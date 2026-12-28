# 由 build_data.py 載入。價格單位：元；重量 kg（輪組 g）
G="https://www.giant-bicycles.com/tw/";MB="https://www.merida-bikes.com/zh-tw/bike/";C="https://www.canyon.com/en-tw/road-bikes/"
TH="https://www.threads.com/@springfieldbikestaiwan/post/DVkkG6PgV7o/"
PC="https://24h.pchome.com.tw/store/LCZQBN";SP="https://specialized.com.tw/collections/performance-road-bikes?page=2"
USD=33.1  # 2026-12-22 收盤 33.12
# 含稅估算：關稅（整車 6%、輪組 5%）再加營業稅 5%，以商品價計，未含運費保險。稅率出處 https://0523.tw/cycling-equipment-import
TAX_BIKE=1.06*1.05;TAX_PART=1.05*1.05
# 品牌|車款|類型|價格(U=美元)|變速|輪組|功率計 y/n/空白|重量|來源|價格性質
B=f'''Giant|Propel Advanced SL 0 Campagnolo|空力|428000|Campagnolo Super Record 13|CADEX Max 50|y||{G}propel-advanced-sl-0-campagnolo-2027|官網
Giant|Propel Advanced SL 0 RED|空力|358000|SRAM RED AXS|CADEX Max 50|y||{G}propel-advanced-sl-0-red-2027|官網
Giant|Propel Advanced SL 1 Ultegra 特仕車|空力|258000|Shimano Ultegra Di2|CADEX Ultra 50|y||{G}propel-advanced-sl-1-ultegra--gts--2027|官網
Giant|Propel Advanced SL 1 Force 特仕車|空力|258000|SRAM Force AXS|CADEX Ultra 50|y||{G}propel-advanced-sl-1-force--gts--2027|官網
Giant|Propel Advanced SL 1|空力|238000|Shimano Ultegra Di2|Giant SLR 0 50|y||{G}propel-advanced-sl-1-2027|官網
Giant|Propel Advanced Pro 0 Dura-Ace|空力|258000|Shimano Dura-Ace Di2|CADEX Ultra 50|||{G}propel-advanced-pro-0-dura-ace--gts--2027|官網
Giant|Propel Advanced Pro 0 Di2|空力|188000|Shimano Ultegra Di2|Giant SLR 0 50|y||{G}propel-advanced-pro-0-di2-2027|官網
Giant|Propel Advanced Pro 0 AXS|空力|188000|SRAM Force AXS|Giant SLR 0 50|y||{G}propel-advanced-pro-0-axs-2027|官網
Giant|Propel Advanced Pro 1 AXS|空力|138000|SRAM Rival AXS|Giant SLR 1 50|y||{G}propel-advanced-pro-1-axs-2027|官網
Giant|Propel Advanced|空力|78800|||||{G}bikes-propel-advanced-2027|官網
Giant|TCR Advanced SL 0 RED|全能|338000|SRAM RED AXS|CADEX Max 40|y||{G}tcr-advanced-sl-0-red-2027|官網
Giant|TCR Advanced SL 1 邁阿密霓彩|全能|258000|Shimano Ultegra Di2|CADEX 40 Ultra|y||{G}tcr-advanced-sl-1--gts--2027|官網
Giant|TCR Advanced Pro|全能|175000|||||{G}bikes-tcr-advanced-pro-2027|官網
Giant|TCR Advanced 0 AXS|全能|118000|SRAM Rival AXS|Giant SLR 2 40|||{G}tcr-advanced-0-axs-2027|官網
Giant|TCR Advanced 2 KOM|全能|68800|Shimano 105|Giant P-R1 鋁輪|||{G}tcr-advanced-2-kom-2027|官網
Giant|TCR Advanced 3|全能|52800|Shimano Tiagra|Giant S-R2 鋁輪|||{G}tcr-advanced-3-2027|官網
Giant|Defy Advanced Pro|耐力|168000|||||{G}bikes-defy-advanced-pro-2027|官網
Giant|Defy Advanced|耐力|68800|||||{G}bikes-defy-advanced-2027|官網
Giant|Contend SL|入門|36800|||||{G}bikes-contend-sl-2027|官網
Giant|Contend|入門|23800|||||{G}bikes-contend|官網
Giant|SCR|入門|16800|||||{G}bikes-scr-2024|官網
Giant|Trinity Advanced SL 0|三鐵|368000|SRAM RED AXS|CADEX 4-Spoke 碟煞輪組|y||{G}trinity-advanced-sl-0-2027|官網
Giant|Trinity Advanced SL 1|三鐵|238000|SRAM Force AXS|Giant SLR 1 50|y||{G}trinity-advanced-sl-1-2027|官網
Giant|Trinity Advanced SL 2|三鐵|198000|SRAM Rival AXS|Giant SLR 2 50|y||{G}trinity-advanced-sl-2-2027|官網
Merida|Reacto One|空力|338000|Shimano Dura-Ace Di2|||7.5|{MB}5927/reacto-one|車店報價
Merida|Reacto 10K|空力|318000|SRAM RED AXS|||7.4|{MB}5925/reacto-10k|車店報價
Merida|Reacto Team|空力|318000|Shimano Dura-Ace Di2|||7.1|{MB}5926/reacto-team|車店報價
Merida|Reacto Pro|空力|258000|Shimano Dura-Ace Di2|||7.7|{MB}5928/reacto-pro|車店報價
Merida|Reacto 9000|空力|218000|Shimano Ultegra Di2|Reynolds BL 60 Expert|||{MB}5929/reacto-9000|車店報價
Merida|Reacto 8000|空力|158000|Shimano Ultegra Di2||||{MB}5930/reacto-8000|車店報價
Merida|Reacto 7000|空力|155000|SRAM Rival AXS|||8.4|{MB}5931/reacto-7000|車店報價
Merida|Reacto 6000|空力|128000|Shimano 105 Di2|||8.4|{MB}5933/reacto-6000-ch|車店報價
Merida|Reacto 5000|空力|99800|Shimano 105 Di2|||9.2|{MB}5934/reacto-5000-ch|車店報價
Merida|Reacto 4000|空力|76000|Shimano 105||||{MB}5935/reacto-4000|車店報價
Merida|Scultura 9000|全能|208000|Shimano Ultegra Di2||||{PC}|通路原價
Merida|Scultura 6000|全能|113000|Shimano 105 Di2|SC45 碳輪組|||{PC}|通路原價
Merida|Scultura 5000|全能|93800|Shimano 105 Di2||||{PC}|通路原價
Merida|Scultura 4000|全能|64800|Shimano 105||||{PC}|通路原價
Merida|Scultura Endurance 6000|耐力|89000|Shimano 105 Di2||||{PC}|通路原價
Merida|Scultura Endurance 4000|耐力|60500|||||{PC}|通路原價
Merida|Scultura Rim 100|入門|23800|Shimano CUES|||9.6|{PC}|通路原價
Merida|Time Warp Tri Limited|三鐵|U6845|Shimano Ultegra Di2|Vision SC 60|||{MB}5672/time-warp-tri-limited-26|澳洲定價換算
Merida|Time Warp Tri 5000|三鐵|U5019|Shimano 105 Di2|Merida Expert CW 鋁輪|||{MB}5673/time-warp-tri-5000-26|澳洲定價換算
Specialized|S-Works Tarmac SL8 Dura-Ace|全能|410000|Shimano Dura-Ace Di2|Roval Rapide CLX II|y|6.62|https://www.specialized.com/tw/zh/s-works-tarmac-sl8-shimano-dura-ace-di2/p/4221536|官網
Specialized|S-Works Tarmac SL8 RED|全能|410000|SRAM RED AXS||||{SP}|官網
Specialized|Tarmac SL8 Pro Ultegra|全能|260000|Shimano Ultegra Di2||||{SP}|官網
Specialized|Tarmac SL8 Pro Force|全能|260000|SRAM Force AXS||||{SP}|官網
Specialized|Tarmac SL8 Expert Ultegra|全能|205000|Shimano Ultegra Di2||||{SP}|官網
Specialized|Tarmac SL8 Expert Rival|全能|205000|SRAM Rival AXS||||{SP}|官網
Specialized|Aethos Comp|全能|130000|Shimano 105 Di2||||{SP}|官網
Canyon|Aeroad CFR Di2|空力|U7999|Shimano Dura-Ace Di2|DT Swiss ARC 1100|||{C}aero-bikes/aeroad/cfr/aeroad-cfr-di2/4480.html|台灣站美元
Canyon|Aeroad CF SLX 8 Di2|空力|U4749|Shimano Ultegra Di2|DT Swiss ARC 1600|||{C}aero-bikes/aeroad/cf-slx/aeroad-cf-slx-8-di2/4533.html|台灣站美元
Canyon|Aeroad CF SLX 7 Di2|空力|U3549|Shimano 105 Di2|DT Swiss ARC 1600|||{C}aero-bikes/aeroad/cf-slx/aeroad-cf-slx-7-di2/4531.html|台灣站美元
Canyon|Ultimate CF SLX 8 Di2|全能|U4349|Shimano Ultegra Di2|DT Swiss ARC 1400|||{C}race-bikes/ultimate/cf-slx/ultimate-cf-slx-8-di2/4372.html|台灣站美元
Canyon|Ultimate CF 7|全能|U2649|Shimano 105|碳輪組|||{C}race-bikes/ultimate/cf-sl/ultimate-cf-7/4367.html|台灣站美元
Canyon|Endurace CFR Di2|耐力|U7999|Shimano Dura-Ace Di2|DT Swiss ARC 1100 65|||{C}endurance-bikes/endurace/cfr/endurace-cfr-di2/4434.html|台灣站美元
Canyon|Endurace CF SLX 8 Di2|耐力|U3999|Shimano Ultegra Di2|碳輪組|||{C}endurance-bikes/endurace/cf-slx/endurace-cf-slx-8-di2/4432.html|台灣站美元
Canyon|Endurace CF 7|耐力|U2199|Shimano 105|碳輪組|||{C}endurance-bikes/endurace/cf/endurace-cf-7/4427.html|台灣站美元
Canyon|Endurace AllRoad|入門|U1099|Shimano CUES|鋁輪組|||{C}endurance-bikes/endurace/allroad/endurace-allroad/4477.html|台灣站美元
Canyon|Speedmax CFR Di2|三鐵|U10850|Shimano Dura-Ace Di2|DT Swiss ARC 1100|||{C}triathlon-bikes/speedmax/cfr/speedmax-cfr-di2/4525.html|台灣站美元
Canyon|Speedmax CFR AXS|三鐵|U10850|SRAM RED AXS|DT Swiss ARC 1100|||{C}triathlon-bikes/speedmax/cfr/speedmax-cfr-axs/4524.html|台灣站美元
Canyon|Speedmax CF SLX 8 Di2|三鐵|U5819|Shimano Ultegra Di2||||{C}triathlon-bikes/speedmax/cf-slx/speedmax-cf-slx-8-di2/4135.html|台灣站美元
Canyon|Speedmax CF 7 Di2 Race|三鐵|U5099|Shimano 105 Di2|DT Swiss ARC 1600|||{C}triathlon-bikes/speedmax/cf/speedmax-cf-7-di2-race/4137.html|台灣站美元
Cervélo|S5 RED AXS|空力|U14500|SRAM RED AXS||||https://www.cervelo.com/products/s5-red-axs-2027|美國官網
Cervélo|S5 Dura-Ace Di2|空力|U14350|Shimano Dura-Ace Di2||||https://www.cervelo.com/products/s5-dura-ace-di2-2027|美國官網
Cervélo|S5 Force AXS|空力|U10250|SRAM Force AXS||||https://www.cervelo.com/products/s5-force-axs-2027|美國官網
Cervélo|S5 Ultegra Di2|空力|U10100|Shimano Ultegra Di2||||https://www.cervelo.com/products/s5-ultegra-di2-2027|美國官網
Cervélo|R5 RED AXS|全能|U14400|SRAM RED AXS||||https://www.cervelo.com/products/r5-red-axs-2027|美國官網
Cervélo|R5 Dura-Ace Di2|全能|U14150|Shimano Dura-Ace Di2||||https://www.cervelo.com/products/r5-dura-ace-di2-2027|美國官網
Cervélo|R5 Force AXS|全能|U10250|SRAM Force AXS||||https://www.cervelo.com/products/r5-force-axs-2027|美國官網
Cervélo|R5 Ultegra Di2|全能|U10100|Shimano Ultegra Di2||||https://www.cervelo.com/products/r5-ultegra-di2-2027|美國官網
Cervélo|Soloist RED AXS|全能|U11000|SRAM RED AXS||||https://www.cervelo.com/products/soloist-red-axs-2027|美國官網
Cervélo|Soloist Force AXS|全能|U8500|SRAM Force AXS||||https://www.cervelo.com/products/soloist-force-axs-2027|美國官網
Cervélo|Soloist Ultegra Di2|全能|U8250|Shimano Ultegra Di2||||https://www.cervelo.com/products/soloist-ultegra-di2-2027|美國官網
Cervélo|Soloist Rival AXS|全能|U6800|SRAM Rival AXS||||https://www.cervelo.com/products/soloist-rival-axs-2027|美國官網
Cervélo|Caledonia-5 RED AXS|耐力|U12750|SRAM RED AXS||||https://www.cervelo.com/products/caledonia-5-red-axs-2027|美國官網
Cervélo|Caledonia-5 Dura-Ace Di2|耐力|U12500|Shimano Dura-Ace Di2||||https://www.cervelo.com/products/caledonia-5-dura-ace-di2-2027|美國官網
Cervélo|Caledonia-5 Force AXS|耐力|U9000|SRAM Force AXS||||https://www.cervelo.com/products/caledonia-5-force-axs-2027|美國官網
Cervélo|Caledonia-5 Ultegra Di2|耐力|U8950|Shimano Ultegra Di2||||https://www.cervelo.com/products/caledonia-5-ultegra-di2-2027|美國官網
Cervélo|Caledonia-5 Rival AXS|耐力|U7400|SRAM Rival AXS||||https://www.cervelo.com/products/caledonia-5-rival-axs-2027|美國官網
Cervélo|P5 RED AXS 1|三鐵|U14750|SRAM RED AXS||||https://www.cervelo.com/products/p5-red-axs-1-2027|美國官網
Cervélo|P5 Dura-Ace Di2|三鐵|U14500|Shimano Dura-Ace Di2||||https://www.cervelo.com/products/p5-dura-ace-di2-2027|美國官網
Cervélo|P5 Force AXS|三鐵|U11000|SRAM Force AXS||||https://www.cervelo.com/products/p5-force-axs-2027|美國官網
Cervélo|P5 Ultegra Di2|三鐵|U10650|Shimano Ultegra Di2||||https://www.cervelo.com/products/p5-ultegra-di2-2027|美國官網
Cervélo|P-Series Ultegra Di2|三鐵|U8800|Shimano Ultegra Di2||||https://www.cervelo.com/products/p-series-ultegra-di2-2027|美國官網
Cervélo|P-Series Rival AXS 1|三鐵|U6950|SRAM Rival AXS||||https://www.cervelo.com/products/p-series-rival-axs-1-2027|美國官網
Cervélo|P-Series 105 Di2|三鐵|U6700|Shimano 105 Di2||||https://www.cervelo.com/products/p-series-105-di2-2027|美國官網
Trek|Madone SLR 9 Gen 8|空力|U12900|Shimano Dura-Ace Di2|Bontrager Aeolus RSL 51|||https://www.trekbikes.com/us/en_US/bikes/road-bikes/performance-road-bikes/madone/p/46707/|美國官網
Trek|Madone SL 7 Gen 8|空力|U6000|||||https://www.trekhp.com/product/trek-madone-sl-7-gen-8-1246986-1.htm|美國車店
Trek|Madone SL 6 AXS Gen 8|空力|U5000|||||https://www.trekhp.com/product/trek-madone-sl-6-axs-gen-8-1268290-1.htm|美國車店
Trek|Madone SL 5 Gen 8|空力|U3700|||||https://www.trekhp.com/product/trek-madone-sl-5-gen-8-770598-1.htm|美國車店
Trek|Domane SLR 7 AXS Gen 5|耐力|U8500|||||https://www.trekhp.com/product/trek-domane-slr-7-axs-gen-5-1260891-1.htm|美國車店
Trek|Domane SL 7 Gen 4|耐力|U6800|||||https://www.trekhp.com/product/trek-domane-sl-7-gen-4-1245370-1.htm|美國車店
Trek|Domane SL 6 AXS Gen 5|耐力|U4200|||||https://www.trekhp.com/product/trek-domane-sl-6-axs-gen-5-1260889-1.htm|美國車店
Trek|Domane SL 5 Gen 5|耐力|U2700|||||https://www.trekhp.com/product/trek-domane-sl-5-gen-5-1260892-1.htm|美國車店
Trek|Domane SL 4 Gen 5|耐力|U2400|||||https://www.trekhp.com/product/trek-domane-sl-4-gen-5-1260890-1.htm|美國車店
Trek|Domane AL 5 Gen 4|入門|U2000|||||https://www.trekhp.com/product/trek-domane-al-5-gen-4-1258675-1.htm|美國車店
Trek|Domane AL 4 Gen 4|入門|U1600|||||https://www.trekhp.com/product/trek-domane-al-4-gen-4-1258681-1.htm|美國車店
Trek|Domane AL 2 Gen 4|入門|U1200|||||https://www.trekhp.com/product/trek-domane-al-2-gen-4-1258665-1.htm|美國車店
Trek|Speed Concept SLR 7 AXS|三鐵|U11200|||||https://www.trekhp.com/product/trek-speed-concept-slr-7-axs-737330-1.htm|美國車店'''
import re
sl=lambda s:re.sub(r'[^a-z0-9\u4e00-\u9fff]+','-',s.lower()).strip('-')
bikes=[]
for l in B.split('\n'):
    b,m,k,p,g,w,pm,kg,src,pt=l.split('|');u=p[:1]=='U'
    bikes.append(dict(id=sl(b+' '+m),brand=b,model=m,kind=k,price=(round(int(p[1:])*USD*TAX_BIKE,-2) if u else n(p)),usd=int(p[1:]) if u else None,group=g,wheels=w,pm={'y':True}.get(pm),kg=n(kg),src=src,priceType=pt))
    if 'Reacto' in m: bikes[-1]['priceSrc']=TH
    if 'Time Warp' in m: bikes[-1]['priceSrc']='https://99spokes.com/en/bikes/merida/2027/time-warp-tri-limited' if 'Limited' in m else 'https://99spokes.com/bikes/merida/2025/time-warp-tri-5000'
FP="https://www.findprice.com.tw/g/dt%20swiss%20%E8%BC%AA%E7%B5%84";BG="https://biggo.com.tw/s/Shimano%20R9270/"
WD=f'''Giant|SLR 0 50|55800|1370|50|50|22.4|{G}slr-50-0-wheelsystem-2026|官網
Giant|SLR 1 50|45800|1460|50|50|22.4|{G}slr-50-1-wheelsystem-2026|官網
Giant|SLR 0 40 Disc|55800||40|40||{G}slr-0-40-disc|官網
Giant|SLR 1 40 Disc|42800||40|40||{G}slr-1-40-disc|官網
Giant|Vuelta Pro 50|23800||50|50||{G}p-x2-disc-brake---thru-axle-hub|官網
Giant|Vuelta Pro 40|23800||40|40||{G}p-r2-disc-brake---thru-axle-hub|官網
Giant|Vuelta 50|16800||50|50||{G}p-r2-disc-brake---thru-qr-hub|官網
CADEX|Ultra 50 Disc|95000|1349|50|50|22.4|https://www.cadex-cycling.com/tw/showcase/cadex-50-wheels|官網
Roval|Rapide CLX III|41000|1305|51|48||https://specialized.com.tw/products/roval-rapide-clx-iii-1000256237|官網
Roval|Rapide CL III|21000|1555|51|48||https://specialized.com.tw/products/roval-rapide-cl-iii-1000256260|官網
Roval|Alpinist CLX III|41000|1131||||https://specialized.com.tw/products/roval-alpinist-clx-iii-1000256320|官網
Shimano|Dura-Ace C50 (R9270)|72590||50|50||{BG}|通路價
Shimano|Dura-Ace C36 (R9270)|66077||36|36||{BG}|通路價
DT Swiss|ARC 1100 Dicut|83788|||||{FP}|通路價
DT Swiss|ERC 1100 Dicut 45|83788||45|45||{FP}|通路價
DT Swiss|ARC 1400 Dicut|63615|||||{FP}|通路價
DT Swiss|ERC 1400 Dicut|63615|||||{FP}|通路價
DT Swiss|PR 1400 Dicut 碟煞（鋁）|25000|||||{FP}|通路價
Zipp|404 S|U1300|1585|50|50|23|https://shop.sram.com/collections/zipp/products/404-s|美國官網
Zipp|303 SW|U2200|1440|40|40|25|https://shop.sram.com/collections/zipp/products/303-sw|美國官網
Zipp|404 Firecrest|U2150|1559|58|58|23|https://shop.sram.com/collections/zipp/products/404-firecrest|美國官網
Zipp|808 Firecrest|U2450||80|80|23|https://shop.sram.com/collections/zipp/products/808-firecrest|美國官網
Zipp|353 NSW|U4300|1310|40|40|25|https://shop.sram.com/products/353-nsw|美國官網'''
wheels=[]
for l in WD.split('\n'):
    b,m,p,g,f,r,iw,src,pt=l.split('|');u=p[:1]=='U'
    wheels.append(dict(id=sl(b+' '+m),brand=b,model=m,price=(round(int(p[1:])*USD*TAX_PART,-2) if u else n(p)),usd=int(p[1:]) if u else None,g=n(g),front=n(f),rear=n(r),inner=n(iw),src=src,priceType=pt))
S="https://sicar.com.tw/article/"
news=[dict(zip(['date','kind','status','title','price','note','src'],x)) for x in [
('2027-02','汽車','預告','Hyundai 新一代 Venue','約 70 萬級距（媒體推估）','媒體報導最快 2027 年 2 月上市','https://speed.ettoday.net/news/3289997'),
('2027-06','汽車','預告','Infiniti QX65','未公布','媒體報導預計 2027 上半年登台，接替 QX50','https://www.kingautos.net/371630'),
('2027-12','汽車','預告','Toyota GR Corolla','未公布','媒體傳聞 2027 下半年少量導入','https://cars.tvbs.com.tw/car-news/343265'),
('2027-12','汽車','預告','Honda CR-V 第七代','未公布','Honda 預告 2027 年推出','https://news.u-car.com.tw/news/article/90341'),
('2026-12-16','汽車','上市','BMW 7 系列 / i7','485 萬起','i7 50 xDrive 續航最長 727 公里（WLTP）',S+'bmw-7-series-i7-launch-2026'),
('2026-12-19','汽車','上市','Mazda MX-5 2027 年式鋅綠特仕色','140 萬起','開放接單',S+'2027-mx5-zinc-green-metallic'),
('2026-12-17','汽車','上市','Bentley Torcal 純電 SUV','1,068 萬起','',S+'bentley-torcal-ev-suv-taiwan-launch%5D'),
('2026-12-16','汽車','上市','Maserati Grecale 新款','328 萬起','',S+'maserati-new-grecale-taiwan-launch-modena-v6-gt2-stradale-mc12'),
('2026-12-14','汽車','上市','Kia Stonic GT-line','93.9 萬','限量 100 台',S+'kia-the-new-stonic-gt-line-taiwan-launch-939k'),
('2026-12-09','汽車','預售','Nissan Qashqai e-POWER','預售 125.9 萬','正式售價待公布',S+'nissan-qashqai-e-power-q-presale-125900')]]
