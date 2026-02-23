# roadmap-cli

CLI-утилита для генерации пошаговых роудмапов пет-проектов с помощью LLM через OpenRouter API.

На выходе — `.md` файл с продуктовой аналитикой, системным анализом, MVP-скоупом и подробным планом по дням (цели, задачи, deliverables, конкретные знания для изучения).

## Установка

```bash
git clone <repo-url> && cd roud
pip install -e .
```

## Настройка

Создай `.env` файл в корне проекта:

```env
OPENROUTER_API_KEY=sk-or-v1-...
OPENROUTER_MODEL=qwen/qwen3-coder
```

- `OPENROUTER_API_KEY` — обязательный, получить на [openrouter.ai](https://openrouter.ai/)
- `OPENROUTER_MODEL` — опционально, по умолчанию `openai/gpt-4.1-mini`

## Использование

```bash
roadmap "AI CRM для холодных звонков"
```

### Опции

| Флаг | По умолчанию | Описание |
|---|---|---|
| `--days` | 14 | Длительность роудмапа (3–60) |
| `--level` | mid | Уровень: `junior`, `mid`, `senior` |
| `--stack` | — | Стек технологий, напр. `"python, fastapi, postgres, react"` |
| `--model` | из `.env` | OpenRouter model id |
| `--lang` | ru | Язык: `ru` или `en` |
| `--out` | авто | Путь до выходного `.md` файла |

### Примеры

```bash
# Роудмап на 21 день для junior на английском
roadmap "Task tracker with Kanban board" --days 21 --level junior --lang en

# С конкретным стеком
roadmap "Телеграм-бот для учёта финансов" --stack "python, aiogram, sqlite" --days 10

# Другая модель
roadmap "Маркетплейс фрилансеров" --model anthropic/claude-sonnet-4
```

## Структура проекта

```
roadmap_cli/
├── cli.py                # Точка входа, typer-команда generate
├── prompts.py            # Системный и пользовательский промпты для LLM
├── openrouter_client.py  # HTTP-клиент для OpenRouter API
├── render_md.py          # Утилита для очистки markdown-ответа
└── utils.py              # Вспомогательные функции
pyproject.toml            # Конфигурация проекта и зависимости
```

## Зависимости

- Python >= 3.10
- [typer](https://typer.tiangolo.com/) — CLI-фреймворк
- [requests](https://docs.python-requests.org/) — HTTP-клиент
- [python-dotenv](https://github.com/theskumar/python-dotenv) — загрузка `.env`
