import math


def is_perfect(n: int) -> bool:
    """Return True if n is a positive perfect number."""
    if n <= 1:
        return False

    divisor_sum = 1  # 1 is a proper divisor for all n > 1
    limit = math.isqrt(n)

    for d in range(2, limit + 1):
        if n % d == 0:
            divisor_sum += d
            paired = n // d
            if paired != d:
                divisor_sum += paired

    return divisor_sum == n


print(is_perfect(6))    # True  (1 + 2 + 3 = 6)
print(is_perfect(28))   # True  (1 + 2 + 4 + 7 + 14 = 28)
print(is_perfect(496))  # True
print(is_perfect(12))   # False
