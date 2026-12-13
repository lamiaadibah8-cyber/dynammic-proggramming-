def fibonacci_series(n):
    if n < 0:
        raise ValueError("n must be a non-negative integer")

    series = [0]
    if n == 0:
        return series

    series.append(1)
    for _ in range(2, n + 1):
        series.append(series[-1] + series[-2])

    return series


n = 8
result = fibonacci_series(n)
print(f"Fibonacci series from 0 to {n}: {result}")