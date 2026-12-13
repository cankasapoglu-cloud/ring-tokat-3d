// Soru Shorts'unun üst soru kartını şeffaf PNG olarak çizer (yuvarlak köşeli kart + temiz, çerçevesiz yazı).
// Kullanım: node soru_kart.mjs <çıktı.png> '<json>'   json: {"satirlar": ["İtfaiye aracında", "neler var?"], "stil": "beyaz" | "lacivert" | "sari", "boy": 92, "en": 960}
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const BETIK = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(path.join(BETIK, '..', 'uzun-01', 'fonts', f)).toString('base64');
const A = JSON.parse(process.argv[3]); const boy = A.boy || 92; const en = A.en || 960;
const STIL = { beyaz: ['#FFFFFF', '#1A237E', '#FB8C00', '#FB8C00'], lacivert: ['#283593', '#FFFFFF', '#FFD54F', '#FFFFFF'], sari: ['#FFD54F', '#1A237E', '#E53935', '#FFFFFF'] };   // zemin, yazı, vurgu (soru işareti), kenarlık
const [zemin, yazi, vurgu, kenar] = STIL[A.stil || 'beyaz'];
const kac = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\?/g, `<span style="color:${vurgu}">?</span>`);
const tarayici = await chromium.launch();
const s = await tarayici.newPage({ viewport: { width: 1200, height: 600 }, deviceScaleFactor: 1 });
await s.setContent(`<style>
@font-face{font-family:Fredoka;font-weight:700;src:url(data:font/woff2;base64,${b64('fredoka-latin-ext-700-normal.woff2')}) format('woff2');unicode-range:U+0100-02BA,U+1E00-1E9F}
@font-face{font-family:Fredoka;font-weight:700;src:url(data:font/woff2;base64,${b64('fredoka-latin-700-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF,U+0131}
html,body{margin:0;background:transparent}
#d{display:inline-block;padding:30px}
#k{display:inline-block;box-sizing:border-box;max-width:${en}px;background:${zemin};border:7px solid ${kenar};border-radius:54px;padding:${Math.round(boy * 0.26)}px ${Math.round(boy * 0.62)}px ${Math.round(boy * 0.32)}px;
   box-shadow:0 10px 0 rgba(0,0,0,.28),0 14px 26px rgba(0,0,0,.30);font:700 ${boy}px/1.12 Fredoka;color:${yazi};text-align:center;white-space:nowrap;letter-spacing:.5px}
</style><div id=d><div id=k>${A.satirlar.map(kac).join('<br>')}</div></div>`);
await s.evaluate(async () => { await document.fonts.load('700 100px Fredoka', 'Şİıçğ abc?'); await document.fonts.ready; });
let w = await s.evaluate(() => document.getElementById('k').scrollWidth);
if (w > en) await s.evaluate(([o]) => { const k = document.getElementById('k'); k.style.fontSize = Math.floor(parseFloat(getComputedStyle(k).fontSize) * o) + 'px'; }, [(en - 20) / w]);
await (await s.$('#d')).screenshot({ path: process.argv[2], omitBackground: true });
await tarayici.close();
