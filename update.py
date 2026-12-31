"""每日檢查：比對 Yahoo 汽車、愛車酷、Giant、Merida、Canyon，結果寫進 data/auto.json。

只寫 data/auto.json，不會動 cars.json 等手動整理的資料；網頁載入時才把兩者合併。
某個來源讀不到或讀到的數量異常時，跳過該來源並保留上次的結果。
第一次執行只記錄現況，不會把既有車款當成新車。
"""
import datetime, html.parser, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
AUTO = ROOT / 'data' / 'auto.json'
YAHOO = 'https://autos.yahoo.com.tw/new-cars/make/'
MAKES = {'toyota': 'Toyota', 'honda': 'Honda', 'mazda': 'Mazda', 'nissan': 'Nissan', 'hyundai': 'Hyundai',
         'kia': 'Kia', 'ford': 'Ford', 'mitsubishi': 'Mitsubishi', 'foxtron': 'Foxtron', 'tesla': 'Tesla',
         'mg': 'MG', 'subaru': 'Subaru', 'suzuki': 'Suzuki', 'volkswagen': 'Volkswagen', 'skoda': 'Škoda',
         'lexus': 'Lexus', 'bmw': 'BMW', 'm-benz': 'Mercedes-Benz', 'audi': 'Audi', 'volvo': 'Volvo', 'porsche': 'Porsche'}
SICAR = 'https://sicar.com.tw/news/domestic'
LAUNCH = re.compile('上市|登場|發表|預售|開賣|售價|萬元?起|登台|抵台|亮相|接單')
NOISE = re.compile('促銷|優惠|租賃|試駕|展示中心|服務中心|贊助|銷售|召回|公益|獎|回顧|快閃|機車|總經理|測試')
BIKES = [('Giant', 'https://www.giant-bicycles.com/tw/bikes/road-bikes/performance-and-racing', r'/tw/(bikes-[\w-]+)$'),
         ('Giant', 'https://www.giant-bicycles.com/tw/bikes/road-bikes/triathlon-and-time-trial', r'/tw/(bikes-[\w-]+)$'),
         ('Merida', 'https://www.merida-bikes.com/zh-tw/bikefinder/tag/reacto-rui-ke-duo-44/root/no-filters', r'/zh-tw/bike/(\d+)(?:-\d+)?/([\w-]+)$'),
         ('Merida', 'https://www.merida-bikes.com/zh-tw/bikefinder/tag/scultura-si-te-la-43/root/bikes-subcategory', r'/zh-tw/bike/(\d+)(?:-\d+)?/([\w-]+)$'),
         ('Merida', 'https://www.merida-bikes.com/zh-tw/bikefinder/tag/warp-tri-45', r'/zh-tw/bike/(\d+)(?:-\d+)?/([\w-]+)$'),
         ('Canyon', 'https://www.canyon.com/en-tw/road-bikes/', r'/en-tw/road-bikes/[\w/-]+/([\w-]+)/(\d+)\.html$')]
PAUSE = 3


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.href, self.text = [], None, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a':
            self.close_link()
            self.href, self.text = a.get('href'), []
        elif tag == 'img' and self.href and a.get('alt'):
            self.text.append(a['alt'])

    def handle_endtag(self, tag):
        if tag == 'a':
            self.close_link()

    def handle_data(self, data):
        if self.href:
            self.text.append(data)

    def close_link(self):
        if self.href:
            self.out.append((self.href, ' '.join(' '.join(self.text).split())))
        self.href = None


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; car-site-daily-check)',
                                               'Accept-Language': 'zh-TW,zh;q=0.9'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode(r.headers.get_content_charset() or 'utf-8', 'replace')


def links(url):
    p = Links()
    p.feed(get(url))
    p.close_link()
    return [(urllib.parse.urljoin(url, h).split('#')[0].split('?')[0], t) for h, t in p.out]


def parse_yahoo(pairs, make):
    """{車系: (年式, 是否新一代, 網址, 名稱, 最低, 最高)}，每個車系只留最新年式。"""
    best = {}
    for url, text in pairs:
        m = re.search(r'/new-cars/model/(.+)-(20\d\d)$', urllib.parse.unquote(url))
        p = re.search(r'(\d+(?:\.\d+)?)\s*[-–~]\s*(\d+(?:\.\d+)?)\s*萬?\s*$', text)
        if not (m and p and m[1].startswith(make + '-')):
            continue
        new, family, year = '(new)' in m[1], m[1].replace('(new)', ''), int(m[2])
        lo, hi = float(p[1]), float(p[2])
        if not 30 <= lo <= hi <= 6000:
            continue
        name = re.sub(r'\s*\(NEW\)', '', text[:p.start()], flags=re.I)
        name = re.split(r'20\d\d', name)[-1].strip() or family
        if family not in best or (year, new) > best[family][:2]:
            best[family] = (year, new, url, name, lo, hi)
    return best


def tidy(name, make, brand):
    for b in (brand, make, 'M-Benz', 'Skoda'):
        if name.lower().startswith(b.lower() + ' '):
            return name[len(b) + 1:]
    return name


def family_of(car):
    m = re.search(r'/new-cars/model/(.+)-20\d\d$', urllib.parse.unquote(car['src']))
    return (m[1] if m else re.sub(r'-20\d\d$', '', car['id'])).replace('(new)', '').replace('.', '-')


def run(fetch=links, today=None):
    today = today or (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).date()
    day = today.isoformat()
    base = json.loads((ROOT / 'data/cars.json').read_text('utf-8'))
    auto = json.loads(AUTO.read_text('utf-8')) if AUTO.exists() else {}
    for k, v in dict(yahoo={}, links={}, patch={}, added=[], news=[], fails=0).items():
        auto.setdefault(k, v)
    known = {family_of(c): c for c in base}
    # 12 月 28、30 日誤判成新品的兩款 Canyon 補貨車，從動態裡移除
    auto['news'] = [n for n in auto['news'] if not re.search(r'/ultimate-cfr-(axs/4071|di2/4069)\.html$', n['src'])]
    found, failed, ok = [], [], []

    def read(label, url):
        try:
            time.sleep(PAUSE if fetch is links else 0)
            return fetch(url)
        except Exception as e:
            failed.append(f'{label}（{type(e).__name__}: {str(e)[:80]}）')

    def news(kind, status, title, price, note, src):
        auto['news'].insert(0, dict(date=day, kind=kind, status=status, title=title, price=price, note=note, src=src, auto=1))

    for make, brand in MAKES.items():
        pairs = read('Yahoo ' + brand, YAHOO + make)
        if pairs is None:
            continue
        now, seen = parse_yahoo(pairs, make), auto['yahoo'].get(make)
        if not now or (seen and len(now) < len(seen) / 2):
            failed.append(f'Yahoo {brand}（只讀到 {len(now)} 款，判定異常）')
            continue
        ok.append(f'Yahoo {brand} {len(now)} 款')
        for fam, (year, new, url, name, lo, hi) in now.items():
            old, model = (seen or {}).get(fam), tidy(name, make, brand)
            rng = f'{lo:g} 萬' if lo == hi else f'{lo:g}–{hi:g} 萬'
            car = known.get(fam.replace('.', '-'))
            if seen is None:
                continue
            if old is None:
                found.append(f'新車款：{brand} {model}（{year} 年式）{rng} {url}')
                news('汽車', '上架', f'{brand} {model}（{year} 年式）', rng, 'Yahoo 汽車新增的車款', url)
                if not car and not any(a['fam'] == fam for a in auto['added']):
                    auto['added'].append(dict(fam=fam, id='auto-' + re.sub(r'[^\w-]', '-', fam), brand=brand, model=model, year=year, body='',
                                              fuel=[], min=lo, max=hi, src=url, sold=None, note=f'{day} 自動加入，性能資料待補', trims=[], dim=None))
                continue
            if old[:4] == [year, new, lo, hi]:
                continue
            jump = max(abs(lo / old[2] - 1), abs(hi / old[3] - 1)) > .4
            newer = [year, new] > old[:2]
            what = f'{year} 年式上架' if newer else '售價調整'
            was = f'原為 {old[2]:g}–{old[3]:g} 萬'
            found.append(f'{what}：{brand} {model} {rng}（{was}）{url}' + ('，變動超過四成，網站價格未自動更改，請人工確認' if jump else ''))
            if jump:
                continue
            news('汽車', '新年式' if newer else '改價', f'{brand} {model}（{year} 年式）', rng, was, url)
            for a in auto['added']:
                if a['fam'] == fam:
                    a.update(year=year, min=lo, max=hi, src=url)
            if car:
                auto['patch'][car['id']] = dict(base=[car['year'], car['min'], car['max']], year=year, min=lo, max=hi, src=url,
                                                note=f'{day} 售價自動更新，車型明細為先前資料')
        merged = {f: v for f, v in (seen or {}).items()}
        merged.update({f: [v[0], v[1], v[4], v[5]] for f, v in now.items()})
        auto['yahoo'][make] = merged

    def fresh(label, url, pick):
        """回傳這次才出現的項目；第一次只記錄。"""
        pairs = read(label, url)
        if pairs is None:
            return []
        now = {}
        for u, t in pairs:
            r = pick(u, t)
            if r and len(r[1]) > len(now.get(r[0], ('', ''))[0]):
                now[r[0]] = (r[1], u)
        seen = auto['links'].get(url)
        if not now:
            failed.append(f'{label}（沒有讀到項目，網頁可能改版）')
            return []
        ok.append(f'{label} {len(now)} 項')
        auto['links'][url] = list(dict.fromkeys([*now, *(seen or [])]))[:600]
        if 'canyon.com' in url and seen:
            # 只列有庫存的車，補貨會讓舊款重新出現；商品編號比看過的都大才算新品
            top = max(int(k.split('/')[-1]) for k in seen)
            return [v for k, v in now.items() if int(k.split('/')[-1]) > top]
        return [] if seen is None else [v for k, v in now.items() if k not in seen]

    def article(u, t):
        m = re.search(r'sicar\.com\.tw/article/([^/]+)$', u)
        return (m[1], t) if m and len(t) > 8 else None

    for title, url in fresh('愛車酷新聞', SICAR, article):
        title = re.sub(r'^(20\d\d[./-]\d+[./-]\d+)\s*|\s*(20\d\d[./-]\d+[./-]\d+)$', '', title)[:90]
        if LAUNCH.search(title) and not NOISE.search(title):
            p = re.search(r'\d[\d,.]*\s*萬', title)
            found.append(f'新車消息：{title} {url}')
            news('汽車', '預售' if '預售' in title else '消息', title, p[0] if p else '', '愛車酷報導', url)

    for brand, url, pat in BIKES:
        def bike(u, t, pat=pat, brand=brand):
            m = re.search(pat, u)
            return ('/'.join(m.groups()), t or m.groups()[0 if brand != 'Merida' else 1].replace('-', ' ')) if m else None
        for text, u in fresh(f'{brand} {urllib.parse.urlparse(url).path.rstrip("/").split("/")[-1]}', url, bike):
            p = re.search(r'(?:NT\$|US\$|\$)\s?[\d,]+', text)
            name = re.split(r'\s*(?:Current price|目前價格|NT\$|US\$|\$)', text)[0][:70].strip() or u.split('/')[-1]
            name = name if name.lower().startswith(brand.lower()) else f'{brand} {name}'
            if any(n['src'] == u for n in auto['news']):
                continue
            found.append(f'自行車新品：{name} {p[0] if p else ""} {u}')
            news('自行車', '上架', name, p[0] if p else '', f'{brand} 官網新增', u)

    auto['news'] = auto['news'][:200]
    if ok:
        auto['checked'], auto['fails'] = day, 0
    else:
        auto['fails'] += 1
    if found:
        auto['updated'] = day
    return auto, found, failed, ok


def main():
    first = not AUTO.exists()
    auto, found, failed, ok = run()
    tmp = AUTO.with_suffix('.tmp')
    tmp.write_text(json.dumps(auto, ensure_ascii=False, indent=0), 'utf-8')
    tmp.replace(AUTO)
    report = '\n'.join([f'讀取成功：{len(ok)} 個來源', *('- ' + x for x in ok), '', f'讀取失敗：{len(failed)} 個來源', *('- ' + x for x in failed)])
    print('\n'.join(found) or '沒有新消息', '\n\n' + report)
    new = [x for x in found if not x.startswith('售價調整')]
    if os.environ.get('GITHUB_ACTIONS'):
        manual = os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch'
        text = f'新車通知：{len(new)} 則\n\n' + '\n\n'.join(new) if new else ''
        if not text and manual:
            text = f'測試訊息：Telegram 通知設定成功。\n這次讀到 {len(ok)} 個來源，{len(failed)} 個讀取失敗，沒有新款。'
        pathlib.Path('telegram.txt').write_text(text, 'utf-8')
    title = body = ''
    if first:
        title = '每日檢查已啟用'
        body = '收到這封信，表示通知設定成功。之後有新車、新年式或改價才會再通知。\n\n' + report
    elif found:
        title = f'新車通知 {auto["updated"]}：{len(found)} 則'
        body = '\n'.join('- ' + x for x in found) + '\n\n由程式自動判讀，請以原廠公告為準。'
    elif auto['fails'] and auto['fails'] % 7 == 3:
        title, body = '每日檢查連續 3 天以上讀不到資料', report
    if title and os.environ.get('GITHUB_ACTIONS'):
        pathlib.Path('issue_title.txt').write_text(title, 'utf-8')
        pathlib.Path('issue_body.md').write_text(body[:60000], 'utf-8')


def telegram():
    """把 telegram.txt 傳給每個 ID。token 和 ID 只從環境變數讀，任何情況都不印出來，失敗也不中斷流程。"""
    token = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
    # 可以放多個 ID（個人、群組），用逗點、頓號、分號、空白或換行分開；手機輸入的長減號也接受
    raw = re.sub(r'[−–—－]', '-', os.environ.get('TELEGRAM_CHAT_ID', ''))
    chats = list(dict.fromkeys(x for x in re.split(r'[\s,，、;；]+', raw) if x))
    f = pathlib.Path('telegram.txt')
    text = f.read_text('utf-8') if f.exists() else ''
    if not (token and chats):
        return print('沒有設定 Telegram，略過')
    if not text:
        return print('沒有新款，不傳 Telegram')
    parts = ['']
    for block in text.split('\n\n'):
        if len(parts[-1]) + len(block) > 3500:
            parts.append('')
        parts[-1] += block[:3500] + '\n\n'
    hint = {401: 'token 不正確', 404: 'token 不正確', 400: 'ID 不正確，或 bot 還沒加入這個群組',
            403: 'bot 被封鎖、被移出群組，或還沒按 Start'}
    for n, chat in enumerate(chats, 1):
        try:
            for part in parts:
                data = urllib.parse.urlencode(dict(chat_id=chat, text=part.strip(), disable_web_page_preview='true')).encode()
                urllib.request.urlopen(f'https://api.telegram.org/bot{token}/sendMessage', data, timeout=30).close()
            print(f'Telegram 第 {n} 個 ID：已送出')
        except urllib.error.HTTPError as e:
            why = hint.get(e.code, '請稍後再試')
            try:
                if 'migrate_to_chat_id' in json.loads(e.read()).get('parameters', {}):
                    why = '群組已升級，ID 換了，請重新查一次群組 ID'
            except Exception:
                pass
            print(f'::warning::Telegram 第 {n} 個 ID 傳送失敗（{e.code}）：{why}')
        except Exception as e:
            print(f'::warning::Telegram 第 {n} 個 ID 傳送失敗（{type(e).__name__}）')


if __name__ == '__main__':
    telegram() if '--telegram' in sys.argv else main()
