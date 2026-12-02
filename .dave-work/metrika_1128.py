"""28.11: счётчик Метрики 114753261 на все страницы + цель lead_form и ClientID в заявке."""
import glob
ID = '114753261'
SNIP = ('<!-- Yandex.Metrika counter -->\n<script type="text/javascript">(function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};'
        'm[i].l=1*new Date();for(var j=0;j<document.scripts.length;j++){if(document.scripts[j].src===r){return;}}'
        "k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})(window,document,'script','https://mc.yandex.ru/metrika/tag.js?id=" + ID + "','ym');"
        "ym(" + ID + ",'init',{ssr:true,webvisor:true,clickmap:true,referrer:document.referrer,url:location.href,accurateTrackBounce:true,trackLinks:true});</script>\n"
        '<noscript><div><img src="https://mc.yandex.ru/watch/' + ID + '" style="position:absolute;left:-9999px" alt=""></div></noscript>\n<!-- /Yandex.Metrika counter -->\n')
n = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8', newline='').read()
    if 'mc.yandex.ru/metrika/tag.js' in s:
        continue
    assert s.count('</head>') == 1, f
    s2 = s.replace('</head>', SNIP + '</head>')
    assert '<SECRET>' not in s2
    open(f, 'w', encoding='utf-8', newline='').write(s2); n += 1
print('pages', n)

f = 'js/lead.js'; s = open(f, encoding='utf-8', newline='').read()
if 'reachGoal' not in s:
    old = "    var utm = {};\n    try { utm = JSON.parse(sessionStorage.getItem('rb_utm') || '{}'); } catch (e) {}\n"
    assert old in s
    s = s.replace(old, old + "    try { var cid = sessionStorage.getItem('rb_ym_cid'); if (cid) utm.ym_client_id = cid; } catch (e) {}\n")
    old2 = "    var left = false;\n"
    assert old2 in s
    s = s.replace(old2, "    // Метрика: цель «Заявка с сайта» (одна на отправку), тип объекта и способ связи — параметрами\n"
                  "    try { if (window.ym) ym(" + ID + ", 'reachGoal', 'lead_form', { obj: type, channel: data.channel || '' }); } catch (e) {}\n" + old2, 1)
    old3 = "  function txt(el)"
    s = s.replace(old3, "  // ClientID Метрики — в заявку, чтобы потом вернуть договоры в Метрику офлайн-конверсиями\n"
                  "  try { if (window.ym) ym(" + ID + ", 'getClientID', function (id) { try { sessionStorage.setItem('rb_ym_cid', id); } catch (e) {} }); } catch (e) {}\n\n" + old3, 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('lead.js ok')
