import json
E=json.load(open('edit.json'))
edl=E['edl']
def film(t):
    acc=0
    for s in edl:
        if s['in']-1e-6<=t<=s['out']+1e-6: return acc+t-s['in']
        acc+=s['out']-s['in']
    raise ValueError(t)
END=sum(s['out']-s['in'] for s in edl)
E['sources']={"c1":"assets/video/c1.mp4",**{f"a{i}":f"assets/video/a{i}.mp4" for i in range(1,9)}}
E['theme']={"fonts":[["Poppins","assets/fonts/Poppins-600.woff2",600],["Poppins","assets/fonts/Poppins-800.woff2",800],["Inter","assets/fonts/Inter-400.woff2",400],["Inter","assets/fonts/Inter-700.woff2",700]],
 "tokens":{"--ink":"#0b1a12","--paper":"#ffffff","--gold":"#ffd23f","--gold-deep":"#ffb400","--gold-hi":"#ffe45c","--btn-ink":"#1d1400","--ember":"#ff4f7b","--serif":"\"Poppins\", Arial, sans-serif","--sans":"\"Inter\", Arial, sans-serif","--em-style":"normal","--cap-right":"300px","--cta-size":"104px","--title-size":"112px","--slam-size":"124px","--hook-scrim":".45","--panel":"440px"}}
E['grade']={"note":"Bright classroom footage: teal-amber LUT keeps the dark-navy charts deep and the colour print lively; slightly darker peraturan clip lifted.",
 "base":{"intensity":1,"adjust":{"contrast":0.1,"highlights":-0.14,"shadows":0.08,"whites":0.02,"blacks":-0.03,"temperature":0.02,"vibrance":0.12,"saturation":0.03},"wheels":{"highlights":{"hue":45,"amount":0.04,"level":0}},"details":{"vignette":0.08,"vignetteFeather":0.75}},
 "exposure":{"c1":0,"a1":0,"a2":0.08,"a3":0.05,"a4":0,"a5":0,"a6":0,"a7":0,"a8":0},"bakedLut":"grading/teal-amber.cube"}
# hook ends where phrase 4 starts
hend=film(edl[3]['in'])
hd=round(hend/3,3)
E['hook']={"overVoice":True,"clips":[{"src":"a8","in":0.6,"out":round(0.6+hd,3)},{"src":"a7","in":0.8,"out":round(0.8+hd,3)},{"src":"a1","in":0.3,"out":round(0.3+hd,3)}],
 "lines":[{"text":"BELI UNTUK KELAS,","style":"kicker","y":560,"in":0.05,"out":round(hend-0.05,2)},
          {"text":"boleh claim ke?","style":"sub","y":630,"in":round(film(edl[1]['in'])+0.05,2),"out":round(film(edl[2]['in']),2)},
          {"text":"BOLEH!","style":"slam","y":700,"in":round(film(edl[2]['in'])+0.05,2),"out":round(hend-0.05,2)}]}
ov=[(edl[3]['in'],"a2",0.0),(6.18,"a6",0.0),(9.16,"a1",3.0),(11.34,"a3",0.4),(13.66,"a2",2.6),(16.48,"a3",3.4),(18.08,"a4",0.0),
    (22.34,"a5",0.3),(25.30,"a4",6.0),(26.88,"a5",3.0),(29.58,"a4",10.0),(32.62,"a5",5.5)]
O=[]
for i,(at,src,cin) in enumerate(ov):
    nxt=film(ov[i+1][0]) if i+1<len(ov) else END
    O.append({"mode":"full","src":src,"in":cin,"dur":round(nxt-film(at),3),"at":["c1",at]})
E['overlays']=O
E['tail']={"src":"a6","in":2.2,"dur":2.4}
c=lambda t:["c1",t]
E['cards']=[
 {"id":"title-main","kind":"title","in":c(3.66),"out":c(5.9),"kicker":"Untuk","title":"Set Keceriaan Kelas","sub":"edisi 2027","y":330},
 {"id":"t-invoice","kind":"title","in":c(6.22),"out":c(8.9),"kicker":"Boleh minta","title":"Invoice","sub":"untuk tujuan claim","y":420},
 {"id":"f-design","kind":"feature","in":c(9.18),"out":c(11.04),"image":"assets/images/pilihan43.jpg","pos":"50% 30%","stat":"43 design","label":"pilih tema kelas"},
 {"id":"f-item","kind":"feature","in":c(11.36),"out":c(13.36),"image":"assets/images/set-mjw.jpg","pos":"50% 55%","stat":"8 item","label":"lengkap satu set"},
 {"id":"f-kalis","kind":"feature","in":c(13.7),"out":c(16.32),"image":"assets/images/set-ocean.jpg","pos":"50% 50%","stat":"Kalis air","label":"tebal · tahan lasak"},
 {"id":"p-duit","kind":"photo","in":c(16.5),"out":c(17.96),"image":"assets/images/cikgu-murid.jpg","pos":"50% 40%","tag":"Duit sendiri"},
 {"id":"f-yuran","kind":"feature","in":c(18.1),"out":c(22.18),"image":"assets/images/senyum.jpg","pos":"50% 40%","stat":"RM2–3","label":"yuran keceriaan seorang"},
 {"id":"p-tanggung","kind":"photo","in":c(22.36),"out":c(24.72),"image":"assets/images/murid-aktif.jpg","pos":"50% 30%","tag":"Lebih bertanggungjawab"},
 {"id":"cta","kind":"cta","in":c(25.32),"buttonAt":c(25.5),"pulseAt":c(35.1),"kicker":"Keceriaan Kelas 2027","title":"Kelas Ceria!","by":"ready stock · hantar 1–2 hari","button":"Klik beg kuning"}]
S=[{"file":"whoosh.mp3","at":0.0,"dur":0.57,"vol":0.22},
   {"file":"impact-bass-1.mp3","at":round(film(edl[2]['in']),3),"lead":0.04,"dur":2.1,"vol":0.28}]
for i,o in enumerate(O):
    S.append({"file":"whoosh.mp3","at":o["at"],"lead":0.13,"dur":0.57,"vol":0.25})
for cd in E['cards']:
    if cd['kind'] in('photo','feature'): S.append({"file":"pop.mp3","at":cd["in"],"lead":0.1,"dur":0.72,"vol":0.3})
S+= [{"file":"impact-bass-1.mp3","at":c(3.66),"lead":0.04,"dur":2.1,"vol":0.3},{"file":"sparkle.mp3","at":c(3.8),"dur":1.8,"vol":0.25},
     {"file":"pop.mp3","at":c(25.9),"lead":0.1,"dur":0.72,"vol":0.35},{"file":"pop.mp3","at":c(28.2),"lead":0.1,"dur":0.72,"vol":0.3},{"file":"impact-bass-1.mp3","at":c(35.1),"lead":0.04,"dur":2.1,"vol":0.32}]
E['sfx']=S
json.dump(E,open('edit.json','w'),ensure_ascii=False,indent=1)
print('end',END,'hook',hend,[ (o['at'][1],o['dur']) for o in O])
