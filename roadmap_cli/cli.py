from __future__ import annotations

import os
import re
from pathlib import Path

import typer
from dotenv import load_dotenv

from .openrouter_client import openrouter_chat
from .prompts import build_messages

app = typer.Typer(no_args_is_help=True)


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9а-яё]+", "_", text, flags=re.IGNORECASE)
    text = re.sub(r"_+", "_", text).strip("_")
    return text[:60] or "project"


@app.command()
def generate(
    topic: str = typer.Argument(..., help="Тема/идея приложения одной строкой"),
    days: int = typer.Option(14, "--days", min=3, max=60, help="Длительность роудмапа в днях"),
    level: str = typer.Option("mid", "--level", help="junior|mid|senior"),
    stack: str = typer.Option("", "--stack", help='Напр: "python, fastapi, postgres, react"'),
    model: str = typer.Option("", "--model", help="OpenRouter model id (или OPENROUTER_MODEL в .env)"),
    lang: str = typer.Option("ru", "--lang", help="ru|en"),
    out: str = typer.Option("", "--out", help="Путь до md файла (по умолчанию авто-имя)"),
):
    """
    Генерирует роудмап и сохраняет .md файл в текущую папку.
    """
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise typer.BadParameter("Не найден OPENROUTER_API_KEY. Укажи env или .env файл.")

    if level not in {"junior", "mid", "senior"}:
        raise typer.BadParameter("level должен быть: junior|mid|senior")

    model = model.strip() or os.getenv("OPENROUTER_MODEL", "openai/gpt-4.1-mini").strip()

    typer.echo(f"Генерирую роудмап: «{topic}» ({days} дней, {level}, модель: {model})...")

    messages = build_messages(topic=topic, days=days, level=level, stack=stack, lang=lang)

    md = openrouter_chat(
        api_key=api_key,
        model=model,
        messages=messages,
    ).strip()

    filename = out.strip()
    if not filename:
        filename = f"roadmap_{slugify(topic)}_{days}d.md"

    path = Path.cwd() / filename
    path.write_text(md, encoding="utf-8")

    typer.echo(f"✅ Готово: {path}")


if __name__ == "__main__":
    app()
