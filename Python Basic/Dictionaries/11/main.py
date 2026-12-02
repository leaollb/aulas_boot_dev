def merge(dict1, dict2):
    merged = {}
    for char in dict1:
        merged[char] = dict1[char]
    for char in dict2:
        merged[char] = dict2[char]
    return merged
