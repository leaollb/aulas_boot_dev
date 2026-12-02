def calculate_experience_points(level):
    total_xp = 0
    for i in range(0, level):
        total_xp += (i*5)
        """
        print(total_xp)
        """
    return total_xp
