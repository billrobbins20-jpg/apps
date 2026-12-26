// node build/test_quick.js  (from the basico folder, after build)
const QC=require("../quick.js"),Q=JSON.parse(require("fs").readFileSync("data.json","utf8")).Q;QC.setup(Q.V);
const it=(id,i)=>Q.F.find(f=>f.id===id).i[i];let bad=0;
for(const f of Q.F)for(const x of f.i){for(const s of[x.s,...x.a]){const r=QC.check(s,x);if(r.level!=="right"){bad++;console.log("SELF",s,r)}}if(QC.check("",x).level!=="no")bad++}
const T=[["long",0,"cuanto tiempo vas tu en mexico","close"],["long",0,"cuanto tiempo tu vas a estar en mexico","right"],["long",1,"cuanto tiempo vas a estar aqui","close"],["saw",0,"vi lo antes","close"],["saw",0,"yo vi antes","part"],
["was",0,"soy en españa la semana pasada","close"],["was",1,"donde estas la semana pasada","close"],["going",0,"voy a mexico la proxmia semana","spelling"],["hear",0,"no puedo oirlo","right"],["been",0,"has visitado mexico","right"],["been",0,"visitado mexico","part"],["went",0,"fue al gimnasio esta manana","close"],["because",0,"no puedo ir porque trabajar","close"],["know",0,"hola que tal","no"],["because",2,"estoy cansada entonces voy a casa","right"]];
for(const[id,i,s,want]of T){const r=QC.check(s,it(id,i));if(r.level!==want)bad++;console.log(r.level===want?"ok ":"XX ",s,"=>",r.level,r.blocks.join(),"|",r.notes.join(" ").replace(/<\/?b>/g,"*"))}
console.log(bad?bad+" FAILED":"all passed");
