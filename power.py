
def power_recursive(base, exp):
    """Рекурсивное возведение в степень."""
    if exp == 0:
        return 1

    if exp < 0:
        return 1 / power_recursive(base, -exp)

    return base * power_recursive(base, exp - 1)


def power_iterative(base, exp):
    """Итеративное возведение в степень."""
    result = 1

    for _ in range(abs(exp)):
        result *= base

    if exp < 0:
        return 1 / result

    return result
