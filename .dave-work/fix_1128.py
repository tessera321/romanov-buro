"""28.11: скрыть команду, убрать неподтверждённые сроки/годы, кейс Чехова — инженерный кейс с объяснением, почему без фото."""
import re


def rx(s, pat, rep, count=1, flags=0):
    s2, k = re.subn(pat, rep, s, count=count, flags=flags)
    assert k >= 1, pat
    return s2


def rw(f, fn):
    s = open(f, encoding='utf-8', newline='').read()
    s2 = fn(s)
    assert '<SECRET>' not in s2
    if s2 != s:
        open(f, 'w', encoding='utf-8', newline='').write(s2)
        print('changed', f)


# 1. Команда: карточки сотрудников скрыты (блок нужен — вернуть, когда будут имена и фото)
def team(s):
    if '<div class="crew">' not in s:
        return s
    return rx(s, r'<div class="crew">', '<!-- Команда скрыта 28.11.2026 до имён и фото сотрудников: вернуть, убрав hidden -->\n    <div class="crew" hidden>')


for f in ('index-inter.html', 'doma-inter.html', 'commerce-inter.html'):
    rw(f, team)

# 2. Кейсы: в плашках показываем только площадь — сроки и годы сдачи не подтверждены
OLD = r"_fx\.push\(\['Срок ремонта', _t\]\); _fx\.push\(\['Год сдачи', c\.year \|\| '20__'\]\); \}"
for f in ('index-inter.html', 'doma-inter.html', 'commerce-inter.html'):
    rw(f, lambda s: re.sub(OLD, "/* срок и год сдачи скрыты 28.11: не подтверждены */ }", s))


def doma(s):
    s = s.replace(",['Год сдачи','20__']", '')
    return s


def com(s):
    s = s.replace(",['Срок','___']", '')
    return s


rw('doma-inter.html', doma)
rw('commerce-inter.html', com)
for f in ('case-dom-spa.html', 'case-dom-terrasa.html', 'case-dom-edem.html', 'case-dom-chekhov.html'):
    rw(f, doma)
for f in ('case-polar.html', 'case-falmec.html', 'case-marcelo.html'):
    rw(f, com)


# 3. Дом в Чехове — инженерный кейс
def chekhov(s):
    s = s.replace('<span class="cs-tag">Дом · инженерия</span>', '<span class="cs-tag">Инженерный кейс · сдан в 2022</span>')
    if 'cs-why-nophoto' not in s:
        note = ('<p class="cs-intro reveal cs-why-nophoto"><b>Почему здесь чертежи, а не фото.</b> '
                'Дом сдан в 2022 году и стал жилым, а интерьеры владельцев мы не публикуем без их согласия. '
                'Да и главное в этом объекте не видно глазами — оно под полом и в котельной. '
                'Поэтому показываем то, по чему работали: разрез, планы этажей, экспликацию и результаты проверок до отделки.</p>')
        s = rx(s, r'(<p class="cs-intro reveal">Разрез, планы этажей и экспликация — по ним считали инженерию\. Нажмите, чтобы увеличить\.</p>)',
               note + r'\1')
    return s


rw('case-dom-chekhov.html', chekhov)


def cases(s):
    return s.replace('<small>270 м² · Чехов</small><span class="ca-chips"><i>Инженерия</i>',
                     '<small>270 м² · Чехов · сдан в 2022</small><span class="ca-chips"><i>Инженерный кейс</i>')


rw('cases.html', cases)
print('ok')
