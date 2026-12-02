def binary_string_to_int(num_servers, num_players, num_admins):
    servers_dec = int(num_servers, 2)
    players_dec = int(num_players, 2)
    admins_dec = int(num_admins, 2)
    return servers_dec, players_dec, admins_dec