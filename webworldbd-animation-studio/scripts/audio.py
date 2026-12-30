#!/usr/bin/env python3
"""হালকা music ও transition SFX বানিয়ে ভিডিওতে যোগ করে; --voice দিলে ducking সহ mix করে।"""
import argparse, json, pathlib, subprocess, tempfile, wave
import numpy as np

SR = 48000

def tone(freq, dur):
    t = np.arange(int(SR * dur)) / SR
    return np.sin(2 * np.pi * freq * t), t

def bed(project):
    total = sum(s["duration"] for s in project["scenes"])
    x = np.zeros(int(SR * total))
    def add(sig, at):
        i = int(at * SR)
        n = min(len(sig), len(x) - i)
        if n > 0:
            x[i:i + n] += sig[:n]
    chords = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    for k, at in enumerate(np.arange(0, total, 2.4)):
        for f in chords[k % 4]:
            s, t = tone(f, 2.4)
            add(0.07 * s * np.minimum(1, t / 0.3) * np.minimum(1, (2.4 - t) / 0.5), at)
    rng = np.random.default_rng(1)
    start = 0.0
    for scene in project["scenes"]:
        noise = rng.standard_normal(int(SR * 0.35))
        noise = np.convolve(noise, np.ones(24) / 24, "same")
        add(0.45 * noise * np.sin(np.linspace(0, np.pi, len(noise))) ** 2, max(0, start - 0.15))
        for i in range(len(scene.get("items", []))):
            s, t = tone(660 + 90 * i, 0.12)
            add(0.3 * s * np.exp(-t * 30), start + 0.55 + i * 0.35)
        start += scene["duration"]
    fade = min(len(x), SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    return np.clip(x, -1, 1), total

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("video")
    ap.add_argument("--voice")
    ap.add_argument("--out", default="final.mp4")
    a = ap.parse_args()
    x, total = bed(json.loads(pathlib.Path(a.project).read_text(encoding="utf-8")))
    with tempfile.TemporaryDirectory() as tmp:
        wav = f"{tmp}/bed.wav"
        with wave.open(wav, "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
            f.writeframes((x * 32767).astype(np.int16).tobytes())
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", a.video, "-i", wav]
        if a.voice:
            cmd += ["-i", a.voice]
            graph = ("[2:a]aresample=48000,loudnorm=I=-13:TP=-1.5,apad,asplit[v][key];"
                     "[1:a]volume=0.5[m];[m][key]sidechaincompress=threshold=0.03:ratio=8[d];"
                     "[v][d]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.9:level=false[a]")
        else:
            graph = "[1:a]loudnorm=I=-18:TP=-1.5[a]"
        cmd += ["-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-t", str(total), a.out]
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()
