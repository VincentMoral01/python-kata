# Kata 3 — Calculateur d'autonomie de drone

## Objectif

Simuler le temps de vol restant d'un drone en fonction de sa batterie et du vent, puis vérifier s'il peut effectuer une mission aller-retour en toute sécurité.

## Fonctions à écrire

1. `autonomie_minutes(capacite_wh: float, consommation_w: float) -> float`
   - Calcule l'autonomie théorique en minutes : `(capacite_wh / consommation_w) * 60`.
   - Lève `ValueError` si `capacite_wh < 0` ou `consommation_w <= 0`.

2. `distance_max_km(autonomie_min: float, vitesse_kmh: float, vent_face_kmh: float = 0.0) -> float`
   - Calcule la distance maximale parcourable : `(vitesse_kmh - vent_face_kmh) * (autonomie_min / 60)`.
   - Si le vent de face est supérieur ou égal à la vitesse du drone, la distance vaut `0.0`.

3. `mission_possible(distance_cible_km: float, capacite_wh: float, consommation_w: float, vitesse_kmh: float, vent_face_kmh: float = 0.0) -> bool`
   - Un drone doit pouvoir faire l'**aller et le retour** (donc `2 * distance_cible_km`) en gardant **20 % de réserve de sécurité** sur l'autonomie.
   - Renvoie `True` si la mission est sûre, `False` sinon.

## Vérifier votre code

```bash
pixi run uv run pytest katas/03_autonomie_drone/test_autonomie_drone.py
```
