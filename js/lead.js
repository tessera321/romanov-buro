/* Отправка заявок со всех форм сайта на /api/lead.php.
   Слушает submit на уровне документа (фаза перехвата) — раньше обработчиков страниц,
   поэтому их интерфейс («Спасибо…») не меняется. Номер короче 10 цифр не отправляется:
   страница сама покажет ошибку. */
(function () {
  var ENDPOINT = '/api/lead.php';

  // UTM и источник запоминаем на первой странице визита
  try {
    var q = new URLSearchParams(location.search), utm = {};
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'yclid'].forEach(function (k) {
      if (q.get(k)) utm[k] = q.get(k);
    });
    if (Object.keys(utm).length) sessionStorage.setItem('rb_utm', JSON.stringify(utm));
    if (!sessionStorage.getItem('rb_ref')) sessionStorage.setItem('rb_ref', document.referrer || '');
  } catch (e) {}

  // ClientID Метрики — в заявку, чтобы потом вернуть договоры в Метрику офлайн-конверсиями
  try { if (window.ym && window.RB_METRIKA_ID) ym(window.RB_METRIKA_ID, 'getClientID', function (id) { try { sessionStorage.setItem('rb_ym_cid', id); } catch (e) {} }); } catch (e) {}

  // Защита от ботов.
  // 1) Ловушка: в каждую форму добавляется поле website, которого человек не видит
  //    (вынесено за экран, без фокуса Tab, без автозаполнения). Бот заполняет все поля подряд.
  // 2) Время: человек не заполнит форму быстрее 3 секунд после загрузки страницы.
  // 3) Цель Метрики «lead» отправляется только после того, как сервер принял заявку, —
  //    чтобы автостратегия Директа не училась на ботах.
  var T0 = Date.now(), firstInput = 0;
  document.addEventListener('input', function () { if (!firstInput) firstInput = Date.now(); }, true);
  function addTrap(form) {
    if (form.querySelector('[name="website"]')) return;
    var w = document.createElement('div');
    w.setAttribute('aria-hidden', 'true');
    w.style.cssText = 'position:absolute!important;left:-9999px!important;top:auto!important;width:1px!important;height:1px!important;overflow:hidden!important;';
    w.innerHTML = '<label>Ваш сайт<input type="text" name="website" tabindex="-1" autocomplete="off" value=""></label>';
    form.appendChild(w);
  }
  function trapAll() { document.querySelectorAll('form').forEach(addTrap); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', trapAll); else trapAll();
  try { new MutationObserver(trapAll).observe(document.documentElement, { childList: true, subtree: true }); } catch (e) {}

  // 4) Невидимая Яндекс SmartCaptcha: обычный посетитель её не видит, подозрительному Яндекс
  //    показывает задание. Скрипт капчи грузится при первом касании формы, токен уходит в заявку,
  //    сервер сверяет его с Яндексом. Если капча не загрузилась или упала — заявка всё равно
  //    уходит, с пометкой cap_err: живого человека из-за сбоя Яндекса не теряем.
  var CAPTCHA_KEY = 'ysc1_UCo9K68cqcEGA3Z0YPELx2nCPSAwS6bwf8hgoGMzfebcf782';
  var capState = '', capWaiters = [];
  function loadCaptcha() {
    if (capState) return;
    capState = 'loading';
    window.rbCaptchaReady = function () { capState = 'ready'; capWaiters.splice(0).forEach(function (f) { f(); }); };
    var s = document.createElement('script');
    s.src = 'https://smartcaptcha.yandexcloud.net/captcha.js?render=onload&onload=rbCaptchaReady';
    s.async = true;
    s.onerror = function () { capState = 'failed'; capWaiters.splice(0).forEach(function (f) { f(); }); };
    document.head.appendChild(s);
  }
  ['focusin', 'input', 'pointerdown'].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (e.target && e.target.closest && e.target.closest('form')) loadCaptcha(); }, true);
  });
  // Пояснение над окном задания капчи: почему просим его пройти
  function capNote(show, again) {
    var n = document.getElementById('rb-cap-note');
    if (!show) { if (n) n.remove(); return; }
    if (!n) {
      n = document.createElement('div');
      n.id = 'rb-cap-note';
      n.setAttribute('role', 'status');
      var narrow = window.innerWidth < 640;
      n.style.cssText = 'position:fixed!important;z-index:2147483647!important;' + (narrow ? 'top:10px!important;' : 'top:14px!important;') + 'left:50%!important;transform:translateX(-50%)!important;'
        + 'width:min(440px,calc(100vw - 24px))!important;box-sizing:border-box!important;padding:14px 18px!important;border-radius:14px!important;'
        + 'background:#1c1a17!important;border:1px solid rgba(196,164,120,.45)!important;box-shadow:0 12px 40px rgba(0,0,0,.45)!important;'
        + 'color:#efe8dc!important;font:400 14px/1.45 "Wix Madefor Text","Wix Madefor Display",system-ui,sans-serif!important;text-align:left!important;pointer-events:none!important;'
        + 'right:auto!important;bottom:auto!important;margin:0!important;height:auto!important;overflow:visible!important;';
      // Яндекс выводит задание в верхнем слое страницы (поверх любого z-index) — кладём пояснение туда же, поверх
      try { n.setAttribute('popover', 'manual'); } catch (e) {}
      document.body.appendChild(n);
    }
    // поднимаем поверх ещё раз, когда шторка Яндекса доедет (на телефоне она выезжает с анимацией)
    var raise = function () { var m = document.getElementById('rb-cap-note'); try { if (m && m.showPopover) { if (m.matches(':popover-open')) m.hidePopover(); m.showPopover(); } } catch (e) {} };
    raise(); setTimeout(raise, 450); setTimeout(raise, 1300);
    var short = window.innerWidth < 640;
    n.style.setProperty('padding', short ? '10px 14px' : '14px 18px', 'important');
    n.style.setProperty('font-size', short ? '13px' : '14px', 'important');
    n.innerHTML = '<div style="font-weight:600;color:#d9b98a;margin:0 0 3px;font-size:' + (short ? '14px' : '15px') + '">'
      + (again ? 'Без проверки заявка не уйдёт' : 'Последний шаг — проверка, что вы не робот') + '</div>'
      + (short
        ? '<div>Так мы отсекаем фальшивые заявки ботов. Сдвиньте ползунок — вводить ничего не нужно.</div>'
        : '<div>Нам приходят фальшивые заявки от ботов, поэтому мы просим пройти короткую проверку. '
          + 'Выполните задание в окне — мышкой или пальцем, вводить ничего не нужно. Сразу после этого заявка уйдёт Владимиру.</div>');
  }

  function captchaToken(cb) {
    var finished = false;
    function done(token, err) { if (finished) return; finished = true; capNote(false); cb(token || '', err || ''); }
    loadCaptcha();
    var loadTimer = setTimeout(function () { if (capState !== 'ready') done('', 'load-timeout'); }, 8000);
    function run() {
      clearTimeout(loadTimer);
      if (finished) return;
      if (capState !== 'ready' || !window.smartCaptcha) return done('', 'load');
      try {
        var box = document.createElement('div');
        document.body.appendChild(box);
        var id = window.smartCaptcha.render(box, {
          sitekey: CAPTCHA_KEY, invisible: true, shieldPosition: 'bottom-left',
          callback: function (token) { done(token); }
        });
        window.smartCaptcha.subscribe(id, 'network-error', function () { done('', 'network'); });
        window.smartCaptcha.subscribe(id, 'javascript-error', function () { done('', 'js'); });
        // Задание показали — рядом пояснение, зачем оно. Закрыли, не пройдя, — открываем ещё раз
        // (случайно промахнулся); закрыли второй раз — заявка уходит с пометкой «closed», сервер ставит ⚠️.
        var shown = 0;
        window.smartCaptcha.subscribe(id, 'challenge-visible', function () { shown++; capNote(true, shown > 1); });
        window.smartCaptcha.subscribe(id, 'success', function () { capNote(false); });
        window.smartCaptcha.subscribe(id, 'challenge-hidden', function () {
          setTimeout(function () {
            if (finished) { capNote(false); return; }
            if (shown < 2) { try { window.smartCaptcha.reset(id); window.smartCaptcha.execute(id); return; } catch (e) {} }
            capNote(false); done('', 'closed');
          }, 1200);
        });
        window.smartCaptcha.execute(id);
        setTimeout(function () { done('', 'timeout'); }, 120000);
      } catch (err) { done('', 'js'); }
    }
    if (capState === 'ready' || capState === 'failed') run(); else capWaiters.push(run);
  }

  function txt(el) { return (el && el.textContent || '').replace(/\s+/g, ' ').trim(); }

  function labelOf(input, form) {
    if (input.id) {
      var l = form.querySelector('label[for="' + input.id + '"]') || document.querySelector('label[for="' + input.id + '"]');
      if (l) return txt(l);
    }
    var g = input.closest('label, .form-group');
    if (g) { var gl = g.querySelector('label'); if (gl && gl !== input) return txt(gl); }
    return input.getAttribute('placeholder') || input.name || input.type;
  }

  function collect(form) {
    var fields = {}, phone = '';
    form.querySelectorAll('input, textarea, select').forEach(function (el) {
      if (el.type === 'hidden' || el.type === 'submit' || el.type === 'button' || el.type === 'file' || el.name === 'website') return;
      if ((el.type === 'checkbox' || el.type === 'radio') && !el.checked) return;
      var v = el.tagName === 'SELECT' ? txt(el.options[el.selectedIndex]) : (el.value || '').trim();
      if (!v) return;
      if (el.type === 'tel' && !phone) { phone = v; return; }
      fields[labelOf(el, form)] = v;
    });

    var pill = form.querySelector('.pill[aria-pressed="true"], .pill[aria-checked="true"]');
    var channel = pill ? txt(pill) : '';
    if (!channel) { // в части форм способ связи — выпадающий список
      [].some.call(form.querySelectorAll('select'), function (s) {
        var o = s.options[s.selectedIndex];
        if (o && !o.disabled && /^(Telegram|MAX|WhatsApp|Звонок)$/.test(txt(o))) { channel = txt(o); return true; }
      });
    }

    // Ответы квиза: выбранные варианты в блоке вокруг формы
    var scope = form.closest('section, .quiz-container') || form.parentElement || form;
    var answers = [];
    scope.querySelectorAll('.selected, [aria-pressed="true"], [aria-checked="true"]').forEach(function (el) {
      if (form.contains(el) && el.classList.contains('pill')) return; // канал связи уже учтён
      var t = txt(el); if (!t || t.length > 140) return;
      var host = el.closest('[data-key]');
      var qt = host && host.querySelector('.quiz-q-text');
      answers.push(qt ? txt(qt) + ' — ' + t : t);
    });
    var range = scope.querySelector('#qrRange');
    if (range && txt(range) && txt(range) !== '—') fields['Предварительный расчёт'] = txt(range);

    var heading = txt((form.closest('section') || document).querySelector('h2, h1'));
    var utm = {};
    try { utm = JSON.parse(sessionStorage.getItem('rb_utm') || '{}'); } catch (e) {}
    try { var cid = sessionStorage.getItem('rb_ym_cid'); if (cid) utm.ym_client_id = cid; } catch (e) {}

    return {
      phone: phone, channel: channel, fields: fields, answers: answers,
      form: form.className || form.id || 'form', block: heading,
      page: document.title, url: location.href,
      referrer: (function () { try { return sessionStorage.getItem('rb_ref') || ''; } catch (e) { return ''; } })(),
      utm: utm, website: (form.querySelector('[name="website"]') || {}).value || '',
      v: 7, t: Date.now() - T0, ti: firstInput ? Date.now() - firstInput : -1
    };
  }

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!(form instanceof HTMLFormElement) || form.dataset.leadSent) return;
    var data = collect(form);
    if (data.phone.replace(/\D/g, '').length < 10) return;
    form.dataset.leadSent = '1';
    // Похоже на бота: заполнена ловушка или форма отправлена быстрее 3 секунд.
    // Ничего не показываем и не отправляем цель — бот не поймёт, что его отсеяли.
    // Сервер всё равно получает заявку с пометкой и пишет её в отдельный журнал, а не в Telegram.
    var bot = !!data.website || data.t < 3000;
    var fileInput = form.querySelector('input[type="file"]');
    var file = fileInput && fileInput.files && fileInput.files[0];

    // После отправки — страница «Спасибо»: способ связи и тип объекта для её текста и ссылок
    var p = location.pathname, COM = /kommerch|shourum-falmec|marcelo-miracles|klub-na-polyarnoy/;
    var type = /domov|gostevoy-dom|dom-v-edeme|dom-v-chehove/.test(p) ? 'house' : COM.test(p) ? 'com' : 'apt';
    var ob = form.querySelector('[name="obj"]'); if (ob && /^(apt|house|com)$/.test(ob.value)) type = ob.value;
    var thanks = '/spasibo/?t=' + type + (data.channel ? '&ch=' + encodeURIComponent(data.channel) : '');
    var left = false;
    function go() { if (left) return; left = true; location.href = thanks; }

    // Метрика: цель «lead» — одна на заявку, только если заявка не похожа на бота и сервер её принял
    // (или ушла запасным путём sendBeacon). Тип объекта и способ связи — параметрами визита.
    var goalSent = false;
    function goal() {
      if (goalSent || bot) return; goalSent = true;
      try { if (window.ym && window.RB_METRIKA_ID) ym(window.RB_METRIKA_ID, 'reachGoal', 'lead', { obj: type, channel: data.channel || '' }); } catch (err) {}
    }

    function send() {
      var body = JSON.stringify(data);
      setTimeout(go, 3000); // если сеть зависла — заявку всё равно добьёт keepalive/sendBeacon
      try {
        fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: body, keepalive: true })
          .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json().catch(function () { return {}; }); })
          .then(function (j) { if (j && j.ok && !j.dup) goal(); })
          .catch(function () { if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, new Blob([body], { type: 'application/json' }))) goal(); })
          .then(function () { setTimeout(go, 600); });
      } catch (err) { setTimeout(go, 600); }
    }

    // Файл («Прикрепите проект или смету») сначала кладём на сервер, в заявку уходит его номер.
    // Не загрузился (размер, тип, сеть) — заявка всё равно уходит, с пометкой.
    // Бот по ловушке или времени — отправляем сразу, без капчи (сервер всё равно отложит её в журнал)
    if (!bot) {
      var sendOriginal = send;
      send = function () {
        captchaToken(function (token, err) {
          data.captcha = token;
          if (err) data.cap_err = err;
          sendOriginal();
        });
      };
    }

    if (file && window.fetch && window.FormData) {
      var fd = new FormData(); fd.append('file', file);
      var done = false;
      var fallback = setTimeout(function () { if (done) return; done = true; data.fields['Файл'] = file.name + ' — не успел загрузиться, попросить прислать в мессенджер'; send(); }, 90000);
      fetch('/api/upload.php', { method: 'POST', body: fd })
        .then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (j) {
          if (done) return; done = true; clearTimeout(fallback);
          if (j && j.ok && j.id) data.files = [j.id];
          else data.fields['Файл'] = file.name + ' — не загрузился (' + ((j && j.error) || 'ошибка') + '), попросить прислать в мессенджер';
          send();
        })
        .catch(function () { if (done) return; done = true; clearTimeout(fallback); data.fields['Файл'] = file.name + ' — не загрузился, попросить прислать в мессенджер'; send(); });
    } else {
      send();
    }
  }, true);
})();
