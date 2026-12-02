def count_vowels(text):
    total_vowels = 0
    unique_vowels = set()
    vowel_set = {"a", "A", "e", "E", "i", "I", "o", "O", "u", "U"}
    for letter in text:
        if letter in vowel_set:
            total_vowels += 1
            unique_vowels.add(letter)
    return total_vowels, unique_vowels
