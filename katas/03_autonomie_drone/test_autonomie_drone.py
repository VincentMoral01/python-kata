import pytest
from autonomie_drone import autonomie_minutes, distance_max_km, mission_possible


def test_autonomie_minutes() -> None:
    assert autonomie_minutes(100.0, 200.0) == pytest.approx(30.0)


def test_autonomie_valeurs_invalides() -> None:
    with pytest.raises(ValueError):
        autonomie_minutes(100.0, 0.0)
    with pytest.raises(ValueError):
        autonomie_minutes(-10.0, 100.0)


def test_distance_max_sans_vent() -> None:
    assert distance_max_km(60.0, 50.0) == pytest.approx(50.0)


def test_distance_max_vent_trop_fort() -> None:
    assert distance_max_km(60.0, 40.0, vent_face_kmh=45.0) == 0.0


def test_mission_possible_avec_reserve() -> None:
    assert mission_possible(10.0, 100.0, 100.0, 60.0) is True
    assert mission_possible(25.0, 100.0, 100.0, 60.0) is False
