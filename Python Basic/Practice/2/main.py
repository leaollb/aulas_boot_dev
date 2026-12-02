def find_min(nums: list[int]) -> int | float:
    min = float("inf")
    for num in nums:
        if min > num:
            min = num
    return min


