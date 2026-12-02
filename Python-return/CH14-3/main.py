def remove_nonints(nums: list[object]) -> list[int]:
    new_list = []
    for num in nums:
        if type(num) is int:
            new_list.append(num)
    return new_list
