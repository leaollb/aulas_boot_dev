def number_sum(n: int) -> int:
    sum = 0
    for i in range(1, n + 1):
        if n < 0:
            return 0
        else:
            sum = sum + i
    return sum
