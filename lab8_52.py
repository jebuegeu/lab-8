def is_prime(n):
    """Проверяет, является ли число простым."""
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def is_perfect(n):
    """Проверяет, является ли число совершенным."""
    if n < 2:
        return False

    total = 0

    for i in range(1, n):
        if n % i == 0:
            total += i

    return total == n



def factorize(n: int) -> list:
    """Разлагает целое число на простые множители."""
    if n == 0:
        print("Ноль нельзя разложить на простые множители.")
        return []

    if n == 1:
        print("Единицу нельзя разложить на простые множители.")
        return []

    factors = []

    if n < 0:
        factors.append(-1)
        n = abs(n)

    divisor = 2

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor

        divisor += 1

    if n > 1:
        factors.append(n)

    return factors
