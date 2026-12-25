import sys,subprocess;sys.path.insert(0,'/home/user/Syafiq-Studio-/sagalassos-vlog/tools')
from retime import *
def lufs(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(o.split('I:')[-1].split()[0])
g=lufs('vo/c.mp3')-lufs('vo/e.mp3');print('tempo',round(S,3),'line gain dB',round(g,1))
fc=[];lab=''
for i,(k,a,b) in enumerate(PIECES):
    if i: fc.append(f"aevalsrc=0:s=44100:d={GAP*S:.4f}[g{i}]");lab+=f"[g{i}]"
    n,v=(0,0) if k=='c' else (1,g)
    fc.append(f"[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono,volume={v:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={b-a-.03:.3f}:d=0.03[p{i}]");lab+=f"[p{i}]"
fc.append(f"{lab}concat=n={2*len(PIECES)-1}:v=0:a=1,rubberband=tempo={S:.5f}:pitchq=quality:formant=preserved,highpass=f=60,loudnorm=I=-16:TP=-2:LRA=11,aresample=48000,apad,atrim=0:80[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo/c.mp3','-i','vo/e.mp3','-filter_complex',';'.join(fc),'-map','[o]','-ac','1','vo/vo.wav'],check=True)
print([(k,round(t,2)) for k,_,_,t in OUT])
