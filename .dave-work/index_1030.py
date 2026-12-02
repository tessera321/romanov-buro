"""Правки «Ремонт квартир» (index-inter.html) по согласованию 30.10. Запуск из корня сайта."""
import re
F = 'index-inter.html'
s = open(F, encoding='utf-8', newline='').read()

def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n == cnt:
        s = s.replace(old, new)
        return
    # в разметке бывают неразрывные пробелы
    pat = '[  ]'.join(re.escape(p) for p in old.split(' '))
    s2, n = re.subn(pat, lambda _m: new, s)
    assert n == cnt, (n, old[:90])
    s = s2

def rre(pat, new, cnt=1, flags=re.S):
    global s
    s2, n = re.subn(pat.replace(' ', '[  ]'), new, s, flags=flags)
    assert n == cnt, (n, pat[:90])
    s = s2

PILLS = ('<div class="lm-pills" role="radiogroup"><button type="button" class="pill" role="radio" aria-checked="true" aria-pressed="true">Telegram</button>'
         '<button type="button" class="pill" role="radio" aria-checked="false" aria-pressed="false">MAX</button></div>')
CONSENT = ('<p class="form-consent">Нажимая кнопку, вы даёте <a href="/soglasie-na-obrabotku/">согласие на обработку персональных данных</a> '
           'и принимаете <a href="/politika-konfidencialnosti/">политику конфиденциальности</a>.</p>')


def inl(kind, btn, ask, what):
    return ('<button type="button" class="btn-primary lm-open">%s</button>'
            '<form class="lm-inl lead-%s" novalidate hidden><span class="lm-inl-t">%s</span>%s'
            '<div class="lm-inl-row"><input class="form-input" type="tel" autocomplete="tel" inputmode="tel" placeholder="+7 (___) ___-__-__" aria-label="Телефон" required>'
            '<button class="btn-primary" type="submit">Прислать</button></div><p class="lm-err" hidden>Проверьте номер телефона</p>'
            '<label for="lmSrc-%s" hidden>Запрос</label><input id="lmSrc-%s" type="text" value="%s" readonly hidden>%s</form>') % (btn, kind, ask, PILLS, kind, kind, what, CONSENT)


# 1. Первый экран
rep('— от черновых работ до последнего плинтуса.</p>', '— от черновых работ до клининга.</p>')
rep('<button class="btn-primary" data-scroll="quizStart">Рассчитать стоимость</button>\n    </div>\n    <p class="hero-cta-note">',
    '<button class="btn-primary hero-calc" data-scroll="quizStart">Рассчитать стоимость + получить бонусы</button>\n    </div>\n    <p class="hero-cta-note">')
rre(r'<p class="hero-cta-note">.*?</p>',
    '<p class="hero-cta-note">Ответьте на 5 вопросов — <span class="hl">ориентир стоимости сразу на сайте, без звонков</span>. Бонус — чек-лист «20 ошибок в дизайн-проекте».</p>')

# 23. Цифры: одно предложение в одном стиле
rre(r'<div class="pp-nums">.*?</div></div></div>',
    '<div class="pp-nums">'
    '<div class="reveal"><b>20</b><span>лет в премиальном ремонте — с 2006 года</span></div>'
    '<div class="reveal"><b>115+</b><span>объектов сдано по актам в Москве и области</span></div>'
    '<div class="reveal"><b>до 5</b><span>лет гарантии на работы по договору подряда</span></div>'
    '<div class="reveal"><b>4–7</b><span>месяцев на квартиру под ключ — в зависимости от площади</span></div>'
    '</div></div>')

# Визуализация / факт: лист дизайн-проекта Magnum + фото после сдачи
rre(r'<div class="cmp-grid">.*?</p>\s*<span class="todo">.*?</span>',
    '<div class="cmp2 reveal">'
    '<figure class="cmp2-sheet"><div class="sh-paper"><div class="sh-img"><img src="/img/magnum/r-living.webp" alt="Лист дизайн-проекта: визуализация гостиной в клубном доме «Magnum»" loading="lazy" decoding="async" width="1197" height="671"></div>'
    '<div class="sh-stamp" aria-hidden="true">'
    '<div class="sh-c sh-brand"><b>БюроРОМАНОВЪ</b><small>Бюро честных интерьеров</small></div>'
    '<div class="sh-c sh-obj"><small>Объект</small><b>Квартира 77 м², клубный дом «Magnum»</b></div>'
    '<div class="sh-c sh-name"><small>Наименование листа</small><b>Гостиная. Визуализация</b></div>'
    '<div class="sh-c"><small>Стадия</small><b>РП</b></div>'
    '<div class="sh-c"><small>Лист</small><b>14</b></div>'
    '<div class="sh-c sh-ok"><small>Согласовано</small><b>Заказчик</b></div>'
    '</div></div><figcaption><span class="cmp2-tag">Проект</span>Лист из утверждённого дизайн-проекта</figcaption></figure>'
    '<figure class="cmp2-photo"><div class="cmp2-ph"><img src="/img/magnum/f-living-960.webp" srcset="/img/magnum/f-living-640.webp 640w, /img/magnum/f-living-960.webp 960w, /img/magnum/f-living.webp 1086w" sizes="(max-width: 900px) 100vw, 36vw" alt="Та же гостиная в «Magnum» после сдачи: мраморная стена, ТВ-зона и подсветка как в проекте" loading="lazy" decoding="async" width="1086" height="1448"></div>'
    '<figcaption><span class="cmp2-tag f">Факт</span>Та же гостиная после сдачи</figcaption></figure>'
    '</div>\n'
    '    <p class="cmp-hint reveal"><span>Квартира 77 м² в Хамовниках: мраморная стена, ТВ-зона, подсветка и мебель — <span class="hl">на тех местах, что в утверждённом листе проекта</span>.</span></p>\n'
    '    <span class="todo">Пара Magnum снята с разных ракурсов. Если будет фото с ракурса визуализации — заменить.</span>')

# 7. Убрать блок «Детали»
rre(r'<section class="details" id="details">.*?</section>\n*', '')

# 8–9. Квиз
rre(r'(<h2 class="section-heading reveal">Рассчитайте стоимость ремонта вашей квартиры</h2>\s*<p class="section-intro reveal">).*?</p>',
    r'\1Получите ориентир стоимости вашей квартиры за 2 минуты — <span class="hl">сразу на экране, без звонка</span>. Телефон — только если захотите бонусы.</p>')
rep('<span class="st">Откроется после 5 ответов</span>', '<span class="st"></span>', 3)
rep('<div class="qz-gifts-t">Ваши материалы<small>Откроются после ответов на все вопросы</small></div>', '<div class="qz-gifts-t">Ваши материалы</div>')
rep('/img/quiz/gift-smeta.webp', '/img/quiz/gift-smeta2.webp')
rep('/img/quiz/gift-doc-20.webp', '/img/quiz/gift-check20.webp')
rep('/img/quiz/gift-book.webp', '/img/quiz/gift-catalog50.webp')
rep('/img/quiz/docs-mock2.webp', '/img/quiz/docs-mock3.webp')
# 11. Без строки «Сопровождение и сдача» + оплата без аванса
rep("var SPLIT=[['Черновые работы',.28],['Инженерные системы',.27],['Чистовая отделка',.35],['Сопровождение и сдача',.10]];",
    "var SPLIT=[['Черновые работы',.31],['Инженерные системы',.30],['Чистовая отделка',.39]];")
rep("Math.round(s[1]*100/.35)", "Math.round(s[1]*100/.39)")
rep("+' 000 ₽/м²')+'</b></div></div>';",
    "+' 000 ₽/м²')+'</b></div><div class=\"qd-row qd-mat qd-pay\"><span>Без аванса — оплата по актам раз в 7–10 дней</span><b>≈ 150–250 тыс. ₽</b></div></div>';")

# 12. Стандарт: подзаголовок под заголовком
rre(r'(<h2 class="reveal">Стандарт честного ремонта: <span class="tone">6 правил, записанных в договоре</span></h2>)</div>(\s*<div class="standard-grid">\s*<div class="standard-aside">)\s*(<p class="lead-p reveal">Не обещания на сайте.*?</p>)',
    r'\1\3</div>\2')

# 24 + проверка проекта — в форму сметы
rep('<h3 class="pt-check-title">Один проект — несколько вариантов сметы под ваш бюджет</h3>',
    '<h3 class="pt-check-title">Получите 2–3 варианта сметы по вашему проекту — и сэкономьте без замен «на аналог»</h3>')
rep('<button class="btn-primary est-go" type="submit">Получить варианты сметы</button>',
    '<label class="est-chk-t"><input type="checkbox" id="estChk" value="Да" checked><i aria-hidden="true"></i>Заодно проверить проект на 20 типичных ошибок</label>'
    '<button class="btn-primary est-go" type="submit">Получить варианты сметы</button>')

# Цитата Владимира + подпись
rre(r'<p class="founder-quote">.*?</p>\s*<span class="todo">Записать цитату со слов Романова.</span>',
    '<p class="founder-quote">«Честный интерьер — это когда вы въезжаете в ту квартиру, что видели на визуализации, и за ту цену, что подписали. Мне проще один раз сделать как надо, чем потом переделывать».</p>'
    '<img class="founder-sign" src="/img/brand/signature.svg" alt="Подпись Владимира Романова" width="233" height="143" loading="lazy" decoding="async">')

# 17. Ошибки: суммы и форма прямо в карточке
rep('<b>≈ 120 000 ₽</b>', '<b>≈ 70 000 ₽</b>')
rep('<b>≈ 280 000 ₽</b>', '<b>≈ 230 000 ₽</b>')
rep('<div class="lm-actions"><button type="button" class="btn-primary" data-lead="checklist">Получить чек-лист</button><button class="btn-outline" data-scroll="final">Прислать проект на проверку</button></div>',
    '<div class="lm-actions">' + inl('checklist', 'Получить чек-лист', 'Куда прислать чек-лист?', 'Чек-лист «20 ошибок в дизайн-проекте»') + '</div>')
rep('Суммы переделок (≈120 000 и ≈280 000 ₽)', 'Суммы переделок (≈70 000 и ≈230 000 ₽)')

# 18. Дизайн-проект
rep('<p class="lead-p reveal"><span class="hl">Проект создают те, кто потом его реализовывает</span>, — поэтому в нём нет нереализуемых узлов, а смета считается по тем же чертежам.</p>',
    '<p class="lead-p reveal"><span class="hl">Проект делает та же команда, что потом строит</span>: в нём нет узлов, которые нельзя собрать, а смета считается по тем же чертежам.</p>')
rep('<div class="lm-actions"><button type="button" class="btn-primary" data-lead="catalog">Получить каталог</button><button class="btn-outline" data-scroll="quizStart">Рассчитать проект</button></div>',
    '<div class="lm-actions">' + inl('catalog', 'Получить каталог', 'Куда прислать каталог?', 'Каталог 50 реализованных дизайн-проектов') + '</div>')

# 19–20
rep('<span class="tone">проектирую и монтирую вместе с интерьером</span>', '<span class="tone">проектируем и монтируем вместе с интерьером</span>')
rep('<button class="btn-primary" type="button" data-fq="" style="margin-top:28px">Рассчитать мою квартиру</button>',
    '<button class="btn-primary price-calc" type="button" data-fq="" style="margin-top:28px">Рассчитать стоимость моей квартиры</button>')

# Новые фото Владимира (Codex, 30.10)
rep('/img/apt/hero-v3-640.webp 640w, /img/apt/hero-v3-960.webp 960w, /img/apt/hero-v3-1280.webp 1280w, /img/apt/hero-v3.webp 1672w',
    '/img/apt/hero-v4-640.webp 640w, /img/apt/hero-v4-960.webp 960w, /img/apt/hero-v4-1280.webp 1280w, /img/apt/hero-v4.webp 1920w')
rep('<img src="/img/apt/hero-v3.webp" srcset', '<img src="/img/apt/hero-v4.webp" srcset')
rep('data-bg="/img/apt/final-kitchen.webp"', 'data-bg="/img/apt/final-v2.webp"')

# Подвал: без повтора слогана
rep('оплата по актам. Отвечаю за результат своим именем.</p>', 'оплата по актам.</p>')

# 22. Порядок блоков
m = re.search(r'(<main id="top">\n)(.*?)(\n*</main>)', s, re.S)
body = m.group(2)
blocks = {}
for mm in re.finditer(r'<section class="([^"]+)"[^>]*>.*?</section>', body, re.S):
    blocks[mm.group(1)] = mm.group(0)
rest = re.sub(r'<section class="([^"]+)"[^>]*>.*?</section>', '', body, flags=re.S)
assert rest.strip() == '', rest.strip()[:300]
ORDER = ['hero7', 'proof2 proof-photo pp2', 'portfolio', 'compare', 'route8', 'quiz', 'standard', 'reviews',
         'price-sec format-section', 'price-truth', 'founder-sec team-section', 'ally', 'control', 'honest', 'mapsec',
         'verify', 'errors', 'eng', 'eng furn', 'design-sec', 'faq', 'final8']
assert sorted(ORDER) == sorted(blocks), sorted(blocks)
s = s[:m.start(2)] + '\n\n'.join(blocks[k] for k in ORDER) + s[m.end(2):]

CSS = ('/*ix1030*/'
 '.hero-calc{max-width:100%;white-space:normal;line-height:1.35}'
 '.cmp2{display:grid;grid-template-columns:1.72fr 1fr;gap:20px;align-items:stretch;margin-top:8px}'
 '.cmp2 figure{margin:0;display:flex;flex-direction:column;min-width:0}'
 '.cmp2 figcaption{display:flex;align-items:center;gap:12px;margin-top:14px;font-size:.86rem;color:var(--text-secondary)}'
 '.cmp2-tag{font-size:11px;letter-spacing:.14em;text-transform:uppercase;padding:5px 10px;border:1px solid var(--border-accent);color:var(--bronze)}'
 '.cmp2-tag.f{background:var(--bronze);color:var(--bg-primary);border-color:var(--bronze)}'
 '.sh-paper{flex:1;background:#EFEBE4;padding:14px;box-shadow:0 30px 70px rgba(0,0,0,.45);display:flex;flex-direction:column;color:#1A1A1A}'
 '.sh-img{border:1px solid #1A1A1A;border-bottom:0;padding:10px;flex:1;display:flex}'
 '.sh-img img{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:1197/671}'
 '.sh-stamp{display:grid;grid-template-columns:1.35fr 1.6fr 1.4fr .5fr .5fr .9fr;border:1px solid #1A1A1A}'
 '.sh-c{padding:7px 9px;border-left:1px solid #1A1A1A;display:flex;flex-direction:column;justify-content:center;gap:2px;min-width:0}'
 '.sh-c:first-child{border-left:0}'
 '.sh-c small{font-size:8.5px;letter-spacing:.08em;text-transform:uppercase;color:#6b6258}'
 '.sh-c b{font-size:11.5px;font-weight:600;line-height:1.25}'
 '.sh-brand b{font-family:"Wix Madefor Display",sans-serif;letter-spacing:.02em;font-size:12.5px}'
 '.sh-ok b{color:#8a6f4c}'
 '.cmp2-ph{flex:1;position:relative;overflow:hidden;min-height:320px;box-shadow:0 30px 70px rgba(0,0,0,.45)}'
 '.cmp2-ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}'
 '@media (max-width: 900px){.cmp2{grid-template-columns:1fr;gap:28px}.sh-paper{padding:8px}.sh-img{padding:6px}'
 '.sh-stamp{grid-template-columns:1.3fr 1fr .45fr .45fr}.sh-obj,.sh-ok{display:none}.sh-c{padding:5px 6px}.sh-c b{font-size:10px}.sh-c small{font-size:7.5px}'
 '.cmp2-ph{min-height:0;aspect-ratio:4/5}}'
 '.qz-docs,.quiz-form .qz-docs{max-width:340px}'
 '.qd-pay b{color:var(--bronze)}.qz-gift .st:empty{display:none}'
 '.standard-head .lead-p{margin-top:18px;max-width:46ch}'
 '.ally-grid{align-items:center}.ally .ally-photo{height:auto !important;min-height:0 !important;aspect-ratio:4/3;align-self:center}'
 '.est-chk-t{position:relative;display:flex;align-items:flex-start;gap:12px;margin:4px 0 2px;font-size:.84rem;color:var(--text-secondary);cursor:pointer;line-height:1.4}'
 '.est-chk-t input{position:absolute;opacity:0;width:1px;height:1px}'
 '.est-chk-t i{flex:0 0 18px;height:18px;border:1px solid var(--bronze);position:relative}'
 '.est-chk-t input:checked + i:after{content:"";position:absolute;left:5px;top:1px;width:5px;height:10px;border:solid var(--bronze);border-width:0 2px 2px 0;transform:rotate(45deg)}'
 '.est-chk-t input:focus-visible + i{outline:2px solid var(--bronze);outline-offset:2px}'
 '.founder-sign{display:block;width:170px;height:auto;margin:-6px 0 18px -6px}'
 '.lm-actions .lm-inl{flex:1 1 100%;width:100%;display:grid;gap:10px;margin:0}'
 '.lm-actions .lm-inl[hidden],.lm-actions .lm-open[hidden]{display:none !important}.map-head .map-stats{justify-content:flex-end}@media (max-width: 900px){.map-head .map-stats{justify-content:flex-start}}'
 '.lm-inl-t{font-size:.86rem;color:var(--text-primary);font-weight:500}'
 '.lm-pills{display:flex;gap:8px}'
 '.lm-inl-row{display:flex;gap:8px}.lm-inl-row .form-input{flex:1;min-width:0;margin:0}.lm-inl-row .btn-primary{flex:0 0 auto;width:auto !important;padding:14px 22px}'
 '.lm-err{margin:0;font-size:.8rem;color:#e08f7a}'
 '.lm-inl .form-consent{text-align:left;margin:0}'
 '.price-calc{text-align:center;justify-content:center}@media (max-width: 900px){.furn .eng-grid{row-gap:20px !important}.furn .eng-grid > div:not(.mfv-grid){margin-top:0 !important}.furn .eng-list{margin-top:0 !important;padding-top:0 !important}}'
 '@media (max-width: 600px){.lm-inl-row{flex-direction:column}.lm-inl-row .btn-primary{width:100% !important}}')
i = s.index('</style>'); s = s[:i] + CSS + s[i:]

JS = ('<script id="lm-inl-js">(function(){'
 'function mask(i){var v=i.value.replace(/\\D/g,"");if(!v){i.value="";return;}if(v[0]==="8")v="7"+v.slice(1);else if(v[0]!=="7")v="7"+v;v=v.slice(0,11);'
 'var r="+7";if(v.length>1)r+=" ("+v.slice(1,4);if(v.length>=4)r+=")";if(v.length>4)r+=" "+v.slice(4,7);if(v.length>7)r+="-"+v.slice(7,9);if(v.length>9)r+="-"+v.slice(9,11);i.value=r;}'
 'document.querySelectorAll(".lm-open").forEach(function(b){var f=b.parentNode.querySelector(".lm-inl");if(!f)return;'
 'b.addEventListener("click",function(){b.hidden=true;f.hidden=false;var t=f.querySelector("input[type=tel]");setTimeout(function(){t.focus();},30);});'
 'var pw=f.querySelector(".lm-pills");pw.addEventListener("click",function(e){var p=e.target.closest(".pill");if(!p)return;[].forEach.call(pw.children,function(x){var on=x===p;x.setAttribute("aria-pressed",on);x.setAttribute("aria-checked",on);});});'
 'var t=f.querySelector("input[type=tel]"),er=f.querySelector(".lm-err");t.addEventListener("input",function(){mask(t);er.hidden=true;});'
 'window.addEventListener("submit",function(e){if(e.target!==f)return;e.preventDefault();if(t.value.replace(/\\D/g,"").length<11){e.stopImmediatePropagation();er.hidden=false;t.focus();}},true);});'
 '})();</script>')
rep('<script src="/js/lead.js?v=3" defer></script>', JS + '<script src="/js/lead.js?v=3" defer></script>')

open(F, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(s))
