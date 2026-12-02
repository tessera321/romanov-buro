"""Прописывает в <head> всех страниц title, description, Open Graph, Twitter и JSON-LD.
Блок между <!-- seo --> и <!-- /seo --> — повторный запуск заменяет его.
Запуск из корня сайта: python .dave-work/seo_apply.py
"""
import re, json, html, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from seo_data import PAGES, SITE

ORG_ID = SITE + '/#org'
AREA = [{"@type": "City", "name": "Москва"}, {"@type": "AdministrativeArea", "name": "Московская область"}]
ORG = {
    "@type": "GeneralContractor", "@id": ORG_ID,
    "name": "БюроРОМАНОВЪ", "alternateName": "Бюро Романовъ",
    "legalName": "ИП Романов Владимир Владимирович", "taxID": "505396149010",
    "slogan": "Бюро честных интерьеров",
    "description": "Ремонт квартир, домов и коммерческих помещений под ключ по дизайн-проекту: смета в договоре, оплата по актам, гарантия до 5 лет.",
    "url": SITE + "/", "logo": SITE + "/icon-512.png", "image": SITE + "/img/og/default.jpg",
    "telephone": "+7 926 393-04-50", "email": "romanovbyuro@yandex.ru",
    "address": {"@type": "PostalAddress", "addressLocality": "Москва", "addressRegion": "Москва", "addressCountry": "RU"},
    "areaServed": AREA,
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "20:00"}],
    "founder": {"@type": "Person", "name": "Владимир Романов"},
    "sameAs": ["https://yandex.ru/profile/186275318151", "https://t.me/romanovvladimir81"],
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "БюроРОМАНОВЪ",
           "inLanguage": "ru-RU", "publisher": {"@id": ORG_ID}}
SERVICES = {
    'index-inter.html': 'Ремонт квартир под ключ',
    'doma-inter.html': 'Ремонт домов и коттеджей под ключ',
    'commerce-inter.html': 'Ремонт коммерческих помещений под ключ',
}
CRUMB = {
    'doma-inter.html': 'Ремонт домов', 'commerce-inter.html': 'Ремонт коммерческих помещений', 'cases.html': 'Объекты',
}


def text(x):
    x = re.sub(r'<[^>]+>', ' ', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()


def faq(s):
    items = re.findall(r'<button class="faq-q"[^>]*>(.*?)</button>\s*<div class="faq-a"><div class="faq-in">(.*?)</div></div>', s, re.S)
    return [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in items]


def ld_for(f, d, s):
    if not d['url']:
        return ''
    url = SITE + d['url']
    graph = []
    if f in SERVICES:
        graph += [ORG, WEBSITE]
        graph.append({"@type": "Service", "name": SERVICES[f], "serviceType": SERVICES[f], "url": url,
                      "provider": {"@id": ORG_ID}, "areaServed": AREA})
        q = faq(s)
        if q:
            graph.append({"@type": "FAQPage", "@id": url + "#faq", "url": url, "mainEntity": q})
    if f in CRUMB:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": CRUMB[f], "item": url}]})
    if not graph:
        return ''
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph},
                                                             ensure_ascii=False, separators=(',', ':')) + '</script>\n'


for f, d in PAGES.items():
    s = open(f, encoding='utf-8', newline='').read()
    s = re.sub(r'<!-- seo -->[\s\S]*?<!-- /seo -->\n?', '', s)
    s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(d['title'], quote=False) + '</title>', s, count=1, flags=re.S)
    s = re.sub(r'\s*<meta name="description"[^>]*>', '', s)
    b = []
    if d['desc']:
        b.append('<meta name="description" content="%s">' % html.escape(d['desc']))
    if d['url']:
        url = SITE + d['url']
        img = SITE + '/img/og/%s.jpg' % (d['slug'] or 'default')
        b += ['<meta property="og:type" content="website">',
              '<meta property="og:site_name" content="БюроРОМАНОВЪ">',
              '<meta property="og:locale" content="ru_RU">',
              '<meta property="og:url" content="%s">' % url,
              '<meta property="og:title" content="%s">' % html.escape(d['title'].replace(' — БюроРОМАНОВЪ', '')),
              '<meta property="og:description" content="%s">' % html.escape(d['desc']),
              '<meta property="og:image" content="%s">' % img,
              '<meta property="og:image:width" content="1200">',
              '<meta property="og:image:height" content="630">',
              '<meta property="og:image:alt" content="%s">' % html.escape(d['og'][2] if d['og'] else 'БюроРОМАНОВЪ — ремонт под ключ'),
              '<meta name="twitter:card" content="summary_large_image">']
    if not b:
        open(f, 'w', encoding='utf-8', newline='').write(s)
        print(f.ljust(22), 'title only')
        continue
    block = '<!-- seo -->\n' +''.join(x + '\n' for x in b) + ld_for(f, d, s) + '<!-- /seo -->\n'
    # после canonical, иначе после <title>
    m = re.search(r'<link rel="canonical"[^>]*>\n?', s) or re.search(r'</title>\n?', s)
    pos = m.end()
    if not s[pos - 1] == '\n':
        block = '\n' + block
    s = s[:pos] + block + s[pos:]
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f.ljust(22), 'faq', len(faq(s)), 'bytes', len(block))
