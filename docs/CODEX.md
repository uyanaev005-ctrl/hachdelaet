# Работа в Codex (с 28.12.2026)

Владелец 28.12: «хочу в кодексе делать видео — как перенести весь этот монтаж и навыки, чтобы он делал так же».
Всё знание уже в репозитории, его читают и Claude, и Codex:

| Что | Claude | Codex |
|---|---|---|
| Общие правила | `CLAUDE.md` | `AGENTS.md` (собирается из CLAUDE.md: `python3 tools/codex_sync.py`) |
| Паспорта каналов, все решения владельца | `docs/channels/*.md` | то же |
| Роли (сценарист, редактор, приёмка…) | `.claude/agents/*.md` | `.codex/agents/*.toml` (тот же текст, имена через `_`) |
| Процесс выпуска «Рынков» с командами | навык `.agents/skills/rynki-vypusk` | тот же навык (`$rynki-vypusk`) |
| Озвучка, музыка, статьи, скачивание, релиз, Telegram | GitHub Actions по `jobs/*.json` | то же — ключи в GitHub Secrets, Codex их не видит и не должен |

Правило: правишь `CLAUDE.md` или роль в `.claude/agents/` → запусти `python3 tools/codex_sync.py` и закоммить всё вместе.

## Как запускать
Проще всего — Codex на компьютере владельца (Codex CLI или приложение), в папке клона репозитория:
```
git clone https://github.com/goldenhis777-coder/hachdelaet && cd hachdelaet
codex      # дальше по-русски: «делаем Рынки №9, вот ролик-образец <ссылка>»
```
Codex сам прочитает `AGENTS.md`, а навык `rynki-vypusk` подхватит по задаче (или вызвать явно: `$rynki-vypusk`).

Что нужно поставить один раз (Windows: удобнее в WSL Ubuntu):
- Python 3.11+ и пакеты: `pip install numpy pillow opencv-python scipy playwright` → `python -m playwright install chromium`
  (Chrome для анимаций; свой путь можно задать `CHROME_PATH`).
- `ffmpeg` (с libx264), `git`, `gh` (`gh auth login` — для запуска workflow и релизов), `yt-dlp` (YouTube-вставки).
- Шрифты из `docs/format.md`.

## Что отличается от Claude
- Стоки Pexels и кадры с YouTube Claude качал встроенным браузером на компьютере владельца. Codex на этом же компьютере
  качает напрямую (`curl`, `yt-dlp`), в облачном Codex — только Pixabay через `broll.yml` и то, что разрешает сеть среды.
- Субагенты: роли из `.codex/agents/` вызываются словами в задании («пусть rynki_priemka_zvuk проверит звук»).
- Рендер тяжёлый (анимации ~3–4 мин на сцену, ролик ~40 мин на 2 ядрах): на компьютере владельца будет быстрее.
