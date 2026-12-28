# 產生 data/*.json。欄位以 | 分隔；修改下方資料後執行 python3 build_data.py
import json
Y="https://autos.yahoo.com.tw/new-cars/model/"
T="https://cars.tvbs.com.tw/spec/"
# id|品牌|車款|年式|車身|動力(逗號)|最低|最高|來源|11月掛牌|備註
M='''toyota-corolla-cross-2026|Toyota|Corolla Cross|2026|SUV|汽油,油電|80.9|98.9|@toyota/2026-toyota-corolla-cross|3877|
toyota-rav4-2027|Toyota|RAV4|2027|SUV|油電,插電|104|149|https://news.u-car.com.tw/Toyota/RAV4/7326/spec|2112|
toyota-yaris-cross-2026|Toyota|Yaris Cross|2026|SUV|汽油|69.5|79.5||1111|
toyota-corolla-altis-2026|Toyota|Corolla Altis|2026|轎車|汽油,油電|73.5|91.9|@toyota/2026-toyota-corolla-altis|581|
toyota-vios-2026|Toyota|Vios|2026|轎車|汽油|60.9|67.5||658|媒體報導將於 2026 年底停產
toyota-camry-2027|Toyota|Camry|2027|轎車|汽油,油電|100.9|125||477|
toyota-crown-sport-2027|Toyota|Crown Sport|2027|SUV|油電,插電|169|209||534|
toyota-crown-crossover-2027|Toyota|Crown Crossover|2027|轎車|油電|157|195|||
toyota-corolla-sport-2026|Toyota|Corolla Sport|2026|掀背|油電|96.9|96.9|||
toyota-prius-phev-2026|Toyota|Prius PHEV|2026|掀背|插電|129.9|137.9|||
toyota-urban-2026|Toyota|Urban Cruiser|2026|SUV|純電|127|127|||
toyota-bz-2026|Toyota|bZ|2026|SUV|純電|128|128|||
toyota-sienna-2026|Toyota|Sienna|2026|MPV|油電|239|296|||
toyota-granvia-2026|Toyota|Granvia|2026|MPV|柴油|175.2|205|||
toyota-alphard-2026|Toyota|Alphard|2026|MPV|油電|316|330|||
toyota-hilux(new)-2026|Toyota|Hilux|2026|皮卡|柴油|161.9|161.9|||
toyota-land-cruiser-2026|Toyota|Land Cruiser|2026|SUV|汽油|288|290|||
toyota-gr86-2026|Toyota|GR86|2026|跑車|汽油|177|178|||
toyota-gr-yaris-2026|Toyota|GR Yaris|2026|跑車|汽油|195|199|||
toyota-gr-supra-2026|Toyota|GR Supra|2026|跑車|汽油|266|280|||
honda-hr-v-2026|Honda|HR-V|2026|SUV|汽油,油電|79.9|98.5|@honda/2026-honda-hr-v|743|
honda-cr-v-2026|Honda|CR-V|2026|SUV|汽油,油電|99.9|129.9|@honda/2026-honda-cr-v|754|
honda-fit-2026|Honda|Fit|2026|掀背|汽油,油電|75.9|82.9||313|
honda-civic-2027|Honda|Civic e:HEV|2027|掀背|油電|128.9|128.9|https://cartrend.tw/honda-civic-ehev-2027-1289-splus-shift-taiwan/||
honda-zr-v-2026|Honda|ZR-V|2026|SUV|油電|119.9|119.9|||
honda-prelude-2027|Honda|Prelude|2027|跑車|油電|174.9|174.9|||
mazda-cx-5(new)-2026|Mazda|CX-5（第三代）|2026|SUV|汽油|94.9|116.9|@mazda/2026-mazda-cx-5|1279|
mazda-cx-30-2027|Mazda|CX-30|2027|SUV|汽油|88.8|108.8||417|
mazda-3-4d-2027|Mazda|Mazda3 四門|2027|轎車|汽油|88.8|99.8|||
mazda-3-5d-2027|Mazda|Mazda3 五門|2027|掀背|汽油|88.8|99.8|||
mazda-cx-60-2027|Mazda|CX-60|2027|SUV|汽油|129.9|171.9|||
mazda-cx-90-2027|Mazda|CX-90|2027|SUV|汽油|171.9|201.9|||
mazda-mx-5-2027|Mazda|MX-5|2027|跑車|汽油|140|159|||
mazda-2-2026|Mazda|Mazda2|2026|掀背|汽油|64.9|64.9|||
nissan-kicks-2026|Nissan|Kicks|2026|SUV|汽油|74.9|85.5||474|
nissan-sentra-2026|Nissan|Sentra|2026|轎車|汽油|78.5|89.9||287|
nissan-x-trail-2026|Nissan|X-Trail|2026|SUV|汽油,油電|99.9|151.9|@nissan/2026-nissan-x-trail|196|
hyundai-tucson-l-2026|Hyundai|Tucson L|2026|SUV|汽油,油電|99.9|131.9||225|
hyundai-venue-2026|Hyundai|Venue|2026|SUV|汽油|73.9|81.9||307|
hyundai-mufasa-2026|Hyundai|Mufasa|2026|SUV|汽油|85.9|94.9||74|
hyundai-custin-2026|Hyundai|Custin|2026|MPV|汽油|130.9|163.9||173|
hyundai-inster-2026|Hyundai|Inster|2026|掀背|純電|94.9|109.9|||
hyundai-santa-fe-2027|Hyundai|Santa Fe|2027|SUV|油電|172.9|217.9|||
hyundai-palisade-2026|Hyundai|Palisade|2026|SUV|油電|258|258|||
hyundai-staria-2027|Hyundai|Staria|2027|MPV||164.8|228.8|||
kia-sportage-2026|Kia|Sportage|2026|SUV|汽油,油電|119.9|138.9|@kia/2026-kia-sportage||
kia-picanto-2026|Kia|Picanto|2026|掀背|汽油|59.9|70.9|||
kia-stonic-2026|Kia|Stonic|2026|SUV|汽油|89.9|93.9|||12 月推出 GT-line 限量 100 台
kia-sorento-2026|Kia|Sorento|2026|SUV||169.9|194.9|||
kia-carnival-2027|Kia|Carnival|2027|MPV||167.9|212.9|||
kia-ev6-2027|Kia|EV6|2027|SUV|純電|166.9|208.9|||
kia-ev9-2027|Kia|EV9|2027|SUV|純電|279.9|299.9|||
ford-territory-2026|Ford|Territory|2026|SUV|汽油,油電|94.9|109.9|@ford/2026-ford-territory|743|
ford-kuga-2026|Ford|Kuga|2026|SUV|汽油|93.9|93.9|||
ford-focus-5d-2026|Ford|Focus|2026|掀背|汽油|92.9|92.9|||
ford-mustang-2026|Ford|Mustang|2026|跑車|汽油|191.9|261.9|||
ford-tourneo-conect-2026|Ford|Tourneo Connect|2026|MPV||129.8|129.8|||
mitsubishi-xforce-2026|Mitsubishi|Xforce|2026|SUV|汽油|79.9|84.2|@mitsubishi/2026-mitsubishi-xforce|339|
mitsubishi-outlander(new)-2026|Mitsubishi|Outlander|2026|SUV||116.9|138.9|||
mitsubishi-cmc-zinger-2026|Mitsubishi|Zinger|2026|MPV|汽油|72.9|92.5|||
foxtron-bria-2026|Foxtron|Bria|2026|掀背|純電|89.9|114.9||234|
foxtron-cavira-2026|Foxtron|Cavira|2026|SUV|純電|123.9|138.9||552|
tesla-model-y-2026|Tesla|Model Y|2026|SUV|純電|189.99|249.99||23|
tesla-model-3-2026|Tesla|Model 3|2026|轎車|純電|174.99|233.79||660|
mg-hs-2026|MG|HS|2026|SUV||93.9|124.9||97|
mg-zs-2027|MG|ZS|2027|SUV|汽油|69.9|72.9||67|
mg-g50-plus-2026|MG|G50 Plus|2026|MPV|汽油|108.5|113.5||110|
subaru-forester-2027|Subaru|Forester|2027|SUV|汽油|125.8|133.8|||
subaru-crosstrek-2026|Subaru|Crosstrek|2026|SUV||114.8|114.8|||
subaru-e-outback-2027|Subaru|E-Outback|2027|SUV|純電|169.8|169.8|||
subaru-wrx-2026|Subaru|WRX|2026|跑車|汽油|166.8|183.8|||
subaru-brz-2027|Subaru|BRZ|2027|跑車|汽油|180.8|180.8|||
suzuki-swift-2026|Suzuki|Swift|2026|掀背||73|73|||
suzuki-jimny-2026|Suzuki|Jimny|2026|SUV|汽油|84.9|84.9|||
suzuki-sx4-s-cross-2026|Suzuki|S-Cross|2026|SUV||98|98|||
suzuki-vitara-2026|Suzuki|Vitara|2026|SUV||104|104|||
suzuki-e-vitara-2026|Suzuki|e Vitara|2026|SUV|純電|115|123|||
volkswagen-golf-2026|Volkswagen|Golf|2026|掀背|輕油電,汽油|118.8|207.8|||
volkswagen-polo-2026|Volkswagen|Polo|2026|掀背|汽油|88.8|124.8|||
volkswagen-t-cross-2027|Volkswagen|T-Cross|2027|SUV|汽油|89.8|106.8|||
volkswagen-t-roc-2026|Volkswagen|T-Roc|2026|SUV||129.8|131.8|||
volkswagen-tiguan-2026|Volkswagen|Tiguan|2026|SUV||139.8|199.8|||
volkswagen-passat-variant-2026|Volkswagen|Passat Variant|2026|旅行車||157.8|197.8|||
volkswagen-id.buzz-2026|Volkswagen|ID. Buzz|2026|MPV|純電|245|269.8|||
skoda-octavia-2026|Škoda|Octavia|2026|轎車|輕油電,汽油|109.8|151.8|||
skoda-octavia-combi-2026|Škoda|Octavia Combi|2026|旅行車|輕油電,汽油|119.8|161.8|||
skoda-fabia-2027|Škoda|Fabia|2027|掀背|汽油|87.8|101.8|||
skoda-scala-2027|Škoda|Scala|2027|掀背|汽油|100.8|106.8|||
skoda-kamiq-2027|Škoda|Kamiq|2027|SUV|汽油|102.8|108.8|||
skoda-karoq-2027|Škoda|Karoq|2027|SUV|汽油|119.8|119.8|||
skoda-kodiaq-2026|Škoda|Kodiaq|2026|SUV||153.8|190.8|||
skoda-superb-combi-2026|Škoda|Superb Combi|2026|旅行車||141.8|186.8|||
lexus-nx-2026|Lexus|NX|2026|SUV|汽油,油電,插電|171|284.5|@lexus/2026-lexus-nx|1349|
lexus-es(new)-2026|Lexus|ES|2026|轎車|油電,純電|177|250||862|
lexus-lbx-2026|Lexus|LBX|2027|SUV||127.9|169|||
lexus-ux-2026|Lexus|UX|2026|SUV|油電|149.9|171.9|||
lexus-rx-2026|Lexus|RX|2027|SUV||246|361|||
lexus-rz-2026|Lexus|RZ|2026|SUV|純電|215|255|||
lexus-is-2026|Lexus|IS|2027|轎車||189|214|||
lexus-lm-2026|Lexus|LM|2026|MPV||429|596|||
bmw-ix3-2027|BMW|iX3|2027|SUV|純電|245|312|@bmw/2027-bmw-ix3||
bmw-3-series-sedan-2026|BMW|3 系列|2026|轎車|汽油|219|620|||
bmw-1-series-2026|BMW|1 系列|2026|掀背|汽油|157|273|||
bmw-5-series-sedan-2026|BMW|5 系列|2026|轎車||299|766|||
bmw-7-series-2026|BMW|7 系列 / i7|2027|轎車|汽油,純電|485|928|https://sicar.com.tw/article/bmw-7-series-i7-launch-2026||12 月 16 日發表的新款
bmw-x1-2026|BMW|X1|2026|SUV|汽油|199|220|||
bmw-x3-2026|BMW|X3|2026|SUV||249|383|||
bmw-x5-2026|BMW|X5|2026|SUV||354|399|||
bmw-ix1-2026|BMW|iX1|2026|SUV|純電|205|235|||
bmw-i4-2026|BMW|i4|2026|轎車|純電|279|333|||
bmw-i5-2026|BMW|i5|2026|轎車|純電|329|485|||
m-benz-glc-2026|Mercedes-Benz|GLC|2026|SUV|輕油電|276|416|||
m-benz-a-class-2026|Mercedes-Benz|A-Class|2026|掀背||165|349|||
m-benz-cla(new)-2026|Mercedes-Benz|CLA|2026|轎車||187|225|||
m-benz-c-class-sedan-2026|Mercedes-Benz|C-Class|2026|轎車||225|391|||
m-benz-e-class-sedan-2026|Mercedes-Benz|E-Class|2026|轎車||301|492|||
m-benz-s-class(new)-2026|Mercedes-Benz|S-Class|2026|轎車||499|1214|||
m-benz-gla-2026|Mercedes-Benz|GLA|2026|SUV||190|274|||
m-benz-glb-2026|Mercedes-Benz|GLB|2026|SUV||201|308|||
m-benz-gle-2026|Mercedes-Benz|GLE|2026|SUV||343|457|||
m-benz-eqa-2026|Mercedes-Benz|EQA|2026|SUV|純電|217|217|||
audi-a3-sportback-2026|Audi|A3 Sportback|2026|掀背||142|350.3|||
audi-a5-sedan-2026|Audi|A5|2026|轎車||227|591|||
audi-a6-sedan-2026|Audi|A6|2026|轎車||288|346|||
audi-a6-sportback-e-tron-2026|Audi|A6 Sportback e-tron|2026|轎車|純電|280|480|||
audi-q3(new)-2026|Audi|Q3|2026|SUV||191|228|||
audi-q5-2026|Audi|Q5|2026|SUV||240|341.5|||
audi-q4-e-tron-2026|Audi|Q4 e-tron|2026|SUV|純電|219|240|||
audi-q7-2026|Audi|Q7|2026|SUV||329|566|||
volvo-ex30-2026|Volvo|EX30|2026|SUV|純電|139.9|174.99|||年底促銷期間 129.9 萬起
volvo-xc40-2027|Volvo|XC40|2027|SUV||169|199|||年底促銷期間 159.8 萬起
volvo-xc60-2027|Volvo|XC60|2027|SUV||239|299|||
volvo-xc90-2027|Volvo|XC90|2027|SUV||299|379|||
volvo-ex40-2027|Volvo|EX40|2027|SUV|純電|169|189|||
volvo-ex90-2027|Volvo|EX90|2027|SUV|純電|295|385|||
porsche-macan(new)-2026|Porsche|Macan|2026|SUV|純電|358|541|||
porsche-cayenne-2027|Porsche|Cayenne|2027|SUV||419|568|||
porsche-taycan-2027|Porsche|Taycan|2027|轎車|純電|416|1032|||
porsche-panamera-2027|Porsche|Panamera|2027|轎車||626|1270|||
porsche-911-carrera-2027|Porsche|911 Carrera|2027|跑車||758|1061|||'''
# id > 名稱,萬,動力,hp,kgm,km/L,續航km,0-100 ; ...   (~ = 未提供)
R='''toyota-corolla-cross-2026>1.8 豪華,80.9,汽油,140,17.5,14.3;1.8 尊爵,88.9,汽油,140,17.5,14.3;1.8 GR Sport,91.5,汽油,140,17.5,14.2;Hybrid 豪華,84.9,油電,122,~,23.5;Hybrid 尊爵,91.9,油電,122,~,23.5;Hybrid GR Sport,98.5,油電,122,~,23.1;Hybrid 旗艦,98.9,油電,122,~,23.5
toyota-rav4-2027>2.5 豪華,104,油電,229,~,24;2.5 尊爵,117,油電,229,~,24;2.5 尊爵+,122,油電,229,~,24;2.5 旗艦,130,油電,229,~,24;Adventure 4WD,133,油電,239,~,20.3;GR Sport 4WD,139,油電,239,~,20.3;PHEV,149,插電,329,~,~,135
toyota-yaris-cross-2026>1.5 享樂版,69.5,汽油,106;1.5 酷動版,73.5,汽油,106;1.5 潮玩版,79.5,汽油,106
toyota-corolla-altis-2026>1.8 經典,73.5,汽油,140,17.5,15.7;1.8 豪華,80.5,汽油,140,17.5,15.6;Hybrid 豪華,86.5,油電,122,~,25.3;Hybrid 尊爵,89.5,油電,122,~,25.3;2.0 GR Sport,91.5,汽油,170,20.4,16.5;Hybrid GR Sport,91.9,油電,122,~,23.5
toyota-camry-2027>2.0 尊爵,100.9,汽油,171;2.0 旗艦,110.9,汽油,171;Hybrid 尊爵,112.9,油電,230;Hybrid 旗艦,125,油電,230
toyota-crown-sport-2027>HEV,169,油電,239;PHEV,209,插電,306
honda-hr-v-2026>1.5 S,79.9,汽油,121,14.8,16.3;e:HEV S,89.9,油電,131,25.8,23.5;e:HEV Prestige,95.9,油電,131,25.8,23.5;Prestige Super Edition,98.5,油電,131,25.8,23.5
honda-cr-v-2026>1.5 VTi-S,99.9,汽油,193,24.8,15;1.5 S,109.9,汽油,193,24.8,15;e:HEV S,122.9,油電,184,34.2,20.5;e:HEV Prestige,129.9,油電,184,34.2,20.5
honda-fit-2026>Home 汽油版,75.9,汽油,121;e:HEV 油電版,82.9,油電,109
mazda-cx-5(new)-2026>25S AWD Elite,94.9,汽油,188,26.2;25S AWD Exclusive,108.9,汽油,188,26.2,13.4;25S AWD Premium,114.9,汽油,188,26.2,13.4;25S AWD Premium Plus,116.9,汽油,188,26.2,13.4
mazda-cx-30-2027>20S Ace Edition,88.8,汽油,165,21.7;20S Premium,98.8,汽油,165,21.7,15;20S Signature,104.8,汽油,165,21.7;20S Air Edition,108.8,汽油,165,21.7
mazda-3-4d-2027>20S Ace Edition,88.8,汽油,165;20S Signature,99.8,汽油,165
nissan-kicks-2026>初綻版,74.9,汽油,135,16.7,16;初綻版 Air,75.9,汽油,135,16.7;盛綻版 Air,81.9,汽油,135,16.7;極綻版,85.5,汽油,135,16.7
nissan-sentra-2026>初綻版,78.5,汽油,135;盛綻版,83.9,汽油,135;極綻版,88.9,汽油,135;極楓版,89.9,汽油,135
nissan-x-trail-2026>初綻版,99.9,汽油,204,30.6,16;盛綻版,109.9,汽油,204,30.6,16;極綻版,118.5,汽油,204,30.6,16;旗艦版,132.9,汽油,204,30.6,16;e-POWER 四驅,151.9,油電,213,~,17.5
hyundai-tucson-l-2026>GLT-A,99.9,汽油,180;GLT-B,110.9,汽油,180;N Line,119.9,汽油,180;Hybrid GLTH-A,113.9,油電,230,35.7;Hybrid GLTH-B,123.9,油電,230,35.7;Hybrid GLTH-C,130.9,油電,230,35.7
hyundai-venue-2026>GLA,73.9,汽油,123,15.7,17.1;GLB,76.9,汽油,123,15.7;GLC,81.9,汽油,123,15.7
kia-sportage-2026>Hybrid Trendy,119.9,油電,235,37.4,20;Hybrid Apex,129.9,油電,235,37.4,20;Hybrid Signature,134.9,油電,235,37.4,20;X-Line 4WD,138.9,汽油,180,27,12.8
ford-territory-2026>渦輪闊境版,94.9,汽油,163,25.5,13.2;Hybrid 原生版,104.9,油電,245,55.6,20;Hybrid 驚豔版,109.9,油電,245,55.6,20
mitsubishi-xforce-2026>樂享版,79.9,汽油,105,14.4,17;酷享版,82.9,汽油,105,14.4,17;狂享版,84.2,汽油,105,14.4,17
foxtron-bria-2026>Elegant,89.9,純電,229,35.7,~,516;Emerge,104.9,純電,229,35.7,~,516;Pioneer,114.9,純電,400,71.4,~,466
foxtron-cavira-2026>Emerge,123.9,純電,249,35.7,~,578;Pioneer,138.9,純電,468,71.4,~,538
tesla-model-y-2026>後輪驅動,189.99,純電,~,~,~,517,5.9;Long Range 全輪驅動,229.99,純電,~,~,~,641,4.8;Performance,249.99,純電,~,~,~,598,3.5
subaru-forester-2027>2.5 i-L,125.8,汽油,185;2.5 i-S,133.8,汽油,185
volkswagen-golf-2026>280 eTSI Life Premium,118.8,輕油電,150;280 eTSI Style,131.8,輕油電,150;280 eTSI R-Line,141.8,輕油電,150;GTI 冰影純粹版,147.8,汽油,265;GTI,159.8,汽油,265;GTI Edition 50,194.8,汽油,325;R Black Edition,207.8,汽油,333
skoda-octavia-2026>1.5 TSI Joy,109.8,輕油電,115;1.5 TSI,121.8,輕油電,150;RS 2.0 TSI,151.8,汽油,265
lexus-nx-2026>200 菁英版,171,汽油,173,21,15.8;200 豪華版,181,汽油,173,21,15.8;350h 豪華版,207.5,油電,243,~,19.4;350h 頂級版,227.5,油電,243,~,19.7;350 Overtrail,234,汽油,279,43.8,11.1;450h+ 豪華版,237.5,插電,309;350h 旗艦版,257.5,油電,243,~,19.7;350 F Sport,263,汽油,279,43.8,10.9;450h+ F Sport,284.5,插電,309
lexus-es(new)-2026>300h 豪華版,177,油電,197;300h 頂級版,197,油電,197;500e 頂級版,205,純電,342,~,~,505;500e 旗艦版,250,純電,342,~,~,505
bmw-ix3-2027>40 Excellence,245,純電,320,51,~,637;40 M Sport,268,純電,320,51,~,637;50 xDrive M Sport,312,純電,469,65.8,~,805
bmw-3-series-sedan-2026>318i Sport,219,汽油,156;318i M Sport,227,汽油,156;320i M Sport,249,汽油,184;330i M Sport,299,汽油,245;M3 Competition M xDrive,620,汽油,530
bmw-7-series-2026>735 Luxury,485,汽油,286,~,~,~,6.9;740 Luxury,609,汽油,400,~,~,~,5.4;i7 50 xDrive,619,純電,455,~,~,727,5.5;740 Excellence,649,汽油,400,~,~,~,5.4;i7 M70 xDrive,928,純電,680,~,~,686,3.8
m-benz-glc-2026>200 4MATIC,276,輕油電,204;300 4MATIC,321,輕油電,258;AMG 43,402,輕油電,421;AMG 53,416,輕油電,449
volvo-ex30-2026>Core,139.9,純電,272,35,~,595;Plus,159.99,純電,272,35,~,595;Ultra Twin Performance,174.99,純電,428,55.4,~,557'''
# id>長,寬,高,軸距,車重(入門),行李廂L
D='''toyota-corolla-cross-2026>4460,1825,1620,2640,1325,487
toyota-rav4-2027>4600,1855,1680,2690,1635
toyota-corolla-altis-2026>4630,1780,1435,2700,1275,470
honda-hr-v-2026>4345,1790,1590,2610,1270
honda-cr-v-2026>4690,1865,1680,2700,1588
mazda-cx-5(new)-2026>4690,1860,1690,2815,1684
nissan-x-trail-2026>4678,1840,1727,2705,1608,575
kia-sportage-2026>4685,1865,1665,2755,1663,586
ford-territory-2026>4685,1935,1706,2726,1625
mitsubishi-xforce-2026>4390,1810,1660,2650
lexus-nx-2026>4660,1865,1660,2690,1610,520
bmw-ix3-2027>4782,1895,1635,2897,2085,578'''
n=lambda s:None if s in('','~') else float(s) if '.' in s else int(s)
tr,di={},{}
for l in (R+'\n'+open('trims_more.txt',encoding='utf8').read().strip()).split('\n'):
    i,r=l.split('>',1);tr[i]=[]
    for t in r.split(';'):
        v=t.split(',')+['~']*8
        tr[i].append(dict(name=v[0],price=n(v[1]),fuel=v[2],hp=n(v[3]),kgm=n(v[4]),kml=n(v[5]),range=n(v[6]),z100=n(v[7])))
for l in D.split('\n'):
    i,r=l.split('>');v=(r.split(',')+['']*6)[:6];di[i]=dict(zip(['l','w','h','wb','kg','boot'],map(n,v)))
cars=[]
for l in M.split('\n'):
    i,b,m,y,body,f,lo,hi,src,sold,note=l.split('|')
    c=dict(id=i.replace('(new)','').replace('.','-'),brand=b,model=m,year=int(y),body=body,fuel=f.split(',') if f else [],min=n(lo),max=n(hi),
      src=T+src[1:] if src[:1]=='@' else src or Y+i.replace('(','%28').replace(')','%29'),sold=n(sold),note=note,trims=tr.pop(i,[]),dim=di.pop(i,None))
    if c['trims']:
        ps=[t['price'] for t in c['trims']];assert min(ps)==c['min'],(i,ps);assert max(ps)<=c['max'],(i,ps)
    if c['trims']: c['fuel']=list(dict.fromkeys(t['fuel'] for t in c['trims']))
    cars.append(c)
assert not tr and not di,(tr.keys(),di.keys());assert len({c['id'] for c in cars})==len(cars)
exec(open('bikes_src.py',encoding='utf8').read())
W=lambda f,o:json.dump(o,open('data/'+f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'),indent=0)
W('cars.json',cars);W('bikes.json',bikes);W('wheels.json',wheels);W('news.json',news)
print(len(cars),len(bikes),len(wheels),len(news))
