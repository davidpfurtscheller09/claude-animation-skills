import sys, json, subprocess, numpy as np, soundfile as sf, sherpa_onnx
M='/tmp/claude-0/-home-user/b29c5294-f3e9-5985-a1a4-52dd67226f3c/scratchpad/asr/sherpa-onnx-whisper-small/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'small-encoder.int8.onnx',decoder=M+'small-decoder.int8.onnx',tokens=M+'small-tokens.txt',language='de',task='transcribe',num_threads=4)
def segs(path,gap=0.12,thr='-35dB'):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af',f'silencedetect=n={thr}:d={gap}','-f','null','-'],capture_output=True,text=True).stderr
    import re
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
    s=[];cur=0.0
    for a,b in zip(st,en):
        if a-cur>0.05: s.append((cur,a))
        cur=b
    if dur-cur>0.05: s.append((cur,dur))
    return s
res={}
for name in sys.argv[1:]:
    x,sr=sf.read(name+'.16k.wav',dtype='float32'); res[name]=[]
    for a,b in segs(name+'.mp3'):
        st=rec.create_stream(); st.accept_waveform(sr,x[int(max(0,a-.05)*sr):int((b+.05)*sr)]); rec.decode_stream(st)
        res[name].append([round(a,3),round(b,3),st.result.text.strip()]); print(name,f'{a:6.2f}-{b:6.2f}',st.result.text.strip(),flush=True)
json.dump(res,open('asr.json','w'),ensure_ascii=False,indent=1)
