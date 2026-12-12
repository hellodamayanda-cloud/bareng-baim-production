"""Editing & final render BB-S01E01: concat klip, mix audio, subtitle ASS, overlay BERSAMBUNG."""
import sys, json, subprocess, os
CLIPS, AUD, OUTMP4 = sys.argv[1], sys.argv[2], sys.argv[3]
WORK = os.path.dirname(OUTMP4); os.makedirs(WORK, exist_ok=True)
ORDER = ["S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08"]   # 3,5,6,6,7,8,7,3 dtk = 45
meta = json.load(open(f"{AUD}/dialog/dialog.json"))
DIALOG_AT = {"S01": 0.4, "S02": 3.8, "S03": 8.8, "S04": 17.35, "S05": 20.6, "S06": 27.5, "S06n": 30.5, "S07": 38.0}
SFX = [("goat_bleat", 2.3, 0.55), ("goat_chew", 14.0, 0.8), ("whoosh", 16.9, 0.5), ("goat_bleat", 25.0, 0.45),
       ("rooster_crow", 35.3, 0.7), ("whoosh", 37.5, 0.4), ("sting", 42.0, 0.5)]
SUB = {"S01": "Kok jemput Baim pakai kambing?", "S02": "Ini mobil sultan!", "S03": "♪ Selamaaat dataaang Baaaim! ♪",
       "S04": "Abang! Mobilnya dimakan!", "S05": "Yaaah! Mobil aku!", "S06": "Udah, Baim jalan aja.",
       "S06n": "Hahaha!", "S07": "Ini siapa lagi?"}

# concat
lst = f"{WORK}/concat.txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(CLIPS)}/{s}.mp4'\n" for s in ORDER))
# ASS subtitle
def ts(x): h = int(x//3600); m = int(x % 3600//60); s = x % 60; return f"{h}:{m:02d}:{s:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,70,70,330,1",
       "Style: Name,DejaVu Sans,44,&H0000D7FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,2,70,70,410,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for sid, t0 in DIALOG_AT.items():
    d = meta[sid]["dur"]; t1 = t0+max(d+0.5, 1.4)
    ass.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Sub,,0,0,0,,{{\\c&H0000D7FF&}}{meta[sid]['who'].upper()}:{{\\c&H00FFFFFF&}} {SUB[sid]}")
ass.append(r"Dialogue: 1,0:00:42.30,0:00:45.00,Sub,,0,0,0,,{\an5\pos(540,1560)\fs120\c&H0000D7FF&\bord9\fad(250,0)\t(0,300,\fscx115\fscy115)\t(300,500,\fscx100\fscy100)}BERSAMBUNG...")
open(f"{WORK}/subtitles_v1.ass", "w").write("\n".join(ass)+"\n")

# audio mix
inp = ["-i", f"{AUD}/music.wav", "-i", f"{AUD}/ambience.wav"]; fl = []; n = 2; dl = []; fx = []
for sid, t0 in DIALOG_AT.items():
    inp += ["-i", f"{AUD}/{meta[sid]['file']}"]; fl.append(f"[{n}]adelay={int(t0*1000)}:all=1,apad[d{n}]"); dl.append(f"[d{n}]"); n += 1
for name, t0, g in SFX:
    inp += ["-i", f"{AUD}/sfx/{name}.wav"]; fl.append(f"[{n}]adelay={int(t0*1000)}:all=1,volume={g},apad[x{n}]"); fx.append(f"[x{n}]"); n += 1
fl.append(f"{''.join(dl)}amix=inputs={len(dl)}:normalize=0,atrim=0:45,asplit[dia][key]")
fl.append("[0]volume=0.32,atrim=0:45[mus]; [mus][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[musd]")
fl.append(f"[1]volume=0.35,atrim=0:45[amb]; {''.join(fx)}amix=inputs={len(fx)}:normalize=0,atrim=0:45[sfx]")
fl.append("[dia][musd][amb][sfx]amix=inputs=4:normalize=0,atrim=0:45,afade=t=out:st=44:d=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
mix = f"{WORK}/mix_v1.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", ";".join(fl), "-map", "[aout]", "-ar", "48000", "-ac", "2", mix], check=True)

# final
vf = f"subtitles={WORK}/subtitles_v1.ass,format=yuv420p"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", mix,
                "-vf", vf, "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-profile:v", "high", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", "45", OUTMP4], check=True)
print("ok", OUTMP4)
