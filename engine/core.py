# core.py - Lógica principal do jogo

import logging
import curses
from .style import style, wrap
from .status_effects import apply_status, get_status_by_name
from .event import execute_event
from .curses_ui import show_inventory_curses, show_map_curses
from .status_ui import show_status_curses

logging.basicConfig(
    level=logging.DEBUG,
    #filename="game.log",
    #filemode="w",
    encoding="utf-8",
    format="[%(asctime)s] %(levelname)s %(name)s:%(lineno)s - %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S"
)

class Game:

    def __init__(self, db, player, config):
        self.db = db
        self.player = player
        self.config = config

        self.allow_save = True
        self.last_save = None
        self.turns = 0
        self.current_status_duration = 0

        self.items = self.db.items
        self.stats = self.db.stats

        self.world = self.db.get_map_by_name(self.config["start_map"])
        self.floors = self.world["floors"]  
        start_floor_index = int(self.config.get("start_floor", 0))  
        self.current_floor = self.floors[str(start_floor_index)]
        self.locations = self.current_floor["locations"]
        self.current_location = self.config.get(
            "initial_player_position",
            self.current_floor["initial_player_position"])
        
        if self.config.get("events"):
            execute_event(
                event_steps=self.config["events"],
                player=self.player,
                inventory=self.player.inventory)

        self.is_player_dead = self.player.hp <= 0
        self.exit_request = False
        self.player.game = self

    def help(self):
        print(style("Commands", st=1), "\n--------")
        print(f"""
* {style("w, a, s, d", st=1)}: Movimenta o personagem pelo cenário
* {style("examine", st=1)}: Examina o local atual ou um item
* {style("map", st=1)}: Desenha o mapa atual na tela
* {style("save", st=1)}: Salva o jogo
* {style("p", st=1)}: Mostra as informações do personagem
* {style("i", st=1)}: Mostra o inventário
* {style("use <item index>", st=1)}: Use item
* {style("del <item index>", st=1)}: Delete item
* {style("help", st=1)}: Mostra essa mensagem de ajuda
""")

    def is_valid_position(self, y, x):
        map_y, map_x = self.current_floor["grid"]
        if (0 <= y < map_y and 0 <= x < map_x):
            return True
        else:
            return False

    def get_map_name(self):
        return self.current_floor["name"]

    def get_map_size(self):
        return self.current_floor["grid"]

    def enter_location(self, y, x, explicit_call=False):
        """
        Move o jogador para a nova posição e processa tudo:
        - Atualiza posição
        - Mostra info do local
        - Executa eventos
        - Chama o narrador
        """

        location = self.check_location(y, x)

        if not location:
            print("Nada de interessante aqui.")
            return

        if explicit_call:
            description = f"\n* Você está em: {self.world['name']} - {self.current_floor['name']}"
            print(style(description, st=3))
        else:
            print(f"Você está em: {style(location['name'], st=1)}")

    def get_directions(self, y, x):
        """Obtém direções disponíveis com base na posição [y, x]"""
        dirs = []
        if self.is_valid_position(y - 1, x):
            dirs.append("north")
        if self.is_valid_position(y + 1, x):
            dirs.append("south")
        if self.is_valid_position(y, x + 1):
            dirs.append("east")
        if self.is_valid_position(y, x - 1):
            dirs.append("west")
        return dirs
        
    def examine_location(self, location):

        print(f"\nVocê está em: {self.world['name']} - {self.current_floor['name']} ({style(location['name'], st=1)})")
        
        if location.get("description"):
            print(wrap(style(location["description"], st=3)))
        else:
            print("Nada de interessante aqui.")

        directions = location.get("directions") or self.get_directions(self.player.y, self.player.x)
        if directions:
            dirs = ', '.join(directions)
            text = f"\nDireções disponíveis: {style(dirs, st=1)}"
            print(wrap(text))
        else:
            print("Nenhuma direção disponível a partir daqui.")

        # Executar evento, se houver
        if "event" in location and location["event"]:
            execute_event(
                player=self.player,
                inventory=self.player.inventory,
                event_steps=location["event"],
                items=self.items
            )

    def check_location(self, y, x):
        """Retorna o dicionário do local com base na posição [y, x]."""
        for loc in self.current_floor["locations"]:
            if loc.get("position") == [y, x]:
                logging.debug(f"'{loc['name']}' encontrado em [{y}, {x}]")
                return loc
        return None

    def move_player(self, direction):
        y, x = self.player.y, self.player.x
        max_y, max_x = self.get_map_size()

        if direction == "w":    y -= 1
        elif direction == "a":  x -= 1
        elif direction == "s":  y += 1
        elif direction == "d":  x += 1

        if not self.is_valid_position(y, x):
            print("Você já chegou ao fim do mapa.")
            return

        if [y, x] in self.current_floor.get("locked_tiles", []):
            print("Caminho bloqueado.")
            return

        self.player.y, self.player.x = y, x
        self.enter_location(y, x)

    def show_map(self):
        curses.wrapper(show_map_curses, self)

    def update_player_status(self):
        status_name = self.player.status
        status_data = get_status_by_name(self.stats, status_name)
        if status_data:
            self.current_status_duration = apply_status(self.player, status_data, self.turns)
            if self.player.hp <= 0:
                print("Você morreu. Fim de jogo.")
                self.is_player_dead = True

    def command_parser(self):
        option = input("\n> ").strip().split()
        if not option:
            return

        command = option[0]
        args = option[1:]
        
        if command in ("w", "a", "s", "d"):
            self.move_player(command)

        elif command in ("help", "h"):
            self.help()

        elif command in ("map", "m"):
            self.show_map()

        elif command == "p":
            self.player.show_player_info()
            #curses.wrapper(show_status_curses, self.player)

        elif command == "i":
            #index = curses.wrapper(show_inventory_curses, self.player.inventory)
            #if index is not None:
            #    self.player.use_item(index)
            self.player.open_inventory()
        
        elif command == "examine":
            location = self.check_location(self.player.y, self.player.x)
            if location:
                self.examine_location(location)

        # TODO:
        # Os dois comandos abaixo só existem para uso com o inventário.
        # Usando curses, não há necessidade de informar os itens manualmente.

        elif command == "use":
            if args:
                try:
                    index = int(args[0])
                    self.player.use_item(index)
                except ValueError:
                    print("Índice inválido")
            else:
                print("Informe o índice do item a ser usado")

        elif command == "del":
            if args:
                try:
                    index = int(args[0])
                    self.player.remove_item(index)
                except ValueError:
                    print("Índice inválido")
            else:
                print("Informe o índice do item a ser removido")

        elif command in ("q", "quit"):
            print("Saindo do jogo...")
            self.exit_request = True

        else:
            print(f"Comando desconhecido: '{style(command, st=3)}'\nDigite 'help' para uma lista de comandos disponíveis.")
