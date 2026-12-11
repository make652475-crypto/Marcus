const o=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));const out=[];
JSON.stringify(o,(k,v)=>{if(k==='commentEntityPayload'){const p=v.properties||{};const a=v.author||{};const t=v.toolbar||{};out.push(`${a.displayName} | ${p.publishedTime} | 👍${t.likeCountNotliked||0} | ${(p.content?.content||'').replace(/https?:\S+/g,'[url]').replace(/\s+/g,' ').slice(0,150)}`)}return v});
console.log(out.join('\n'));
