def factorial(num: int) -> int:
    factorialized = 1
    for number in range(1, num + 1):
        if number == 0:
            continue
        else:
            factorialized *= number
            print(factorialized)    
    return factorialized
