def find_min(nums: list[int]) -> int | float:
    min = float("inf")
    for n in nums:
        if n < min:
            min = n
    return min
