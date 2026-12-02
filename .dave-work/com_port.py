import re
f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. Кейсы: факты-статусы вместо таблицы «по договору / по факту»
s, n = re.subn(r'<table class="pf-table">.*?</table>', '<div class="pf-facts" id="pfFacts"></div>', s, count=1, flags=re.S)
assert n == 1
i = s.index("var th = document.querySelector('#pfPanel thead');")
j = s.index("(function(w,el){el.innerHTML=''", i)
new_js = ("var _f = function(l, v){ return '<div><small>' + l + '</small><b>' + v + '</b></div>'; }, _ar = ((c.sub + ' ' + c.chips.join(' ')).match(/(\\d+[,.]?\\d*)\\s?м²/) || [])[1];\n"
          "      var _fx = [];\n"
          "      if (c.special){ _fx = c.special.map(function(r){ return [r[0], r[1]]; }); }\n"
          "      else { var _t = /\\d/.test(c.term[1]) ? c.term[1] : c.term[0];\n"
          "        if (_ar) _fx.push(['Площадь', _ar + '\\u00a0м²']); _fx.push(['Срок ремонта', _t]); _fx.push(['Год сдачи', c.year || '20__']); }\n"
          "      $('pfFacts').innerHTML = ''; $('pfFacts').hidden = true;\n"
          "      $('pfChips').innerHTML = _fx.map(function(r){ return '<span class=\"pf-st\">' + r[0] + ' <b>' + r[1] + '</b></span>'; }).join('') + c.chips.filter(function(x){ return !(_ar && x.replace(/\\s/g,'') === (_ar + 'м²')); }).map(function(x){ return '<span>' + x + '</span>'; }).join('');\n      ")
s = s[:i] + new_js + s[j:]

# 2. «Моя роль»: заголовок сверху, ниже фото и пункты на одном уровне
i = s.index('<section class="ally">')
j = s.index('</section>', i)
blk = s[i:j]
m = re.search(r'\n(\s*)<span class="label-sm reveal">.*?<p class="lead-p reveal">.*?</p>\n', blk, flags=re.S)
head = m.group(0).strip('\n')
head_lines = [l.strip() for l in head.split('\n')]
blk2 = blk.replace(m.group(0), '\n')
blk2 = blk2.replace('<div class="container">\n    <div class="ally-grid">',
                    '<div class="container">\n    <div class="sec-head">' + '\n        '.join(head_lines) + '</div>\n    <div class="ally-grid">', 1)
assert blk2 != blk.replace(m.group(0), '\n')
s = s[:i] + blk2 + s[j:]

# 3. «Получите план»: заголовок сверху
i = s.index('<section class="final8"')
j = s.index('</section>', i)
blk = s[i:j]
m = re.search(r'\n\s*(<h2 class="reveal">.*?</h2>)\n\s*(<p class="lead-p reveal">.*?</p>)\n', blk, flags=re.S)
blk2 = blk.replace(m.group(0), '\n', 1)
blk2 = blk2.replace('<div class="container">\n    <div class="final8-grid">',
                    '<div class="container">\n    <div class="sec-head">' + m.group(1) + '\n        ' + m.group(2) + '</div>\n    <div class="final8-grid">', 1)
assert 'sec-head' in blk2
s = s[:i] + blk2 + s[j:]

# 4. Скрипты: полоса прокрутки табов кейсов и карусель инженерии
idx = open('index-inter.html', encoding='utf-8').read()
a = idx.index('<script id="pf-tabbar">'); b = idx.index('</script>', a) + 9
car = open('.dave-work/car1113.js', encoding='utf-8').read()
eng = car[:car.index('</script>') + 9]
assert 'id="pf-tabbar"' not in s and 'id="eng-car"' not in s
k = s.rindex('</body>')
s = s[:k] + idx[a:b] + '\n' + eng + '\n' + s[k:]

open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok')
