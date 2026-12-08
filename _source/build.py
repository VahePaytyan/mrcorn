#!/usr/bin/env python3
"""Mr Corn static site generator: HY (default) / EN / RU, home + 5 branch pages per language."""
import json, os, shutil, sys, html
from urllib.parse import quote

BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://example.github.io/mrcorn'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')
PHONE = '+374 93 196040'
PHONE_TEL = '+37493196040'
IG = 'https://www.instagram.com/__mr.corn___/'
TT = 'https://www.tiktok.com/@mr.corn16'
UPDATED = '2026-12-08'

LANGS = ['hy', 'en', 'ru']
PREFIX = {'hy': '', 'en': 'en/', 'ru': 'ru/'}
LOCALE = {'hy': 'hy_AM', 'en': 'en_US', 'ru': 'ru_RU'}

T = {
 'brand': {'hy': 'Միստր Կոռն', 'en': 'Mr. Corn', 'ru': 'Мистер Корн'},
 'tagline': {'hy': 'Տաք, հյութեղ ու միշտ թարմ եգիպտացորեն Երևանում', 'en': 'Hot, juicy and always fresh sweet corn in Yerevan', 'ru': 'Горячая, сочная и всегда свежая кукуруза в Ереване'},
 'home_title': {'hy': 'Միստր Կոռն — թարմ եգիպտացորեն Երևանում | մենյու, գներ, հասցեներ', 'en': 'Mr. Corn — fresh sweet corn in Yerevan | menu, prices, locations', 'ru': 'Мистер Корн — свежая кукуруза в Ереване | меню, цены, адреса'},
 'home_desc': {'hy': 'Միստր Կոռն (Mr. Corn)՝ եգիպտացորենի բաժակներ Երևանում 2018 թվականից։ Փոքր 1000 ֏, միջին 1500 ֏, մեծ 2000 ֏, ամբողջական եգիպտացորեն 500 ֏։ 8 հավելումն անվճար է։ Թումանյան 29, Մաշտոց 22, Երազ այգի, Հաղթանակի այգի, Մայլեռ։',
               'en': 'Mr. Corn (Միստր Կոռն): sweet corn cups in Yerevan since 2018. Small 1000 AMD, medium 1500 AMD, large 2000 AMD, corn on the cob 500 AMD. All 8 toppings free. Tumanyan 29, Mashtots 22, Eraz Park, Victory Park, Myler.',
               'ru': 'Мистер Корн (Mr. Corn): кукуруза в стаканчиках в Ереване с 2018 года. Маленький 1000 драм, средний 1500, большой 2000, початок 500 драм. Все 8 добавок бесплатно. Туманяна 29, Маштоца 22, парк Эраз, парк Победы, Майлер.'},
 'menu': {'hy': 'Մենյու', 'en': 'Menu', 'ru': 'Меню'},
 'cups': {'hy': 'Եգիպտացորեն բաժակով', 'en': 'Corn in a cup', 'ru': 'Кукуруза в стаканчике'},
 'size': {'hy': 'Չափ', 'en': 'Size', 'ru': 'Размер'},
 'volume': {'hy': 'Ծավալ', 'en': 'Volume', 'ru': 'Объём'},
 'net': {'hy': 'Զուտ քաշ՝ առանց բաժակի', 'en': 'Net weight, without cup', 'ru': 'Вес нетто, без стаканчика'},
 'price': {'hy': 'Գին', 'en': 'Price', 'ru': 'Цена'},
 'small': {'hy': 'Փոքր', 'en': 'Small', 'ru': 'Маленький'},
 'medium': {'hy': 'Միջին', 'en': 'Medium', 'ru': 'Средний'},
 'large': {'hy': 'Մեծ', 'en': 'Large', 'ru': 'Большой'},
 'ml': {'hy': 'մլ', 'en': 'ml', 'ru': 'мл'},
 'g': {'hy': 'գ', 'en': 'g', 'ru': 'г'},
 'amd': {'hy': '֏', 'en': 'AMD', 'ru': '֏'},
 'netnote': {'hy': 'Զուտ քաշը՝ եգիպտացորեն և հավելումներ, առանց բաժակի։', 'en': 'Net weight = corn and toppings, without the cup.', 'ru': 'Вес нетто — кукуруза с добавками, без стаканчика.'},
 'cob': {'hy': 'Ամբողջական եգիպտացորեն', 'en': 'Corn on the cob', 'ru': 'Кукуруза в початке'},
 'cobdesc': {'hy': 'Թարմ եգիպտացորենի ամբողջական գլուխ՝ բրենդային փաթեթով', 'en': 'Whole fresh corn on the cob in branded wrap', 'ru': 'Целый свежий початок в фирменной упаковке'},
 'tops': {'hy': '8 հավելում՝ անվճար', 'en': '8 toppings — free', 'ru': '8 добавок — бесплатно'},
 'topsnote': {'hy': 'Ընտրիր բաժակի չափը, ավելացրու ուզածդ հավելումները՝ անվճար, և վայելիր։', 'en': 'Pick your cup size, add any toppings you like for free, and enjoy.', 'ru': 'Выберите размер стаканчика, добавьте любые добавки бесплатно и наслаждайтесь.'},
 'free': {'hy': 'անվճար', 'en': 'free', 'ru': 'бесплатно'},
 'menuimg': {'hy': 'Պաշտոնական մենյու', 'en': 'Official menu', 'ru': 'Официальное меню'},
 'branches': {'hy': 'Մասնաճյուղեր', 'en': 'Locations', 'ru': 'Адреса'},
 'hours': {'hy': 'Ժամեր', 'en': 'Hours', 'ru': 'Часы работы'},
 'address': {'hy': 'Հասցե', 'en': 'Address', 'ru': 'Адрес'},
 'phone': {'hy': 'Հեռախոս', 'en': 'Phone', 'ru': 'Телефон'},
 'more': {'hy': 'Մանրամասն', 'en': 'Details', 'ru': 'Подробнее'},
 'route': {'hy': 'Երթուղի Google Maps-ում', 'en': 'Directions on Google Maps', 'ru': 'Маршрут в Google Maps'},
 'yroute': {'hy': 'Yandex Maps', 'en': 'Yandex Maps', 'ru': 'Яндекс Карты'},
 'seasonal': {'hy': 'Սեզոնային', 'en': 'Seasonal', 'ru': 'Сезонно'},
 'contacts': {'hy': 'Կապ', 'en': 'Contact', 'ru': 'Контакты'},
 'about': {'hy': 'Միստր Կոռնը եգիպտացորենի խորտկարանների ցանց է Երևանում՝ հիմնադրված 2018 թվականին։ Մենք պատրաստում ենք տաք եգիպտացորեն բաժակներով և ամբողջական գլուխներով՝ 8 անվճար հավելումներով։',
           'en': 'Mr. Corn is a chain of sweet corn kiosks in Yerevan, founded in 2018. We serve hot corn in cups and on the cob, with 8 free toppings.',
           'ru': 'Мистер Корн — сеть точек с кукурузой в Ереване, основана в 2018 году. Горячая кукуруза в стаканчиках и в початках, 8 добавок бесплатно.'},
 'home': {'hy': 'Գլխավոր', 'en': 'Home', 'ru': 'Главная'},
 'updated': {'hy': 'Թարմացված է', 'en': 'Updated', 'ru': 'Обновлено'},
 'langname': {'hy': 'Հայ', 'en': 'EN', 'ru': 'РУ'},
 'branch_title': {'hy': 'Միստր Կոռն — {n} | եգիպտացորեն, մենյու և ժամեր', 'en': 'Mr. Corn — {n} | sweet corn, menu and hours', 'ru': 'Мистер Корн — {n} | кукуруза, меню и часы'},
 'branch_desc': {'hy': 'Միստր Կոռն {n}՝ {a}։ {h}։ Եգիպտացորեն բաժակով 1000–2000 ֏, ամբողջական 500 ֏, 8 հավելումն անվճար։ Հեռ. +374 93 196040։',
                 'en': 'Mr. Corn {n}: {a}. {h}. Corn cups 1000–2000 AMD, corn on the cob 500 AMD, 8 free toppings. Tel. +374 93 196040.',
                 'ru': 'Мистер Корн {n}: {a}. {h}. Кукуруза в стаканчике 1000–2000 драм, початок 500 драм, 8 добавок бесплатно. Тел. +374 93 196040.'},
 'nophoto': {'hy': 'Մասնաճյուղի լուսանկարները շուտով', 'en': 'Location photos coming soon', 'ru': 'Фото точки скоро'},
}
TOPS = [
 {'hy': 'Աղ', 'en': 'Salt', 'ru': 'Соль'},
 {'hy': 'Լայմի հյութ', 'en': 'Lime juice', 'ru': 'Сок лайма'},
 {'hy': 'Կարագ', 'en': 'Butter', 'ru': 'Сливочное масло'},
 {'hy': 'Պանիր', 'en': 'Cheese', 'ru': 'Сыр'},
 {'hy': 'Ֆիրմային սոուս', 'en': 'Signature sauce', 'ru': 'Фирменный соус'},
 {'hy': 'Չիպս', 'en': 'Chips', 'ru': 'Чипсы'},
 {'hy': 'Չիլի պղպեղ', 'en': 'Chili pepper', 'ru': 'Перец чили'},
 {'hy': 'Սև պղպեղ', 'en': 'Black pepper', 'ru': 'Чёрный перец'},
]
CUPS = [('small', 250, 197, 1000), ('medium', 350, 297, 1500), ('large', 500, 397, 2000)]

BR = [
 {'slug': 'tumanyan-29', 'name': {'hy': 'Թումանյան 29', 'en': 'Tumanyan 29', 'ru': 'Туманяна 29'},
  'addr': {'hy': 'Թումանյան փողոց 29, Երևան 0002', 'en': '29 Tumanyan St, Yerevan 0002', 'ru': 'ул. Туманяна 29, Ереван 0002'},
  'street': {'hy': 'Թումանյան փողոց 29', 'en': '29 Tumanyan St', 'ru': 'ул. Туманяна 29'}, 'city': 'Yerevan', 'zip': '0002',
  'q': 'Mr. corn, 29 Tumanyan St, Yerevan', 'geo': (40.185216, 44.513226), 'oh': 'Mo-Su 09:00-24:00',
  'hours': {'hy': 'Ամեն օր 09:00–24:00', 'en': 'Daily 09:00–24:00', 'ru': 'Ежедневно 09:00–24:00'}, 'season': None,
  'yandex': 'https://yandex.ru/maps/org/mr_corn/64885085389/'},
 {'slug': 'mashtots-22', 'name': {'hy': 'Մաշտոց 22', 'en': 'Mashtots 22', 'ru': 'Маштоца 22'},
  'addr': {'hy': 'Մաշտոցի պողոտա 22, Երևան 0022', 'en': '22 Mashtots Ave, Yerevan 0022', 'ru': 'пр. Маштоца 22, Ереван 0022'},
  'street': {'hy': 'Մաշտոցի պողոտա 22', 'en': '22 Mashtots Ave', 'ru': 'пр. Маштоца 22'}, 'city': 'Yerevan', 'zip': '0022',
  'q': '22 Mashtots Ave, Yerevan', 'geo': None, 'oh': 'Mo-Su 09:00-24:00',
  'hours': {'hy': 'Ամեն օր 09:00–24:00', 'en': 'Daily 09:00–24:00', 'ru': 'Ежедневно 09:00–24:00'}, 'season': None, 'yandex': None},
 {'slug': 'eraz-park', 'name': {'hy': 'Երազ այգի', 'en': 'Eraz Park', 'ru': 'Парк Эраз'},
  'addr': {'hy': 'Թբիլիսյան խճուղի 1/9, Երազ այգի, Երևան 0052', 'en': '1/9 Tbilisyan Hwy, Eraz Park, Yerevan 0052', 'ru': 'Тбилисское шоссе 1/9, парк Эраз, Ереван 0052'},
  'street': {'hy': 'Թբիլիսյան խճուղի 1/9', 'en': '1/9 Tbilisyan Hwy', 'ru': 'Тбилисское шоссе 1/9'}, 'city': 'Yerevan', 'zip': '0052',
  'q': 'Eraz Park, 1/9 Tbilisyan Hwy, Yerevan', 'geo': None, 'oh': 'Mo-Su 16:00-23:00',
  'hours': {'hy': 'Ամեն օր 16:00–23:00', 'en': 'Daily 16:00–23:00', 'ru': 'Ежедневно 16:00–23:00'}, 'season': None, 'yandex': None},
 {'slug': 'victory-park', 'name': {'hy': 'Հաղթանակի այգի', 'en': 'Victory Park', 'ru': 'Парк Победы'},
  'addr': {'hy': 'Ազատության պողոտա 2, Հաղթանակի այգի, Երևան 0010', 'en': '2 Azatutyan Ave, Victory Park, Yerevan 0010', 'ru': 'пр. Азатутян 2, парк Победы, Ереван 0010'},
  'street': {'hy': 'Ազատության պողոտա 2', 'en': '2 Azatutyan Ave', 'ru': 'пр. Азатутян 2'}, 'city': 'Yerevan', 'zip': '0010',
  'q': 'Victory Park, 2 Azatutyan Ave, Yerevan', 'geo': None, 'oh': None,
  'hours': {'hy': 'Մայիս–հոկտեմբեր 16:00–23:00, մյուս ամիսներին 12:00–21:00', 'en': 'May–Oct 16:00–23:00, other months 12:00–21:00', 'ru': 'Май–октябрь 16:00–23:00, в остальные месяцы 12:00–21:00'},
  'season': {'hy': 'ապրիլ–դեկտեմբեր', 'en': 'April–December', 'ru': 'апрель–декабрь'}, 'yandex': None},
 {'slug': 'myler', 'name': {'hy': 'Մայլեռ', 'en': 'Myler Mountain Resort', 'ru': 'Майлер'},
  'addr': {'hy': 'Myler Mountain Resort, գ. Եղիպատրուշ 0311', 'en': 'Myler Mountain Resort, Yeghipatrush 0311', 'ru': 'Myler Mountain Resort, с. Египатруш 0311'},
  'street': {'hy': 'Myler Mountain Resort', 'en': 'Myler Mountain Resort', 'ru': 'Myler Mountain Resort'}, 'city': 'Yeghipatrush', 'zip': '0311',
  'q': 'GF56+WQC Yeghipatrush, Myler Mountain Resort', 'geo': None, 'oh': None,
  'hours': {'hy': '09:00–18:00', 'en': '09:00–18:00', 'ru': '09:00–18:00'},
  'season': {'hy': 'դեկտեմբերի 12 – մարտ', 'en': 'December 12 – March', 'ru': '12 декабря – март'}, 'yandex': None},
]

def e(s): return html.escape(str(s), quote=True)
def url(lang, path=''): return f"{BASE}/{PREFIX[lang]}{path}"
def rel_root(depth): return '../' * depth
def gmap(q): return 'https://www.google.com/maps/search/?api=1&query=' + quote(q)
def gembed(q): return 'https://www.google.com/maps?q=' + quote(q) + '&output=embed'

def menu_ld(lang):
    return {"@type": "Menu", "@id": f"{BASE}/#menu-{lang}", "name": f"{T['brand'][lang]} — {T['menu'][lang]}", "inLanguage": lang,
     "hasMenuSection": [
      {"@type": "MenuSection", "name": T['cups'][lang], "description": T['netnote'][lang], "hasMenuItem": [
        {"@type": "MenuItem", "name": f"{T[k][lang]} ({v} {T['ml'][lang]})",
         "description": f"{T['volume'][lang]} {v} {T['ml'][lang]}, {T['net'][lang]} {w} {T['g'][lang]}",
         "offers": {"@type": "Offer", "price": str(p), "priceCurrency": "AMD"}} for k, v, w, p in CUPS]},
      {"@type": "MenuSection", "name": T['cob'][lang], "hasMenuItem": [{"@type": "MenuItem", "name": T['cob'][lang], "description": T['cobdesc'][lang], "offers": {"@type": "Offer", "price": "500", "priceCurrency": "AMD"}}]},
      {"@type": "MenuSection", "name": T['tops'][lang], "hasMenuItem": [{"@type": "MenuItem", "name": t[lang], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "AMD"}} for t in TOPS]}]}

def org_ld():
    return {"@type": "Organization", "@id": f"{BASE}/#org", "name": "Միստր Կոռն", "alternateName": ["Mr. Corn", "Mr Corn", "Мистер Корн", "Mister Corn"],
            "url": f"{BASE}/", "logo": f"{BASE}/assets/logo.png", "foundingDate": "2018", "telephone": PHONE, "sameAs": [IG, TT]}

def rest_ld(b, lang):
    d = {"@type": "FastFoodRestaurant", "@id": f"{url(lang, 'branches/' + b['slug'] + '.html')}#place", "name": f"{T['brand'][lang]} — {b['name'][lang]}",
         "parentOrganization": {"@id": f"{BASE}/#org"}, "url": url(lang, 'branches/' + b['slug'] + '.html'), "telephone": PHONE,
         "image": [f"{BASE}/assets/photos/{x[0]}" for x in BRPHOTOS.get(b['slug'], [])] + [f"{BASE}/assets/photos/{f}" for f, _ in PHOTOS[:3]] + [f"{BASE}/assets/menu-1.jpg", f"{BASE}/assets/menu-2.jpg"], "logo": f"{BASE}/assets/logo.png",
         "servesCuisine": "Sweet corn", "priceRange": "500–2000 AMD", "currenciesAccepted": "AMD", "hasMenu": {"@id": f"{BASE}/#menu-{lang}"},
         "address": {"@type": "PostalAddress", "streetAddress": b['street'][lang], "addressLocality": b['city'], "postalCode": b['zip'], "addressCountry": "AM"},
         "hasMap": gmap(b['q'])}
    if b['geo']: d["geo"] = {"@type": "GeoCoordinates", "latitude": b['geo'][0], "longitude": b['geo'][1]}
    if b['oh']: d["openingHours"] = b['oh']
    else: d["description"] = f"{T['seasonal'][lang]}: {b['season'][lang]}. {b['hours'][lang]}."
    return d

CSS = """
:root{--g:#1f8f3a;--gd:#14662a;--y:#f6d21a;--yl:#fff4b0;--ink:#132013;--soft:#4c5a48;--bg:#7dc242;--card:#ffffff}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:64px}
body{margin:0;font:16px/1.55 "Noto Sans Armenian","Noto Sans",system-ui,sans-serif;color:var(--ink);background:#f7fbef;overflow-x:clip}
a{color:var(--gd)}img{max-width:100%;height:auto;display:block}
.top{position:sticky;top:0;z-index:5;background:var(--g);color:#fff;display:flex;align-items:center;gap:12px;padding:8px max(4vw,14px)}
.top a.home{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800}
.top img{width:44px;height:auto;background:#fff;border-radius:8px;padding:3px}
.top nav{margin-left:auto;display:flex;flex-wrap:wrap;gap:6px}
.top nav a{color:#fff;text-decoration:none;font-weight:700;font-size:14px;padding:6px 10px;border-radius:999px;border:1.5px solid rgba(255,255,255,.55);min-height:36px;display:inline-flex;align-items:center}
.top nav a[aria-current]{background:var(--y);color:var(--ink);border-color:var(--y)}
.hero{background:var(--bg);padding:clamp(24px,5vw,56px) max(4vw,14px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(18px,4vw,48px);align-items:center}
.hero .logo{background:#fff;border-radius:24px;padding:clamp(14px,3vw,30px);box-shadow:0 8px 0 var(--gd)}
.hero h1{font-size:clamp(28px,4.4vw,48px);line-height:1.08;margin:0 0 12px;color:#fff;text-shadow:0 2px 0 var(--gd);text-wrap:balance}
.hero p{font-size:18px;color:#10300f;margin:0 0 16px;font-weight:600}
.cta{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:10px 18px;border-radius:999px;background:var(--y);color:var(--ink);font-weight:800;text-decoration:none;border:2px solid var(--gd)}
.btn.alt{background:#fff}
.band{padding:clamp(26px,4vw,56px) max(4vw,14px);max-width:1180px;margin:0 auto}
h2{font-size:clamp(24px,3vw,34px);margin:0 0 14px;line-height:1.1}
.price{width:100%;border-collapse:separate;border-spacing:0;background:var(--card);border-radius:16px;overflow:hidden;border:2px solid var(--g)}
.price th,.price td{padding:12px 14px;text-align:left;border-bottom:1px solid #e3eed6}
.price th{background:var(--g);color:#fff;font-size:14px}.price th.n{text-align:right}.tw{overflow-x:auto}
.price td.n{text-align:right;white-space:nowrap;font-weight:800}
.price tr:last-child td{border-bottom:0}
.note{color:var(--soft);font-size:14px;margin:8px 0 0}
.cob{margin-top:16px;display:flex;justify-content:space-between;align-items:center;gap:14px;background:var(--yl);border:2px solid var(--g);border-radius:16px;padding:14px 16px}
.cob b{font-size:18px}.cob .n{font-size:22px;font-weight:800;white-space:nowrap}
.tops{display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:12px 0 0;list-style:none}
.tops li{background:#fff;border:2px solid var(--y);border-radius:999px;padding:7px 14px;font-weight:700}
.menuimgs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:14px}
.menuimgs a{display:block;border-radius:14px;overflow:hidden;border:2px solid var(--g);background:#fff}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}.gal a{display:block;border-radius:14px;overflow:hidden;border:2px solid var(--g);background:#fff}.gal img{aspect-ratio:3/4;object-fit:cover;width:100%}.bph{max-width:520px;margin-top:14px;border-radius:16px;overflow:hidden;border:2px solid var(--g)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.card{background:var(--card);border-radius:16px;border:2px solid #dbe9c8;border-top:6px solid var(--y);padding:16px}
.card h3{margin:0 0 6px;font-size:19px}.card p{margin:4px 0}
.tag{display:inline-block;background:var(--g);color:#fff;border-radius:6px;padding:1px 8px;font-size:13px;margin-top:6px}
.map{width:100%;height:340px;border:0;border-radius:16px;margin-top:14px;background:#e6efd9}
.info{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
footer{background:var(--gd);color:#e9f6dc;padding:24px max(4vw,14px);font-size:15px}
footer a{color:#fff}
.crumbs{font-size:14px;margin:0 0 10px}
@media(max-width:700px){.price th,.price td{padding:9px 7px;font-size:14px}.hero p.lead{font-size:20px}.hero{grid-template-columns:minmax(0,1fr)}.hero .logo{max-width:340px}.menuimgs{grid-template-columns:minmax(0,1fr)}.top nav a{padding:5px 8px;font-size:13px}.top .bn{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

def head(lang, title, desc, path, depth, ld):
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(l, path)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url("hy", path)}">'
    r = rel_root(depth)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(lang, path)}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(T['brand'][lang])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(lang, path)}">
<meta property="og:image" content="{BASE}/assets/photos/dsc07484.jpg">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="theme-color" content="#1f8f3a">
<link rel="icon" href="{r}assets/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;600;800&family=Noto+Sans:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>
</head>
<body>
"""

def topbar(lang, path, depth):
    r = rel_root(depth)
    links = ''.join(f'<a href="{r}{PREFIX[l]}{path}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{T["langname"][l]}</a>' for l in LANGS)
    home = f'{r}{PREFIX[lang]}' or './'
    return f'<header class="top"><a class="home" href="{home}"><img src="{r}assets/logo.png" width="737" height="533" alt="{e(T["brand"][lang])} logo"><span class="bn">{e(T["brand"][lang])}</span></a><nav aria-label="language">{links}</nav></header>'

def menu_block(lang, r):
    rows = ''.join(f'<tr><td>{T[k][lang]}</td><td class="n">{v} {T["ml"][lang]}</td><td class="n">{w} {T["g"][lang]}</td><td class="n">{p:,} {T["amd"][lang]}</td></tr>' for k, v, w, p in CUPS)
    tops = ''.join(f'<li>{e(t[lang])}</li>' for t in TOPS)
    return f"""<section class="band" id="menu"><h2>{T['menu'][lang]}</h2>
<h3>{T['cups'][lang]}</h3>
<div class="tw"><table class="price"><thead><tr><th>{T['size'][lang]}</th><th class="n">{T['volume'][lang]}</th><th class="n">{T['net'][lang]}</th><th class="n">{T['price'][lang]}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">{T['netnote'][lang]}</p>
<div class="cob"><div><b>{T['cob'][lang]}</b><div class="note" style="margin:2px 0 0">{T['cobdesc'][lang]}</div></div><div class="n">500 {T['amd'][lang]}</div></div>
<h3 style="margin-top:24px">{T['tops'][lang]}</h3><p class="note">{T['topsnote'][lang]}</p><ul class="tops">{tops}</ul>
<h3 style="margin-top:28px">{T['menuimg'][lang]}</h3>
<div class="menuimgs"><a href="{r}assets/menu-2.jpg"><img src="{r}assets/menu-2.jpg" width="1701" height="2552" loading="lazy" alt="{e(T['menuimg'][lang])} 1 — {e(T['brand'][lang])}"></a><a href="{r}assets/menu-1.jpg"><img src="{r}assets/menu-1.jpg" width="1701" height="2552" loading="lazy" alt="{e(T['menuimg'][lang])} 2 — {e(T['brand'][lang])}"></a></div>
</section>"""

def footer(lang, r):
    return f"""<footer><p><b>{T['brand'][lang]}</b> · Mr. Corn · {T['phone'][lang]}: <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
<p><a href="{IG}">Instagram @__mr.corn___</a> · <a href="{TT}">TikTok @mr.corn16</a></p>
<p>{T['updated'][lang]}: {UPDATED}</p></footer></body></html>"""

def write(path, content):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)


PHOTOS = [
 ('dsc07438.jpg', {'hy':'Միստր Կոռն եգիպտացորեն բաժակով՝ չիլի պղպեղով','en':'Mr. Corn sweet corn in a branded cup with chili pepper','ru':'Кукуруза Мистер Корн в фирменном стаканчике с перцем чили'}),
 ('dsc07484.jpg', {'hy':'Երկու բաժակ Միստր Կոռն եգիպտացորեն հավելումներով','en':'Two Mr. Corn cups of sweet corn with toppings','ru':'Два стаканчика кукурузы Мистер Корн с добавками'}),
 ('dsc07460.jpg', {'hy':'Եգիպտացորեն բաժակով՝ ֆիրմային սոուսով','en':'Corn cup topped with the signature sauce','ru':'Кукуруза в стаканчике с фирменным соусом'}),
 ('dsc07424.jpg', {'hy':'Եփած եգիպտացորենի կոճակներ Միստր Կոռն թղթի վրա','en':'Boiled corn on the cob on Mr. Corn paper','ru':'Варёные початки кукурузы на фирменной бумаге Мистер Корн'}),
 ('dsc07396.jpg', {'hy':'Եգիպտացորենի կոճակ Միստր Կոռն փաթեթավորմամբ','en':'Corn on the cob in Mr. Corn wrapping','ru':'Початок кукурузы в фирменной упаковке Мистер Корн'}),
 ('dsc07412.jpg', {'hy':'Եգիպտացորենի կոճակ Միստր Կոռն կրպակի մոտ','en':'Corn on the cob at a Mr. Corn kiosk','ru':'Початок кукурузы у киоска Мистер Корн'}),
 ('dsc07480.jpg', {'hy':'Միստր Կոռն աշխատակից՝ եգիպտացորենի բաժակներով','en':'Mr. Corn staff member holding corn cups','ru':'Сотрудница Мистер Корн со стаканчиками кукурузы'}),
 ('dsc07452.jpg', {'hy':'Եգիպտացորենի հատիկներ՝ չիլի պղպեղով, մոտիկից','en':'Close-up of corn kernels with chili pepper','ru':'Зёрна кукурузы с перцем чили крупным планом'}),
]
BRPHOTOS = {'mashtots-22': [('mashtots-22-kiosk.jpg', {'hy':'Միստր Կոռն կրպակը Մեսրոպ Մաշտոցի պողոտա 22-ում','en':'Mr. Corn kiosk at 22 Mesrop Mashtots Avenue','ru':'Киоск Мистер Корн на проспекте Месропа Маштоца, 22'}, 1080, 1350)]}
PH_T = {'hy':'Իրական լուսանկարներ','en':'Real photos','ru':'Настоящие фото'}
PH_BT = {'hy':'Մասնաճյուղի լուսանկար','en':'Branch photo','ru':'Фото филиала'}

def gallery(lang, r):
    items = ''.join(f'<a href="{r}assets/photos/{f}"><img src="{r}assets/photos/{f}" width="900" height="1200" loading="lazy" alt="{e(a[lang])}"></a>' for f, a in PHOTOS)
    return f'<section class="band" id="photos"><h2>{PH_T[lang]}</h2><div class="gal">{items}</div></section>'

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets'))
    for f in ['logo.png', 'menu-1.jpg', 'menu-2.jpg']:
        shutil.copyfile(os.path.join(os.path.dirname(OUT), f), os.path.join(OUT, 'assets', f))
    open(os.path.join(OUT, 'assets', 'site.css'), 'w').write(CSS)
    shutil.copytree(os.path.join(os.path.dirname(OUT), 'photos'), os.path.join(OUT, 'assets', 'photos'))
    urls = []
    for lang in LANGS:
        depth = 0 if lang == 'hy' else 1; r = rel_root(depth)
        ld = [org_ld(), menu_ld(lang), {"@type": "WebSite", "@id": f"{url(lang)}#site", "url": url(lang), "name": T['brand'][lang], "inLanguage": lang}] + [rest_ld(b, lang) for b in BR]
        cards = ''.join(f"""<article class="card"><h3>{e(b['name'][lang])}</h3><p>{e(b['addr'][lang])}</p><p class="note">{e(b['hours'][lang])}</p>{f'<span class="tag">{T["seasonal"][lang]}: {e(b["season"][lang])}</span>' if b['season'] else ''}<p><a href="{r}{PREFIX[lang]}branches/{b['slug']}.html">{T['more'][lang]} →</a></p></article>""" for b in BR)
        page = head(lang, T['home_title'][lang], T['home_desc'][lang], '', depth, ld) + topbar(lang, '', depth) + f"""
<main><section class="hero"><div class="logo"><img src="{r}assets/logo.png" width="737" height="533" alt="{e(T['brand'][lang])} — Mr. Corn logo" fetchpriority="high"></div>
<div><h1>{T['brand'][lang]}</h1><p class="lead" style="font-size:22px;font-weight:800">{T['tagline'][lang]}</p><p>{T['about'][lang]}</p>
<div class="cta"><a class="btn" href="#menu">{T['menu'][lang]}</a><a class="btn alt" href="#branches">{T['branches'][lang]}</a><a class="btn alt" href="tel:{PHONE_TEL}">{PHONE}</a></div></div></section>
{gallery(lang, r)}
{menu_block(lang, r)}
<section class="band" id="branches"><h2>{T['branches'][lang]}</h2><div class="grid">{cards}</div></section></main>""" + footer(lang, r)
        write(f"{PREFIX[lang]}index.html", page); urls.append('')
        for b in BR:
            path = f"branches/{b['slug']}.html"; d2 = depth + 1; r2 = rel_root(d2)
            title = T['branch_title'][lang].format(n=b['name'][lang])
            desc = T['branch_desc'][lang].format(n=b['name'][lang], a=b['addr'][lang], h=b['hours'][lang])
            bld = [org_ld(), menu_ld(lang), rest_ld(b, lang),
                   {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": T['home'][lang], "item": url(lang)}, {"@type": "ListItem", "position": 2, "name": b['name'][lang], "item": url(lang, path)}]}]
            yl = f' · <a class="btn alt" href="{b["yandex"]}">{T["yroute"][lang]}</a>' if b['yandex'] else ''
            season = f'<p><span class="tag">{T["seasonal"][lang]}: {e(b["season"][lang])}</span></p>' if b['season'] else ''
            page = head(lang, title, desc, path, d2, bld) + topbar(lang, path, d2) + f"""
<main><section class="band"><p class="crumbs"><a href="{r2}{PREFIX[lang]}">{T['home'][lang]}</a> › {e(b['name'][lang])}</p>
<h1 style="font-size:clamp(26px,4vw,40px);margin:0 0 14px">{T['brand'][lang]} — {e(b['name'][lang])}</h1>
<div class="info"><div class="card"><h3>{T['address'][lang]}</h3><p>{e(b['addr'][lang])}</p></div>
<div class="card"><h3>{T['hours'][lang]}</h3><p>{e(b['hours'][lang])}</p>{season}</div>
<div class="card"><h3>{T['phone'][lang]}</h3><p><a href="tel:{PHONE_TEL}">{PHONE}</a></p></div></div>
<div class="cta" style="margin-top:14px"><a class="btn" href="{gmap(b['q'])}">{T['route'][lang]}</a>{yl}</div>
{''.join(f'<h3 style="margin-top:18px">{PH_BT[lang]}</h3><div class="bph"><img src="{r2}assets/photos/{f}" width="{w}" height="{h}" loading="lazy" alt="{e(a[lang])}"></div>' for f, a, w, h in BRPHOTOS.get(b['slug'], []))}
<iframe class="map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{gembed(b['q'])}" title="{e(b['name'][lang])} map"></iframe>
</section>{menu_block(lang, r2)}</main>""" + footer(lang, r2)
            write(f"{PREFIX[lang]}{path}", page)
    # sitemap with hreflang
    paths = [''] + [f"branches/{b['slug']}.html" for b in BR]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in paths:
        for lang in LANGS:
            sm.append(f'<url><loc>{url(lang, p)}</loc><lastmod>{UPDATED}</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, p)}"/>' for l in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("hy", p)}"/></url>')
    sm.append('</urlset>')
    write('sitemap.xml', '\n'.join(sm))
    write('robots.txt', f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write('404.html', head('hy', 'Միստր Կոռն — էջը չի գտնվել', 'Page not found', '', 0, [org_ld()]).replace(f'<link rel="canonical" href="{url("hy")}">', '<meta name="robots" content="noindex">') + topbar('hy', '', 0) + f'<main class="band"><h1>404</h1><p><a href="{BASE}/">Միստր Կոռն</a> · <a href="{BASE}/en/">Mr. Corn</a> · <a href="{BASE}/ru/">Мистер Корн</a></p></main>' + footer('hy', ''))
    write('.nojekyll', '')
    write('llms.txt', f"# Միստր Կոռն (Mr. Corn)\n\n> Sweet corn kiosk chain in Yerevan, Armenia, founded 2018. Corn in cups: small 250 ml / 197 g net (without cup) 1000 AMD; medium 350 ml / 297 g 1500 AMD; large 500 ml / 397 g 2000 AMD; corn on the cob 500 AMD. 8 free toppings: salt, lime juice, butter, cheese, signature sauce, chips, chili pepper, black pepper. Phone {PHONE}.\n\n## Locations\n" + ''.join(f"- [{b['name']['en']}]({url('en', 'branches/' + b['slug'] + '.html')}): {b['addr']['en']}; {b['hours']['en']}" + (f" (seasonal: {b['season']['en']})" if b['season'] else '') + "\n" for b in BR) + f"\n## Languages\n- [Հայերեն]({url('hy')})\n- [English]({url('en')})\n- [Русский]({url('ru')})\n")
    print('built', sum(len(f) for _, _, f in os.walk(OUT)), 'files')

if __name__ == '__main__':
    build()
