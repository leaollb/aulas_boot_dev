def purchase_item(price, gold_available):
    if gold_available < price:
        raise Exception("not enough gold")
    remaining_gold = gold_available - price
    return remaining_gold
