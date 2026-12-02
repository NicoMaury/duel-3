"""Job minimal : calcule un total et l'affiche."""


def total(values: list[int]) -> int:
    return sum(values)


def main() -> None:
    print(f"Total : {total([1, 2, 3])}")


if __name__ == "__main__":
    main()
