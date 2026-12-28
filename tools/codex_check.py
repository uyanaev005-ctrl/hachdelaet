"""Проверка, что на этом компьютере можно собирать ролики (для Codex и любого нового окружения).
    python3 tools/codex_check.py
Печатает, что есть и чего не хватает, и как поставить. Ничего не ставит и никуда не отправляет."""
import importlib, os, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); os.chdir(ROOT)
bad = 0


def say(ok, what, fix=""):
    global bad
    if not ok: bad += 1
    print(("  есть   " if ok else "  НЕТ    ") + what + ("" if ok or not fix else f"   → {fix}"))


say(sys.version_info >= (3, 11), f"Python {sys.version.split()[0]} (нужен 3.11+)")
for mod, pkg in (("numpy", "numpy"), ("cv2", "opencv-python-headless"), ("PIL", "pillow"), ("scipy", "scipy"), ("playwright", "playwright")):
    try: importlib.import_module(mod); ok = True
    except Exception: ok = False
    say(ok, f"пакет {pkg}", f"pip install {pkg}")
for b, fix in (("ffmpeg", "sudo apt install ffmpeg"), ("ffprobe", "ставится вместе с ffmpeg"), ("git", ""), ("gh", "https://cli.github.com, потом gh auth login"),
               ("yt-dlp", "pip install -U yt-dlp (расшифровки и кадры с YouTube)")):
    say(bool(shutil.which(b)), b, fix)
if shutil.which("ffmpeg"):
    enc = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
    say("libx264" in enc, "ffmpeg с libx264", "нужна обычная сборка ffmpeg")
if shutil.which("gh"):
    say(subprocess.run(["gh", "auth", "status"], capture_output=True).returncode == 0, "вход в GitHub (gh)", "gh auth login")
r = subprocess.run(["git", "push", "--dry-run", "origin", "HEAD:refs/heads/codex-check"], capture_output=True, text=True)
say(r.returncode == 0, "право пушить в репозиторий", "войди под аккаунтом владельца репозитория (без этого не работают озвучка, релиз и Telegram)")
try:
    from playwright.sync_api import sync_playwright
    exe = os.environ.get("CHROME_PATH") or ("/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe} if exe else {})); b.close()
    ok = True
except Exception: ok = False
say(ok, "Chrome/Chromium для анимаций", "python3 -m playwright install --with-deps chromium")
for f in ("assets/fonts/Montserrat-VF.ttf", "assets/icons3d/fluent", "assets/grade", "samples/music/sfx_markets",
          "samples/images/markets_host/maks_host.jpg", "episodes/markets_n08/shots.json"):
    say(os.path.exists(f), f, "git sparse-checkout add " + (os.path.dirname(f) if "." in os.path.basename(f) else f))
free = shutil.disk_usage(ROOT).free / 1e9
say(free > 15, f"свободно на диске {free:.0f} ГБ (на выпуск нужно ~15)")
print("\nВсё готово." if not bad else f"\nНе хватает: {bad}. Поставь и запусти ещё раз.")
sys.exit(1 if bad else 0)
