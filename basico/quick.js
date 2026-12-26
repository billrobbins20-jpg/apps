/* Quick-fire: checker first (pure functions, tested in build/test_quick.js), then the screen. */
const QC=(()=>{
const norm=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9 ]/g," ").split(/\s+/).filter(Boolean);
const lev=(a,b)=>{let r=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){let p=r[0];r[0]=i;for(let j=1;j<=b.length;j++){const t=r[j];r[j]=Math.min(r[j]+1,r[j-1]+1,p+(a[i-1]===b[j-1]?0:1));p=t}}return r[b.length]};
const WHO=["I","you","she or he","we","they"],WHEN={now:"now",past:"past",used:"used to"},PRON=["yo","tu","usted","ella","nosotros","ustedes","ellos","ellas"];
let forms={};
const setup=V=>{forms={};V.forEach(([v,t,fs])=>fs.forEach((f,p)=>(forms[norm(f)[0]]??=[]).push({v,t,p,f})))};
/* two forms of the same verb: say how they differ */
const verbPair=(x,y)=>{for(const a of forms[x]||[])for(const b of forms[y]||[])if(a.v===b.v)return[a,b];return null};
const typo=(x,y)=>{const n=Math.max(x.length,y.length),d=lev(x,y);return n>=4&&d<=1||n>=7&&d<=2};
const sub=(x,y)=>x===y?0:verbPair(x,y)?.5:typo(x,y)&&!(forms[x]&&forms[y])?.25:1;
const align=(inp,tg)=>{const n=inp.length,m=tg.length,D=Array.from({length:n+1},(_,i)=>Array.from({length:m+1},(_,j)=>i?j?0:i*.5:j));
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)D[i][j]=Math.min(D[i-1][j-1]+sub(inp[i-1],tg[j-1]),D[i-1][j]+.5,D[i][j-1]+1);
 const map=Array(m).fill(null),extra=[];let i=n,j=m;while(i||j){if(i&&j&&D[i][j]===D[i-1][j-1]+sub(inp[i-1],tg[j-1])){map[j-1]=inp[i-1];i--;j--}else if(i&&D[i][j]===D[i-1][j]+.5){extra.unshift(inp[i-1]);i--}else j--}
 return{cost:D[n][m],map,extra}};
const product=bs=>bs.reduce((acc,b)=>acc.flatMap(a=>b.s.map(s=>[...a,s])),[[]]);
/* returns {level, blocks:[ok|near|miss], notes:[html], used:spanish shown, alt:bool}. level: right, spelling, close, part, no */
const check=(text,item)=>{let words=norm(text);const all=product(item.b).map(p=>({p,t:p.map(norm)})),bag=new Set(all.flatMap(x=>x.t.flat()));
 const dropped=words.filter(w=>PRON.includes(w)&&!bag.has(w));words=words.filter(w=>!dropped.includes(w));
 let best=null;for(const c of all){const tg=c.t.flat(),r=align(words,tg);if(!best||r.cost<best.cost)best={...r,...c,tg}}
 let altBest=null;for(const a of item.a){const tg=norm(a),r=align(words,tg);if(!altBest||r.cost<altBest.cost)altBest={...r,tg,s:a}}
 const notes=[],B=s=>`<b>${s}</b>`,pron=dropped.length&&words.length?`You can drop ${B({tu:"tú"}[dropped[0]]||dropped[0])}: the verb already says who.`:"";
 if(altBest&&altBest.cost===0&&best.cost>0)return{level:"right",blocks:item.b.map(()=>"ok"),notes:[`Yours works too. This is another way to say it.`,pron].filter(Boolean),alt:true};
 let k=0;const st=c=>c===0?"ok":c<1?"near":"miss",blocks=item.b.map((b,bi)=>{const ts=best.t[bi],cs=ts.map((t,i)=>best.map[k+i]===null?1:sub(best.map[k+i],t));const lost=ts.every((t,i)=>cs[i]===1),es=best.p[bi];
  ts.forEach((t,i)=>{const w=best.map[k+i];if(!w||cs[i]===0||lost&&!forms[w])return;const v=verbPair(w,t);if(v){const[a,c]=v;notes.push(`You wrote ${B(a.f)} (${WHO[a.p]}, ${WHEN[a.t]}). Here it's ${B(c.f)} (${WHO[c.p]}, ${WHEN[c.t]}).`)}else if((forms[w]||[]).some(f=>f.v==="ser")&&(forms[t]||[]).some(f=>f.v==="estar"))notes.push(`For where someone is or how they feel, use ${B("estar")}: ${B(es)}, not ${B(w)}.`);else if(cs[i]<1)notes.push(`Spelling: ${B(es)}.`)});
  if(lost&&!notes.some(n=>n.startsWith("For where")&&n.includes(B(es)))){const w=ts.map((_,i)=>best.map[k+i]).filter(Boolean).join(" ");notes.push(w?`${B(w)} should be ${B(es)} (${b.e}).`:`Missing: ${B(es)} (${b.e}).`)}
  else if(!lost&&ts.some((_,i)=>best.map[k+i]===null))notes.push(`This block needs all of ${B(es)} (${b.e}).`);
  k+=ts.length;return lost?"miss":cs.every(c=>c===0)?"ok":"near"});
 const same=best.cost>0&&[...words].sort().join()===[...best.tg].sort().join();
 if(same)notes.splice(0,9,"You have all the right words. Only the order is different.");
 else if(best.extra.length)notes.push(`Not needed: ${B(best.extra.join(", "))}.`);
 if(pron)notes.push(pron);
 const spellOnly=best.cost>0&&!best.extra.length&&best.tg.every((t,i)=>best.map[i]!==null&&sub(best.map[i],t)<=.25);
 const viaAlt=words.length&&1-best.cost/best.tg.length<.7&&altBest&&altBest.cost<=best.cost-1&&altBest.cost/altBest.tg.length<.6;
 if(viaAlt)notes.splice(0,9,`You were close to another way of saying it: ${B(altBest.s)}.`);
 const sc=!words.length?0:viaAlt?1-altBest.cost/altBest.tg.length:1-best.cost/best.tg.length,level=best.cost===0?"right":spellOnly?"spelling":same||sc>=.7?"close":sc>=.4?"part":"no";
 return{level,blocks:same?blocks.map(b=>b==="miss"?"near":b):blocks,notes:[...new Set(notes)].slice(0,level==="no"?2:4)}};
return{setup,check,norm}})();
if(typeof module!=="undefined")module.exports=QC;

/* ---- screen. Uses the helpers handed over by index.html ---- */
if(typeof window!=="undefined")window.Quick=(Q,{$,esc,play,stop,pack,ls})=>{
const ROLE={Q:["Question word","#a3271b"],N:["No","#5b5f6b"],L:["It / me / you","#7a45c4"],V:["Who + verb","#1f7f74"],W:["Second verb","#14213d"],X:["What / where","#946200"],T:["When","#1c6796"],J:["Joining word","#c23f20"]};
const LV={right:"¡Eso es!",spelling:"Right, just check the spelling.",close:"Close. They'd probably understand you.",part:"Halfway there.",no:"Not yet. Look at the blocks."};
QC.setup(Q.V);
let o=Object.assign({g:"All",say:false,en:true,n:0,h:{}},ls.get("qf",{})),f=null,i=0,queue=[],res=null,done=false,t0=0,tm=0,got=0,tot=0,again=false,secs=0;
const save=()=>ls.set("qf",o),GR=["All",...new Set(Q.F.map(x=>x.g))];
/* next pattern: ones with misses return after two others, clean ones much later, new ones in between */
const choose=()=>{const pool=Q.F.filter(x=>o.g==="All"||x.g===o.g),not=pool.filter(x=>x!==f),P=not.length?not:pool,due=P.filter(x=>o.h[x.id]&&o.h[x.id].due<=o.n).sort((a,b)=>o.h[a.id].due-o.h[b.id].due),fresh=P.filter(x=>!o.h[x.id]);return due[0]||fresh[0]||P.slice().sort((a,b)=>o.h[a.id].due-o.h[b.id].due)[0]};
const start=()=>{f=choose();queue=[0,1,2,3];got=tot=0;again=false;pack("qf").catch(()=>{});next(false)};
const next=focus=>{clearInterval(tm);if(!queue.length)return finish();const q=queue.shift();again=q>=10;i=q%10;res=null;done=false;t0=performance.now();draw();if(!o.say&&focus)$("qin").focus();if(o.say)countdown()};
const finish=()=>{const h=o.h[f.id]||{s:0};h.s=got>=4?h.s+1:0;h.due=o.n+1+(got>=4?6*h.s:3);o.h[f.id]=h;o.n++;save();
 $("qcard").innerHTML=`<div class="eng big">${got} of ${tot} first time</div><p style="margin:0 0 4px">${got>=tot?"This pattern is sticking. It'll come back later to check.":"This one will come back soon."}</p><p class="qall" lang="es">${f.i.map(x=>esc(x.s)).join("<br>")}</p><div class="act"><button class="main" id="qmore">Next pattern</button><button id="qredo">Same again</button></div>`;
 $("qmore").onclick=()=>{stop();start();if(!o.say)$("qin").focus()};$("qredo").onclick=()=>{stop();queue=[0,1,2,3];got=tot=0;next(true)};$("qtip").hidden=true};
const countdown=()=>{const T=10000;tm=setInterval(()=>{const p=Math.min(1,(performance.now()-t0)/T),b=$("qbar");if(!b)return clearInterval(tm);b.style.width=p*100+"%";if(p>=1){clearInterval(tm);reveal()}},80)};
const hear=()=>{stop();play("qf",f.id+i)};
const reveal=()=>{clearInterval(tm);done=true;res={level:"shown",blocks:f.i[i].b.map(()=>"ok"),notes:[]};draw();hear()};
const mark=ok=>{if(!again){tot++;if(ok)got++}if(!ok&&!again)queue.push(i+10)};
const check=()=>{const v=$("qin").value;if(!v.trim())return;secs=Math.round((performance.now()-t0)/1000);res=QC.check(v,f.i[i]);res.text=v;done=true;draw();hear()};
const ok=()=>res&&(res.level==="right"||res.level==="spelling");
const draw=()=>{const x=f.i[i],q=again?"Try again":i?"Same pattern, one change":f.n;$("qtip").hidden=false;$("qtip").innerHTML=f.t;
 $("qcard").innerHTML=`<div class="qtop"><span>${q}</span><span class="qdots">${[0,1,2,3].map(k=>`<i class="${k<i||again?"d":k===i?"cur":""}"></i>`).join("")}</span></div><div class="eng big">${esc(x.e)}</div>`
 +`<div class="qb">${x.b.map((b,k)=>{const s=done?res.blocks[k]:"";return`<div class="b ${s}" style="--c:${ROLE[b.r][1]}"><small>${ROLE[b.r][0]}</small>${done?`<strong lang="es">${esc(b.s[0])}</strong>`:""}${o.en||done?`<span>${esc(b.e)}</span>`:`<span>…</span>`}${done&&res.level!=="shown"&&!res.alt?`<em>${{ok:"✓",near:"almost",miss:"missed"}[s]}</em>`:""}</div>`}).join("")}</div>`
 +(done?(res.level==="shown"?"":`<div class="res" role="status">${LV[res.level]}${ok()?` <span class="sec">${secs} s</span>`:""}<p>You wrote: <span lang="es">${esc(res.text)}</span></p>${res.notes.map(n=>`<p>${n}</p>`).join("")}</div>`)+`<p class="full" lang="es">${esc(x.s)}</p>`
  +`<div class="act">${res.level==="shown"?`<button class="main" id="qy">I got it</button><button id="qn">I missed it</button>`:`<button class="main" id="qnx">Next</button>`}<button id="qh">Hear it</button>${res.level!=="shown"&&!ok()?`<button id="qov">Mine was fine</button>`:""}</div>`
 :o.say?`<div class="qtime"><i id="qbar"></i></div><p style="margin:0">Say it out loud before the bar fills.</p><div class="act"><button class="main" id="qs">Show me</button></div>`
 :`<form id="qf"><input id="qin" lang="es" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="Type it in Spanish" aria-label="Your Spanish"><div class="act"><button class="main" type="submit">Check</button><button type="button" id="qs">Show me</button></div></form>`);
 if(!done){$("qs").onclick=reveal;if(!o.say)$("qf").onsubmit=e=>{e.preventDefault();check()};return}
 $("qh").onclick=hear;if(res.level==="shown"){$("qy").onclick=()=>{stop();mark(true);next(true)};$("qn").onclick=()=>{stop();mark(false);next(true)}}
 else{$("qnx").onclick=()=>{stop();mark(ok());next(true)};$("qnx").focus({preventScroll:true});if($("qov"))$("qov").onclick=()=>{stop();mark(true);next(true)}}};
const bar=()=>{$("qg").innerHTML=GR.map((g,k)=>`<button class="pill" id="qg${k}" aria-pressed="${g===o.g}">${esc(g)}</button>`).join("");GR.forEach((g,k)=>$("qg"+k).onclick=()=>{stop();o.g=g;save();bar();f=null;start()});
 [["qm0",false],["qm1",true]].forEach(([id,v])=>{$(id).setAttribute("aria-pressed",o.say===v);$(id).onclick=()=>{if(o.say===v)return;stop();o.say=v;save();bar();if(!done){t0=performance.now();clearInterval(tm);draw();if(v)countdown()}}});
 $("qen").setAttribute("aria-pressed",o.en);$("qen").onclick=()=>{o.en=!o.en;save();$("qen").setAttribute("aria-pressed",o.en);const v=$("qin")?.value,typing=!!v;if($("qin")||o.say&&!done){draw();if(typing)$("qin").value=v}}};
return{open(){bar();if(!f)start();else if(!done&&o.say){t0=performance.now();draw();countdown()}},close(){clearInterval(tm)}}};
