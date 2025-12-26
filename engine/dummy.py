DUMMY_CONFIG = {
    "start_map": "example_map",
    "start_floor": 0
}

DUMMY_PLAYER = {
    "name": "Kyle",
    "hp": 100,
    "class": None,
    "strength": 70,
    "agility": 50,
    "stealth": 40,
    "intelligence": 45,
    "status": "normal",
    "inventory": [],
    "position": [0, 0]
}

DUMMY_ITEMS = [{
    "id": 1,
    "item_id": "",
    "title": "",
    "description": "",
    "usable": False,
    "disposable": False,
    "stats": None
}]

DUMMY_MAP = {
    "name": "Mapa de exemplo",
    "short": "example_map",
    "floors": {
        "0": {
            "name": "Nível principal",
            "grid": [2, 2],
            "initial_player_position": [0 ,0],
            "locked_tiles": [],
            "locations": []
        }
    }
}

DUMMY_STATS = {
    "status_id": 1,
    "shortname": "normal",
    "name": "Normal",
    "description": "Estado normal",
    "stats": None
}