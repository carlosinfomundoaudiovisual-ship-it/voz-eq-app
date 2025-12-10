from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pyrnnoise import RNNoise
import librosa, soundfile as sf, numpy as np, uuid, os
from pathlib import Path

app=FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])

BASE=Path(__file__).parent
UPLOAD=BASE/"uploads"; OUTPUT=BASE/"outputs"
UPLOAD.mkdir(exist_ok=True); OUTPUT.mkdir(exist_ok=True)

def apply_eq_fft(y,sr):
    y=y.astype(np.float64)
    S=np.fft.rfft(y); freqs=np.fft.rfftfreq(len(y),1/sr)
    g=np.ones_like(freqs)
    g[freqs<80]*=0.5
    mask=(freqs>=2000)&(freqs<=4000); g[mask]*=1.6
    g[freqs>=8000]*=1.2
    y_eq=np.fft.irfft(S*g, n=len(y))
    m=np.max(np.abs(y_eq)); 
    if m>1: y_eq=y_eq/m
    return y_eq.astype(np.float32)

@app.post("/procesar")
async def procesar(file:UploadFile=File(...)):
    job=str(uuid.uuid4())
    orig=UPLOAD/f"{job}.wav"
    with orig.open("wb") as f: f.write(await file.read())
    y,_=librosa.load(orig, sr=48000, mono=True)
    tmp=UPLOAD/f"{job}_48k.wav"; sf.write(tmp,y,48000)
    den=UPLOAD/f"{job}_den.wav"
    rn=RNNoise(sample_rate=48000)
    for _ in rn.denoise_wav(str(tmp), str(den)): pass
    y2,sr2=librosa.load(den, sr=None, mono=True)
    final=OUTPUT/f"{job}_processed.wav"
    sf.write(final, apply_eq_fft(y2,sr2), sr2)
    return JSONResponse({"url":f"/download/{final.name}"})

@app.get("/download/{f}")
def dl(f:str):
    p=OUTPUT/f
    return FileResponse(p, filename=f)