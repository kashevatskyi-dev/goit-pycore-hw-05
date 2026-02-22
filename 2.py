import re
from typing import Callable, Iterator


def generator_numbers(text: str) -> Iterator[float]:
    """
    Знаходить у тексті всі дійсні числа (частини доходів), які чітко відокремлені
    пробілами з обох боків, і повертає їх через генератор.

    Під "дійсними числами" маються на увазі: 10, 10.5, -3.14 тощо.
    """
    # Число має бути між пробілами: " 123 " / " -3.14 " / " 0.5 "
    pattern = r"(?<=\s)[+-]?\d+(?:\.\d+)?(?=\s)"

    for match in re.finditer(pattern, f" {text} "):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Iterator[float]]) -> float:
    """
    Підсумовує всі числа, які повертає генератор func(text), і повертає загальний прибуток.
    """
    return sum(func(text))

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
