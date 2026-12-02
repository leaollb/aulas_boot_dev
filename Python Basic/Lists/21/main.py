def reverse_list(items):
    new_items = []
    for item in range(len(items) - 1, -1, -1):
        new_items.append(items[item])
    return new_items



# it works 
"""
def reverse_list(items):
    new_items = []
    for item in range(0, len(items)):
        last_item = items.pop()
        new_items.append(last_item)
        print(new_items)

    return new_items
"""
# works for numbers
"""
def reverse_list(items):
    new_items = []
    for item in range(len(items), 0, -1):
        print(item)
        new_items.append(item)
        print(new_items)


    return new_items
"""