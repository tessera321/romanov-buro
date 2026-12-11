<?php
// Приём заявок с сайта: пишет в журнал на сервере и отправляет в Telegram.
// Токен бота и chat_id лежат вне сайта: ~/romanovbyuro.ru/private/config.php
// (return ['tg_token' => '...', 'tg_chat_ids' => ['...']];)

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }

// Timeweb: PHP сайта видит только public_html, поэтому private лежит внутри сайта (закрыт .htaccess). Beget: уровнем выше
$private = is_dir(dirname(__DIR__) . '/private') ? dirname(__DIR__) . '/private' : dirname(__DIR__, 2) . '/private';
$config  = is_file("$private/config.php") ? require "$private/config.php" : [];

$raw = file_get_contents('php://input', false, null, 0, 20000);
$d = json_decode($raw, true);
if (!is_array($d)) { http_response_code(400); echo '{"ok":false}'; exit; }

// Защита от ботов. Подозрительная заявка не уходит в Telegram и почту, а пишется в private/spam.log —
// чтобы при сомнениях её можно было найти. Боту отвечаем «ok», чтобы он не понял, что отсеян.
//  — скрытое поле website заполнено (человек его не видит);
//  — форма отправлена быстрее 3 секунд после загрузки страницы (поле t, мс; шлёт lead.js с версии 6);
//  — телефон из одной повторяющейся цифры.
// Заявки без поля v (старый lead.js из кэша браузера) принимаются как раньше.
$spam = '';
if (!empty($d['website'])) $spam = 'ловушка';
elseif (isset($d['v']) && isset($d['t']) && is_numeric($d['t']) && (int)$d['t'] < 3000) $spam = 'быстро ' . (int)$d['t'] . ' мс';
else {
    $pd = preg_replace('/\D/', '', (string)($d['phone'] ?? ''));
    if (strlen($pd) === 11 && in_array($pd[0], ['7', '8'], true)) $pd = substr($pd, 1);
    if (strlen($pd) >= 10 && preg_match('/^(\d)\1+$/', $pd)) $spam = 'телефон';
    // Номера, которые уже приходили фальшивыми (бот в настоящем браузере с серверов хостинга, 06.12, 08.12 и 11.12.2026)
    elseif (in_array($pd, ['9202737031', '9202734377'], true)) $spam = 'номер в чёрном списке';
}

// Яндекс SmartCaptcha (с 08.12.2026, lead.js версии 7). Ключ сервера — captcha_server_key в private/config.php.
//  — токен есть и Яндекс подтвердил → заявка обычная;
//  — токен есть, но Яндекс его отверг → в журнал спама;
//  — токена нет, а lead.js сообщил о сбое капчи (cap_err) → заявка уходит с пометкой ⚠️;
//  — токена нет и сбоя нет (запрос мимо сайта, старая страница из кэша) → в журнал спама;
//  — Яндекс не ответил → заявка уходит с пометкой ⚠️ (сбой Яндекса не должен терять людей).
$capNote = '';
$capKey = (string)($config['captcha_server_key'] ?? '');
if ($spam === '' && $capKey !== '') {
    $tok = is_string($d['captcha'] ?? null) ? trim($d['captcha']) : '';
    $capErr = is_string($d['cap_err'] ?? null) ? mb_substr(preg_replace('/[^a-z-]/', '', $d['cap_err']), 0, 20) : '';
    if ($tok === '') {
        if ($capErr === 'closed') $capNote = 'посетитель дважды закрыл проверку «я не робот», не пройдя её — похоже на бота, проверить номер';
        elseif ($capErr !== '') $capNote = 'капча не сработала у посетителя (' . $capErr . ') — проверить вручную';
        else $spam = 'нет капчи';
    } else {
        $ipC = trim(explode(',', $_SERVER['HTTP_X_FORWARDED_FOR'] ?? $_SERVER['REMOTE_ADDR'] ?? '')[0]);
        $ch = curl_init('https://smartcaptcha.yandexcloud.net/validate');
        curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 5,
            CURLOPT_POSTFIELDS => http_build_query(['secret' => $capKey, 'token' => mb_substr($tok, 0, 2000), 'ip' => $ipC])]);
        $resp = curl_exec($ch);
        $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        $j = $code === 200 ? json_decode((string)$resp, true) : null;
        if (is_array($j) && ($j['status'] ?? '') === 'ok') { /* человек */ }
        elseif (is_array($j)) $spam = 'капча не пройдена';
        else $capNote = 'капчу не удалось проверить (Яндекс не ответил) — проверить вручную';
    }
}

// Заявка с адреса хостинга/дата-центра: обычный человек сидит с домашнего или мобильного интернета.
// Не отсеиваем (так бывает у VPN), а помечаем ⚠️ — номер стоит проверить до звонка.
if ($spam === '') {
    $ipH = trim(explode(',', $_SERVER['HTTP_X_FORWARDED_FOR'] ?? $_SERVER['REMOTE_ADDR'] ?? '')[0]);
    $host = filter_var($ipH, FILTER_VALIDATE_IP) ? (string)@gethostbyaddr($ipH) : '';
    if ($host !== '' && $host !== $ipH && preg_match('/hosted-by|vds|vps|dedic|server|cloud|hosting|colo|datacent|aeza|timeweb|selectel|firstbyte|beget|hetzner|ovh|contabo|digitalocean|amazonaws|googleusercontent|linode|vultr/i', $host)) {
        $capNote .= ($capNote !== '' ? '; ' : '') . 'отправлено с сервера хостинга (' . mb_substr($host, 0, 60) . '), а не с домашнего или мобильного интернета — похоже на бота, проверить номер';
    }
    // Тот же номер уже оставлял заявку — пишем когда
    $pdR = preg_replace('/\D/', '', (string)($d['phone'] ?? ''));
    if (strlen($pdR) === 11) $pdR = substr($pdR, 1);
    if (strlen($pdR) === 10 && is_file("$private/leads.csv") && ($fhR = fopen("$private/leads.csv", 'r'))) {
        $seen = '';
        while (($rr = fgetcsv($fhR)) !== false) {
            $x = preg_replace('/\D/', '', (string)($rr[1] ?? ''));
            if (strlen($x) === 11) $x = substr($x, 1);
            if ($x === $pdR) $seen = substr((string)$rr[0], 8, 2) . '.' . substr((string)$rr[0], 5, 2);
        }
        fclose($fhR);
        if ($seen !== '') $capNote .= ($capNote !== '' ? '; ' : '') . "этот номер уже оставлял заявку $seen";
    }
}

if ($spam !== '') {
    $priv = is_dir(dirname(__DIR__) . '/private') ? dirname(__DIR__) . '/private' : dirname(__DIR__, 2) . '/private';
    $ipS = explode(',', $_SERVER['HTTP_X_FORWARDED_FOR'] ?? $_SERVER['REMOTE_ADDR'] ?? '')[0];
    @file_put_contents("$priv/spam.log", date('c') . " [$spam] ip=" . substr($ipS, 0, 64) . ' ua=' . mb_substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 200) . ' ' . mb_substr($raw, 0, 1500) . "\n", FILE_APPEND | LOCK_EX);
    echo '{"ok":true}'; exit;
}

$clean = function ($v, $max = 300) {
    $v = is_scalar($v) ? (string)$v : '';
    $v = trim(preg_replace('/\s+/u', ' ', strip_tags($v)));
    return mb_substr($v, 0, $max);
};
$phone = $clean($d['phone'] ?? '', 40);
if (strlen(preg_replace('/\D/', '', $phone)) < 10) { http_response_code(422); echo '{"ok":false,"error":"phone"}'; exit; }

if (!is_dir($private)) @mkdir($private, 0700, true);

// Ограничение частоты: не больше 5 заявок в 10 минут с одного IP; повтор той же заявки за минуту не дублируется
$ip = $_SERVER['HTTP_X_FORWARDED_FOR'] ?? $_SERVER['REMOTE_ADDR'] ?? '';
$ip = $clean(explode(',', $ip)[0], 64);
$rlFile = "$private/ratelimit.json";
$rl = is_file($rlFile) ? (json_decode(file_get_contents($rlFile), true) ?: []) : [];
$now = time();
foreach ($rl as $k => $t) { $rl[$k] = array_values(array_filter((array)$t, fn($x) => is_int($x) ? $x > $now - 600 : false)); if (!$rl[$k]) unset($rl[$k]); }
$sig = md5($phone . '|' . ($d['form'] ?? '') . '|' . ($d['url'] ?? ''));
if (isset($rl["sig:$sig"])) { echo '{"ok":true,"dup":true}'; exit; }
if (count($rl["ip:$ip"] ?? []) >= 5) { http_response_code(429); echo '{"ok":false,"error":"rate"}'; exit; }
$rl["ip:$ip"][] = $now; $rl["sig:$sig"] = [$now - 540]; // запись сигнатуры живёт 60 секунд
file_put_contents($rlFile, json_encode($rl), LOCK_EX);

// Сообщение: сверху то, по чему звонить (телефон и способ связи), затем ответы человека; служебное — внизу мелко.
$h = fn($v) => htmlspecialchars((string)$v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$digits = preg_replace('/\D/', '', $phone);
if (strlen($digits) === 11 && in_array($digits[0], ['7', '8'], true)) $digits = substr($digits, 1);
$phoneNice = strlen($digits) === 10
    ? sprintf('+7 (%s) %s-%s-%s', substr($digits, 0, 3), substr($digits, 3, 3), substr($digits, 6, 2), substr($digits, 8, 2))
    : $phone;
$channel = $clean($d['channel'] ?? '', 30);
$fields = [];
foreach ((array)($d['fields'] ?? []) as $k => $v) { $fields[$clean($k, 80)] = $clean($v, 500); }
$estimate = $fields['Предварительный расчёт'] ?? '';
unset($fields['Предварительный расчёт']);
$qa = [];
foreach (array_slice((array)($d['answers'] ?? []), 0, 15) as $a) {
    $a = $clean($a, 300);
    $p = mb_strpos($a, ' — ');
    $qa[] = $p === false ? ['', $a] : [mb_substr($a, 0, $p), mb_substr($a, $p + 3)];
}
$pagePath = parse_url($clean($d['url'] ?? '', 300), PHP_URL_PATH) ?: '/';
$utm = array_filter(array_map(fn($v) => $clean($v, 120), (array)($d['utm'] ?? [])));
$meta = [];
if (!empty($d['block'])) $meta[] = 'Форма: ' . $clean($d['block'], 160);
$meta[] = 'Страница: ' . $pagePath;
if ($utm) $meta[] = 'Метки: ' . implode(' · ', array_map(fn($k, $v) => "$k=$v", array_keys($utm), $utm));
if (!empty($d['referrer'])) $meta[] = 'Откуда пришёл: ' . $clean($d['referrer'], 200);
$isTest = stripos(json_encode($utm), 'test') !== false;

// Прикреплённые файлы: только те, что реально лежат в private/uploads (их номера выдал upload.php)
$files = [];
foreach (array_slice((array)($d['files'] ?? []), 0, 5) as $fid) {
    $fid = is_scalar($fid) ? (string)$fid : '';
    if (!preg_match('/^\d{8}-\d{6}-[a-f0-9]{12}$/', $fid)) continue;
    $bin = "$private/uploads/$fid.bin"; $meta_f = "$private/uploads/$fid.json";
    if (!is_file($bin) || !is_file($meta_f)) continue;
    $info = json_decode(file_get_contents($meta_f), true) ?: [];
    $files[] = ['path' => $bin, 'name' => (string)($info['name'] ?? 'file'), 'size' => (int)($info['size'] ?? filesize($bin))];
}
$fileLine = fn($f) => $f['name'] . ' (' . max(1, round($f['size'] / 1048576, 1)) . ' МБ)';

// Telegram (HTML-разметка)
$t = [];
$t[] = ($isTest ? '🧪 <b>ТЕСТОВАЯ ЗАЯВКА</b>' : '🔔 <b>Новая заявка с сайта</b>');
if ($capNote !== '') $t[] = '⚠️ ' . $h($capNote);
$t[] = '';
$t[] = '📞 <b>' . $h($phoneNice) . '</b>';
if ($channel !== '') $t[] = '💬 Связаться: <b>' . $h($channel) . '</b>';
if ($qa) {
    $t[] = '';
    $t[] = '📝 <b>Ответы</b>';
    foreach ($qa as $i => [$q, $ans]) {
        $t[] = '';
        if ($q !== '') $t[] = ($i + 1) . '. ' . $h($q);
        $t[] = '     → <b>' . $h($ans) . '</b>';
    }
}
if ($estimate !== '') { $t[] = ''; $t[] = '💰 Ориентир на сайте: <b>' . $h($estimate) . '</b>'; }
if ($files) { $t[] = ''; foreach ($files as $f) $t[] = '📎 Файл: <b>' . $h($fileLine($f)) . '</b> — следующим сообщением'; }
if ($fields) {
    $t[] = '';
    foreach ($fields as $k => $v) $t[] = '▫️ ' . $h($k) . ': <b>' . $h($v) . '</b>';
}
$t[] = '';
$t[] = '───────────';
$t[] = '<i>' . implode("\n", array_map($h, $meta)) . '</i>';
$tgText = implode("\n", $t);

// Почта и MAX — тот же порядок, обычным текстом
$lines = [];
$lines[] = $isTest ? 'ТЕСТОВАЯ ЗАЯВКА' : 'Новая заявка с сайта romanovbyuro.ru';
if ($capNote !== '') $lines[] = 'ВНИМАНИЕ: ' . $capNote;
$lines[] = '';
$lines[] = 'Телефон: ' . $phoneNice;
if ($channel !== '') $lines[] = 'Связаться: ' . $channel;
if ($qa) {
    $lines[] = '';
    $lines[] = 'ОТВЕТЫ';
    foreach ($qa as $i => [$q, $ans]) $lines[] = ($i + 1) . '. ' . ($q !== '' ? $q . ' — ' : '') . $ans;
}
if ($estimate !== '') { $lines[] = ''; $lines[] = 'Ориентир на сайте: ' . $estimate; }
foreach ($fields as $k => $v) $lines[] = $k . ': ' . $v;
foreach ($files as $f) $lines[] = 'Прикреплён файл: ' . $fileLine($f) . ' — отправлен в Telegram-группу, копия на сервере в private/uploads (хранится 90 дней)';
$lines[] = '';
$lines[] = '———';
foreach ($meta as $m) $lines[] = $m;
$text = implode("\n", $lines);

// Журнал — заявка не потеряется, даже если Telegram недоступен
// Последние колонки — откуда пришла заявка (адрес, браузер, язык, переход): видны только в журнале на сервере
$row = [date('c'), $phone, $clean($d['channel'] ?? '', 30), $clean($d['url'] ?? '', 300), json_encode($d, JSON_UNESCAPED_UNICODE),
    $ip, $clean($_SERVER['HTTP_USER_AGENT'] ?? '', 300), $clean($_SERVER['HTTP_ACCEPT_LANGUAGE'] ?? '', 60), $clean($_SERVER['HTTP_REFERER'] ?? '', 300)];
$fh = fopen("$private/leads.csv", 'a');
if ($fh) { flock($fh, LOCK_EX); fputcsv($fh, $row); flock($fh, LOCK_UN); fclose($fh); }

$delivered = [];

// 1. Почта (внутри России, работает всегда)
foreach ((array)($config['emails'] ?? ['romanovbyuro@yandex.ru']) as $to) {
    $subj = '=?UTF-8?B?' . base64_encode(($isTest ? '[ТЕСТ] ' : '') . 'Заявка с сайта: ' . $phoneNice . ($channel !== '' ? ' · ' . $channel : '')) . '?=';
    $hdr = "From: =?UTF-8?B?" . base64_encode('Сайт Романовъ') . "?= <noreply@romanovbyuro.ru>\r\n"
         . "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
    if (@mail($to, $subj, $text, $hdr, '-fnoreply@romanovbyuro.ru')) $delivered[] = 'email';
}

// 2. Telegram — через мост на Cloudflare (api.telegram.org с российского хостинга недоступен)
$tgToken = rb_tg_token($config['tg_token'] ?? '');
if ($tgToken && !empty($config['tg_relay_url'])) {
    foreach ((array)($config['tg_chat_ids'] ?? []) as $chat) {
        $r = rb_post(rtrim($config['tg_relay_url'], '/') . "/bot$tgToken/sendMessage",
            ['chat_id' => $chat, 'text' => $tgText, 'parse_mode' => 'HTML', 'disable_web_page_preview' => 'true'],
            ['X-Relay-Secret: ' . ($config['tg_relay_secret'] ?? '')]);
        if ($r === 400) { // разметка не принята — шлём простым текстом, чтобы заявка не потерялась
            $r = rb_post(rtrim($config['tg_relay_url'], '/') . "/bot$tgToken/sendMessage",
                ['chat_id' => $chat, 'text' => $text, 'disable_web_page_preview' => 'true'],
                ['X-Relay-Secret: ' . ($config['tg_relay_secret'] ?? '')]);
        }
        if ($r === 200) $delivered[] = 'telegram';
        foreach ($files as $f) {
            $r = rb_post(rtrim($config['tg_relay_url'], '/') . "/bot$tgToken/sendDocument",
                ['chat_id' => $chat, 'caption' => 'Файл к заявке ' . $phoneNice, 'document' => new CURLFile($f['path'], 'application/octet-stream', $f['name'])],
                ['X-Relay-Secret: ' . ($config['tg_relay_secret'] ?? '')], 120);
            if ($r === 200) $delivered[] = 'telegram-file';
        }
    }
}

// 3. MAX — напрямую, российский сервис
if (!empty($config['max_token'])) {
    foreach ((array)($config['max_user_ids'] ?? []) as $uid) {
        $r = rb_post('https://platform-api.max.ru/messages?user_id=' . urlencode($uid),
            json_encode(['text' => $text], JSON_UNESCAPED_UNICODE),
            ['Authorization: ' . $config['max_token'], 'Content-Type: application/json']);
        if ($r === 200) $delivered[] = 'max';
    }
}

// Log channel acknowledgements without phone numbers, message text or credentials.
@file_put_contents("$private/delivery.log", date('c') . ' ' . $sig . ' ' . json_encode($delivered) . "\n", FILE_APPEND | LOCK_EX);
if (!$delivered) @file_put_contents("$private/delivery-errors.log", date('c') . " ни один канал не доставил: $phone\n", FILE_APPEND);

echo json_encode(['ok' => true]);

// Токен BotFather из сохранённой строки (если вставили сообщение целиком — берём сам токен)
function rb_tg_token($s) {
    return preg_match('/\b(\d{6,12}:[A-Za-z0-9_-]{30,40})\b/', (string)$s, $m) ? $m[1] : '';
}

function rb_post($url, $body, $headers = [], $timeout = 8) {
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => $timeout,
        CURLOPT_POSTFIELDS => $body, CURLOPT_HTTPHEADER => $headers,
    ]);
    curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return $code;
}
