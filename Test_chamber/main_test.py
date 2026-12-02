def get_word_count(book_text: str) -> int:
    count = book_text.split()
    return len(count)
    

def get_word_count_dict(book_text: str) -> dict[str, int]:
    lowercase = book_text.lower()
    word_dict = {}
    for l in lowercase:
        if l not in word_dict:
            word_dict[l] = 1
        else:
            word_dict[l] += 1    
    return word_dict

def sort_on(word_tuple: tuple[str, int]) -> int:
    return word_tuple[1]

def chars_dict_to_sorted_list(word_dict: dict[str, int]) -> list[tuple[str, int]]:
    list = []
    for character in word_dict:
        count = word_dict[character]
        list.append((character, count))
    sorted_list = sorted(list, reverse=True, key=sort_on)
    return sorted_list