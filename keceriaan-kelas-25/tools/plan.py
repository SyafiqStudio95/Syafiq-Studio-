#!/usr/bin/env python3
"""Write edit.json for Video 25 (scenes, cards, SFX); then toolkit/make_edl.py fills the cuts from keep.txt."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c=lambda t:["c1",t]
old=json.load(open(os.path.join(R,"../hover-ball-3/edit.json")))
E={"sources":{k:f"assets/video/{k}.mp4" for k in ["c1","h1","h2"]+[f"a{i}" for i in range(1,9)]}}
E["theme"]=old["theme"]; E["theme"]["tokens"].update({"--gold":"#ffd23f","--ember":"#ff4f7b","--cta-size":"104px","--slam-size":"190px","--hook-scrim":".35"})
g=old["grade"]; g["note"]="Soft teal-amber: poster colours stay lively, cream walls neutral; darker clips lifted a little."
g["exposure"]={"c1":0,"h1":0,"h2":0,"a1":0,"a2":.12,"a3":.12,"a4":.04,"a5":0,"a6":.04,"a7":0,"a8":0}; E["grade"]=g
# film times of the hook: must equal the first three cuts of the edl
H=[0,1.5667,3.3667,4.6333]
E["hook"]={"overVoice":True,"clips":[{"src":"h1","in":0,"out":H[1]},{"src":"h2","in":0,"out":round(H[2]-H[1],4)},{"src":"a7","in":2.0,"out":round(2+H[3]-H[2],4)}],
 "lines":[{"text":"ADA!","style":"slam","y":930,"in":.8,"out":1.55},{"text":"ADA!","style":"slam","y":930,"in":2.62,"out":3.35},
 {"text":"DINDING KELAS","style":"kicker","y":560,"in":3.4,"out":4.62},{"text":"yang cantik?","style":"question","y":640,"in":3.75,"out":4.62}]}
E["edl"]=[]
E["tail"]={"src":"a1","in":4.9,"dur":2.0}
# full-frame footage, back to back: (voice time, clip, clip in, SECONDS from build)
E["overlays"]=[{"mode":"full","src":s,"in":i,"dur":1,"at":c(t)} for t,s,i in [(5.06,"a8",.3),(6.68,"a6",.9),(8.38,"a1",0),(11.12,"a4",8),(13.12,"a3",0),(16.32,"a2",.6),(17.46,"a1",3),(19.46,"a5",1.5),(23.12,"a6",3),(24.2,"a4",0),(27.4,"a5",3.6),(30.44,"a4",12)]]
T=lambda id,a,b,k,t,s,y=330:{"id":id,"kind":"title","in":c(a),"out":c(b),"kicker":k,"title":t,"sub":s,"y":y}
E["cards"]=[
 {"id":"p-beg","kind":"photo","in":0,"out":H[1],"image":"assets/images/hari-pertama.jpg","tag":"Beg sekolah","instant":True},
 {"id":"p-buku","kind":"photo","in":H[1],"out":H[2],"image":"assets/images/cikgu-murid.jpg","tag":"Buku latihan","pos":"30% 100%"},
 T("t-belum",5.06,6.5,"Dinding kelas","Belum Lagi!","masih kosong…"),
 T("title-main",8.38,11.0,"Kenalkan","Set Keceriaan Kelas","edisi 2027"),
 {"id":"f-design","kind":"feature","in":c(11.12),"out":c(13.0),"image":"assets/images/pilihan43.jpg","stat":"43 design","label":"pilih tema kegemaran kelas","pos":"50% 12%","panelW":560,"panelH":470},
 {"id":"f-item","kind":"feature","in":c(13.12),"out":c(15.98),"image":"assets/images/set-space.jpg","stat":"8 item","label":"lengkap dalam satu set","pos":"50% 50%","panelW":643,"panelH":470},
 T("t-kalis",16.32,19.1,"Bahan tebal","Kalis Air!","PVC tarpaulin · tahan lasak"),
 {"id":"f-yuran","kind":"feature","in":c(19.46),"out":c(22.95),"image":"assets/images/kelas-murid.jpg","stat":"RM2–3","label":"duit sendiri atau yuran","pos":"40% 50%","panelW":643,"panelH":440},
 {"id":"p-tanggung","kind":"photo","in":c(24.2),"out":c(27.05),"image":"assets/images/murid-aktif.jpg","tag":"Bertanggungjawab","pos":"50% 40%"},
 {"id":"cta","kind":"cta","in":c(27.4),"buttonAt":c(27.5),"pulseAt":c(30.44),"kicker":"Keceriaan Kelas 2027","title":"Kelas Ceria!","by":"murid teruja · cikgu meroket","button":"Klik beg kuning"}]
W=lambda t,v=.25:{"file":"whoosh.mp3","at":t,"lead":.13,"dur":.57,"vol":v}
P=lambda t,v=.3:{"file":"pop.mp3","at":t,"lead":.1,"dur":.72,"vol":v}
I=lambda t,v=.3:{"file":"impact-bass-1.mp3","at":t,"lead":.04,"dur":2.1,"vol":v}
E["sfx"]=[W(0,.22),P(.82,.35),W(H[1]),P(2.64,.35),W(H[2]),I(c(5.06),.32),W(c(6.68)),W(c(8.38)),I(c(8.4)),{"file":"sparkle.mp3","at":c(8.5),"dur":1.8,"vol":.25},
 W(c(11.12)),P(c(11.2)),W(c(13.12)),P(c(13.2)),W(c(16.32)),W(c(17.46)),P(c(17.5)),W(c(19.46)),P(c(19.5)),W(c(23.12)),W(c(24.2)),P(c(24.25)),W(c(27.4)),P(c(27.6),.35),W(c(30.44)),I(c(30.44),.32)]
json.dump(E,open(os.path.join(R,"edit.json"),"w"),ensure_ascii=False,indent=1)
os.system(f"python3 {R}/../toolkit/make_edl.py {R}")
E=json.load(open(os.path.join(R,"edit.json")))
f=lambda t:round(round(t*30)/30,4)
st,t=[],0
for s in E["edl"]: st.append(t); t=f(t+f(f(s["out"])-f(s["in"])))
assert [round(x,3) for x in st[1:4]]==[round(x,3) for x in H[1:]],st[:4]
def at(v):
    for s,b in zip(E["edl"],st):
        if s["in"]-1e-6<=v<=s["out"]+1e-6: return f(b+v-s["in"])
    raise SystemExit(v)
O=E["overlays"]; ts=[at(o["at"][1]) for o in O]+[t]
# the first shot of a cut starts on the cut itself, so no black frame shows between shots
for k,o in enumerate(O):
    snap=min(st,key=lambda b:abs(b-ts[k]))
    if abs(snap-ts[k])<.08: ts[k]=snap; 
    o["at"]=ts[k]
for k,o in enumerate(O): o["dur"]=f(ts[k+1]-ts[k])
json.dump(E,open(os.path.join(R,"edit.json"),"w"),ensure_ascii=False,indent=1)
print([(o["src"],o["at"],o["dur"]) for o in O],"end",t)
