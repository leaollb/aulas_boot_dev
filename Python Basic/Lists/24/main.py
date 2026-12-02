def check_ingredient_match(recipe, inventory):
    correct = 0
    missing_ingredients = []
    for items in recipe:
        if items in inventory: 
            correct += 1
        else: 
            missing_ingredients.append(items)
    percentage = correct / len(recipe) *100
    return percentage, missing_ingredients