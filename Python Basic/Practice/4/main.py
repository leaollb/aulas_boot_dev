def factorial(num: int) -> int:
    factory:int = 1
    for n in range(1, num+1):
        factory = n * factory
    return factory
