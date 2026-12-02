def check_ingredient_match(recipe, inventory):
    has_ingredient = 0
    missing_ingredients = []
    for i in recipe:
        if i not in inventory:
            missing_ingredients.append(i)
        else: has_ingredient +=  1
    percentage_required = (has_ingredient/ len(recipe)) * 100
    return percentage_required, missing_ingredients
