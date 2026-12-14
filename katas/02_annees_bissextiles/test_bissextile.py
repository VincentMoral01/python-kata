from bissextile import est_bissextile


def test_annee_courante_non_bissextile() -> None:
    assert est_bissextile(2023) is False


def test_divisible_par_4_non_seculaire() -> None:
    assert est_bissextile(2024) is True


def test_seculaire_non_divisible_par_400() -> None:
    assert est_bissextile(1900) is False


def test_seculaire_divisible_par_400() -> None:
    assert est_bissextile(2000) is True
