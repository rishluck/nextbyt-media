# Original festive music bed: celesta/bell melody, warm pad, sleigh shaker. Usage: python3 xmas_music.py out.wav seconds
import numpy as np, sys, wave
out=sys.argv[1]; dur=float(sys.argv[2]); sr=44100; n=int(sr*dur); t=np.arange(n)/sr
bpm=96; beat=60/bpm; hz=lambda m:440*2**((m-69)/12)
mix=np.zeros(n)
def add(s,sig):
    e=min(n,s+len(sig));
    if s<n: mix[s:e]+=sig[:e-s]
def bell(m,L=1.6,amp=.18):
    tt=np.arange(int(L*sr))/sr; f=hz(m)
    return amp*(np.sin(2*np.pi*f*tt)*np.exp(-tt*3)+.45*np.sin(2*np.pi*f*2.0*tt)*np.exp(-tt*5)+.25*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt*8)+.12*np.sin(2*np.pi*f*4.2*tt)*np.exp(-tt*12))
chords=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,67]]  # Cmaj7 Am7 Fmaj7 G
bar=beat*4
for i in range(int(dur/bar)+1):
    s=int(i*bar*sr); L=int((bar+.4)*sr); tt=np.arange(L)/sr; env=np.minimum(1,tt/.5)*np.exp(-tt*.35)
    sig=np.zeros(L)
    for m in chords[i%4]: f=hz(m); sig+=.035*env*(np.sin(2*np.pi*f*tt)+.25*np.sin(2*np.pi*2*f*tt))
    sig+=.08*env*np.sin(2*np.pi*hz(chords[i%4][0]-24)*tt)
    add(s,sig)
# original melody (scale degrees over chords), eighth-note grid
mel=[76,79,83,79, 76,74,72,None, 72,76,79,76, 74,72,69,None, 69,72,77,76, 74,72,69,72, 71,74,79,77, 76,74,71,None]
for j,m in enumerate(mel*2):
    st=j*beat/2
    if st>=dur-1.2: break
    if m: add(int(st*sr),bell(m,amp=.13 if j%2 else .17))
# sleigh shaker
rng=np.random.default_rng(4); L=int(.06*sr); nz=np.diff(rng.normal(0,1,L),prepend=0)*np.exp(-np.arange(L)/sr*70)
for j in range(int(dur/(beat/2))):
    if j*beat/2<1.0: continue
    add(int(j*beat/2*sr),(.05 if j%2 else .03)*nz)
fi=int(.6*sr); fo=int(2.0*sr); mix[:fi]*=np.linspace(0,1,fi); mix[-fo:]*=np.linspace(1,0,fo)
# simple reverb
d=int(.09*sr); r=mix.copy()
for k,g in [(1,.35),(2,.2),(3,.12),(5,.06)]: r[k*d:]+=g*mix[:-k*d]
r=np.tanh(r*1.1); r/=np.max(np.abs(r))*1.12
st=np.stack([r,np.roll(r,int(.015*sr))],1)
with wave.open(out,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes())
