def get_even_and_odd_teams(players):
    return players[0:len(players):2], players[1:len(players):2]

'''
#get an extra []

def get_even_and_odd_teams(players):
    even_list = []
    odd_list = []
    even_list.append(players[0:len(players):2])
    odd_list.append(players[1:len(players):2])
    return even_list, odd_list
'''
