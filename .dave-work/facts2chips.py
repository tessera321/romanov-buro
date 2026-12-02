f = 'index-inter.html'
s = open(f, encoding='utf-8', newline='').read()
old = """      if (c.special){ $('pfFacts').innerHTML = c.special.map(function(r){ return _f(r[0], r[1]); }).join(''); }
      else { var _t = /\\d/.test(c.term[1]) ? c.term[1] : c.term[0] + ', идёт';
        $('pfFacts').innerHTML = (_ar ? _f('Площадь', _ar + '\u00a0м²') : '') + _f('Срок ремонта', _t) + _f('Год сдачи', c.year || '20__'); }"""
assert old in s, 'old not found'
new = """      var _fx = [];
      if (c.special){ _fx = c.special.map(function(r){ return [r[0], r[1]]; }); }
      else { var _t = /\\d/.test(c.term[1]) ? c.term[1] : c.term[0] + ', идёт';
        if (_ar) _fx.push(['Площадь', _ar + '\u00a0м²']); _fx.push(['Срок ремонта', _t]); _fx.push(['Год сдачи', c.year || '20__']); }
      $('pfFacts').innerHTML = ''; $('pfFacts').hidden = true;
      $('pfChips').innerHTML = _fx.map(function(r){ return '<span class="pf-st">' + r[0] + ' <b>' + r[1] + '</b></span>'; }).join('') + c.chips.filter(function(x){ return !(_ar && x.replace(/\\s/g,'') === (_ar + 'м²')); }).map(function(x){ return '<span>' + x + '</span>'; }).join('');"""
s = s.replace(old, new)
open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok')
