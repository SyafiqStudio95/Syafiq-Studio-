# Synthesise assets/sfx/sad-pad.mp3 and bell-toll.mp3 (original, no licence):
#   python3 tools/make_sad_sfx.py assets/sfx/sad-pad.mp3 assets/sfx/bell-toll.mp3
import numpy as np, subprocess, sys
SR=48000
def hz(n): return 440*2**((n-69)/12)
def tone(f, dur, harm=8, roll=1.6, vib=0.003, ph=0.0):
    t=np.arange(int(dur*SR))/SR
    v=1+vib*np.sin(2*np.pi*5.2*t+ph)
    out=np.zeros_like(t)
    for k in range(1,harm+1):
        out+=np.sin(2*np.pi*f*k*np.cumsum(v)/SR+ph*k)/k**roll
    return out
def env(n, a, r):
    e=np.ones(n); A=int(a*SR); R=int(r*SR)
    e[:A]=np.linspace(0,1,A)**1.5; e[-R:]*=np.linspace(1,0,R)**1.5; return e
L=15.0; N=int(L*SR); mix=np.zeros((N,2))
def add(sig, start, pan=0.0, g=1.0):
    s=int(start*SR); e=min(N, s+len(sig)); sig=sig[:e-s]*g
    mix[s:e,0]+=sig*(1-pan)/2*2**0.5/1.4; mix[s:e,1]+=sig*(1+pan)/2*2**0.5/1.4
chords=[(0.0,4.6,[50,53,57,62]),(4.0,4.1,[46,50,53,58]),(7.5,4.1,[43,46,50,55]),(11.0,4.0,[45,49,52,57])]
for st,du,notes in chords:
    for i,n in enumerate(notes):
        for d,p in ((-0.0018,-0.6),(0.0,0.0),(0.0019,0.6)):
            add(tone(hz(n)*(1+d),du,harm=7,roll=1.9,ph=i+d*900)*env(int(du*SR),1.3,1.4),st,pan=p,g=0.05)
# low drone D2
add(tone(hz(38),L,harm=4,roll=2.2,vib=0.0)*env(N,2.5,3.5),0,g=0.10)
# descending cello-like line
for st,du,n in ((1.0,3.2,69),(4.3,3.2,67),(7.7,3.3,65),(11.1,3.6,64)):
    add(tone(hz(n),du,harm=10,roll=1.3,vib=0.006)*env(int(du*SR),0.8,1.6),st,pan=0.1,g=0.07)
# simple reverb: feedback combs
out=mix.copy()
for dly,g in ((0.0297,0.75),(0.0371,0.72),(0.0411,0.7),(0.0437,0.68)):
    D=int(dly*SR); buf=np.zeros_like(mix)
    for c in range(2):
        y=np.zeros(N); x=mix[:,c]
        for i in range(0,N,D):
            seg=x[i:i+D]+ (y[i-D:i-D+len(x[i:i+D])]*g if i>=D else 0)
            y[i:i+len(seg)]=seg
        buf[:,c]=y
    out+=buf*0.12
out*=env(N,2.0,3.0)[:,None]
out/=np.abs(out).max()/0.8
pcm=(out*32767).astype(np.int16).tobytes()
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","2","-i","-","-af","lowpass=f=5000","-b:a","192k",sys.argv[1]],input=pcm,check=True)
# bell toll
T=6.0; n=int(T*SR); t=np.arange(n)/SR; b=np.zeros(n)
for r,a,d in ((0.5,0.5,4.5),(1.0,1.0,3.5),(1.19,0.6,2.5),(1.56,0.35,2.0),(2.0,0.3,1.6),(2.74,0.2,1.0),(3.0,0.12,0.8)):
    b+=a*np.sin(2*np.pi*hz(50)*r*t)*np.exp(-t/d)
b*=np.minimum(1,t/0.004); b/=np.abs(b).max()/0.8
pcm=np.repeat((b*32767).astype(np.int16)[:,None],2,1).tobytes()
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","2","-i","-","-af","aecho=0.8:0.7:60|130:0.35|0.2","-b:a","192k",sys.argv[2]],input=pcm,check=True)
