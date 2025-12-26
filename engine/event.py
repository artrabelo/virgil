from .style import *

def execute_event(event_steps, player, inventory, items=None):
    """
    Executa uma lista de ações definidas em um evento.
    """
    allow_next = True

    for key, value in event_steps.items():

        if key == "get_status":
            if player.status != value:
                allow_next = False

        elif key == "change_status" and allow_next:
            player.status = value
            print(f"Seu status mudou para: [{style(value, fg=33)}]")

        elif key == "change_player_name" and allow_next:
            player.change_name(value)

        elif key == "print_message" and allow_next:
            text = f'"{wrap(value)}"'
            print(f'{style(text, st=3)}')

        elif key == "author_message" and allow_next:
            author, message = value["author"], value["text"]
            print(style(author, st=1))
            print(f"  {message}")

        elif key == "add_item" and allow_next:
            if items:
                item = next((i for i in items if i.get("shortname") == value or i.get("title") == value), None)
                if item:
                    inventory.add_item(item)
                else:
                    print(f"Item '{value}' não encontrado.")

        elif key == "get_item":
            if not any(item.get("shortname") == value for item in inventory.items):
                allow_next = False

        elif key == "change_player_health" and allow_next:
            player.change_health(value)

        elif key == "change_floor":            
            # value deve ser um dicionário: {"new_floor": int, "new_position": [y, x]}
            new_floor = value.get("new_floor")
            new_position = value.get("new_position")

            # Atualiza o andar atual e mapa
            player.game.current_floor = new_floor
            player.game.map = player.game.world["floors"][new_floor]
            player.game.locations = player.game.map["locations"]

            # Atualiza a posição do jogador
            if new_position:
                player.y, player.x = new_position

            print(f"Você se desloca para {player.game.map['name']} - {player.game.world['name']}.")
            player.game.enter_location(player.y, player.x, explicit_call=True)     

        else:
            logging.warning(f"Evento não encontrado: {key}")       

        if not allow_next:
            break
