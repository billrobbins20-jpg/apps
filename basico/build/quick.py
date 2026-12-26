"""Quick-fire content: patterns of four sentences, each one change away from the first.
A sentence is (english, blocks, other full answers). A block is "role|spanish|literal english"; "/" separates
Spanish that is equally right, the first one being the one shown and recorded.
Roles: Q question word, N no, L it/me/you, V who+verb, W second verb, X thing or place, T time, J joining word."""
F=[
("long","Questions","How long are you here for?","Spanish says <b>how much time are you going to be</b>. English skips “going to be”, Spanish needs it: <b>vas a estar</b>.",[
 ("How long are you in Mexico for?","Q|cuánto tiempo|how much time;V|vas a|you're going to;W|estar|be;X|en México|in Mexico",["cuánto tiempo vas a quedarte en México","cuánto tiempo te vas a quedar en México","cuánto tiempo te quedas en México","cuánto tiempo estás en México","cuánto tiempo estarás en México"]),
 ("How long is she here for?","Q|cuánto tiempo|how much time;V|va a|she's going to;W|estar|be;X|aquí/acá|here",["cuánto tiempo va a quedarse aquí","cuánto tiempo se va a quedar aquí","cuánto tiempo se queda aquí","cuánto tiempo está aquí"]),
 ("How long are they in Madrid for?","Q|cuánto tiempo|how much time;V|van a|they're going to;W|estar|be;X|en Madrid|in Madrid",["cuánto tiempo van a quedarse en Madrid","cuánto tiempo se van a quedar en Madrid","cuánto tiempo se quedan en Madrid","cuánto tiempo están en Madrid"]),
 ("How long are we at the beach for?","Q|cuánto tiempo|how much time;V|vamos a|we're going to;W|estar|be;X|en la playa|at the beach",["cuánto tiempo vamos a quedarnos en la playa","cuánto tiempo nos vamos a quedar en la playa","cuánto tiempo estamos en la playa"])]),
("saw","It & me","I saw it","The little word <b>lo</b> (it) goes <b>before</b> the verb: <b>it I-saw</b>. With no: <b>no lo vi</b>.",[
 ("I saw it earlier.","L|lo|it;V|vi|I saw;T|antes/más temprano|earlier",["lo he visto antes"]),
 ("Did you see it yesterday?","L|lo|it;V|viste|you saw;T|ayer|yesterday",[]),
 ("She saw it yesterday.","L|lo|it;V|vio|she saw;T|ayer|yesterday",[]),
 ("I didn't see it.","N|no|no;L|lo|it;V|vi|I saw",["no lo he visto"])]),
("was","Past","Where I was","<b>Estuve</b> is the past of <b>estoy</b>. Use it for where you were: estuve, estuviste, estuvo, estuvimos, estuvieron.",[
 ("I was in Spain last week.","V|estuve/estaba|I was;X|en España|in Spain;T|la semana pasada|last week",["la semana pasada estuve en España","la semana pasada estaba en España"]),
 ("Where were you last week?","Q|dónde|where;V|estuviste/estabas|you were;T|la semana pasada|last week",[]),
 ("She was here yesterday.","V|estuvo/estaba|she was;X|aquí/acá|here;T|ayer|yesterday",["ayer estuvo aquí","ayer estaba aquí"]),
 ("We were at the beach yesterday.","V|estuvimos/estábamos|we were;X|en la playa|at the beach;T|ayer|yesterday",["ayer estuvimos en la playa","ayer estábamos en la playa"])]),
("going","Future","Where I'm going","<b>Voy a</b> does two jobs: going to a <b>place</b> (voy a México) and going to <b>do</b> something (voy a verlo).",[
 ("I'm going to Mexico next week.","V|voy|I'm going;X|a México|to Mexico;T|la próxima semana/la semana que viene/la semana próxima|next week",["la próxima semana voy a México","la semana que viene voy a México","voy a ir a México la próxima semana"]),
 ("Where are you going tonight?","Q|adónde/a dónde/dónde|to where;V|vas|you're going;T|esta noche|tonight",["adónde vas a ir esta noche"]),
 ("What are you going to do tomorrow?","Q|qué|what;V|vas a|you're going to;W|hacer|do;T|mañana|tomorrow",["qué haces mañana"]),
 ("I'm going to see it tomorrow.","V|voy a|I'm going to;W|verlo|see it;T|mañana|tomorrow",["lo voy a ver mañana","mañana voy a verlo","mañana lo voy a ver"])]),
("hear","It & me","I can't hear it","English says <i>I can't hear it</i>. Spanish just says <b>no it I-hear</b>. Swap <b>lo</b> for <b>te</b> (you) or <b>me</b> (me).",[
 ("I can't hear it.","N|no|no;L|lo|it;V|oigo/escucho|I hear",["no puedo oírlo","no lo puedo oír","no puedo escucharlo","no lo puedo escuchar"]),
 ("I can't hear you.","N|no|no;L|te|you;V|oigo/escucho|I hear",["no puedo oírte","no te puedo oír","no puedo escucharte","no te puedo escuchar"]),
 ("Can you hear me?","L|me|me;V|oyes/escuchas|you hear",["puedes oírme","me puedes oír","puedes escucharme","me puedes escuchar"]),
 ("I heard it yesterday.","L|lo|it;V|escuché/oí|I heard;T|ayer|yesterday",["ayer lo escuché","ayer lo oí"])]),
("went","Past","I went","<b>Fui, fuiste, fue, fuimos, fueron</b>. Remember <b>a + el = al</b>: al gimnasio, but <b>a la</b> playa.",[
 ("I went to the gym this morning.","V|fui|I went;X|al gimnasio|to the gym;T|esta mañana|this morning",["esta mañana fui al gimnasio","he ido al gimnasio esta mañana"]),
 ("Where did you go yesterday?","Q|adónde/a dónde/dónde|to where;V|fuiste|you went;T|ayer|yesterday",[]),
 ("We went to the beach yesterday.","V|fuimos|we went;X|a la playa|to the beach;T|ayer|yesterday",["ayer fuimos a la playa"]),
 ("I went to eat with friends.","V|fui a|I went to;W|comer|eat;X|con amigos/con unos amigos/con mis amigos|with friends",[])]),
("because","Explain","Because, but, so","Two short sentences and one joining word. <b>Porque</b> = because, <b>pero</b> = but, <b>así que</b> = so.",[
 ("I can't go because I have to work.","N|no|no;V|puedo|I can;W|ir|go;J|porque|because;V|tengo que|I have to;W|trabajar|work",[]),
 ("I want to go but I'm tired.","V|quiero|I want;W|ir|go;J|pero|but;V|estoy|I am;X|cansado/cansada|tired",[]),
 ("I'm tired, so I'm going home.","V|estoy|I am;X|cansado/cansada|tired;J|así que/entonces/por eso|so;V|voy/me voy|I'm going;X|a casa|home",["estoy cansado así que me voy a ir a casa","estoy cansado así que voy a ir a casa"],"Estoy cansado, así que voy a casa."),
 ("I'm learning Spanish because I want to travel.","V|estoy|I am;W|aprendiendo/estudiando|learning;X|español|Spanish;J|porque|because;V|quiero|I want;W|viajar|travel",["aprendo español porque quiero viajar"])]),
("fix","Explain","When you get stuck","Learn these four by heart. They keep the conversation in Spanish when a word is missing.",[
 ("How do you say this in Spanish?","Q|cómo|how;V|se dice|it's said;X|esto/eso|this;X|en español|in Spanish",["cómo se dice en español"]),
 ("What does that mean?","Q|qué|what;V|significa/quiere decir|it means;X|eso/esto|that",[]),
 ("I don't understand that word.","N|no|no;V|entiendo/comprendo|I understand;X|esa palabra/esta palabra|that word",[]),
 ("Can you repeat it?","V|puedes/puede|you can;W|repetirlo|repeat it",["lo puedes repetir","me lo puedes repetir","puedes repetir","lo puede repetir"])]),
("been","Past","Have you been?","Say <b>been in</b> a place: <b>he estado en</b>. <b>He visitado</b> works too, but this is what people say most.",[
 ("Have you been to Mexico?","V|has estado|you have been;X|en México|in Mexico",["has ido a México","estuviste en México","has visitado México"]),
 ("I've never been to Spain.","N|nunca|never;V|he estado|I have been;X|en España|in Spain",["no he estado nunca en España","nunca he ido a España","nunca he visitado España","no he estado en España nunca"]),
 ("Has she been here before?","V|ha estado|she has been;X|aquí/acá|here;T|antes|before",[]),
 ("I've been here twice.","V|he estado|I have been;X|aquí/acá|here;T|dos veces|two times",[])]),
("must","Future","I have to","<b>Tengo que</b> + basic verb. <b>Me</b> and <b>lo</b> can stick on the end: irme, comprarlo.",[
 ("I have to go now.","V|tengo que|I have to;W|irme|leave;T|ahora/ya|now",["me tengo que ir ahora","me tengo que ir ya","ya me tengo que ir","tengo que irme"]),
 ("Do you have to work tomorrow?","V|tienes que|you have to;W|trabajar|work;T|mañana|tomorrow",["mañana tienes que trabajar"]),
 ("I have to buy it today.","V|tengo que|I have to;W|comprarlo|buy it;T|hoy|today",["lo tengo que comprar hoy","hoy tengo que comprarlo"]),
 ("We don't have to pay.","N|no|no;V|tenemos que|we have to;W|pagar|pay",[])]),
("since","Questions","How long have you been?","Spanish asks <b>how much time do you carry</b> here: <b>llevas</b>. It covers any “have you been …ing”.",[
 ("How long have you been here?","Q|cuánto tiempo|how much time;V|llevas|you carry;X|aquí/acá|here",["hace cuánto que estás aquí","desde cuándo estás aquí","hace cuánto estás aquí","hace cuánto tiempo que estás aquí"]),
 ("How long has she been in Spain?","Q|cuánto tiempo|how much time;V|lleva|she carries;X|en España|in Spain",["hace cuánto que está en España","desde cuándo está en España"]),
 ("How long have you been learning Spanish?","Q|cuánto tiempo|how much time;V|llevas|you carry;W|aprendiendo/estudiando|learning;X|español|Spanish",["desde cuándo estudias español","hace cuánto que estudias español"]),
 ("I've been here a week.","V|llevo|I carry;T|una semana|a week;X|aquí/acá|here",["llevo aquí una semana","hace una semana que estoy aquí"])]),
("help","It & me","Can you …?","<b>Me</b> and <b>lo</b> stick on the end of the second verb: ayudar<b>me</b>, escribir<b>lo</b>.",[
 ("Can you help me?","V|puedes/puede|you can;W|ayudarme|help me",["me puedes ayudar","me puede ayudar","me ayudas"]),
 ("Can you write it?","V|puedes/puede|you can;W|escribirlo|write it",["lo puedes escribir","me lo puedes escribir","lo puede escribir"]),
 ("Can you wait for me?","V|puedes/puede|you can;W|esperarme|wait for me",["me puedes esperar","me esperas"]),
 ("Can you tell me where it is?","V|puedes/puede|you can;W|decirme|tell me;Q|dónde|where;V|está|it is",["me puedes decir dónde está","me dices dónde está"])]),
("used","Past","I used to","For how things used to be: <b>-aba</b> for -ar verbs (trabajaba), <b>-ía</b> for the rest (vivía).",[
 ("I used to work in a bar.","V|trabajaba|I used to work;X|en un bar|in a bar",["antes trabajaba en un bar"]),
 ("Where did you use to work?","Q|dónde|where;V|trabajabas|you used to work",["dónde trabajabas antes"]),
 ("I used to live here.","V|vivía|I used to live;X|aquí/acá|here",["antes vivía aquí","vivía aquí antes"]),
 ("We used to live near the beach.","V|vivíamos|we used to live;X|cerca de la playa|near the beach",["antes vivíamos cerca de la playa"])]),
("know","It & me","I don't know","<b>Sé</b> = I know. The question word and the verb stay in normal order: <b>no sé dónde está</b>.",[
 ("I don't know where it is.","N|no|no;V|sé|I know;Q|dónde|where;V|está|it is",[]),
 ("Do you know where it is?","V|sabes/sabe|you know;Q|dónde|where;V|está|it is",[]),
 ("Do you know what time it opens?","V|sabes/sabe|you know;Q|a qué hora/cuándo|at what time;V|abre|it opens",[]),
 ("I don't know what to do.","N|no|no;V|sé|I know;Q|qué|what;W|hacer|to do",[])]),
("common","Explain","First, last, only","Small words that carry a lot: <b>primera, última, solo, otro</b>. <b>Vez</b> means time, as in one time.",[
 ("It's the first time.","V|es|it is;X|la primera vez|the first time",["es mi primera vez"]),
 ("Is it the last one?","V|es|it is;X|el último/la última|the last",["es este el último","este es el último","es esta la última"]),
 ("I only have one.","X|solo/solamente|only;V|tengo|I have;X|uno/una|one",["tengo solo uno","tengo solo una"]),
 ("Is there another one?","V|hay|there is;X|otro/otra|another",["hay otro más","hay uno más"])]),
("exist","Questions","Is there …?","<b>Hay</b> for is there and there are. Its past is <b>había</b>: there was, there were.",[
 ("Is there a supermarket near here?","V|hay|there is;X|un supermercado|a supermarket;X|cerca de aquí/cerca/por aquí|near here",[]),
 ("Is there one near here?","V|hay|there is;X|uno/una|one;X|cerca de aquí/cerca/por aquí|near here",[]),
 ("Is there a bus to the centre?","V|hay|there is;X|un autobús/un bus|a bus;X|al centro/para el centro/hasta el centro|to the centre",[]),
 ("There were a lot of people.","V|había|there were;X|mucha gente/muchas personas|a lot of people",["hubo mucha gente"])]),
]
PR=["yo","tú","ella","nosotros","ellos"]
V={"ir":dict(now="voy vas va vamos van",past="fui fuiste fue fuimos fueron"),"estar":dict(now="estoy estás está estamos están",past="estuve estuviste estuvo estuvimos estuvieron",used="estaba estabas estaba estábamos estaban"),
"tener":dict(now="tengo tienes tiene tenemos tienen",past="tuve tuviste tuvo tuvimos tuvieron"),"ver":dict(now="veo ves ve vemos ven",past="vi viste vio vimos vieron"),
"oír":dict(now="oigo oyes oye oímos oyen",past="oí oíste oyó oímos oyeron"),"escuchar":dict(now="escucho escuchas escucha escuchamos escuchan",past="escuché escuchaste escuchó escuchamos escucharon"),
"poder":dict(now="puedo puedes puede podemos pueden",past="pude pudiste pudo pudimos pudieron"),"querer":dict(now="quiero quieres quiere queremos quieren",past="quise quisiste quiso quisimos quisieron"),
"haber":dict(now="he has ha hemos han"),"llevar":dict(now="llevo llevas lleva llevamos llevan",past="llevé llevaste llevó llevamos llevaron"),
"trabajar":dict(now="trabajo trabajas trabaja trabajamos trabajan",past="trabajé trabajaste trabajó trabajamos trabajaron",used="trabajaba trabajabas trabajaba trabajábamos trabajaban"),
"vivir":dict(now="vivo vives vive vivimos viven",past="viví viviste vivió vivimos vivieron",used="vivía vivías vivía vivíamos vivían"),
"saber":dict(now="sé sabes sabe sabemos saben"),"entender":dict(now="entiendo entiendes entiende entendemos entienden",past="entendí entendiste entendió entendimos entendieron"),
"ser":dict(now="soy eres es somos son")}
def cap(s):
    i=next(k for k,c in enumerate(s) if c.isalpha()); return s[:i]+s[i].upper()+s[i+1:]
def build():
    fs=[];aud=[]
    for id_,g,name,tip,items in F:
        out=[]
        for i,it in enumerate(items):
            bl=[dict(zip("rse",b.split("|"))) for b in it[1].split(";")]
            for b in bl: b["s"]=b["s"].split("/")
            s=it[3] if len(it)>3 else cap(" ".join(b["s"][0] for b in bl)); s=s.rstrip(".")
            s=f"¿{s}?" if it[0].endswith("?") else s+"."
            out.append(dict(e=it[0],b=bl,a=it[2],s=s)); aud.append(("qf",f"{id_}{i}",s,"ef_dora" if s[0]=="¿" else "em_alex"))
        fs.append(dict(id=id_,g=g,n=name,t=tip,i=out))
    verbs=[[v,t,f.split()] for v,ts in V.items() for t,f in ts.items()]
    return dict(F=fs,V=verbs),aud
if __name__=="__main__":
    d,a=build()
    for x in a: print(x[2])
