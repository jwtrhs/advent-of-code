import collections
import functools


def read_numbers(path: str) -> list[int]:
    numbers = [int(it) for it in open(path, "r").readlines() if it.strip()]
    return numbers


def count_numbers(numbers: list[int]) -> dict[int, int]:
    counts: dict[int, int] = collections.defaultdict(int)
    for n in numbers:
        counts[n] += 1
    return counts


def product_ordered_counts(counts: dict[int, int], n: int = 3, reverse: bool = False) -> int:
    ordered_counts = sorted(counts.items(), key=lambda x: x[1], reverse=reverse)
    return functools.reduce(
        lambda a, b: a * b,
        [it[0] for it in ordered_counts[:n]],
        1,
    )


numbers = read_numbers("test.txt")
counts = count_numbers(numbers)
product_max = product_ordered_counts(counts, 3, True)
product_min = product_ordered_counts(counts, 3, False)
print(f"test max: {product_max}")
print(f"test min: {product_min}")


numbers = read_numbers("input1.txt")
counts = count_numbers(numbers)
product_max = product_ordered_counts(counts, 3, True)
product_min = product_ordered_counts(counts, 3, False)
print(f"part 1: {product_max}")
print(f"part 2: {product_min}")


