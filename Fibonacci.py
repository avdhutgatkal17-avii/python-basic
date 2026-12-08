def fibonacci(n: int) -> list[int]:
    """Return the first n Fibonacci numbers starting from 0."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return []

    seq = [0]
    if n == 1:
        return seq

    a, b = 0, 1
    seq.append(b)
    for _ in range(2, n):
        a, b = b, a + b
        seq.append(b)
    return seq


print(fibonacci(10))
