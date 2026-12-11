// node ytdeep.mjs <handle> [n]  -> per-video views/likes/comments/sponsor flags with an optional YOUTUBE_PROXY
import { execFileSync } from 'child_process';
import fs from 'fs';
const [,, handle, nArg = '15'] = process.argv;
const N = +nArg;
const get = url => execFileSync('curl', ['-s', '-m', '30', ...(process.env.YOUTUBE_PROXY ? ['-x', process.env.YOUTUBE_PROXY] : []), '-H', 'Accept-Language: en-US,en', '-H', 'Cookie: CONSENT=YES+1', url], { maxBuffer: 50e6 }).toString();
const grabJson = (html, name) => {
  const i = html.indexOf(name + ' = ');
  if (i < 0) return null;
  let s = i + name.length + 3, depth = 0, inStr = false, esc = false;
  for (let j = s; j < html.length; j++) {
    const c = html[j];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true; else if (c === '{') depth++; else if (c === '}') { depth--; if (depth === 0) return JSON.parse(html.slice(s, j + 1)); }
  }
  return null;
};
const vhtml = get(`https://www.youtube.com/@${handle}/videos`);
const ids = [...new Set([...vhtml.matchAll(/"videoId":"([\w-]{11})"/g)].map(m => m[1]))].slice(0, N);
const rows = [];
for (const id of ids) {
  const h = get(`https://www.youtube.com/watch?v=${id}`);
  const p = grabJson(h, 'ytInitialPlayerResponse') || {};
  const d = JSON.stringify(grabJson(h, 'ytInitialData') || {});
  const vd = p.videoDetails || {};
  const like = (d.match(/"accessibilityText":"([\d,.KkM]+) likes?"/) || d.match(/like this video along with ([\d,]+) other/) || [])[1];
  const cm = (d.match(/"commentCount":\{"simpleText":"([^"]+)"/) || d.match(/"contextualInfo":\{"runs":\[\{"text":"([^"]+)"/) || [])[1];
  const desc = vd.shortDescription || '';
  const paid = /paidContentOverlay|"isPaidPromotion":true/.test(h);
  const spons = /sponsor|#ad\b|partner|affiliate|promo code|use code|check out|try .* free|👉|link below|link in/i.test(desc.slice(0, 600));
  rows.push({ id, date: p.microformat?.playerMicroformatRenderer?.publishDate?.slice(0, 10), len: Math.round((+vd.lengthSeconds || 0) / 60), views: +vd.viewCount, like, cm, paid, spons, title: (vd.title || '').slice(0, 70), desc: desc.slice(0, 350).replace(/\s+/g, ' ') });
}
fs.writeFileSync(`deep_${handle}.json`, JSON.stringify(rows, null, 1));
for (const r of rows) console.log([r.date, r.len + 'm', r.views, 'L' + r.like, 'C' + r.cm, r.paid ? 'PAID' : '', r.spons ? 'spons?' : '', r.title].join(' | '));
const v = rows.map(r => r.views).filter(Boolean).sort((a, b) => a - b);
console.log('median', v[Math.floor(v.length / 2)], 'n', v.length);
