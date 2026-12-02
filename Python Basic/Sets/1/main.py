def remove_duplicates(spells):

# 1st way
    """
    spell_set = set()
    spell_list = []
    for spell in spells:
        if spell not in spell_list:
            spell_list.append(spell)
            spell_set.add(spell)
    return spell_list
    """

# 2nd way

    return list(set(spells))