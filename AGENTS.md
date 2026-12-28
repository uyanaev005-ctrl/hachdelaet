<!-- СГЕНЕРИРОВАНО tools/codex_sync.py из CLAUDE.md — не правь руками -->
# Notes for Claude sessions

Video pipeline for vertical Shorts/Reels: topic → facts → TTS voice (GitHub Actions) → render (Lux v2) → cover → description → QA → Telegram → publish via Upload-Post.
Read `docs/format.md` (format, engine, QA, delivery) and `docs/channel.md` (this channel's niche, tone, used topics) before making an episode.
First-time setup: `docs/SETUP.md`.

## Several channels — one passport each (don't mix them)
- Each channel has its own passport: `docs/channels/<channel>.md`. Ask (or infer from the chat name) which channel you are working on, read ONLY that passport, and don't carry rules between channels.
  (28.11.2026 the «Рынки» format moved to «Мэд»; 29.11.2026 the owner moved it back to Седой — work on «Рынки», Мэд is paused.)
- «Мэд Инвестор» → `docs/channels/mad.md`. НА ПАУЗЕ с 29.11.2026 (владелец: «Мэда забей, будем на Седого делать»).
- «Бобр с Уолл-стрит» (long 16:9 YouTube, бобр + лесные звери) → `docs/channels/bobr.md`; риг и персонажи — `bobr/`.
- Канал о рынках «Рынки» (long 16:9) → `docs/channels/markets.md`. С 11.12.2026 НОВЫЙ ФОРМАТ: ведущий — ИИ-персонаж «Макс Рублёв, трезвый инвестор» (бренд TRADEVOKER) в HeyGen (только на весь экран), сценарий пишет Claude, озвучка — клон голоса владельца в ElevenLabs, монтаж как у Олега Артемьева «Ленивый инвестор»; Седой и старый монтаж отменены, из старого — только графики TradingView.
- «Дядя Ваня» (вертикальные рилс 9:16 о крипте, ведущий Дядя Ваня) → `docs/channels/vanya.md` (с 01.12.2026). Решения из чата Дяди Вани в паспорт Седого не пишем.
- «Трейд Воркер» (long 16:9 о крипте, ведущий — владелец в HeyGen, графики — его запись TradingView; стиль из COIN 22 + «Ленивый инвестор») → `docs/channels/tradeworker.md` (с 09.12.2026). Решения из этого чата в другие паспорта не пишем.
- MaksFX (рабочее «макс обуч»; обучающий канал о крипте, ведущий — Макс, монтаж по образцу КриптоБоша) → `docs/channels/obuch.md` (с 12.12.2026); агенты `.claude/agents/obuch-*.md`. Решения из этого чата в другие паспорта не пишем.
- `docs/channel.md` is the older Shorts channel's file; a new channel gets a new `docs/channels/<name>.md`.
- НОВЫЙ КАНАЛ: сначала прочитай `docs/channels/_shablon_kanala.md` — МЕХАНИКА работы с владельцем, разбор формата конкурентов, агенты (`.claude/agents/`) и инструменты с «Рынков» (12.12.2026). Формат и правила монтажа «Рынков» не переносить — новый формат владелец берёт у своих конкурентов.

## Keep the repo in sync with the chat (owner's standing rule)
- Whenever something is changed, decided or approved in the chat (characters, formats, style, rules, voice, scripts, code), update the matching file in the repo in the same turn — the channel passport `docs/channels/<channel>.md`, the code (e.g. `bobr/`), or this file — without waiting to be asked.
- Commit and push to `main` right away (`git pull --rebase` first), so the repo never keeps an older version than what was agreed in the chat. Tell the owner in one line what was updated.
- If a chat edit contradicts the passport, the chat wins: rewrite the passport, don't keep both versions.

## Deliver every finished video to Telegram (required)

    python3 pipeline/deliver.py --title "<series> №N — <topic>" --slug <slug> \
        --video <final.mp4> --cover <cover.jpg> [--cover <grid_preview.jpg>] --desc <description.md>

- Pushes a temporary branch `outbox/<slug>-<time>`; `.github/workflows/telegram.yml` sends it to the chats in `config/telegram.json` and deletes the branch.
- Check: `gh run list --workflow telegram.yml -L 3`. A short text: `--note "..."`. Videos over 48 MB are re-encoded automatically.

## Publish every finished, checked video via Upload-Post (Instagram, Facebook, Threads, YouTube Shorts)

    python3 pipeline/publish.py --title "<series> №N — <topic>" --slug <slug> \
        --video <final.mp4> --cover <cover.jpg> --desc <description.md> [--dry-run]

- Builds per-platform captions from description.md, pushes `publish/<slug>-<time>`; `.github/workflows/publish.yml` uploads, waits for the result,
  reports links to Telegram and as run annotations, deletes the branch. Key check without posting: run the workflow manually (check = true).
- Publishing is public and immediate: only finished, checked videos, and never the same video twice.

## Secrets (GitHub → Settings → Secrets and variables → Actions) — never in files, commits, logs or chat
- `LUMEAN_API_KEY` — TTS (ElevenLabs via Lumean)
- `TELEGRAM_BOT_TOKEN` — delivery bot
- `UPLOAD_POST_API_KEY` — publishing

## Codex (с 28.12.2026)
- Владелец делает видео и в Codex. Для него `AGENTS.md` и `.codex/agents/*.toml` собираются из этого файла и `.claude/agents/` — после правки
  CLAUDE.md или ролей запусти `python3 tools/codex_sync.py` и закоммить вместе. Процесс «Рынков» с командами — навык `.agents/skills/rynki-vypusk/SKILL.md`
  (новые уроки выпуска дописывать туда же). Подробно — `docs/CODEX.md`.

## Для Codex (с 28.12.2026)
- Этот файл собирается скриптом `python3 tools/codex_sync.py` из `CLAUDE.md` — правь `CLAUDE.md`, потом запусти скрипт и закоммить оба.
- Слова «Claude», «агент Claude», «.claude/agents» в тексте выше относятся и к тебе: те же роли лежат в `.codex/agents/*.toml`
  (имена через подчёркивание: `rynki_scenarist`, `rynki_redaktor`, `rynki_priemka_uderzhanie`, `rynki_priemka_motion`, `rynki_priemka_zvuk`, …).
  Вызывай их по имени в задании, как в инструкции к роли («Пусть rynki_scenarist напишет…, потом rynki_redaktor проверит»).
- Весь процесс выпуска «Рынков» шаг за шагом, с командами — навык `.agents/skills/rynki-vypusk/SKILL.md` (`$rynki-vypusk`).
  Перед любым выпуском прочитай его и паспорт `docs/channels/markets.md` (там все решения владельца по формату).
- Окружение и что делать, если чего-то нет (Chrome, ffmpeg, браузер владельца для стоков) — `docs/CODEX.md`.
- Секреты только в GitHub Secrets; тяжёлое и всё, где нужны ключи (озвучка, музыка, статьи, скачивание, релиз, Telegram, публикация), идёт
  через GitHub Actions (`jobs/*.json` + push) — это работает одинаково у Claude и у Codex.
