import json,sys
sys.path.insert(0,"tools")
from retime import film
W=lambda t,v=.22:dict(file="whoosh.mp3",at=t,lead=.13,dur=.57,vol=v)
Pp=lambda t:dict(file="pop.mp3",at=t,lead=.1,dur=.72,vol=.26)
I=lambda t,v=.3:dict(file="impact-bass-1.mp3",at=t,lead=.04,dur=2.1,vol=v)
caps=[(3.0,3.55,"bandar *Isparta,*"),(3.58,5.65,"yang terkenal dengan|*bunga* *ros.*"),(5.8,7.15,"Destinasi kami ialah"),(7.2,8.3,"*Sagalassos,*"),(8.5,9.5,"sebuah kota purba"),(9.56,10.6,"yang *tersembunyi*"),(10.66,12.0,"di Pergunungan Taurus."),
(12.32,14.15,"Jaraknya kira-kira|*40* *kilometer,*"),(14.26,16.6,"atau hampir|*satu* *jam* memandu,"),(16.82,18.3,"merentasi jalan berbukit"),(18.32,19.7,"dan pemandangan desa"),(19.74,20.7,"yang *mendamaikan.*"),
(21.8,23.2,"Setibanya di pintu masuk,"),(23.32,25.1,"kami mendaftar dan|membeli *tiket.*"),(25.28,26.45,"Bagi pelawat asing,"),(26.56,28.2,"harganya *lapan* *euro* seorang."),(28.6,29.2,"Sekarang,"),(29.36,31.0,"mari kita melangkah|ke *masa* *lalu!*"),
(32.0,33.0,"Sagalassos pernah menjadi"),(33.5,34.95,"antara kota *terkaya*"),(35.0,36.2,"di wilayah Pisidia."),(36.42,39.5,"Pada tahun *333*|sebelum Masihi,"),(39.72,41.3,"*Alexander* *Agung* menawannya."),(41.6,42.3,"Kemudian,"),(42.4,43.8,"di bawah *empayar* *Rom,*"),(43.88,45.25,"kota ini berkembang pesat"),(45.32,47.3,"dan terkenal dengan|hasil *pertanian*"),(47.36,49.1,"serta *tembikar* *merahnya.*"),
(50.17,51.25,"Di sini berdirinya"),(51.3,53.3,"*Air* *Pancut* *Antonine*|yang megah,"),(53.38,55.4,"dengan air yang|kembali *mengalir.*"),(55.56,56.45,"Ada juga teater"),(56.48,59.2,"yang mampu memuatkan|*9,000* penonton,"),(59.46,60.7,"*Perpustakaan* *Neon,*"),(60.76,61.65,"tempat mandian *Rom,*"),(61.7,63.8,"serta *dataran* *kota*|yang luas."),
(64.83,65.6,"Namun…"),(65.84,66.75,"*gempa* *bumi,*"),(66.84,67.72,"wabak penyakit"),(67.78,69.3,"dan kemerosotan ekonomi"),(69.38,71.7,"akhirnya memaksa|penduduknya *pergi*"),(71.76,73.0,"pada abad *ketujuh.*"),
(73.81,74.6,"Hari ini,"),(74.7,76.9,"Sagalassos masih|*teguh* *berdiri,*"),(77.08,78.85,"setia menceritakan|*kisahnya.*")]
C=[]
for a,b,t in caps:
    ps=t.split("|");n=sum(map(len,ps));q=a
    for p in ps: e=q+(b-a)*len(p)/n; C.append([round(q,2),round(e,2),p]); q=e
pl=lambda i,a,b,k,t,s,**x:dict(id=i,kind="place",**{"in":a,"out":b},kicker=k,title=t,sub=s,**x)
E=dict(sources={"c1":"assets/video/c1.mp4"},
grade=dict(note="Syafiq Studio Cinematic: Anatolia LUT (honey marble, teal shadows, steel sky, autumn gold) + soft contrast, vignette, fine grain",
 base=dict(intensity=1,adjust=dict(contrast=.06,highlights=-.12,shadows=.09,whites=0,blacks=-.03,vibrance=.08,saturation=0),details=dict(vignette=.22,vignetteFeather=.7,grain=.04)),
 exposure={"c1":.12},bakedLut="grading/teal-amber.cube"),
hook=dict(overVoice=True,clips=[{"src":"c1","in":i,"out":i+1} for i in (0,1,2)],lines=[
 dict(text="KOTA PURBA",style="kicker",y=600,**{"in":.1,"out":1.76}),dict(text="yang tersembunyi",style="question",y=680,**{"in":.3,"out":1.76}),
 dict(text="DI PERGUNUNGAN",style="kicker",y=600,**{"in":1.8,"out":2.7}),dict(text="Türkiye",style="slam",y=680,**{"in":1.85,"out":2.7})]),
edl=[{"src":"c1","in":0,"out":79.5,"a":0,"b":79,"z":1.0,"note":"Voice-over penuh; montaj 41 syot dalam shots.json"}],
captions=C,tail={"src":"c1","in":79.5,"dur":.5,"hold":True},
cards=[dict(id="title-main",kind="title",**{"in":7.15,"out":12.2},kicker="Pergunungan Taurus",title="Sagalassos",sub="kota purba yang tersembunyi",y=330),
 dict(id="jalan",kind="chapter",**{"in":12.4,"out":21.0},num="",name="Isparta ke Sagalassos",tag="Perjalanan pagi",nodes=[dict(at=12.85,label="Isparta",sub="mula"),dict(at=13.4,label="40 km",sub="jarak"),dict(at=15.32,label="± 1 jam",sub="memandu")]),
 dict(id="sejarah",kind="chapter",**{"in":36.4,"out":47.2},num="",name="Jejak Sejarah",tag="Wilayah Pisidia",nodes=[dict(at=37.1,label="333 SM",sub="Alexander Agung"),dict(at=42.9,label="Empayar Rom",sub="kota berkembang")]),
 pl("t-pancut",51.25,55.45,"01","Air Pancut Antonine","airnya kembali mengalir"),pl("t-teater",56.05,59.35,"02","Teater","9,000 penonton"),
 pl("t-neon",59.42,60.68,"03","Perpustakaan Neon",""),pl("t-mandian",60.72,61.68,"04","Mandian Rom",""),pl("t-dataran",61.75,64.3,"05","Dataran Kota",""),
 dict(id="abad",kind="title",**{"in":71.72,"out":73.48},kicker="Ditinggalkan",title="Abad ke-7",sub="penduduknya pergi",y=330),
 dict(id="penutup",kind="title",**{"in":77.02,"out":80.0},kicker="Ağlasun, Burdur",title="Sagalassos",sub="Vlog Türkiye oleh Syafiq Studio",y=330,hold=True)],
sfx=[I(.04,.24),W(1),W(2),I(2.05,.24),W(3),I(7.2,.26),W(12.3),Pp(12.85),Pp(13.4),Pp(15.32),W(21.2),W(32),W(36.4),Pp(37.1),I(39.72,.24),Pp(42.9),W(49.9),dict(file="sparkle.mp3",at=51.3,dur=1.8,vol=.2),W(55.5),W(59.4),W(60.7),W(61.7),I(64.8,.3),W(73.5),I(77.05,.26)])
# ---- raw-take times -> film times, then the location section (times from take e)
for c in E["cards"]:
    c["in"],c["out"]=film(c["in"]),(80.0 if c["out"]==80 else film(c["out"]))
    for n in c.get("nodes",[]): n["at"]=film(n["at"])
E["captions"]=[[film(a),film(b),p] for a,b,p in C]
for x in E["sfx"]: x["at"]=film(x["at"])
e=lambda t:film(t,"e")
loc=[(.16,1.5,"*Sagalassos* terletak"),(1.52,2.68,"di daerah *Ağlasun,*"),(2.72,3.85,"wilayah *Burdur,*"),(4.12,5.24,"antara tarikan bersejarah"),(5.28,6.58,"yang *wajib* *dilawati*"),(6.64,7.6,"di *Türkiye!*")]
E["captions"]=sorted(E["captions"]+[[e(a),e(b),p] for a,b,p in loc])
E["cards"][2:2]=[pl("lokasi",e(1.4),e(3.95),"Lokasi","Ağlasun, Burdur","barat daya Türkiye"),pl("tarikan",e(4.1),e(7.6),"Tarikan bersejarah","Wajib dilawati","Senarai Sementara UNESCO, 2009")]
E["sfx"]+=[W(e(.1)),Pp(e(1.6)),W(e(4.0)),I(e(5.6),.2)]
H=[film(i) for i in (0,1,2,3)]
E["hook"]["clips"]=[{"src":"c1","in":H[i],"out":H[i+1]} for i in range(3)]
E["edl"][0]["note"]="Voice-over penuh; montaj 45 syot dalam shots.json"
json.dump(E,open("edit.json","w"),ensure_ascii=False,indent=1);print(len(C),"captions")
