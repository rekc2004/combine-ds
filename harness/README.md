# Combine DS

Самостоятельная файловая версия Combine для **DeepSeek Harness**. Не является форком `rekc2004/combine` и не требует Claude Code или Kimi Code.

## Что внутри

- Нет выбора моделей, effort и фиксированных агентов.
- Поиск, анализ/создание архитектуры, каркас, реализация и проверка безопасности являются этапами `combine-workflow`.
- Субагент — только необязательная изоляция самостоятельного этапа, без ролевой или модельной привязки.
- Нет собственных хуков: правила подаются через `AGENTS.md`, навыки загружаются по требованию, граф запускается вручную.
- TRIZ включён по умолчанию и читается по одной справке; `--without triz` отключает его при установке.
- PROJECT, общие TOOLS/LESSONS и их инструменты сохраняются без публикации реальных данных владельца.

## Установка тестового выпуска

Требуются Python 3 и [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness). Скачайте и распакуйте ZIP из [Releases](https://github.com/rekc2004/combine-ds/releases), затем в корне пакета:

```bash
python install.py --user --dry-run
python install.py --user
```

Глобальная установка использует `$DSH_HOME` или `~/.dsh`: добавляет управляемый блок в `AGENTS.md`, навыки в `skills/` и вспомогательные файлы в `combine/`.

Для копии в конкретный проект:

```bash
python install.py --target /path/to/project --dry-run
python install.py --target /path/to/project
```

Проектный вариант пишет в `AGENTS.md` и `.dsh/`. Существующий текст AGENTS вне управляемого блока и существующий `PROJECT.md` сохраняются.

Проверка:

```bash
python install.py --user --check
python install.py --target /path/to/project --check
```

Установка без TRIZ:

```bash
python install.py --user --without triz
```

## Навыки

- `combine-workflow` — анализ, архитектура, этапы, TASK, изолированное выполнение и handoff.
- `combine-triz` — условный TRIZ/ARIZ без полной предварительной загрузки.
- `combine-verify` — реальные проверки и ревью результата.
- `combine-memory` — PROJECT, TOOLS, LESSONS, повторное использование и ручной граф.

## Необязательный Inkling

Inkling не входит в базовую работу и никогда не устанавливается или не запускается автоматически. `optional/INKLING-MCP.md` описывает предлагаемое подключение через локальный MCP-инструмент `mcp__inkling__ask`.

**MCP-адаптер в этом выпуске ещё не поставляется.** Существующий OpenAI-compatible HTTP endpoint не является MCP-сервером сам по себе.

## Что проверено и что нет

Автономные тесты проверяют состав, этапную модель, глобальную/проектную установку, `--dry-run`, `--check`, отключение TRIZ, сохранение пользовательских файлов, отказ от повреждённого manifest и ручной граф. Из корня исходного репозитория:

```bash
python -m unittest discover -s tests -v
```

Живой DeepSeek Harness, обнаружение навыков, compaction/resume и Inkling MCP ещё не проверены. Выпуск `v0.1.0-rc.1` предназначен именно для этих тестов.

## Лицензия

MIT, см. [LICENSE](LICENSE).
