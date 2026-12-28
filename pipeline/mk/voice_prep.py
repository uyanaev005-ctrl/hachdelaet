"""Озвучка «Рынков» одним шагом (после tts.yml и git pull): главы → общий голос → тише вдохи → громкость.
    python3 pipeline/mk/voice_prep.py episodes/<ep>
= group_mix.py → debreath.py --db 8 → loudnorm в два прохода (linear, I −14, TP −1.5) → audio/voice_chain.wav
Выходит −14…−15 LUFS (мешают пики) — нормально: финал всё равно сводится в −14."""
import json, os, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def main(ep):
    a = os.path.join(ep, "audio"); py = sys.executable
    subprocess.run([py, os.path.join(ROOT, "pipeline/group_mix.py"), ep], check=True)
    db = os.path.join(tempfile.mkdtemp(), "db.wav")
    subprocess.run([py, os.path.join(ROOT, "pipeline/debreath.py"), os.path.join(a, "voice_final.wav"), db, "--db", "8"], check=True)
    ln = "loudnorm=I=-14:TP=-1.5:LRA=11"
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", db, "-af", ln + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    out = os.path.join(a, "voice_chain.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", db, "-af",
                    f"{ln}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                    f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true", "-ar", "44100", out], check=True)
    print("готово:", out)


if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"))
