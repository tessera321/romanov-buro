// Собирает все <style> страницы в один блок, убирает неиспользуемые правила и сжимает.
// node purge.mjs <site-dir> [--write] [file ...]
import fs from 'node:fs';
import path from 'node:path';
import { PurgeCSS } from 'purgecss';
import { safeMin } from './min.mjs';

const dir = process.argv[2];
const write = process.argv.includes('--write');
let files = process.argv.slice(3).filter(a => !a.startsWith('--'));
if (!files.length) files = fs.readdirSync(dir).filter(f => f.endsWith('.html'));
const extraJs = fs.readdirSync(path.join(dir, 'js')).filter(f => f.endsWith('.js'))
  .map(f => fs.readFileSync(path.join(dir, 'js', f), 'utf8')).join('\n');

for (const f of files) {
  const p = path.join(dir, f);
  const html = fs.readFileSync(p, 'utf8');
  const scripts = [...html.matchAll(/<script\b[\s\S]*?<\/script>/gi)].map(m => [m.index, m.index + m[0].length]);
  const inScript = i => scripts.some(([a, b]) => i > a && i < b);
  const blocks = [...html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi)].filter(m => !inScript(m.index));
  const css = blocks.map(m => m[1]).join('\n');
  const [res] = await new PurgeCSS().purge({
    content: [{ raw: html.replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '') + '\n' + extraJs, extension: 'html' }],
    css: [{ raw: css }],
    safelist: { standard: [/ymaps/, /leaflet/], greedy: [/ymaps/, /leaflet/] },
    keyframes: true,
    fontFace: false,
    variables: false,
    dynamicAttributes: ['aria-current','aria-pressed','aria-selected','aria-expanded','aria-hidden','data-theme','data-i','data-key','data-m','type','class','href','style','src','hidden','open','disabled'],
  });
  const out = safeMin(res.css);
  console.log(f.padEnd(22), 'css', (css.length / 1024 | 0) + 'KB', '→ purged', (res.css.length / 1024 | 0) + 'KB', '→ min', (out.length / 1024 | 0) + 'KB', 'blocks', blocks.length);
  if (write) {
    let s = '', last = 0;
    blocks.forEach((m, i) => {
      s += html.slice(last, m.index) + (i === 0 ? '<style>' + out + '</style>' : '');
      last = m.index + m[0].length;
      // убрать пустую строку, оставшуюся после удалённого блока
    });
    s += html.slice(last);
    fs.writeFileSync(p, s);
  }
}
