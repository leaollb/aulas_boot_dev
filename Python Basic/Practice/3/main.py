def remove_nonints(nums: list[object]) -> list[int]:
    int_nums:list = []
    for num in nums:
        if type(num) is int:
            int_nums.append(num)
    return int_nums
