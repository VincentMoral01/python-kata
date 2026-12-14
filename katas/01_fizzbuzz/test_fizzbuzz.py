from fizzbuzz import fizzbuzz


def test_nombre_simple() -> None:
    assert fizzbuzz(1) == "1"
    assert fizzbuzz(7) == "7"


def test_multiple_de_3() -> None:
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(9) == "Fizz"


def test_multiple_de_5() -> None:
    assert fizzbuzz(5) == "Buzz"
    assert fizzbuzz(10) == "Buzz"


def test_multiple_de_3_et_5() -> None:
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(30) == "FizzBuzz"
