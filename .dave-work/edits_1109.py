"""Правки 09.11: общие (меню, кнопки, TG/MAX, висящие предлоги) на всех страницах +
блоки «Ремонта квартир» (index-inter.html). Запуск из корня сайта. Идемпотентен по маркерам."""
import glob, re, sys

NB = ' '

# ---------- 1. Общий CSS для всех страниц ----------
SW_CSS = """/*sw1109*/
.hdr.gl.open{background:rgba(14,14,14,.97)!important;box-shadow:0 0 0 100vmax rgba(0,0,0,.6)}
.btn-primary.btn-primary.btn-primary{--ic:48px;--ii:8px}
.hdr .top-bar-cta.top-bar-cta.top-bar-cta{--ic:36px;--ii:5px}
.btn-outline{padding-top:19px;padding-bottom:19px}
.hdr .gl-soc{gap:8px;align-items:center}
.hdr .gl-soc>a,.hdr .gl-dsoc>a{height:46px;min-width:0;padding:0 18px;gap:8px;border-radius:var(--r-ctl,10px)!important;background:rgba(245,240,232,.09);border:1px solid rgba(245,240,232,.34);color:var(--text-primary);font-size:.72rem!important;font-weight:600;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;transition:background-color .25s,border-color .25s}
.hdr .gl-soc>a svg,.hdr .gl-dsoc>a svg{flex:0 0 auto;color:var(--bronze)}
.hdr .gl-soc>a:hover,.hdr .gl-dsoc>a:hover{background:rgba(245,240,232,.17);border-color:rgba(245,240,232,.6)}
.hdr .gl-dsoc{gap:10px;margin:14px 0 14px}
.hdr .gl-dsoc>a{flex:1 1 0;height:56px}
"""

TG_IC = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M21.5 4.5 2.6 11.8l6.2 2.1 2.3 6.6 3.4-4.4 5.3 3.9z"/><path d="m8.8 13.9 9.6-6.6"/></svg>'
MAX_IC = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H10l-6 4z"/></svg>'


def soc_buttons(s):
    def fix(m):
        block = m.group(0)
        block = re.sub(r'(<a [^>]*aria-label="Написать в Telegram"[^>]*>)TG</a>', r'\1' + TG_IC + 'Telegram</a>', block)
        block = re.sub(r'(<a [^>]*aria-label="Написать в MAX"[^>]*>)MAX</a>', r'\1' + MAX_IC + 'MAX</a>', block)
        return block
    return re.sub(r'<div class="gl-d?soc">.*?</div>', fix, s, flags=re.S)


# ---------- 2. Висящие предлоги ----------
SHORT = ('в|во|и|а|но|да|с|со|к|ко|о|об|обо|от|до|по|за|из|у|не|ни|для|без|под|над|при|про|изо|'
         'что|как|или|если|я|мы|вы|он|она|они|их|ее|её|же|ли|бы|то|это|на|из-за|из-под')
RX_SHORT = re.compile(r'(?<![\wЀ-ӿ\-])(' + SHORT + r')[ \t\r\n]+(?=[^\s<]|<(?!/?(?:p|div|li|h\d|ul|ol|br|section|td|tr)\b))', re.I)
RX_DASH = re.compile(r'(?<=[^\s>])[ \t\r\n]+(—|–)(?=[ \t\r\n])')


def nbsp_text(t):
    t = RX_SHORT.sub(lambda m: m.group(1) + NB, t)
    t = RX_DASH.sub(lambda m: NB + m.group(1), t)
    return t


TOK = re.compile(r'(<script\b[^>]*>.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S | re.I)


INLINE_OPEN = re.compile(r'<(span|a|b|strong|em|i|small|mark|u|sup|sub|nobr)\b', re.I)
INLINE_CLOSE = re.compile(r'</(span|a|b|strong|em|i|small|mark|u|sup|sub|nobr)>', re.I)
RX_TAIL = re.compile(r'(?<![\wЀ-ӿ\-])(' + SHORT + r')[ \t\r\n]+$', re.I)
RX_HEADDASH = re.compile(r'^[ \t\r\n]+(—|–)(?=[ \t\r\n])')


def hanging(s):
    parts = [p for p in TOK.split(s) if p]
    out = []
    for k, p in enumerate(parts):
        if not p.startswith('<'):
            p = nbsp_text(p)
            nxt = parts[k + 1] if k + 1 < len(parts) else ''
            prv = parts[k - 1] if k else ''
            if INLINE_OPEN.match(nxt) or INLINE_CLOSE.match(nxt):
                p = RX_TAIL.sub(lambda m: m.group(1) + NB, p)
            if INLINE_CLOSE.match(prv) or INLINE_OPEN.match(prv):
                p = RX_HEADDASH.sub(lambda m: NB + m.group(1), p)
            out.append(p)
            continue
        if p.startswith('<'):
            low = p[:80].lower()
            js = low.startswith('<script') and 'ld+json' not in low and ('type=' not in low or 'javascript' in low or 'module' in low)
            if js:
                # только строки с кириллицей внутри JS (кавычки ' или ")
                p = re.sub(r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"",
                           lambda m: nbsp_text(m.group(0)) if re.search('[Ѐ-ӿ]', m.group(0)) else m.group(0), p)
            out.append(p)
    return ''.join(out)


def add_css(s, marker, css):
    if marker in s:
        s = re.sub(re.escape(marker) + r'.*?(?=/\*[a-z]{2}\d{4}\*/|</style>)', lambda m: css, s, count=1, flags=re.S)
        return s
    i = s.find('</style>')
    assert i > 0
    return s[:i] + css + s[i:]


# ---------- 3. «Ремонт квартир» ----------
IX_CSS = """/*ix1109*/
@media (min-width:981px){
 .hero7-photo{top:var(--hdr-h,84px)!important}
 .hero7-photo img{object-position:70% 0%!important}
 .hero7-scrim{background:linear-gradient(90deg,rgba(22,22,22,.98) 0%,rgba(22,22,22,.96) 40%,rgba(22,22,22,.9) 50%,rgba(22,22,22,.68) 58%,rgba(22,22,22,.26) 67%,rgba(22,22,22,0) 76%),linear-gradient(0deg,rgba(28,28,28,.96) 0%,rgba(28,28,28,.5) 16%,rgba(28,28,28,0) 34%)!important}
 .hero7 h1 .tone{color:rgba(245,240,232,.56)}
}
.portfolio .section-intro,.errors .section-intro,.standard .lead-p{max-width:none!important}
.standard-head{margin-bottom:clamp(28px,3vw,44px)}
.standard-head .lead-p{margin-bottom:0}
@media (min-width:981px){
 .standard .standard-aside .ctr{margin-top:28px!important;padding-top:0!important}
 .standard .standard-aside .contract-btn{margin-top:0}
}
/* кейсы: факты вместо столбцов «по договору / по факту» */
.pf-facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(0,1fr));gap:0;margin:18px 0 22px;border-top:1px solid var(--divider);border-bottom:1px solid var(--divider)}
.pf-facts>div{padding:14px 18px 14px 0;min-width:0}
.pf-facts>div+div{padding-left:18px;border-left:1px solid var(--divider)}
.pf-facts small{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--text-muted);margin-bottom:6px}
.pf-facts b{display:block;font-family:var(--display);font-weight:400;font-size:clamp(1.25rem,1.6vw,1.6rem);letter-spacing:-.02em;line-height:1.1;color:var(--text-primary);font-variant-numeric:lining-nums}
/* «Что сделали» — ровные строки с разделителями */
.pf-wl{gap:0 32px!important;border-top:1px solid var(--divider)}
.pf-wl li{padding:9px 0 9px 18px!important;border-bottom:1px solid var(--divider);line-height:1.45!important;align-self:stretch}
.pf-wl li::before{top:calc(9px + .725em - 3px)!important;width:6px;height:6px}
.pf-wl li:first-child{grid-column:1/-1}
/* «От заявки до ключей» — компактный степпер вместо крупных плиток */
@media (min-width:901px){
 .r9v .r9-tabs{gap:0 18px;margin:0 0 22px}
 .r9v .r9-tab{display:block;padding:14px 0 0;background:none!important;border:0;border-top:2px solid rgba(245,240,232,.14);border-radius:0;text-align:left;color:var(--text-secondary)}
 .r9v .r9-tab i{display:inline;font-size:.86rem;margin-right:6px}
 .r9v .r9-tab b{display:inline;font-size:.95rem}
 .r9v .r9-tab small{display:block;margin-top:4px;font-size:.78rem}
 .r9v .r9-tab:hover{border-color:rgba(181,161,138,.55)}
 .r9v .r9-tab[aria-selected="true"]{background:none!important;border-color:var(--bronze);border-top-color:var(--bronze)}
 .r9v .r9-tab[aria-selected="true"] b{color:var(--bronze)}
}
/* квиз: фото-варианты 3 + 1 */
@media (min-width:901px){#quizStart .quiz-options.qz-photo{grid-template-columns:repeat(3,minmax(0,1fr))!important}}
/* «60 человек в команде» — карточки горизонтальные */
@media (min-width:901px){
 .founder-info .founder-facts{grid-template-columns:1fr!important;gap:12px!important}
 .founder-info .founder-facts>div{display:grid;grid-template-columns:44px minmax(0,15em) minmax(0,1fr);column-gap:22px;align-items:center;padding:18px 22px}
 .founder-info .founder-facts>div .p-ic{margin:0}
 .founder-info .founder-facts>div h3{margin:0}
 .founder-info .founder-facts>div p{margin:0}
}
@media (min-width:901px) and (max-width:1180px){
 .founder-info .founder-facts>div{grid-template-columns:44px minmax(0,1fr)}
 .founder-info .founder-facts>div p{grid-column:2}
}
/* «Моя роль» и «Получите план»: заголовок сверху, ниже фото слева и текст справа на одном уровне */
.sec-head{margin-bottom:clamp(28px,3.4vw,52px)}
.sec-head h2{margin-bottom:16px}
.sec-head .lead-p{margin:0}
.ally-grid,.final8-grid{align-items:stretch!important}
.ally-grid>div:nth-child(2) .ally-rows{margin-top:0}
.ally-photo,.final8-photo{min-height:0!important;height:100%}
@media (max-width:900px){.ally-photo{min-height:260px!important}.final8-photo{aspect-ratio:4/5;max-height:460px;height:auto}}
.final8 .sec-head h2{max-width:24ch}
.final8-grid .fp-cap{margin-top:0}
"""


def index_edits(s):
    # подзаголовок «115+ квартир» — короче, в одну строку
    s = re.sub(r'(<p class="section-intro reveal">)Скрытые двери, теневой плинтус.*?</p>',
               r'\1Сложные узлы, от которых другие бригады отговаривают, — <span class="hl">берём и делаем, пока стены открыты</span>.</p>',
               s, count=1, flags=re.S)
    # двухцветные заголовки
    s = s.replace('<h2 class="reveal">Я знаю слабые места вашего застройщика до того, как вскрою стены</h2>',
                  '<h2 class="reveal">Я знаю слабые места вашего застройщика <span class="tone">до того, как вскрою стены</span></h2>')
    s = s.replace('style="max-width:26ch">Две ошибки из моего чек-листа, которые сэкономили клиентам 300 000 ₽ ещё до старта работ</h2>',
                  'style="max-width:30ch">Две ошибки из моего чек-листа, <span class="tone">которые сэкономили клиентам 300 000 ₽ ещё до старта работ</span></h2>')
    # таблица кейса → блок фактов
    s = s.replace('<table class="pf-table"><thead><tr><th></th><th>По договору</th><th>По факту</th></tr></thead><tbody id="pfTable"></tbody></table>',
                  '<div class="pf-facts" id="pfFacts"></div>')
    old_js = re.search(r"      var th = document\.querySelector\('#pfPanel thead'\);\n.*?\n      }\n", s, re.S)
    if old_js:
        new_js = ("      var _f = function(l, v){ return '<div><small>' + l + '</small><b>' + v + '</b></div>'; }, _ar = ((c.sub + ' ' + c.chips.join(' ')).match(/(\\d+[,.]?\\d*)\\s?м²/) || [])[1];\n"
                  "      if (c.special){ $('pfFacts').innerHTML = c.special.map(function(r){ return _f(r[0], r[1]); }).join(''); }\n"
                  "      else { var _t = /\\d/.test(c.term[1]) ? c.term[1] : c.term[0] + ', идёт';\n"
                  "        $('pfFacts').innerHTML = (_ar ? _f('Площадь', _ar + ' м²') : '') + _f('Срок ремонта', _t) + _f('Год сдачи', c.year || '20__'); }\n")
        s = s[:old_js.start()] + new_js + s[old_js.end():]
    # «Моя роль»: заголовок над сеткой
    m = re.search(r'(<section class="ally">\s*<div class="container">\s*)(<div class="ally-grid">)(.*?)(<div>\s*)(<span class="label-sm reveal">Моя роль в вашем ремонте</span>\s*<h2 class="reveal">.*?</h2>\s*<p class="lead-p reveal">.*?</p>\s*)', s, re.S)
    if m:
        head = '<div class="sec-head">' + m.group(5).strip() + '</div>\n    '
        s = s[:m.start()] + m.group(1) + head + m.group(2) + m.group(3) + m.group(4) + s[m.end():]
    # «Получите план»: то же
    m = re.search(r'(<section class="final8" id="final">\s*<div class="container">\s*)(<div class="final8-grid">)(.*?</div>\s*</div>\s*<div>\s*)(<h2 class="reveal">Получите план.*?</h2>\s*<p class="lead-p reveal">.*?</p>)', s, re.S)
    if m:
        head = '<div class="sec-head">' + m.group(4).strip() + '</div>\n    '
        s = s[:m.start()] + m.group(1) + head + m.group(2) + m.group(3) + s[m.end():]
    return s


for f in sorted(glob.glob('*.html')):
    s0 = open(f, encoding='utf-8', newline='').read()
    s = add_css(s0, '/*sw1109*/', SW_CSS)
    s = soc_buttons(s)
    if f == 'index-inter.html':
        s = add_css(s, '/*ix1109*/', IX_CSS)
        s = index_edits(s)
    s = hanging(s)
    if s != s0:
        open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f, 'changed' if s != s0 else '-', s.count(NB) - s0.count(NB), 'nbsp+')
