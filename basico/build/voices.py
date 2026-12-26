"""Records every sentence and word with Kokoro-82M (Alex = statements/answers, Dora = questions).
Needs: pip install kokoro-onnx onnx, ffmpeg; the Kokoro fp32 ONNX model and voice .bin files.
Usage: KOKORO=model.onnx VOICES=voicedir WORK=cachedir python voices.py 0/1, then: python voices.py pack"""
import os,sys,json,hashlib,subprocess,re,numpy as np
from sentences import build
import quick
W=os.environ["WORK"];os.makedirs(W,exist_ok=True);H=os.path.dirname(os.path.abspath(__file__))
def plain(s): return re.sub(r"<[^>]+>","",s)
def jobs():
    _,a=build(); a+=quick.build()[1]
    for c in json.load(open(H+"/words.json")):
        for i,l in enumerate(c.get("lines",[])): a+=[("w_"+c["id"],f"{i}q",plain(l["q"]),"ef_dora"),("w_"+c["id"],f"{i}a",plain(l["a"]),"em_alex")]
        for i,w in enumerate(c.get("words",[])):
            t=w[1].replace(" / ",", "); a.append(("w_"+c["id"],str(i),t[0].upper()+t[1:]+".","em_alex"))
    return a
def path(t,v): return f"{W}/{hashlib.md5((v+t).encode()).hexdigest()}.mp3"
def timed(path):
    """Expose the model's per-sound durations as a second output."""
    import onnx; from onnx import helper,TensorProto
    m=onnx.load(path);n=next(x for x in m.graph.node if x.name=="/encoder/Clip")
    m.graph.output.append(helper.make_tensor_value_info(n.output[0],TensorProto.FLOAT,None));return m.SerializeToString()
def enye(ph):
    """The model turns ñ into a "j" sound (manjana). n+y with the stress before it comes out as a clean ñ."""
    return ph.replace("ɲˈ","ˈnj").replace("ɲ","nj")
def record(k,n):
    """Single words sound poor on their own, so they are spoken after a lead-in phrase that is then cut off.
    word_takes.json: words that needed another cut point ("-2","0"), another lead-in ("b-1") or none ("plain")."""
    import onnxruntime as ort; from kokoro_onnx.tokenizer import Tokenizer
    so=ort.SessionOptions();so.intra_op_num_threads=1
    S=ort.InferenceSession(timed(os.environ["KOKORO"]),so,providers=["CPUExecutionProvider"]);T=Tokenizer()
    V={v:np.fromfile(f"{os.environ['VOICES']}/{v}.bin",dtype=np.float32).reshape(-1,1,256) for v in("ef_dora","em_alex")}
    takes=json.load(open(H+"/word_takes.json")); words={t for g,_,t,_ in jobs() if g.startswith("w_") and g!="w_rutina"}
    for t,v in list(dict.fromkeys((t,v) for _,_,t,v in jobs()))[k::n]:
        p=path(t,v)
        if os.path.exists(p): continue
        take=takes.get(t,"-1") if t in words else "plain"; lead=""
        if take!="plain": lead=T.phonemize("Muy bien." if take[0]=="b" else "Escucha y repite.","es-419")+" "
        tk=T.tokenize(lead+enye(T.phonemize(t,"es-419")))
        y,d=S.run(None,{"input_ids":np.array([[0,*tk,0]],dtype=np.int64),"style":V[v][len(tk)],"speed":np.array([1],dtype=np.float32)}); y=y.reshape(-1).copy(); d=d.reshape(-1)
        if lead: y=y[int((d[:1+len(T.tokenize(lead))].sum()+int(take.strip("b")))*600):].copy(); y[:240]*=np.linspace(0,1,240)
        e=np.abs(y)>abs(y).max()*.015; a,b=0 if lead else e.argmax(),len(y)-e[::-1].argmax()
        y=np.concatenate([np.zeros(1200),y[max(0,a-960):b+1920]*.8/abs(y).max(),np.zeros(2400)]).astype(np.float32)
        subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","24000","-ac","1","-i","-","-b:a","40k","-write_xing","0","-id3v2_version","0","-f","mp3",p+".t"],input=y.tobytes(),check=True); os.rename(p+".t",p)
def pack():
    out={};idx={}
    for g,k,t,v in jobs():
        b=open(path(t,v),"rb").read(); o=out.setdefault(g,bytearray()); idx.setdefault(g,{})[k]=[len(o),len(b)]; o+=b
    for g,o in out.items(): open(f"{H}/../voices-2/{g}.mp3","wb").write(o)
    d,_=build(); d["Q"]=quick.build()[0]; d["W"]=json.load(open(H+"/words.json"))
    json.dump(d,open(H+"/../data.json","w"),ensure_ascii=False,separators=(",",":"))
    json.dump(idx,open(H+"/../voices-2/index.json","w"),ensure_ascii=False,separators=(",",":"))
    print({g:len(o)//1024 for g,o in out.items()},"KB; total MB",sum(map(len,out.values()))/1e6)
if __name__=="__main__":
    if sys.argv[1]=="pack": pack()
    else: record(*map(int,sys.argv[1].split("/")))
