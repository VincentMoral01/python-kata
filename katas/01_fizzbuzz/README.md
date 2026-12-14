# Kata 1 — FizzBuzz

## Objectif

Écrire une fonction `fizzbuzz(n: int) -> str` qui prend un entier `n` et renvoie :
- `"FizzBuzz"` si `n` est divisible à la fois par `3` et par `5`,
- `"Fizz"` si `n` est divisible par `3`,
- `"Buzz"` si `n` est divisible par `5`,
- le nombre converti en texte (ex. `"7"`) dans tous les autres cas.

## Étape bonus

Dans `afficher_suite(limite: int)`, afficher les résultats de `1` à `limite` inclus.

## Vérifier votre code

```bash
pixi run uv run pytest katas/01_fizzbuzz/test_fizzbuzz.py
```
