# engine/database.py - Manipula o carregamento dos dados do jogo

import os
import logging
from .file_handler import load_data

class Database:

    def __init__(self, root="data"):

        logging.debug(f"Criando instância do banco de dados usando o diretório '{root}'")
        self.root = root

        self.paths = {
            "items": os.path.join(root, "items.json"),
            "stats": os.path.join(root, "stats.json"),
            "maps": os.path.join(root, "maps"),
            "player": os.path.join(root, "player.json"),
            "events": os.path.join(root, "events.json")
        }

        self.items = self.load_safe(self.paths["items"], fallback=[])
        self.stats = self.load_safe(self.paths["stats"], fallback=[])
        self.maps = []
        if not self.maps:
            self.load_maps()

        self.player = self.load_safe(self.paths["player"], fallback={
            "name": None,
            "hp": 100,
            "class": None,
            "strength": 70,
            "agility": 50,
            "stealth": 40,
            "intelligence": 45,
            "status": "Normal"
        })

        event_path = self.paths.get("events")
        self.events = self.load_safe(event_path, fallback={}) if event_path and os.path.exists(event_path) else {}

    def load_safe(self, path, fallback):
        try:
            logging.debug(f"Arquivo carregado: '{path}'")
            return load_data(path)
        except Exception as e:
            logging.error(f"Erro ao carregar '{path}': {e}")
            return fallback

    def load_maps(self):
        map_dir = self.paths["maps"]
        if os.path.exists(map_dir):
            for file in os.listdir(map_dir):
                if file.endswith(".json"):
                    path = os.path.join(map_dir, file)
                    map_data = self.load_safe(path, fallback=None)
                    if map_data:
                        logging.debug(f"Mapa carregado: {map_data['name']}")
                        self.maps.append(map_data)
        else:
            logging.warning("Pasta de mapas não encontrada. Nenhum mapa carregado.")

    def get_item_by_shortname(self, shortname):
        for item in self.items:
            if item.get("short") == shortname:
                return item
        return None

    def get_status_by_name(self, name):
        return next((status for status in self.stats if status.get("name") == name), None)

    def get_map_by_name(self, name):
        return next((m for m in self.maps if m.get("short") == name), None)

    def get_event(self, event_name):
        return self.events.get(event_name)
