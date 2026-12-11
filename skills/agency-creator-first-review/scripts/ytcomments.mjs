// node ytcomments.mjs <videoId> [n] -> top comments (author, likes, text)
import { createRequire } from "module"; const require = createRequire(import.meta.url);
import { execFileSync } from 'child_process';
const [,, id, nArg = '20'] = process.argv;
const curl = (args) => execFileSync('curl', ['-s', '-m', '30', ...(process.env.YOUTUBE_PROXY ? ['-x', process.env.YOUTUBE_PROXY] : []), ...args], { maxBuffer: 50e6 }).toString();
const html = curl(['-H', 'Accept-Language: en-US,en', '-H', 'Cookie: CONSENT=YES+1', `https://www.youtube.com/watch?v=${id}`]);
const key = (html.match(/"INNERTUBE_API_KEY":"([^"]+)"/) || [])[1];
const ver = (html.match(/"INNERTUBE_CLIENT_VERSION":"([^"]+)"/) || [])[1];
const tok = [...html.matchAll(/"continuationCommand":\{"token":"([^"]+)","request":"CONTINUATION_REQUEST_TYPE_WATCH_NEXT"/g)].map(m => m[1]).pop();
if (!tok) { console.log('no comment token'); process.exit(); }
const body = JSON.stringify({ context: { client: { clientName: 'WEB', clientVersion: ver, hl: 'en' } }, continuation: tok });
const res = curl(['-H', 'Content-Type: application/json', '-d', body, `https://www.youtube.com/youtubei/v1/next?key=${key}`]);
const out = [];
for (const m of res.matchAll(/"commentEntityPayload":\{"key":"[^"]+","properties":\{"commentId":"[^"]+","content":\{"content":"((?:[^"\\]|\\.)*)"[\s\S]*?"publishedTime":"([^"]*)"[\s\S]*?"author":\{"channelId":"[^"]+","displayName":"([^"]+)"[\s\S]*?"likeCountNotliked":"([^"]*)"/g)) {
  out.push(`${m[3]} | ${m[2]} | 👍${m[4] || 0} | ${JSON.parse('"' + m[1] + '"').replace(/\s+/g, ' ').slice(0, 140)}`);
}
require("fs").writeFileSync("cm_last.json",res);console.log(out.slice(0, +nArg).join('\n') || res.slice(0, 300));
