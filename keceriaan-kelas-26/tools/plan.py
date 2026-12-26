#!/usr/bin/env python3
"""Write edit.json for Video 26 (scenes, cards, SFX); then toolkit/make_edl.py fills the cuts from keep.txt."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c=lambda t:["c1",t]
old=json.load(open(os.path.join(R,"../hover-ball-3/edit.json")))
E={"sources":{k:f"assets/video/{k}.mp4" for k in ["c1"]+[f"a{i}" for i in range(1,9)]}}
E["theme"]=old["theme"]; E["theme"]["tokens"].update({"--gold":"#ffd23f","--ember":"#ff4f7b","--cta-size":"104px","--slam-size":"190px","--hook-scrim":".58"})
g=old["grade"]; g["note"]="Soft teal-amber: poster colours stay lively, cream walls neutral; darker clips lifted a little."
g["exposure"]={"c1":0,"a1":0,"a2":.12,"a3":.12,"a4":.04,"a5":0,"a6":.04,"a7":0,"a8":0}; E["grade"]=g
# film times of the hook: H[0], H[1], H[3] must sit on the first cuts of the edl; H[2] is a free picture cut
H=[0,.6667,1.9,3.1]
E["hook"]={"overVoice":True,"clips":[{"src":"a4","in":10.5,"out":round(10.5+H[1],4)},{"src":"a5","in":1.5,"out":round(1.5+H[2]-H[1],4)},{"src":"a1","in":3.0,"out":round(3+H[3]-H[2],4)}],
 "lines":[{"text":"CIKGU,","style":"kicker","y":520,"in":0,"out":3.05},{"text":"sudah bersedia","style":"question","y":610,"in":.7,"out":3.05},
 {"text":"2027?","style":"slam","y":860,"in":1.95,"out":3.05}]}
E["edl"]=[]
E["tail"]={"src":"a1","in":4.9,"dur":2.0}
# full-frame footage, back to back: (voice time, clip, clip in, SECONDS from build)
E["overlays"]=[{"mode":"full","src":s,"in":i,"dur":1,"at":c(t)} for t,s,i in [(3.42,"a7",0),(8.04,"a8",.3),(9.52,"a6",2.6),(11.14,"a1",0),(13.96,"a5",0),(17.36,"a4",5.2),(18.4,"a4",10.6),(20.1,"a3",0),(21.62,"a2",0),(23.9,"a1",2.6),(27.04,"a3",3.5),(30.6,"a4",0),(34.16,"a5",3.6),(37.22,"a4",12)]]
T=lambda id,a,b,k,t,s,y=330:{"id":id,"kind":"title","in":c(a),"out":c(b),"kicker":k,"title":t,"sub":s,"y":y}
F=lambda id,a,b,im,st,l,**k:{"id":id,"kind":"feature","in":c(a),"out":c(b),"image":"assets/images/"+im,"stat":st,"label":l,**k}
Q=lambda id,a,b,im,tag,pos="50% 50%":{"id":id,"kind":"photo","in":c(a),"out":c(b),"image":"assets/images/"+im,"tag":tag,"pos":pos}
E["cards"]=[
 Q("p-kemas",3.42,4.7,"kelas-kemas.jpg","1. Kelas dikemas?"),
 Q("p-jadual",4.86,6.28,"jadual.jpg","2. Jadual dibuat?"),
 Q("p-hiasan",6.5,7.8,"kelas-cantik.jpg","3. Hiasan kelas?"),
 T("t-belum",8.04,9.46,"Yang terakhir","Belum Ada?","dinding masih kosong…"),
 T("title-main",11.14,13.82,"Kenalkan","Set Keceriaan Kelas","edisi 2027"),
 F("f-design",13.96,17.25,"pilihan43.jpg","43 design","siap dicetak, tinggal pilih",pos="50% 12%",panelW=560,panelH=470),
 F("f-item",22.5,23.84,"set-ocean.jpg","8 item","lengkap dalam satu set",pos="50% 50%",panelW=500,panelH=490),
 T("t-kalis",23.9,26.95,"Bahan tebal","Kalis Air!","PVC tarpaulin · tahan lasak"),
 F("f-yuran",27.04,30.5,"kelas-murid.jpg","RM2–3","yuran kelas atau duit sendiri",pos="60% 50%",panelW=643,panelH=440),
 Q("p-tanggung",30.6,33.85,"murid-aktif.jpg","Lebih bertanggungjawab","50% 40%"),
 {"id":"cta","kind":"cta","in":c(34.16),"buttonAt":c(34.3),"pulseAt":c(37.22),"kicker":"Keceriaan Kelas 2027","title":"Kelas Ceria!","by":"murid teruja · cikgu meroket","button":"Klik beg kuning"}]
W=lambda t,v=.25:{"file":"whoosh.mp3","at":t,"lead":.13,"dur":.57,"vol":v}
P=lambda t,v=.3:{"file":"pop.mp3","at":t,"lead":.1,"dur":.72,"vol":v}
I=lambda t,v=.3:{"file":"impact-bass-1.mp3","at":t,"lead":.04,"dur":2.1,"vol":v}
E["sfx"]=[W(0,.22),W(H[1],.2),I(H[2]+.05,.3),
 *[f(c(t+o)) for t in (3.42,4.86,6.5) for f,o in ((W,0),(P,.2))],
 I(c(8.04),.32),W(c(9.52)),W(c(11.14)),I(c(11.16)),{"file":"sparkle.mp3","at":c(11.3),"dur":1.8,"vol":.25},W(c(13.96)),P(c(14.1)),
 *[f(c(t)) for t in (17.36,18.4,20.1,21.62) for f in (P,)],W(c(18.42),.2),W(c(20.12),.2),W(c(21.64),.2),P(c(22.6)),
 W(c(23.9)),P(c(24.0)),W(c(27.04)),P(c(27.2)),W(c(30.6)),P(c(30.75)),W(c(34.16)),P(c(34.36),.35),W(c(37.22)),I(c(37.22),.32)]
json.dump(E,open(os.path.join(R,"edit.json"),"w"),ensure_ascii=False,indent=1)
os.system(f"python3 {R}/../toolkit/make_edl.py {R}")
E=json.load(open(os.path.join(R,"edit.json")))
f=lambda t:round(round(t*30)/30,4)
st,t=[],0
for s in E["edl"]: st.append(t); t=f(t+f(f(s["out"])-f(s["in"])))
assert abs(st[1]-H[1])<.002 and abs(st[2]-H[3])<.002,st[:4]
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
