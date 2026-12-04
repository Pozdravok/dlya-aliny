"""Original 40-second winter waltz: celesta, soft strings, harp. No samples."""
from pathlib import Path
import numpy as np,wave,subprocess,json
B=Path(__file__).parent;sr=44100;beat=60/72;bar=3*beat;length=16*bar;n=round(length*sr)
mix=np.zeros((n,2),dtype=np.float64)
def hz(m):return 440*2**((m-69)/12)
def add(note,start,dur,kind='bell',amp=.1,pan=0):
 t=np.arange(round(dur*sr))/sr;f=hz(note)
 if kind=='bell':
  env=(1-np.exp(-t/.008))*np.exp(-t/1.1)
  y=(np.sin(2*np.pi*f*t)+.26*np.sin(2*np.pi*f*2*t)*np.exp(-t/.35)+.12*np.sin(2*np.pi*f*3*t)*np.exp(-t/.16))*env
 elif kind=='pad':
  env=np.minimum(t/.45,1)*np.minimum(np.maximum((dur-t)/.55,0),1)
  y=(np.sin(2*np.pi*f*t+.005*np.sin(2*np.pi*.3*t))+.25*np.sin(2*np.pi*f*2.002*t)+.10*np.sin(2*np.pi*f*3*t))*env*(.96+.04*np.cos(2*np.pi*.7*t))
 else:
  env=(1-np.exp(-t/.005))*np.exp(-t/.42);y=(np.sin(2*np.pi*f*t)+.14*np.sin(2*np.pi*f*2*t))*env
 y*=amp;idx=(round(start*sr)+np.arange(len(t)))%n
 mix[idx,0]+=y*np.sqrt((1-pan)/2);mix[idx,1]+=y*np.sqrt((1+pan)/2)
chords=[[50,57,62,66],[47,54,59,62],[43,55,59,62],[45,57,61,64],[50,57,62,66],[42,54,57,61],[43,55,59,62],[45,57,61,64]]
melody=[[74,78,81,78],[76,78,74,73],[71,74,78,74],[73,74,71,69],[71,74,79,78],[76,74,71,74],[73,76,81,79],[78,76,73,69],[74,78,81,86],[83,81,78,76],[78,81,85,81],[78,76,73,69],[71,74,79,78],[76,74,71,74],[73,76,78,76],[73,69,76,73]]
for b in range(16):
 chord=chords[b//2];st=b*bar
 for k,m in enumerate(chord):add(m,st-.12,bar+.48,'pad',.022,(-.35 if k%2 else .35))
 add(chord[0]-12,st,bar,'pad',.022,0)
 for k,m in enumerate(chord[1:]):add(m+12,st+(k*.5+.5)*beat,1.8,'harp',.023,(-.45 if k%2 else .45))
 for k,(m,offset) in enumerate(zip(melody[b],[0,1,1.5,2])):add(m,st+offset*beat,2.4,'bell',.080 if k==0 else .058,(-.22 if b%2 else .22))
# Short, low-level stereo reflections create a warm room without a harsh tail.
dry=mix.copy()
for delay,gain in [(.11,.12),(.23,.075),(.37,.04)]:mix+=np.roll(dry,round(delay*sr),axis=0)*gain
mix*=.77/np.max(np.abs(mix));assert np.isfinite(mix).all() and np.max(np.abs(mix))<.8
temp=B/'qa';temp.mkdir(exist_ok=True);wav=temp/'winter-waltz.wav'
with wave.open(str(wav),'wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-i',str(wav),'-c:a','libmp3lame','-b:a','160k','-metadata','title=Winter fairytale','-metadata','artist=Marsel Studio',str(B/'assets/winter-fairytale.mp3')],check=True)
print(json.dumps({'seconds':length,'peak':float(np.max(np.abs(mix))),'size':(B/'assets/winter-fairytale.mp3').stat().st_size}))
