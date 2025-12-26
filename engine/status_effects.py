# status_effects.py - Aplica efeitos de status ao jogador

import logging

def apply_status(player, status_data, turn_counter):
    """
    Aplica os efeitos do status atual do jogador, se houver.
    Retorna nova duração se aplicável.
    """
    if not status_data or status_data["name"] == "Normal":
        return None

    stats = status_data.get("stats")
    if not stats:
        return None

    log_prefix = f"[STATUS] {status_data['name']}:"

    for effect, value in stats.items():
        if effect == "change_player_health":
            player.hp += value
            logging.debug(f"{log_prefix} Alterando HP em {value}. Novo HP: {player.hp}")

    return turn_counter + 1

def get_status_by_name(stats, name):
    return next((s for s in stats if s.get("name") == name), None)
