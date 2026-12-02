import fs from 'node:fs';
import { execSync } from 'node:child_process';
const f = process.argv[2], pat = new RegExp(process.argv[3]);
const orig = execSync(`git show HEAD:${f}`, { maxBuffer: 1e8 }).toString();
const now = fs.readFileSync(f, 'utf8');
const sels = s => new Set([...s.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi)].map(m => m[1]).join('\n').replace(/\/\*[\s\S]*?\*\//g, '').match(/[^{}@;]+(?=\{)/g).map(x => x.trim().replace(/\s+/g, ' ')));
const a = sels(orig), b = sels(now);
for (const s of a) if (!b.has(s) && pat.test(s)) console.log(s.slice(0, 200));
