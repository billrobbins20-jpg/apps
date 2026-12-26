"""All sentence-builder content. Order of people: yo, tú, ella, nosotros, ellos.
Every combination produced here is recorded as one whole sentence by voices.py."""
T={"ahora":"now","ahora mismo":"right now","hoy":"today","esta tarde":"this afternoon","esta noche":"tonight",
"mañana":"tomorrow","más tarde":"later","esta semana":"this week","este fin de semana":"this weekend",
"la próxima semana":"next week","ayer":"yesterday","anoche":"last night","la semana pasada":"last week",
"antes":"before","este mes":"this month","este año":"this year"}
SUB=["I","you","she","we","they"]
def cap(s): return s[0].upper()+s[1:]
# English builders: (person, mode, rest) -> sentence without end mark. mode: p statement, q question, n negative
def be(p,m,r):
    b=["am","are","is","are","are"][p]; c=["I'm","you're","she's","we're","they're"][p]
    return {"p":f"{c} {r}","n":f"{c} not {r}","q":f"{b} {SUB[p]} {r}"}[m]
def do(base,third):
    def f(p,m,r):
        d="does" if p==2 else "do"
        return {"p":f"{SUB[p]} {third if p==2 else base} {r}","n":f"{SUB[p]} {d}n't {base} {r}","q":f"{d} {SUB[p]} {base} {r}"}[m]
    return f
def have(p,m,r):
    h="has" if p==2 else "have"; c=["I've","you've","she's","we've","they've"][p]
    return {"p":f"{c} {r}","n":f"{SUB[p]} {h}n't {r}","q":f"{h} {SUB[p]} {r}"}[m]
def just(p,m,r):
    h="has" if p==2 else "have"; c=["I've","you've","she's","we've","they've"][p]
    return {"p":f"{c} just {r}","q":f"{h} {SUB[p]} just {r}"}[m]
def can(p,m,r): return {"p":f"{SUB[p]} can {r}","n":f"{SUB[p]} can't {r}","q":f"can {SUB[p]} {r}"}[m]
def past(p,m,r): # r=(past,base)
    return {"p":f"{SUB[p]} {r[0]}","n":f"{SUB[p]} didn't {r[1]}","q":f"did {SUB[p]} {r[1]}"}[m]
MY=["my","your","her","our","their"]
def adj(s): return [s+"o",s+"o",s+"a",s+"os",s+"os"]
def refl(v): return [v+x for x in("me","te","se","nos","se")]
# middle: (spanish | 5 forms, english | 5 forms, options) ; options: t=allowed times, n=Spanish after "no", ne=English after not
P=[
dict(id="estar",name="Estoy…",en="I am (place, feeling)",v=["estoy","estás","está","estamos","están"],e=be,
 tip="<b>Estar</b> is for where you are and how you feel. Watch the little words: <b>está</b> = is, <b>estás</b> = you are, <b>esta</b> / <b>este</b> = this.",
 t=["ahora","hoy","esta semana"],m=[("en casa","at home"),("aquí","here"),("en el trabajo","at work"),(adj("cansad"),"tired"),(adj("ocupad"),"busy")]),
dict(id="ndo",name="Estoy …ando",en="I am doing",v=["estoy","estás","está","estamos","están"],e=be,
 tip="What's happening right now. <b>-ar</b> verbs end in <b>-ando</b>, <b>-er / -ir</b> verbs end in <b>-iendo</b>. Only <b>estar</b> changes with the person.",
 t=["ahora mismo","hoy","esta semana"],m=[("trabajando","working"),("comiendo","eating",dict(t=["ahora mismo"])),("cocinando","cooking",dict(t=["ahora mismo","hoy"])),("estudiando español","studying Spanish"),("viajando","travelling")]),
dict(id="tener",name="Tengo…",en="I have",v=["tengo","tienes","tiene","tenemos","tienen"],e=do("have","has"),
 tip="After <b>no</b>, Spanish usually drops <b>un / una</b>: tengo una reserva → no tengo reserva. Hunger is something you <i>have</i>: tengo hambre.",
 t=["hoy","mañana","la próxima semana"],m=[("tiempo","time"),("una reserva","a reservation",dict(n="reserva")),("planes","plans"),("clase","class"),("una reunión","a meeting",dict(n="reunión")),("hambre","hungry",dict(t=["ahora"],e=be))]),
dict(id="tque",name="Tengo que…",en="I have to",v=["tengo que","tienes que","tiene que","tenemos que","tienen que"],e=do("have to","has to"),yoq=1,
 tip="Tener + <b>que</b> + the basic verb. The second verb never changes, except the little <b>me / te / se / nos</b> stuck on the end of irse.",
 t=["hoy","mañana","esta semana"],m=[("trabajar","work"),(refl("ir"),"leave",dict(t=["ahora","hoy","mañana"])),("estudiar","study"),("comprar comida","buy food"),("descansar","rest")]),
dict(id="ira",name="Voy a…",en="I'm going to",v=["voy a","vas a","va a","vamos a","van a"],e=lambda p,m,r:be(p,m,"going to "+r),yoq=1,
 tip="The easy future: <b>ir + a + basic verb</b>. Learn these five and you can talk about any plan.",
 t=["esta tarde","mañana","la próxima semana"],m=[("trabajar","work"),("ir al gimnasio","go to the gym"),("cocinar","cook"),("viajar","travel"),(refl("quedar"),"stay",dict(suf=" en casa",sufe=" at home"))]),
dict(id="querer",name="Quiero…",en="I want",v=["quiero","quieres","quiere","queremos","quieren"],e=do("want","wants"),
 tip="Follow it with a thing (quiero un café) or a basic verb (quiero salir). In a café, <b>¿Quieres…?</b> also works as an offer.",
 t=["esta noche","mañana","este fin de semana"],m=[("un café","a coffee",dict(t=["ahora"],n="café",ne="coffee")),("salir","to go out"),("comer algo","to eat something",dict(t=["ahora","más tarde"],n="comer nada",ne="to eat anything")),("ir a la playa","to go to the beach"),("descansar","to rest")]),
dict(id="poder",name="Puedo…",en="I can",v=["puedo","puedes","puede","podemos","pueden"],e=can,yoq=1,
 tip="<b>¿Puedo…?</b> asks permission, <b>¿Puedes…?</b> asks a favour. The <b>o</b> becomes <b>ue</b>, except for <i>nosotros</i>: podemos.",
 t=["ahora","más tarde","mañana"],m=[("ayudar","help"),("pagar con tarjeta","pay by card",dict(t=["ahora","más tarde"])),("salir","go out"),("empezar","start"),("hablar","talk")]),
dict(id="necesitar",name="Necesito…",en="I need",v=["necesito","necesitas","necesita","necesitamos","necesitan"],e=do("need","needs"),
 tip="A regular <b>-ar</b> verb, so the endings are the standard pattern: <b>-o, -as, -a, -amos, -an</b>.",
 t=["ahora","hoy","esta noche"],m=[("ayuda","help"),("un taxi","a taxi",dict(n="taxi")),("dormir","to sleep"),("una habitación","a room",dict(n="habitación",t=["hoy","esta noche"])),("comprar agua","to buy water",dict(t=["ahora","hoy"]))]),
dict(id="hay",name="Hay…",en="there is / are",v=["hay"],e=lambda p,m,r:{"p":"there's ","n":"there isn't ","q":"is there "}[m]+r,one=1,
 tip="<b>Hay</b> never changes: there is, there are, is there? Use it to ask if something exists. Use <b>está</b> to ask where a thing is.",
 t=[],m=[("un supermercado cerca","a supermarket nearby",dict(n="ningún supermercado cerca")),("un baño aquí","a toilet here",dict(n="baño aquí")),
  ("una mesa libre","a free table",dict(t=["ahora","esta noche","mañana"],n="ninguna mesa libre")),("una fiesta","a party",dict(t=["esta noche","mañana","este fin de semana"],n="ninguna fiesta")),
  ("clase","a class",dict(t=["hoy","mañana","la próxima semana"])),("algo que hacer","something to do",dict(t=["hoy","esta noche","este fin de semana"],n="nada que hacer",ne="anything to do",qe="anything to do"))]),
dict(id="este",name="Este es…",en="this is",one=1,v=["este"],e=None,t=[],
 tip="<b>Este</b> for masculine things, <b>esta</b> for feminine, <b>esto</b> when you don't know what it is. No accent: <b>está</b> with an accent means <i>is</i>.",
 m=[(None,"my friend",dict(x=dict(p=("este es","mi amigo","this is my friend"),q=("este es","tu amigo","is this your friend"),n=("este no es","mi amigo","this isn't my friend")),l="amigo")),
  (None,"my table",dict(x=dict(p=("esta es","mi mesa","this is my table"),q=("esta es","tu mesa","is this your table"),n=("esta no es","mi mesa","this isn't my table")),l="mesa")),
  (None,"my seat",dict(x=dict(p=("este es","mi asiento","this is my seat"),q=("este es","tu asiento","is this your seat"),n=("este no es","mi asiento","this isn't my seat")),l="asiento")),
  (None,"the street",dict(x=dict(p=("esta es","la calle","this is the street"),q=("esta es","la calle","is this the street"),n=("esta no es","la calle","this isn't the street")),l="calle")),
  (None,"for me",dict(x=dict(p=("esto es","para mí","this is for me"),q=("esto es","para mí","is this for me"),n=("esto no es","para mí","this isn't for me")),l="para mí"))]),
dict(id="vivir",name="Vivo…",en="I live",v=["vivo","vives","vive","vivimos","viven"],e=lambda p,m,r:be(p,m,"living "+r),
 tip="Spanish uses the plain present where English says <i>I'm living</i>. To ask where, see <b>¿Dónde…?</b>",
 t=["ahora","este mes","este año"],m=[("aquí","here"),("en el centro","in the centre"),("cerca de la playa","near the beach"),("con amigos","with friends"),(adj("sol"),"alone")]),
dict(id="haber",name="He vivido…",en="I have lived / been / eaten",v=["he","has","ha","hemos","han"],e=have,
 tip="Asking if someone has ever done something: <b>he, has, ha, hemos, han</b> + a word ending in <b>-ado</b> (-ar) or <b>-ido</b> (-er / -ir). That second word never changes.",
 t=["antes","este año","esta semana"],m=[("vivido en España","lived in Spain",dict(t=["antes","este año"])),("estado aquí","been here"),("comido aquí","eaten here"),("trabajado allí","worked there"),(["viajado "+x for x in adj("sol")],"travelled alone",dict(t=["antes","este año"]))]),
dict(id="acabar",name="Acabo de…",en="I have just",v=["acabo de","acabas de","acaba de","acabamos de","acaban de"],e=just,modes="pq",
 tip="<b>Acabar de + basic verb</b> = to have just done it. It already means a moment ago, so it needs no time word.",
 t=[],m=[("llegar","arrived"),("comer","eaten"),("decir algo","said something"),("hablar con ella","spoken to her"),(refl("despertar"),"woken up"),("terminar","finished")]),
dict(id="pasado",name="Fui, comí…",en="I went, I ate",v=None,e=past,
 tip="Finished past. <b>-ar</b>: -é, -aste, -ó, -amos, -aron. <b>-er / -ir</b>: -í, -iste, -ió, -imos, -ieron. <b>Fui</b> is irregular, so learn it by heart.",
 t=["ayer","anoche","la semana pasada"],m=[
 (["fui","fuiste","fue","fuimos","fueron"],("went to the beach","go to the beach"),dict(o="a la playa",l="ir a la playa")),
 (["comí","comiste","comió","comimos","comieron"],("ate with friends","eat with friends"),dict(o="con amigos",l="comer con amigos")),
 (["trabajé","trabajaste","trabajó","trabajamos","trabajaron"],("worked","work"),dict(o="",l="trabajar")),
 (["cociné","cocinaste","cocinó","cocinamos","cocinaron"],("cooked","cook"),dict(o="",l="cocinar")),
 (["salí","saliste","salió","salimos","salieron"],("went out","go out"),dict(o="",l="salir"))]),
dict(id="gustar",name="Me gusta…",en="I like",v=["me gusta","te gusta","le gusta","nos gusta","les gusta"],e=do("like","likes"),
 tip="It works backwards: <i>the coffee pleases me</i>. So <b>gusta</b> stays the same and the little word changes: me, te, le, nos, les.",
 t=[],m=[("el café","coffee"),("la música","music"),("cocinar","cooking"),("bailar","dancing"),("esta ciudad","this city")]),
dict(id="donde",name="¿Dónde…? ¿Qué…?",en="where, what, when",v=None,modes="q",noyo=1,e=None,
 tip="Question word first, then the verb. The verb ending already says who, so you don't need <i>tú</i> or <i>ella</i>.",
 t=[],m=[
 (["vivo","vives","vive","vivimos","viven"],["","where are you living","where is she living","where are we living","where are they living"],dict(w="dónde",l="¿Dónde? · vivir",t=["ahora","este año"])),
 (["he vivido","has vivido","ha vivido","hemos vivido","han vivido"],["","where have you lived","where has she lived","where have we lived","where have they lived"],dict(w="dónde",l="¿Dónde? · haber vivido",t=["antes"])),
 (["estoy","estás","está","estamos","están"],["","where are you","where is she","where are we","where are they"],dict(w="dónde",l="¿Dónde? · estar",t=["ahora"])),
 (["acabo de decir","acabas de decir","acaba de decir","acabamos de decir","acaban de decir"],["","what have you just said","what has she just said","what have we just said","what have they just said"],dict(w="qué",l="¿Qué? · acabar de decir",t=[])),
 (["voy a hacer","vas a hacer","va a hacer","vamos a hacer","van a hacer"],["","what are you going to do","what is she going to do","what are we going to do","what are they going to do"],dict(w="qué",l="¿Qué? · ir a hacer",t=["esta tarde","mañana","la próxima semana"])),
 (["llego","llegas","llega","llegamos","llegan"],["","when do you arrive","when does she arrive","when do we arrive","when do they arrive"],dict(w="cuándo",l="¿Cuándo? · llegar",t=[]))]),
]
def pick(x,p): return x[p] if isinstance(x,list) else x
def build():
    """-> (data for the page, [(pack,key,text,voice)])"""
    pats=[];aud=[]
    for P_ in P:
        ps=[0] if P_.get("one") else [1,2,3,4] if P_.get("noyo") else range(5)
        mids=[];cells={}
        for mi,mm in enumerate(P_["m"]):
            es,en,o=mm[0],mm[1],(mm[2] if len(mm)>2 else {})
            ts=o.get("t",P_["t"]); lab=o.get("l") or pick(es,0)+o.get("suf","")
            le=en if isinstance(en,str) else en[1] if isinstance(en,tuple) else en[1]
            if P_["id"]!="donde": le=le+o.get("sufe","")
            mids.append(dict(l=lab,e=le,t=ts))
            for mo in P_.get("modes","pqn"):
                for p in ps:
                    if p==0 and mo=="q" and not P_.get("yoq") and not P_.get("one"): continue
                    pre=""
                    if "x" in o: a,b,e=o["x"][mo]
                    elif P_["id"]=="donde": pre=o["w"]; a=es[p]; b=""; e=en[p]
                    elif P_["v"] is None: a=es[p]; b=o["o"]; e=P_["e"](p,mo,en)
                    else:
                        a=P_["v"][p]; b=(o.get("n") if mo=="n" and "n" in o else pick(es,p))+o.get("suf","")
                        r=(o.get("ne") if mo=="n" else o.get("qe") if mo=="q" else None) or pick(en,p)
                        e=(o.get("e") or P_["e"])(p,mo,r+o.get("sufe",""))
                    if mo=="n" and "x" not in o: pre="no"
                    cells[f"{p}{mo}{mi}"]=[pre,a,b,e]
                    for t in [""]+ts:
                        s=cap(" ".join(x for x in(pre,a,b,t) if x))
                        s=f"¿{s}?" if mo=="q" else s+"."
                        aud.append((P_["id"],f"{p}{mo}{mi}{t}",s,"ef_dora" if mo=="q" else "em_alex"))
        pats.append(dict(id=P_["id"],name=P_["name"],en=P_["en"],tip=P_["tip"],one=P_.get("one",0),v=P_["v"],modes=P_.get("modes","pqn"),m=mids,c=cells))
    return dict(P=pats,T=T),aud
if __name__=="__main__":
    d,a=build(); import collections,random
    print(len(a),collections.Counter(x[0] for x in a)); random.seed(4)
    for P_ in d["P"]:
        print("##",P_["id"])
        for k in random.sample(list(P_["c"]),min(9,len(P_["c"]))):
            c=P_["c"][k]; print("  ",k,"|".join(c[:3]),"=",c[3])
