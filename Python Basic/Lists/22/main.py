def filter_messages(messages):
    filtered = []
    dang_num = []

    for message in range(0, len(messages)):
        split_messages = messages[message].split()
        good_messages = []
        counter = 0
        for word in split_messages:
            if word == "dang":
                counter+=1

            else:
                good_messages.append(word)
                
        good_messages = " ".join(good_messages)
        filtered.append(good_messages)
        dang_num.append(counter)

    return filtered, dang_num
