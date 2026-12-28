"""Синхронизация инструкций Claude → Codex (владелец 28.12.2026: «хочу в кодексе делать видео… чтобы он делал так же»).

    python3 tools/codex_sync.py

Источник правды — CLAUDE.md и .claude/agents/*.md (их правят обе стороны). Скрипт пересобирает:
  AGENTS.md              ← CLAUDE.md + блок «Для Codex» (Codex читает AGENTS.md в корне репозитория)
  .codex/agents/*.toml   ← .claude/agents/*.md (name / description / developer_instructions)
Навыки (.agents/skills/*/SKILL.md) пишутся руками, общие для Claude и Codex.
Запускать после каждой правки CLAUDE.md или агентов и коммитить вместе с ними.
"""
import os, re, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

CODEX_BLOCK = """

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
"""


def toml_str(s):
    return '"""\n' + s.replace("\\", "\\\\").replace('"""', '\\"\\"\\"').rstrip() + '\n"""'


def main():
    claude = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read()
    head = "<!-- СГЕНЕРИРОВАНО tools/codex_sync.py из CLAUDE.md — не правь руками -->\n"
    open(os.path.join(ROOT, "AGENTS.md"), "w", encoding="utf-8").write(head + claude.rstrip() + CODEX_BLOCK)
    out = os.path.join(ROOT, ".codex", "agents"); os.makedirs(out, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, ".claude", "agents", "*.md"))):
        txt = open(f, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
        if not m: continue
        meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        name = meta.get("name", os.path.basename(f)[:-3]).replace("-", "_")
        body = m.group(2).replace(".claude/agents/", ".codex/agents/")
        body = ("Ты работаешь в Codex. Роль перенесена из .claude/agents/" + os.path.basename(f) +
                " — где ниже написано про Claude или его инструменты, делай то же своими средствами (shell, правка файлов, веб-поиск).\n\n" + body)
        effort = {"high": "high", "max": "high", "medium": "medium", "low": "low"}.get(meta.get("effort", ""), "high")
        toml = (f'name = "{name}"\n'
                f'description = {toml_str(meta.get("description", ""))}\n'
                f'model_reasoning_effort = "{effort}"\n'
                f'developer_instructions = {toml_str(body)}\n')
        open(os.path.join(out, name + ".toml"), "w", encoding="utf-8").write(toml); n += 1
    print(f"AGENTS.md обновлён; агентов для Codex: {n} → .codex/agents/")


if __name__ == "__main__":
    main()
