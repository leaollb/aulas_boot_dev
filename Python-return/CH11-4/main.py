"""
def find_missing_ids(first_ids, second_ids):
    third_ids = set()
    for id in first_ids:
        if id not in second_ids:
            third_ids.add(id)
    return third_ids
"""
def find_missing_ids(first_ids, second_ids):
    first_set = set(first_ids)
    second_set = set(second_ids)
    third_set = first_set - second_set
    return third_set
