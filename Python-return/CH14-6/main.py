def divide_list(nums: list[int], divisor: int) -> list[float]:
    divided_list = []
    to_append = 0
    for num in nums:
        to_append = num / divisor
        divided_list.append(to_append)
    return divided_list
