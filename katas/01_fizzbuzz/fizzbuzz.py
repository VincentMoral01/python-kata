def fizzbuzz(n: int) -> str:
    raise NotImplementedError


def afficher_suite(limite: int) -> None:
    for nombre in range(1, limite + 1):
        print(fizzbuzz(nombre))


if __name__ == "__main__":
    afficher_suite(20)
