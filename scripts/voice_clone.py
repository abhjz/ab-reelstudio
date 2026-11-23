#!/usr/bin/env python3
"""Generate narration in a cloned voice with a local VoiceStudio server.

  voice_clone.py --sample sample.wav --lines lines.txt --out ./vo [--plain plain.txt]
                 [--lang ar] [--seeds 7,8,9,10] [--speed 0.9] [--steps 32] [--url http://localhost:3900]

lines.txt: one short sentence per line (text sent to the generator).
--plain:   same number of lines, plain text used only to score each take with Whisper
           (optional; needs mlx_whisper or faster_whisper, otherwise the first take is kept).
Writes c1.wav ..., vo_raw.wav (24 kHz mono, 0.25 s gaps) and tts_check.json.
Local only: nothing leaves the machine. One request at a time (parallel calls hang the app).
"""
import argparse, difflib, json, os, re, subprocess, sys, urllib.request

def health(url):
    try:
        with urllib.request.urlopen(url + "/health", timeout=5) as r:
            return b'"ok"' in r.read()
    except Exception:
        return False

def norm(s):
    s = re.sub(r"[ً-ْٰـ]", "", s)
    s = re.sub(r"[أإآ]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    return [w for w in (re.sub(r"[^ء-ي0-9a-zA-Z]", "", x) for x in s.lower().split()) if w]

def transcriber(lang):
    try:
        import mlx_whisper
        return lambda p: mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language=lang)["text"]
    except Exception:
        pass
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("large-v3", compute_type="int8")
        return lambda p: " ".join(s.text for s in m.transcribe(p, language=lang)[0])
    except Exception:
        return None

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--sample", required=True); a.add_argument("--lines", required=True)
    a.add_argument("--out", required=True); a.add_argument("--plain")
    a.add_argument("--lang", default="ar"); a.add_argument("--seeds", default="7,8,9,10")
    a.add_argument("--speed", default="0.9"); a.add_argument("--steps", default="32")
    a.add_argument("--url", default="http://localhost:3900"); a.add_argument("--good", type=float, default=0.85)
    o = a.parse_args()
    if not os.path.isfile(o.sample): sys.exit("Sample not found: " + o.sample)
    if not health(o.url): sys.exit("VoiceStudio is not running at %s. Open the app (macOS: open -a VoiceStudio) and wait for it to finish loading." % o.url)
    lines = [l.strip() for l in open(o.lines, encoding="utf-8") if l.strip()]
    plain = [l.strip() for l in open(o.plain, encoding="utf-8") if l.strip()] if o.plain else None
    if plain is not None and len(plain) != len(lines): sys.exit("--plain must have the same number of lines as --lines")
    sample = os.path.abspath(o.sample)
    os.makedirs(o.out, exist_ok=True); os.chdir(o.out)
    stt = transcriber(o.lang) if plain else None
    report = []
    for i, line in enumerate(lines, 1):
        best = (-1.0, None, "")
        for seed in [s for s in o.seeds.split(",") if s]:
            out = "c%d_s%s.wav" % (i, seed)
            r = subprocess.run(["curl", "-s", "-m", "900", "-X", "POST", o.url + "/generate", "-F", "text=" + line,
                                "-F", "language=" + o.lang, "-F", "speed=" + o.speed, "-F", "num_step=" + o.steps,
                                "-F", "seed=" + seed, "-F", "ref_audio=@" + sample, "-o", out])
            if r.returncode or not os.path.isfile(out): sys.exit("Generation failed on line %d" % i)
            head = open(out, "rb").read(4)
            if head != b"RIFF":
                msg = open(out, encoding="utf-8", errors="replace").read()[:300]
                sys.exit("VoiceStudio refused line %d: %s\n(model_licence_required = accept the model licences in the app's Model Catalogue yourself.)" % (i, msg))
            if not stt:
                best = (1.0, out, ""); break
            hyp = stt(out)
            sc = difflib.SequenceMatcher(None, norm(plain[i - 1]), norm(hyp)).ratio()
            if sc > best[0]: best = (sc, out, hyp)
            if sc >= o.good: break
        os.replace(best[1], "c%d.wav" % i)
        for f in os.listdir("."):
            if re.fullmatch(r"c%d_s\d+\.wav" % i, f): os.remove(f)
        report.append({"i": i, "score": round(best[0], 2), "text": line, "heard": best[2].strip()})
        print(i, round(best[0], 2), best[2].strip(), flush=True)
    json.dump(report, open("tts_check.json", "w"), ensure_ascii=False, indent=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.25", "gap.wav"], check=True)
    with open("list.txt", "w") as f:
        for i in range(1, len(lines) + 1):
            f.write("file 'c%d.wav'\n" % i + ("file 'gap.wav'\n" if i < len(lines) else ""))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-ar", "24000", "-ac", "1", "vo_raw.wav"], check=True)
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "vo_raw.wav"]).decode().strip()
    low = [r["i"] for r in report if r["score"] < 0.8 and stt]
    print("vo_raw.wav %ss" % dur + ("; re-check lines: %s" % low if low else ""))

if __name__ == "__main__":
    main()
