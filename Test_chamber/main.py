from stats import get_word_count, get_word_count_dict, chars_dict_to_sorted_list

def main() -> None:
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    word_count_dict = chars_dict_to_sorted_list(text)
    print(f"Found {word_count} total words")
    print(word_count_dict)

def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()



main()