def find_missing_ids(first_ids, second_ids):
    first_ids = set(first_ids)
    second_ids = set(second_ids)
    third_ids = first_ids - second_ids
    return third_ids
