def get_even_and_odd_teams(players):
    even_team = []
    odd_team = []
    for player in range(0, len(players), 2):
        even_team.append(players[player])
    for player in range(1, len(players), 2):
        odd_team.append(players[player])
    return even_team, odd_team