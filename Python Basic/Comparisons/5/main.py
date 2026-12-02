def check_swords_for_army(number_of_swords, number_of_soldiers):
    is_armed = number_of_swords == number_of_soldiers
    if is_armed:
        return "correct amount"
    return "incorrect amount"