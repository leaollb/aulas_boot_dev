def get_most_common_enemy(enemies_dict):
    most_common = None
    times_found = float("-inf")
    for enemy in enemies_dict:
        encounters = enemies_dict[enemy]
        if encounters > times_found:
            most_common = enemy
            times_found = encounters
    return most_common
