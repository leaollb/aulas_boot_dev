def reverse_list(items):
    reversed_list = []
    item_to_add = ()
    for item in range(len(items), 0, -1):
        item_to_add = items.pop()
        reversed_list.append(item_to_add)
    return reversed_list