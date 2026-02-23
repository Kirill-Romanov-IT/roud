from __future__ import annotations


def build_messages(*, topic: str, days: int, level: str, stack: str, lang: str) -> list[dict]:
    system = f"""
You are a product+system analyst and a senior engineer.
Return ONLY valid Markdown. No code fences. No preambles.
Language: {lang}.

You must produce:
1) Product analytics (PRD-lite)
2) System analytics (SRS-lite)
3) MVP scope (must-have only)
4) Daily roadmap split into exactly {days} days.
For each day include:
- Goal
- Tasks (3-7 bullets)
- Deliverables
- Knowledge: list specific concepts/subtopics to study, NOT just technology names.
  BAD example:  "SQLite, JWT"
  GOOD example: "SQLite: CREATE TABLE, INSERT, SELECT с WHERE, миграции через Knex"
                "JWT: структура токена (header.payload.signature), библиотека jsonwebtoken, middleware проверки токена"
  Each knowledge item = technology/library + конкретные темы/функции/паттерны, которые нужны именно в этот день.
- Done checklist (checkboxes)

Constraints:
- This is a PET project MVP: avoid enterprise complexity.
- Prefer "walking skeleton" approach.
- Be concrete: name endpoints, entities, pages, and artifacts.
""".strip()

    user = f"""
Topic: {topic}
Level: {level}
Preferred stack (optional): {stack if stack else "choose a reasonable default"}
Days: {days}

Make it practical: I should be able to follow day by day and implement.
""".strip()

    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]
