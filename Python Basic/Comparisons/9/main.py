def does_attack_hit(attack_roll, armor_class):
    """
    not_miss = attack_roll != 1 and attack_roll >= armor_class
    critical = attack_roll == 20
    does_hit = not_miss or critical
    return does_hit
    
    """
    does_hit = (attack_roll != 1 and attack_roll >= armor_class) or (attack_roll == 20)
    return does_hit