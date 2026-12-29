"""依 photos.txt 到 Wikimedia Commons 找開放授權的照片，縮圖存到 img/，作者與授權存到 data/photos.json。
只新增或更換照片，不碰其他資料。任何一張失敗都保留原有照片，下次再試。"""
import datetime, fnmatch, hashlib, html, json, pathlib, re, shutil, time, urllib.error, urllib.parse, urllib.request

API = 'https://commons.wikimedia.org/w/api.php'
OUT, IMG = pathlib.Path('data/photos.json'), pathlib.Path('img')
UA = {'User-Agent': 'car-photo-fetcher/1.0 (scheduled job; python-urllib)'}
FREE = re.compile(r'^(CC0|CC BY(-SA)? \d|CC BY(-SA)?$|Public domain|PDM)', re.I)
# 檔名出現這些字的不是車頭外觀照
SKIP = re.compile(r'interior|dashboard|cockpit|rear|\bback\b|engine|wheel|logo|badge|seat|trunk|boot|cutaway|police|taxi|camera|grille|'
                  r'emblem|(head|tail) ?light|charg|heck|innen|wreck|crash|[-–] h[ _]\d|內裝|車尾', re.I)
FRONT = re.compile(r'front|vorne|[-–] f[ _]\d', re.I)
RETRY_DAYS, LIMIT_SECONDS = 14, 12 * 60


class Stop(Exception):
    """對方要求放慢，今天先停，明天再繼續。"""


def get(url, data=None):
    for wait in (10, 30, 60, None):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, UA), timeout=30) as r:
                return r.read(8_000_000)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503):
                raise
            ask_wait = e.headers.get('Retry-After', '') if e.headers else ''
            if wait is None or (ask_wait.isdigit() and int(ask_wait) > 120):
                raise Stop(f'圖庫限制連線（HTTP {e.code}）')
            time.sleep(max(wait, int(ask_wait) if ask_wait.isdigit() else 0))


def ask(**q):
    q = dict(q, action='query', format='json', formatversion=2, redirects=1, prop='imageinfo',
             iiprop='url|extmetadata|size|mime', iiurlwidth=500, iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist')
    for wait in (10, 20, None):
        r = json.loads(get(API, urllib.parse.urlencode(q).encode()))
        if 'error' not in r:
            break
        # 圖庫的搜尋很忙時稍等再試，還是不行就留到下次
        if wait is None or 'too-busy' not in str(r['error'].get('code')):
            raise RuntimeError(r['error'].get('code'))
        time.sleep(wait)
    return sorted(r.get('query', {}).get('pages', []), key=lambda p: p.get('index', 0))


def text(m, k):
    s = re.sub(r'<[^>]+>', ' ', str(m.get(k, {}).get('value', '')))
    return ' '.join(html.unescape(s).split())


def usable(p):
    """回傳照片資料；沒有開放授權、不是照片或查不到作者就回傳 None。"""
    i = (p.get('imageinfo') or [None])[0]
    if not i or i.get('mime') not in ('image/jpeg', 'image/png') or not i.get('thumburl'):
        return None
    m = i.get('extmetadata', {})
    lic, by = text(m, 'LicenseShortName'), text(m, 'Artist')[:80]
    if not FREE.match(lic) or not by:
        return None
    u = text(m, 'LicenseUrl')
    return dict(title=p['title'], page=i['descriptionurl'], by=by, lic=lic, licUrl=u if u.startswith(('http://', 'https://')) else '',
                thumb=i['thumburl'], ratio=i['width'] / max(i['height'], 1))


def search(words, rule):
    good = []
    for n, p in enumerate(ask(generator='search', gsrsearch=words, gsrnamespace=6, gsrlimit=40)):
        name = p['title'].replace('_', ' ')
        if re.search(rule, name, re.I) and not SKIP.search(name):
            x = usable(p)
            if x and 1.2 < x['ratio'] < 2.3:
                good.append((not FRONT.search(name), n, x))
    return min(good, key=lambda g: g[:2])[2] if good else None


def find(spec):
    for one in spec.split('||'):
        x = find_one(one.strip())
        if x:
            return x


def find_one(spec):
    if spec.startswith('?'):
        words, rule = spec[1:].split('~', 1)
        return search(words.strip(), rule.strip())
    if '/wiki/' in spec:
        spec = urllib.parse.unquote(spec.split('/wiki/', 1)[1].split('?')[0])
    title = 'File:' + re.sub(r'^(File|檔案|文件):', '', spec.replace('_', ' ').strip(), flags=re.I)
    pages = ask(titles=title)
    return usable(pages[0]) if pages else None


def save_image(key, x):
    if urllib.parse.urlsplit(x['thumb']).hostname not in ('upload.wikimedia.org', 'thumb.wikimedia.org'):
        raise RuntimeError('圖片網址不在 Wikimedia：' + str(urllib.parse.urlsplit(x['thumb']).hostname))
    b = get(x['thumb'])
    ext = '.jpg' if b[:3] == b'\xff\xd8\xff' else '.png' if b[:8] == b'\x89PNG\r\n\x1a\n' else None
    if not ext:
        raise RuntimeError('下載的內容不是圖片')
    name = f"{re.sub(r'[^a-z0-9-]+', '', key)}-{hashlib.sha1(x['title'].encode()).hexdigest()[:6]}{ext}"
    IMG.mkdir(exist_ok=True)
    (IMG / name).write_bytes(b)
    return name


def load(f, default):
    try:
        return json.loads(pathlib.Path(f).read_text('utf-8'))
    except Exception:
        return default


def entries():
    """photos.txt 的每一行，加上每日檢查發現、清單裡還沒有的新車。"""
    out = []
    for line in pathlib.Path('photos.txt').read_text('utf-8-sig').splitlines():
        c = [x.strip() for x in line.split('|', 2)]
        if len(c) == 3 and not line.lstrip().startswith('#'):
            out.append((c[1], c[2], False))
    for c in load('data/auto.json', {}).get('added', []):
        if not any(fnmatch.fnmatchcase(c['id'], k) for k, _, _ in out):
            words = re.findall(r'[A-Za-z0-9]+', f"{c['brand']} {c['model']}")
            year = f"({c['year']}|{c['year'] - 1})"      # 檔名要有同一年式才用，避免配到舊款
            rule = ''.join(rf'(?=.*\b{re.escape(w)}\b)' for w in words) + rf'(?=.*{year})'
            out.append((c['id'], f"?{' '.join(words)} {c['year']}~^{rule}", True))
    return out


def run(today, clock=time.monotonic, pause=1.0):
    old = load(OUT, {})
    files, tried = dict(old.get('files', {})), dict(old.get('tried', {}))
    rows, start, stopped, count, bad, why = entries(), clock(), False, 0, [], ''
    # 網頁也會讀這份清單：這裡抓不到的，由看網頁的人的瀏覽器直接向圖庫查
    shutil.copyfile('photos.txt', 'data/photo_list.txt')
    for key, spec, auto in rows:
        if not spec:
            files.pop(key, None)
            continue
        have = files.get(key)
        if have and have['spec'] == spec and (IMG / have['file']).exists():
            continue
        if spec.startswith('img/'):
            name = spec[4:]
            if re.fullmatch(r'[^/\\]+\.(jpe?g|png|webp|gif)', name, re.I) and (IMG / name).exists():
                files[key] = dict(spec=spec, file=name, by='自備照片', lic='', licUrl='', page='')
            else:
                bad.append(f'{key}：找不到 {spec}')
            continue
        last = tried.get(key, {})
        if last.get('spec') == spec and (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(last['date'])).days < RETRY_DAYS:
            continue
        if stopped or clock() - start > LIMIT_SECONDS:
            stopped = True
            continue
        try:
            time.sleep(pause * (3 if '?' in spec else 1))
            x = find(spec)
            if not x:
                files.pop(key, None)
                tried[key] = dict(spec=spec, date=today)
                bad.append(f'{key}：沒有合適的照片')
                continue
            name = save_image(key, x)
            files[key] = dict(spec=spec, file=name, **{k: x[k] for k in ('title', 'page', 'by', 'lic', 'licUrl')}, **({'note': '自動配對'} if auto else {}))
            tried.pop(key, None)
            count += 1
        except Stop as e:
            stopped, why = True, str(e)
        except Exception as e:
            bad.append(f'{key}：{type(e).__name__} {str(e)[:80]}')
    keys = {k for k, _, _ in rows}
    files = {k: v for k, v in files.items() if k in keys}
    tried = {k: v for k, v in tried.items() if k in keys}
    items = {}
    ids = [x['id'] for f in ('cars', 'bikes', 'wheels') for x in load(f'data/{f}.json', [])] + [x['id'] for x in load('data/auto.json', {}).get('added', [])]
    for i in ids:
        # 後面的行優先，方便在最後加一行單獨指定
        k = next((k for k, s, _ in reversed(rows) if fnmatch.fnmatchcase(i, k)), None)
        if k in files:
            items[i] = k
    new = dict(files=files, items=items, tried=tried, stopped=why, problems=bad)
    if new != old:
        tmp = OUT.with_suffix('.tmp')
        tmp.write_text(json.dumps(new, ensure_ascii=False, indent=1), 'utf-8')
        tmp.replace(OUT)
    # 清掉不再使用的下載檔，使用者自己放的照片不動
    used = {v['file'] for v in files.values()}
    for v in old.get('files', {}).values():
        if v['file'] not in used and v.get('page'):
            (IMG / v['file']).unlink(missing_ok=True)
    print(f'### 照片\n\n這次新增 {count} 張，共 {len(files)} 張，{len(items)} 款有照片。' + (f'今天先抓到這裡，下次繼續。{why}' if stopped else ''))
    print(''.join(f'\n- {b}' for b in bad))


if __name__ == '__main__':
    run((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).date().isoformat())
