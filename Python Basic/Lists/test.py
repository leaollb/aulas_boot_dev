players =  [
            "Harry",
            "Hermione",
            "Ron",
            "Ginny",
            "Fred",
            "Neville",
            "Draco",
            "Luna",
            "Cho",
            "Gregory",
            "Lee",
            "Michael",
            "Lavender",
            "Frank",
            "Anthony",
            "Allan",
        ]
even_team = []
odd_team = []
for i in range(0, len(players), 2):
    even_team.append(players[i])
    print(even_team)
for i in range(1, len(players), 2):
    odd_team.append(players[i])
    print(odd_team)