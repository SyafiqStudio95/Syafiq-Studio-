# one shot -> 1080x1920/30fps mp4 with an exact frame count.  shot.py idx
import sys,json,subprocess,os,cv2,numpy as np
from PIL import Image,ImageOps
S=json.load(open('shots.json'));i=int(sys.argv[1]);s=S[i];n=s['n'];out=f'clean/{i:02d}.mp4'
enc=['-an','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-r','30','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-y',out]
if 'photo' in s:
    im=np.array(ImageOps.exif_transpose(Image.open(f"src/IMG_20251103_{s['photo']}.jpg")).convert('RGB'));H,W=im.shape[:2]
    f=min(W/1080,H/1920)                     # source px per output px at cover
    pre=cv2.GaussianBlur(im,(0,0),max(.01,.35*(f/ max(s['z0'],s['z1'])))) if f/max(s['z0'],s['z1'])>1.2 else im
    p=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv']+enc,stdin=subprocess.PIPE)
    for k in range(n):
        u=k/max(1,n-1);z=s['z0']*(s['z1']/s['z0'])**u;c=[s['c0'][j]+(s['c1'][j]-s['c0'][j])*u for j in(0,1)]
        g=f/z;cx=min(max(c[0]*W,540*g),W-540*g);cy=min(max(c[1]*H,960*g),H-960*g)
        M=np.array([[g,0,cx-540*g],[0,g,cy-960*g]],np.float32)
        p.stdin.write(cv2.warpAffine(pre,M,(1080,1920),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP).tobytes())
    p.stdin.close();sys.exit(p.wait())
sp=s.get('sp',1);need=n/30*sp+.1;src=f"src/VID_20251103_{s['v']}.mp4";trf=f'clean/{i}.trf'
base='scale=1080:1920:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709'
inp=['ffmpeg','-v','error','-threads','2','-ss',str(s['in']),'-t',f'{need:.3f}','-i',src]
subprocess.run(inp+['-vf',f'{base},vidstabdetect=shakiness=6:accuracy=9:result={trf}','-f','null','-'],check=True)
subprocess.run(inp+['-vf',f"{base},vidstabtransform=input={trf}:smoothing=24:optzoom=1:interpol=bicubic,unsharp=5:5:.4,setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop=-1:stop_mode=clone",'-frames:v',str(n)]+enc,check=True)
