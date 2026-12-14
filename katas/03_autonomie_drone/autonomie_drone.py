RESERVE_SECURITE = 0.20


def autonomie_minutes(capacite_wh: float, consommation_w: float) -> float:
    raise NotImplementedError


def distance_max_km(
    autonomie_min: float,
    vitesse_kmh: float,
    vent_face_kmh: float = 0.0,
) -> float:
    raise NotImplementedError


def mission_possible(
    distance_cible_km: float,
    capacite_wh: float,
    consommation_w: float,
    vitesse_kmh: float,
    vent_face_kmh: float = 0.0,
) -> bool:
    raise NotImplementedError
