def est_bissextile(annee: int) -> bool:
    raise NotImplementedError


if __name__ == "__main__":
    for annee in (1900, 2000, 2023, 2024):
        print(f"{annee} : {est_bissextile(annee)}")
