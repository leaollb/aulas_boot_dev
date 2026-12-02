def join_strings(strings: list[str]) -> str:
    joined_string = ""
    for string in strings:
        joined_string += string + ","
    joined_string = joined_string[:-1]
    return joined_string
