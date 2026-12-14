# Kata 2 — Années bissextiles

## Objectif

Écrire une fonction `est_bissextile(annee: int) -> bool` qui renvoie `True` si `annee` est bissextile, et `False` sinon.

## Règles du calendrier grégorien

Une année est bissextile si :
1. Elle est divisible par `4` **et** pas divisible par `100`, **OU**
2. Elle est divisible par `400`.

Exemples :
- `2024` → `True` (divisible par 4, pas par 100)
- `1900` → `False` (divisible par 100, pas par 400)
- `2000` → `True` (divisible par 400)
- `2023` → `False`

## Vérifier votre code

```bash
pixi run uv run pytest katas/02_annees_bissextiles/test_bissextile.py
```
