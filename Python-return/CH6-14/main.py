def binary_string_to_int(num_servers, num_players, num_admins):
    server_int = int(num_servers, 2)
    players_int = int(num_players, 2)
    admins_int = int(num_admins, 2)
    return server_int, players_int, admins_int
