"""python3 dinle.py ses16k.wav : sesi yaziya doker. Kurulum: pip install sherpa-onnx; model: github.com/k2-fsa/sherpa-onnx surumlerinden sherpa-onnx-whisper-small, MODEL degiskeni o klasor"""
import sys,os
import sherpa_onnx as so,numpy as np,wave
w=wave.open(sys.argv[1]);a=np.frombuffer(w.readframes(w.getnframes()),'int16').astype('float32')/32768
d=os.environ['MODEL']+'/small-'
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.onnx',decoder=d+'decoder.onnx',tokens=d+'tokens.txt',language='tr',task='transcribe',num_threads=4)
# sessizlikte bol: 20 sn civari parcalar
SR=16000;i=0
while i<len(a):
    j=min(len(a),i+22*SR)
    if j<len(a):
        k=a[i+14*SR:j];e=np.convolve(np.abs(k),np.ones(3200)/3200,'same');j=i+14*SR+int(e.argmin())
    s=r.create_stream();s.accept_waveform(SR,a[i:j]);r.decode_stream(s);print(f'[{i/SR:5.1f}-{j/SR:5.1f}]',s.result.text.strip(),flush=True);i=j
