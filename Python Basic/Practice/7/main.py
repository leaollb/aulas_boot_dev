def join_strings(strings: list[str]) -> str:
    phrase = ""
    did_first = False
    for string in strings:
        if did_first:
            phrase += ","
        phrase += string
        did_first = True
    return phrase