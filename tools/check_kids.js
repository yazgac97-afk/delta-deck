// Checks the 1.4.0 list-item cards built at runtime by core.indexDeck: balanced math delimiters and HTML tags, KaTeX renders.
global.window = {}; const P=require("path"); const R=P.join(__dirname,".."); const D=P.join(R,"app","data"); global.SRS=require(P.join(R,"app","srs.js"));
require(D+"/cards.js"); require(D+"/books.js"); for (const c of ["sot","ben","spot","bou","edx","tal","nefm"]) require(D+"/"+c+".js");
const C=require(P.join(R,"app","core.js")); const katex=require(P.join(R,"app","node_modules","katex"));
let bad=[], segs=0;
const bal=(h)=>{const o=(h.match(/\\\(/g)||[]).length, c=(h.match(/\\\)/g)||[]).length, O=(h.match(/\\\[/g)||[]).length, Cc=(h.match(/\\\]/g)||[]).length; return o===c&&O===Cc;};
const tags=(h)=>{const st=[]; for(const m of h.matchAll(/<\/?([a-z0-9]+)[^>]*>/gi)){const t=m[1].toLowerCase(); if(["br","img","hr"].includes(t))continue; if(m[0][1]==="/"){if(st.pop()!==t)return false;} else st.push(t);} return !st.length;};
for (const b of window.DD_BOOKS) { const d=C.indexDeck(JSON.parse(JSON.stringify(b.data)));
  for (const k of d.kids) for (const L of ["en","tr"]) for (const f of ["q","a"]) { const h=k[f][L];
    if(!bal(h)||!tags(h)) bad.push(k.id+"."+f+"."+L);
    for (const m of h.matchAll(/\\\((.+?)\\\)/gs)) { segs++; try{katex.renderToString(m[1],{throwOnError:true});}catch(e){bad.push(k.id+" katex "+e.message.slice(0,60));} } } }
console.log(`list-item cards: ${segs} math segments, ${bad.length} problems`); if (bad.length) { console.log(bad.slice(0, 20).join("\n")); process.exit(1); }
