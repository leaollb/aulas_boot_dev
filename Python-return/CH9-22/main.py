def filter_messages(messages):
    list_less_dang = []
    list_dang_counter = []
    for message in messages:
        words = message.split()
        good_words = []
        dangs = 0
        for word in words:
            if word == "dang":
                dangs += 1
            else:
                good_words.append(word)
        list_less_dang.append(" ".join(good_words))
        list_dang_counter.append(dangs)
    return list_less_dang, list_dang_counter


'''
#testing - kinda weird

def filter_messages(messages):
    list_less_dang = []
    list_dang_counter = []
    for message in messages:
        words = message.split()
        good_words = []
        dangs = 0
        for word in words:
            if word == "dang":
                dangs += 1
            else:
                good_words.append(word)
        list_less_dang.append(good_words)
        list_dang_counter.append(dangs)
    return list_less_dang, list_dang_counter
'''