"""Отдельные страницы кейсов домов по шаблону кейсов «Коммерции» (23.11)."""
import json, re, sys, os
sys.path.insert(0, os.path.expandvars(r'%APPDATA%\DAVE\pypkgs'))
from PIL import Image

N = ' '
SHELL = open('case-polar.html', encoding='utf-8').read()
DOMA = open('doma-inter.html', encoding='utf-8').read()
BASE = 'https://romanovbyuro.ru'


def nb(t):
    """Неразрывные пробелы после коротких слов и между числом и единицей."""
    t = re.sub(r'(?<=\b[а-яёА-ЯЁ]{1})\s|(?<=\b[а-яёА-ЯЁ]{2})\s(?=\S)', N, t)
    t = re.sub(r'(\d)\s(?=(м²|м\b|мм|мес|точ|млн|₽|этаж|помещ|санузл|газов|ряд|кв))', r'\1' + N, t)
    return t


def esc(t): return t.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


H = {
 'b1': dict(
    file='case-dom-spa.html', url='/obekty/gostevoy-dom-so-spa/', img='b1', og='dom-spa',
    title='Гостевой дом со SPA 110 м², «Папушево-парк»', crumb='Гостевой дом со SPA',
    tag='Дом · гостевой дом со SPA', card_sub='110 м² · Папушево-парк', card_chips=['Хаммам и сауна', 'Блок для персонала'],
    h1='Гостевой дом со SPA, 110 м², «Папушево-парк»',
    lead='Одноэтажный гостевой дом в коттеджном посёлке: гостиная с камином, кухня-столовая, хаммам, сауна и отдельный блок для персонала. Инженерия и отделка — по рабочей документации студии FIVE Architects.',
    desc='Гостевой дом 110 м² с хаммамом, сауной и блоком для персонала: отопление и тёплые полы Rehau, вентиляция и кондиционирование, кровельные воронки с подогревом, отделка по проекту FIVE Architects.',
    facts=[('110,1 м²', 'по экспликации проекта'), ('14', 'помещений на одном этаже'), ('914 м', 'труб Rehau: отопление и тёплые полы'), ('6 мес', 'срок по договору')],
    task_h='Задача — <span class="tone">SPA и жильё персонала под одной крышей</span>',
    task=['Хаммам и сауна дают пар и влажность рядом с гостиной и кухней. Поэтому вентиляцию и кондиционирование смонтировали до потолков, а санузлы и SPA-зону закрыли гидроизоляцией до плитки.',
          'Дом разделён на две части. Гостевая — прихожая, гостиная, кухня-столовая и комната отдыха с хаммамом и сауной. Служебная — кухня-гостиная и две спальни персонала со своим санузлом.',
          'Кровля плоская, с внутренним водостоком. Воронки — с электроподогревом, чтобы сток не замерзал зимой, а ливневую канализацию проложили в шумоизоляции: её не слышно в комнатах.'],
    rooms_cap='Экспликация по проекту, м²',
    rooms=[('Прихожая', '3,6'), ('Санузел', '2,9'), ('Уличная кладовая', '3,5'), ('Кухня-столовая', '22,4'), ('Гостиная', '18,0'),
           ('Кухня-гостиная персонала', '9,6'), ('Спальня персонала', '5,9'), ('Спальня персонала', '5,9'), ('Санузел персонала', '3,1'),
           ('Комната отдыха', '15,8'), ('Санузел', '2,4'), ('Раздевалка', '3,5'), ('Хаммам', '6,3'), ('Сауна', '7,1')], total='110,1',
    viz_intro='Визуализации студии FIVE Architects. Каждый узел на стройке сверяем с проектом.',
    renders=[('living', 'Гостиная с камином', 'Гостиная: камин в мраморной облицовке, диван и телевизор на стене из камня'),
             ('living2', 'Камин и диван', 'Двусторонний камин в мраморной колонне и тёмный модульный диван'),
             ('living3', 'Гостиная вечером', 'Гостиная с вечерней подсветкой: кресло, диван и камин'),
             ('fire', 'Зона у камина', 'Камин, торшер и растения у стены из камня с подсветкой'),
             ('kitchen', 'Кухня и гостиная', 'Вид из гостиной на тёмную кухню с островом и обеденным столом'),
             ('dining', 'Кухня-столовая', 'Кухня-столовая: тёмные фасады до потолка, обеденный стол и подвесной светильник'),
             ('rest', 'Комната отдыха', 'Комната отдыха: круглый стол с креслами и подвесные светильники'),
             ('rest2', 'Комната отдыха у входа в SPA', 'Круглый стол, мраморная стена и светильники-кольца'),
             ('wc', 'Душевая', 'Душевая в мраморе с тропическим душем и полотенцесушителем'),
             ('sauna', 'Сауна', 'Сауна: полки из дерева с подсветкой и печь с камнями'),
             ('hammam', 'Хаммам', 'Хаммам: тёмная плитка, каменная скамья и мягкий свет')],
    dwg_intro='Отделка, перегородки, кровля и санузлы — на отдельных листах с размерами. Нажмите, чтобы увеличить.',
    drawings=[('views', 'Перспективные виды'), ('plan', 'План с отделкой и мебелью'), ('walls', 'Кладочный план перегородок'),
              ('roof', 'План кровли с воронками'), ('wc', 'Развёртки санузла')],
    works_h='Что <span class="tone">сделали</span>',
    works=[('Отопление и тёплые полы', 'Трубы Rehau: 354 м разводки отопления и 560 м контуров тёплого пола.'),
           ('Вода и канализация', 'Коллекторы Oventrop, защита от протечек Neptun, 24 точки водоразбора.'),
           ('Вентиляция', 'Приточно-вытяжная система и кондиционирование, 129 м воздуховодов.'),
           ('Электрика', 'Электроснабжение и освещение по проекту, карнизы с электроприводом.'),
           ('Кровля и водосток', 'Воронки с электроподогревом, ливневая канализация в шумоизоляции.'),
           ('Отделка', 'Потолки Knauf с теневым профилем, теневые плинтусы, стены, полы, сантехника.')],
    todo='Нужно от Владимира: год сдачи, фото готового дома и этапов работ, согласие владельца и студии FIVE Architects на публикацию визуализаций.',
 ),
 'b7': dict(
    file='case-dom-terrasa.html', url='/obekty/gostevoy-dom-s-terrasoy/', img='b7', og='dom-terrasa',
    title='Гостевой дом с террасой 63,6 м², «Папушево-парк»', crumb='Гостевой дом с террасой',
    tag='Дом · гостевой дом', card_sub='63,6 м² · Папушево-парк', card_chips=['Камин и мангал', 'Laminam 3×1 м'],
    h1='Гостевой дом с террасой, 63,6 м², «Папушево-парк»',
    lead='Компактный дом с кухней-гостиной, камином и дровяным мангалом на террасе. Системы — как в большом доме: отопление с тёплыми полами, вентиляция, кондиционирование и отдельный блок для персонала.',
    desc='Гостевой дом 63,6 м² с террасой и камином: отопление и тёплые полы Rehau, вентиляция и кондиционирование, керамогранит Laminam 3000×1000 мм, отделка по проекту FIVE Architects.',
    facts=[('63,6 м²', 'по экспликации проекта'), ('24,6 м²', 'кухня-гостиная с камином'), ('7', 'помещений, из них 4 — для персонала'), ('6 мес', 'срок по договору')],
    task_h='Задача — <span class="tone">всё как в большом доме, на 64 м²</span>',
    task=['Гостевая часть — прихожая, кухня-гостиная с камином и санузел. Служебная — вторая кухня-гостиная, две спальни и санузел персонала.',
          'Сети заходят в дом через отверстия в фундаментной плите. Их положение согласовали с авторским надзором заранее, а не сверлили потом.',
          'Стены и камин облицованы крупноформатным керамогранитом Laminam 3000×1000 мм — раскладка плит задана в рабочих чертежах.'],
    rooms_cap='Экспликация по проекту, м²',
    rooms=[('Прихожая', '5,3'), ('Кухня-гостиная', '24,6'), ('Санузел', '4,0'), ('Санузел персонала', '4,4'),
           ('Кухня-гостиная персонала', '11,6'), ('Спальня персонала', '6,8'), ('Спальня персонала', '6,8')], total='63,6',
    viz_intro='Визуализации студии FIVE Architects. Каждый узел на стройке сверяем с проектом.',
    renders=[('terrace', 'Вид с террасы', 'Кухня-гостиная через панорамное остекление с террасы'),
             ('fire', 'Камин', 'Камин в мраморной облицовке, кресла и торшер'),
             ('dining', 'Кухня-гостиная', 'Обеденный стол на десять мест, светлая кухня и мраморная колонна'),
             ('dining2', 'Обеденный стол', 'Стол с мраморной столешницей под подвесным светильником'),
             ('kitchen', 'Кухня', 'Светлая кухня до потолка, подсветка столешницы и деревянный потолок'),
             ('lounge', 'Зона у камина', 'Кресла у камина и мраморная стена с подсветкой'),
             ('lounge2', 'Камин и кухня', 'Камин, кресло и кухня с встроенной техникой'),
             ('wc', 'Санузел', 'Каменная раковина и подсветка в нише санузла'),
             ('sink', 'Раковина из камня', 'Двойная раковина из цельного камня с латунными смесителями'),
             ('bedroom', 'Спальня', 'Спальня с окном, римской шторой и настенным светильником'),
             ('staff', 'Кухня персонала', 'Небольшая кухня с круглым столом и встроенной техникой')],
    dwg_intro='Маркировочный план, кровля, мебель, перегородки и санузел — на отдельных листах с размерами. Нажмите, чтобы увеличить.',
    drawings=[('plan', 'Маркировочный план 1 этажа'), ('roof', 'План кровли'), ('furn', 'План расстановки мебели'),
              ('walls', 'Кладочный план перегородок'), ('wc', 'Развёртки санузла')],
    works_h='Что <span class="tone">сделали</span>',
    works=[('Отопление и тёплые полы', 'Трубы Rehau, водяной тёплый пол, разводка до чистовых полов.'),
           ('Вода и канализация', 'Ввод сетей через фундаментную плиту, отверстия согласованы с авторским надзором.'),
           ('Вентиляция', 'Приточно-вытяжная система и кондиционирование.'),
           ('Электрика', 'Освещение и розетки по проекту, электрические полотенцесушители.'),
           ('Отделка', 'Потолки Knauf с теневым профилем, теневые плинтусы, керамогранит Laminam 3×1 м.'),
           ('Изделия', 'Мебель и камин индивидуального изготовления по чертежам дизайнера.')],
    todo='Нужно от Владимира: год сдачи, фото готового дома и этапов работ, согласие владельца и студии FIVE Architects на публикацию визуализаций.',
 ),
 'edem': dict(
    file='case-dom-edem.html', url='/obekty/dom-v-edeme/', img='edem', og='dom-edem',
    title='Дом 436 м² в «Эдеме», «Папушево-парк» — в работе', crumb='Дом в «Эдеме»',
    tag='Дом · в работе', card_sub='436 м² · Папушево-парк', card_chips=['В работе', 'Потолки до 4,2 м'],
    h1='Дом 436 м² в «Эдеме», «Папушево-парк»',
    lead='Двухэтажный дом с потолками 3,9–4,2 м на первом этаже, лестницей из массива дуба и террасой 93 м². Ведём отделку и инженерию по дизайн-проекту, сдача по графику — январь 2027.',
    desc='Отделка и инженерия дома 436 м²: потолки до 4,2 м, травертин, дубовый паркет, лестница из массива, 4 санузла, терраса 93 м². График работ до января 2027.',
    facts=[('436 м²', 'два этажа по экспликации проекта'), ('3,9–4,2 м', 'потолки первого этажа'), ('93 м²', 'терраса из террасной доски'), ('январь 2027', 'сдача по графику')],
    task_h='Задача — <span class="tone">высокие потолки без единой волны</span>',
    task=['На высоте 4 м видна любая неровность стен и потолков. Поэтому график начинается с перегородок и штукатурки, а чистовая отделка идёт только после инженерии и стяжек.',
          'Двери — в одной плоскости со стенами, по периметру — теневой профиль. Такие решения требуют идеально ровных стен: ошибку в несколько миллиметров здесь видно сразу.',
          'Смета — 48 разделов: перегородки, штукатурка, гидроизоляция, полы по тёплому полу, лестница, камин, четыре санузла, кухня и все инженерные системы.'],
    rooms_cap='Площадь по экспликации, м²',
    rooms=[('Первый этаж', '283,4'), ('Второй этаж', '152,2')], total='435,6',
    sched=[('15 июня — 26 июля', 'Перегородки из пазогребневых плит и штукатурка стен.'),
           ('27 июля — 6 сентября', 'Черновая электрика и сантехника, вентиляция и трассы кондиционирования.'),
           ('7–27 сентября', 'Черновая стяжка.'),
           ('28 сентября — 18 октября', 'Перегородки и потолки из ГКЛ.'),
           ('19 октября — 8 ноября', 'Керамогранит на стенах и полу — в доме и на улице.'),
           ('9–29 ноября', 'Базовая шпаклёвка, финишные полы, монтаж лестницы.'),
           ('30 ноября — 10 января', 'Теневые плинтусы, шпаклёвка и окраска стен и потолков.'),
           ('С 11 января 2027', 'Розетки, выключатели, светильники и чистовая сантехника.')],
    viz_intro='Визуализации из дизайн-проекта. Фото этапов добавим по ходу работ.',
    renders=[('facade', 'Фасад', 'Двухэтажный дом с панорамным остеклением и террасой вечером'),
             ('hall1', 'Холл второго этажа', 'Холл с дубовыми дверями в одной плоскости со стенами и жалюзи на окнах'),
             ('hall2', 'Холл: вид к лестнице', 'Холл второго этажа с картиной в торце и подсветкой в потолке'),
             ('stairs', 'Лестница с подсветкой', 'Лестница из массива дуба с подсветкой ступеней и стеклянным ограждением'),
             ('bath1', 'Санузел', 'Тумба из тёмного камня, зеркало с подсветкой и стена под мрамор'),
             ('bath2', 'Санузел при спальне', 'Душевая за стеклом, керамогранит под мрамор и подвесной унитаз'),
             ('wardrobe1', 'Гардероб', 'Гардеробная с открытыми полками и подсветкой'),
             ('wardrobe2', 'Гардероб со стеклянными дверями', 'Шкаф со стеклянными дверями в чёрной раме'),
             ('wardrobe3', 'Гардеробная', 'Гардеробная с полками для обуви и вешалами')],
    dwg_intro='Полы, тёплый пол, развёртки и мебель — на отдельных листах с размерами. Нажмите, чтобы увеличить.',
    drawings=[('plan1', 'План полов 1 этажа'), ('plan2', 'План полов 2 этажа'), ('warm', 'Схема тёплого пола 1 этажа'),
              ('hall', 'Развёртка холла 2 этажа'), ('kitchen', 'Эскиз кухни и острова')],
    works_h='Что <span class="tone">делаем</span>',
    works=[('Перегородки', 'ГКЛ и пазогребневые плиты, шумоизоляция Knauf.'),
           ('Стены и потолки', 'Штукатурка, гидроизоляция, теневой профиль по периметру.'),
           ('Полы', 'По тёплому полу: травертин, трёхслойный паркет из дуба, керамогранит 1200×2400 мм.'),
           ('Лестница', 'Массив дуба, стеклянное ограждение, подсветка ступеней.'),
           ('Инженерия', 'Отопление с котельной, водопровод и канализация, вентиляция, кондиционирование, электрика.'),
           ('Терраса', '93 м² террасной доски.')],
    todo='Нужно от Владимира: подтвердить площадь 436 м² и статус, роль на объекте, фото этапов, согласие владельца и застройщика на публикацию визуализаций.',
 ),
 'chekhov': dict(
    file='case-dom-chekhov.html', url='/obekty/dom-v-chehove/', img='chekhov', og='dom-chekhov',
    title='Инженерия дома 270 м² с подвалом, Чехов', crumb='Дом в Чехове',
    tag='Дом · инженерия', card_sub='270 м² · Чехов', card_chips=['Инженерия', '2 газовых котла'],
    h1='Инженерия дома 270 м² с подвалом, Чехов',
    lead='Двухэтажный дом с подвалом, гаражом и котельной. Смонтировали отопление на двух газовых котлах, тёплые полы, водоснабжение и канализацию — и проверили каждую точку до отделки.',
    desc='Инженерия дома 270 м² с подвалом: обвязка двух газовых котлов, водяные тёплые полы 111 м², 400 м труб Rehau, два санузла, опрессовка 36 точек и проверка 325 точек электрики.',
    facts=[('270,2 м²', 'подвал и два этажа'), ('2', 'газовых котла с обвязкой'), ('111 м²', 'водяных тёплых полов'), ('2022', 'работы приняты по акту')],
    task_h='Задача — <span class="tone">тёплый пол вместо радиаторов</span>',
    task=['На первом этаже тёплый пол — основное отопление веранды, кухни, прихожей и санузла. Пол уложен по плитам перекрытия пирогом 290 мм: гидроизоляция, керамзит, ЭППС 100 мм и водяной тёплый пол в армированной стяжке.',
          'Два газовых котла обвязали в котельной и после запуска сбалансировали контуры по помещениям.',
          'Водоснабжение — 400 м трасс Rehau с теплоизоляцией, коллекторы, фильтры и защита от протечек. До закрытия стен опрессовали 36 точек водоснабжения и проверили 325 точек электрики.'],
    rooms_cap='Площадь по экспликации, м²',
    rooms=[('Подвал', '25,9'), ('Первый этаж', '162,0'), ('Второй этаж', '82,3')], total='270,2',
    renders=[],
    dwg_intro='Разрез, планы этажей и экспликация — по ним считали инженерию. Нажмите, чтобы увеличить.',
    drawings=[('section', 'Разрез дома'), ('plan1', 'План 1 этажа'), ('plan2', 'План 2 этажа'), ('expl', 'Экспликация помещений')],
    works_h='Что <span class="tone">сделали</span>',
    works=[('Отопление', 'Обвязка и запуск двух газовых котлов, 9 радиаторов, балансировка контуров.'),
           ('Тёплые полы', 'Водяные, 111 м², в армированной стяжке по утеплителю.'),
           ('Водоснабжение', 'Rehau, 400 м трасс с теплоизоляцией, коллекторы, фильтры, защита от протечек.'),
           ('Горячая вода', 'Накопительный водонагреватель в котельной.'),
           ('Санузлы', 'Два санузла: душевые в строительном исполнении, инсталляции, тропический душ.'),
           ('Проверка', 'Опрессовка 36 точек водоснабжения, проверка 325 точек электрики.')],
    todo='Нужно от Владимира: роль на объекте (смета подрядчика «ДОМЕО»), фото дома и этапов работ, согласие владельца на публикацию.',
 ),
}
ORDER = ['b1', 'edem', 'b7', 'chekhov']


def fig(src, full, cap, alt, cls):
    return (f'<figure class="cs-fig {cls} reveal"><button type="button" class="cs-zoom" data-full="{full}" aria-label="Открыть: {esc(cap)}">'
            f'<img src="{src}" alt="{esc(alt)}" loading="lazy" decoding="async"></button><figcaption>{nb(cap)}</figcaption></figure>')


# --- шапка и подвал «Домов», ссылки на разделы ведут на /remont-domov/
def to_doma(x):
    x = x.replace('href="#top" data-scroll="top" aria-current="page"', 'href="/remont-domov/"')
    x = x.replace('href="#top" data-scroll="top"', 'href="/remont-domov/"')
    x = x.replace('<button class="top-bar-cta" data-scroll="quizStart">Рассчитать стоимость</button>', '<a class="top-bar-cta" href="/remont-domov/#quiz">Рассчитать стоимость</a>')
    x = x.replace('<button class="btn-primary" data-scroll="quizStart">Рассчитать стоимость</button>', '<a class="btn-primary" href="/remont-domov/#quiz">Рассчитать стоимость</a>')
    x = re.sub(r'href="#([a-z][a-z0-9-]*)" data-scroll="\1"', r'href="/remont-domov/#\1"', x)
    assert 'data-scroll' not in x, re.findall(r'.{60}data-scroll.{40}', x)
    return x


hi = DOMA.index('<header'); HEADER = to_doma(DOMA[hi:DOMA.index('</header>') + 9])
fi = DOMA.index('<footer'); FOOTER = to_doma(DOMA[fi:DOMA.index('</footer>') + 9])
FOOTER = re.sub(r'\n\s*<span class="todo"[^>]*>Почта, телефон.*?</span>', '', FOOTER, flags=re.S)
assert 'todo' not in FOOTER

FINAL = '''<section class="final8" id="final">
  <div class="container">
    <div class="final8-grid">
      <div class="photo ph-img final8-photo reveal" role="img" aria-label="Владимир Романов у построенного дома" style="background-position:80% 30%" data-bg="/img/hero-doma.webp">
        <span class="ph-label">Портрет Владимира Романова, тот же стиль, что на первом экране</span>
        <div class="portrait-badge"><div class="portrait-badge-name">Владимир Романов</div><div class="portrait-badge-role">Отвечаю за результат своим именем</div></div>
      </div>
      <div>
        <h2 class="reveal">Строите или купили дом? <span class="tone">Посчитаем ремонт по вашему проекту</span></h2>
        <p class="lead-p reveal">За 1 рабочий день назову предварительный ориентир, через 2–3 дня приеду на объект. Оставьте номер — свяжемся и подскажем, куда отправить проект.</p>
        <form class="lead-form-card reveal" novalidate>
          <div class="form-row2">
            <div class="form-group"><label for="fArea">Площадь дома, м²</label><input class="form-input" id="fArea" name="area" type="text" inputmode="numeric" placeholder="Например, 250"></div>
            <div class="form-group"><label for="fStage">Стадия дома</label><select class="form-input" id="fStage" name="stage"><option>Коробка без окон и кровли</option><option>Тёплый контур закрыт</option><option>Контур и часть инженерии готовы</option><option>Жилой дом: капремонт или переделка</option></select></div>
          </div>
          <div class="form-row2">
            <div class="form-group"><label for="fProj">Дизайн-проект</label><select class="form-input" id="fProj" name="project"><option>Есть готовый проект</option><option>Есть планировки и референсы</option><option>Нужен проект</option></select></div>
            <div class="form-group"><label for="fWhere">Где удобнее связаться</label><select class="form-input f-where" id="fWhere" name="where"><option>Telegram</option><option>MAX</option><option>Звонок</option></select></div>
          </div>
          <div class="form-group"><label for="fPhone">Телефон</label><input class="form-input" id="fPhone" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+7 (___) ___-__-__" required></div>
          <button class="btn-primary" type="submit" style="width:100%">Получить смету и выезд</button>
          <p class="form-consent">Нажимая кнопку, вы даёте <a href="/soglasie-na-obrabotku/">согласие на обработку персональных данных</a> и принимаете <a href="/politika-konfidencialnosti/">политику конфиденциальности</a>.</p>
        </form>
        <p class="final8-alt reveal">Хотите сначала ориентир? <button type="button" data-fq="">Рассчитать стоимость за 2 минуты</button></p>
      </div>
    </div>
  </div>
</section>'''

CSS = '''<style id="hc1123">/*hc1123*/
/* Кейсы домов: портретные визуализации по три в ряд */
@media (min-width:901px){.cs-gal .w4{grid-column:span 4}}
@media (max-width:900px){.cs-gal .w4{grid-column:span 1}}
.cs-res.cs-tall img{aspect-ratio:3/4}
.cs-sched .cs-works-list h3{color:var(--bronze)}
/*/hc1123*/</style>
'''

FQ_OLD_START = "var FMT={ready:'Есть дизайн-проект',none:'Нужна концепция и проект',turnkey:'Под ключ с мебелью'};"
FQ_NEW_HEAD = r"""var FMT={ready:'Есть дизайн-проект',plans:'Есть планировки',none:'Нужен проект'};
var Q=[{k:'format',t:'Есть ли дизайн-проект?',o:[['ready','Есть готовый дизайн-проект'],['plans','Есть планировки и референсы'],['none','Нужен проект с нуля']]},
{k:'area',t:'Какая площадь дома?',o:[['s','Меньше 150 м²'],['150','150–200 м²'],['201','201–300 м²'],['301','301–400 м²'],['400','Более 400 м²'],['0','Пока не знаю точно']]},
{k:'type',t:'На какой стадии дом сейчас?',o:[['box','Коробка без окон и кровли'],['warm','Тёплый контур закрыт'],['eng','Контур и часть инженерии готовы'],['redo','Жилой дом: капремонт или переделка']]},
{k:'when',t:'Когда хотите начать?',o:[['soon','В ближайший месяц'],['q','Через 2–3 месяца'],['plan','Позже, пока считаю бюджет']]}];
var RATE=90000,K={box:1,warm:1,eng:1,redo:1.1},A={},steps=[],i=0;"""


def patch_fq(s):
    a = s.index("var FMT={ready:", s.index("getElementById('fqDlg')")); b = s.index('var RATE=90000', a); b = s.index('\n', b)
    s = s[:a] + FQ_NEW_HEAD + s[b:]
    old = s[s.index(" var a=+A.area||0,k=K[A.type]||1"):]
    old = old[:old.index("'<form class=\"fq-form\"")]
    new = (" var a=+A.area||0,k=K[A.type]||1,tot=a?'от '+mln(a*RATE*k)+' млн ₽':'от '+Math.round(RATE*k/1000)+' 000 ₽/м²';\n"
           " var note=A.format==='none'?'Дизайн-проект считается отдельно.':A.format==='plans'?'По планировкам и референсам соберём техзадание.':'Смету и график по вашему проекту посчитаем после выезда.';\n"
           " body.innerHTML='<p class=\"fq-step\">Предварительный расчёт</p><h3 id=\"fqT\">Работы под ключ: '+tot+'</h3><p class=\"fq-sub\">Ориентир по ставке от 90 000 ₽/м² работ. Срок назову после выезда — он зависит от стадии дома. '+note+'</p>'+\n ")
    s = s.replace(old, new, 1)
    s, n = re.subn(r"Смету и[ \u00a0]график запуска пришлём за[ \u00a0]2[ \u00a0]рабочих дня'", "Свяжемся и согласуем выезд на объект'", s, count=1); assert n == 1
    return s


def build(key):
    h = H[key]; d = f"/img/doma/{h['img']}"; url = BASE + h['url']
    s = SHELL
    # head
    s = re.sub(r'<title>.*?</title>', '<title>' + nb(h['title']) + N + '— БюроРОМАНОВЪ</title>', s, count=1)
    for pat, val in [(r'(<meta name="description" content=")[^"]*', h['desc']), (r'(<meta property="og:description" content=")[^"]*', h['desc']),
                     (r'(<meta property="og:title" content=")[^"]*', h['title']), (r'(<meta property="og:url" content=")[^"]*', url),
                     (r'(<link rel="canonical" href=")[^"]*', url), (r'(<meta property="og:image" content=")[^"]*', BASE + f"/img/og/{h['og']}.jpg"),
                     (r'(<meta property="og:image:alt" content=")[^"]*', h['crumb'])]:
        s, n = re.subn(pat, lambda m: m.group(1) + esc(val), s, count=1); assert n == 1, pat
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Объекты", "item": BASE + "/obekty/"},
        {"@type": "ListItem", "position": 3, "name": "Дома", "item": BASE + "/obekty/#house"},
        {"@type": "ListItem", "position": 4, "name": h['crumb'], "item": url}]}
    s = re.sub(r'(<script type="application/ld\+json" id="ld-crumbs">).*?(</script>)', lambda m: m.group(1) + json.dumps(crumbs, ensure_ascii=False) + m.group(2), s, count=1, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)

    # main
    m = []
    m.append(f'''<section class="cs-hero">
  <img class="cs-hero-img" src="{d}/hero.webp" srcset="{d}/hero-640.webp 640w, {d}/hero-960.webp 960w, {d}/hero.webp 1920w" sizes="100vw" alt="{esc(h['crumb'])}" fetchpriority="high">
  <div class="cs-hero-shade"></div>
  <span class="cs-tag">{h['tag']}</span>
  <div class="cs-wrap cs-hero-txt">
    <nav class="cs-crumbs" aria-label="Навигация"><a href="/">Главная</a><span>/</span><a href="/obekty/">Объекты</a><span>/</span><a href="/obekty/#house">Дома</a><span>/</span><span aria-current="page">{h['crumb']}</span></nav>
    <h1>{nb(h['h1'])}</h1>
    <p class="cs-lead">{nb(h['lead'])}</p>
  </div>
</section>''')
    m.append('<section class="cs-facts" aria-label="Объект в цифрах"><div class="cs-wrap"><dl class="cs-facts-row">' +
             ''.join(f'<div><dt>{nb(a)}</dt><dd>{nb(b)}</dd></div>' for a, b in h['facts']) + '</dl></div></section>')
    rows = ''.join(f'<tr><td>{nb(a)}</td><td>{b}</td></tr>' for a, b in h['rooms'])
    m.append(f'''<section class="cs-sec cs-task"><div class="cs-wrap cs-grid">
  <div class="cs-col-a"><h2 class="section-heading reveal">{nb(h['task_h'])}</h2>''' + ''.join(f'<p class="cs-p reveal">{nb(p)}</p>' for p in h['task']) + f'''</div>
  <div class="cs-col-b reveal"><table class="cs-rooms cs-what"><caption>{h['rooms_cap']}</caption><tbody>{rows}</tbody><tfoot><tr><td>Итого</td><td>{h['total']}</td></tr></tfoot></table></div>
</div></section>''')
    if h.get('sched'):
        m.append('<section class="cs-sec cs-works cs-sched" id="schedule"><div class="cs-wrap cs-grid">\n  <div class="cs-col-a"><h2 class="section-heading reveal">График работ — <span class="tone">ключи в январе 2027</span></h2>'
                 '<p class="cs-p reveal">Этапы по графику из договора: сначала стены и инженерия, потом отделка.</p></div>\n  <ul class="cs-works-list">' +
                 ''.join(f'<li class="reveal"><h3>{nb(a)}</h3><p>{nb(b)}</p></li>' for a, b in h['sched']) + '</ul>\n</div></section>')
    if h['renders']:
        m.append(f'<section class="cs-sec cs-viz" id="project"><div class="cs-wrap"><h2 class="section-heading reveal">Дизайн-проект — <span class="tone">что строим</span></h2><p class="cs-intro reveal">{nb(h["viz_intro"])}</p><div class="cs-gal cs-res cs-tall">' +
                 ''.join(fig(f'{d}/r-{n}.webp', f'{d}/r-{n}.webp', c, a, 'w4') for n, c, a in h['renders']) + '</div></div></section>')
    m.append(f'<section class="cs-sec cs-project"><div class="cs-wrap"><h2 class="section-heading reveal">Рабочие чертежи — <span class="tone">по ним строим</span></h2><p class="cs-intro reveal">{nb(h["dwg_intro"])}</p><div class="cs-gal cs-dwg">' +
             ''.join(fig(f'{d}/d-{n}.webp', f'{d}/d-{n}.webp', c, 'Чертёж: ' + c.lower(), 'w6') for n, c in h['drawings']) + '</div></div></section>')
    m.append(f'''<section class="cs-sec cs-works"><div class="cs-wrap cs-grid">
  <div class="cs-col-a"><h2 class="section-heading reveal">{h['works_h']}</h2></div>
  <ul class="cs-works-list">''' + ''.join(f'<li class="reveal"><h3>{nb(a)}</h3><p>{nb(b)}</p></li>' for a, b in h['works']) + '''</ul>
</div></section>''')
    m.append(f'<span class="todo cs-wrap">{h["todo"]}</span>')
    m.append(FINAL)
    others = [k for k in ORDER if k != key]
    cards = ''.join(f'''<a class="cs-more-card" href="{H[k]['url']}"><div class="cs-more-img"><img src="/img/doma/{H[k]['img']}/hero-640.webp" alt="{esc(H[k]['crumb'])}" loading="lazy" decoding="async"></div><div class="cs-more-body"><small>{H[k]['tag']}</small><b>{nb(H[k]['crumb'])}, {H[k]['card_sub'].split(' · ')[0]}</b><span>Посмотреть детали ремонта →</span></div></a>''' for k in others)
    m.append(f'<section class="cs-more cs-wrap" aria-labelledby="csMoreH"><div class="cs-more-head"><h2 id="csMoreH">Другие дома</h2><a href="/obekty/#house">Все дома ({len(ORDER)}) →</a></div><div class="cs-more-grid">{cards}</div></section>')
    m.append('<nav class="cs-back cs-wrap" aria-label="Навигация по сайту"><a class="btn-primary" href="/remont-domov/">Вернуться на главную</a><a class="btn-outline" href="/obekty/">Все объекты</a></nav>')
    main = '<main id="top" class="cs">\n' + '\n'.join(m) + '\n</main>'

    b = s.index('<body>') + len('<body>'); e = s.index('<div class="mobile-bar">')
    old = s[b:e]
    lb = re.search(r'<dialog class="cs-lb".*?</dialog>', old, re.S).group(0)
    s = s[:b] + '\n' + HEADER + '\n' + main + '\n' + lb + '\n' + FOOTER + '\n\n' + s[e:]
    # мобильная панель: быстрый расчёт в окне (квиза на странице кейса нет)
    s = s.replace('<button class="btn-primary" data-scroll="quizStart">Получить смету</button>', '<button class="btn-primary" type="button" data-fq="">Получить смету</button>', 1)
    assert 'data-scroll="quizStart"' not in s[s.index('<div class="mobile-bar">'):s.index('<div class="mobile-bar">') + 400]
    s = patch_fq(s)
    for w in ['Полярн', 'клуб на', 'polar/']:
        body = s[s.index('<body>'):]
        body_vis = re.sub(r'<script.*?</script>', '', body, flags=re.S)
        assert w not in body_vis, (key, w)
    assert '<SECRET>' not in s
    open(h['file'], 'w', encoding='utf-8', newline='').write(s)

    # картинка для соцсетей 1200×630
    os.makedirs('img/og', exist_ok=True)
    im = Image.open(f'img/doma/{h["img"]}/hero.webp').convert('RGB'); W, Hh = im.size; r = 1200 / 630
    if W / Hh > r: nw = int(Hh * r); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, Hh))
    else: nh = int(W / r); im = im.crop((0, (Hh - nh) // 2, W, (Hh - nh) // 2 + nh))
    im.resize((1200, 630), Image.LANCZOS).save(f'img/og/{h["og"]}.jpg', quality=84)
    print('ok', h['file'], len(s))


for k in ORDER: build(k)
json.dump({k: {x: H[k][x] for x in ('url', 'img', 'crumb', 'card_sub', 'card_chips', 'tag', 'file')} for k in ORDER},
          open('.dave-work/doma_pages.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
