# status_ui.py - Interface visual de status do jogador com curses

import curses

def show_status_curses(stdscr, player):
    curses.curs_set(0)
    stdscr.clear()

    def bar(value, max_value, width=30):
        filled = int((value / max_value) * width)
        return "█" * filled + "─" * (width - filled)

    stdscr.addstr(0, 0, f"========= {player.name} =========", curses.A_BOLD)
    stdscr.addstr(2, 2, f"HP:       [{bar(player.hp, 100)}] {player.hp}/100")
    stdscr.addstr(4, 2, f"Classe:   {player.class_type or 'Desconhecida'}")
    stdscr.addstr(5, 2, f"Status:   {player.status or 'Normal'}")

    stdscr.addstr(7, 0, "Atributos:", curses.A_UNDERLINE)
    stdscr.addstr(8, 2, f"Força:        {player.strength}")
    stdscr.addstr(9, 2, f"Agilidade:    {player.agility}")
    stdscr.addstr(10, 2, f"Furtividade:  {player.stealth}")
    stdscr.addstr(11, 2, f"Inteligência: {player.intelligence}")

    stdscr.addstr(13, 0, "(pressione qualquer tecla para sair)")
    stdscr.refresh()
    stdscr.getch()
