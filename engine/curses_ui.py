# curses_ui.py - Interface de inventário e mapa com ncurses

import curses

def show_inventory_curses(stdscr, inventory):
    curses.curs_set(0)
    stdscr.clear()

    max_y, max_x = stdscr.getmaxyx()
    if max_y < 15 or max_x < 60:
        stdscr.addstr(0, 0, "Aumente o tamanho da janela do terminal.", curses.A_BOLD)
        stdscr.refresh()
        stdscr.getch()
        return

    selected = 0

    while True:
        stdscr.clear()

        # Lista de itens (coluna esquerda)
        stdscr.addstr(0, 0, "=== INVENTÁRIO ===", curses.A_BOLD)
        for idx, item in enumerate(inventory.items):
            name = f"{idx+1}. {item['name']}"
            if idx == selected:
                stdscr.addstr(idx + 2, 0, name, curses.A_REVERSE)
            else:
                stdscr.addstr(idx + 2, 0, name)

        # Painel de detalhes (coluna direita)
        if inventory.items:
            selected_item = inventory.items[selected]
            stdscr.addstr(0, 40, "=== DETALHES ===", curses.A_BOLD)
            stdscr.addstr(2, 40, f"Nome: {selected_item.get('name', 'Desconhecido')}")
            stdscr.addstr(3, 40, f"ID: {selected_item.get('shortname', 'N/A')}")
            stdscr.addstr(4, 40, f"Tipo: {selected_item.get('type', 'N/A')}")
            stdscr.addstr(5, 40, f"Quantidade: {selected_item.get('quantity', 1)}")

            desc = selected_item.get('description', '')
            if desc:
                desc_lines = [desc[i:i+30] for i in range(0, len(desc), 30)]
                for i, line in enumerate(desc_lines):
                    stdscr.addstr(7 + i, 40, line)

        stdscr.refresh()

        key = stdscr.getch()

        # Navegação
        if key == curses.KEY_UP:
            selected = (selected - 1) % len(inventory.items) if inventory.items else 0
        elif key == curses.KEY_DOWN:
            selected = (selected + 1) % len(inventory.items) if inventory.items else 0
        elif key in (10, 13):  # Enter
            return selected
        elif key in (27, ord('q')):  # ESC ou q
            return None

def show_map_curses(stdscr, game):
    curses.curs_set(0)
    y_max, x_max = game.get_map_size()
    cursor_y, cursor_x = game.player.y, game.player.x

    def draw_grid():
        stdscr.clear()
        stdscr.addstr(0, 0, f"=== MAPA: {game.get_map_name()} ===", curses.A_BOLD)
        offset_y = 2

        for y in range(y_max):
            for x in range(x_max):
                symbol = " . "
                for loc in game.map["locations"]:
                    if loc["position"] == [y, x]:
                        symbol = " ? "
                if [y, x] == [game.player.y, game.player.x]:
                    symbol = " @ "
                if [y, x] == [cursor_y, cursor_x]:
                    stdscr.addstr(offset_y + y, 2 + x * 4, symbol, curses.A_REVERSE)
                else:
                    stdscr.addstr(offset_y + y, 2 + x * 4, symbol)

        info_line = offset_y + y_max + 2
        stdscr.hline(info_line, 0, ord("-"), 40)
        location = game.check_location([cursor_y, cursor_x])
        if location:
            stdscr.addstr(info_line + 1, 0, f"Local: {location['name']}")
            if location.get("description"):
                stdscr.addstr(info_line + 2, 0, location["description"][:60])
        else:
            stdscr.addstr(info_line + 1, 0, "Nada aqui.")
        stdscr.addstr(info_line + 4, 0, "Use as setas para mover o cursor. Q para sair.")
        stdscr.refresh()

    while True:
        draw_grid()
        key = stdscr.getch()
        if key in (ord('q'), 27):
            break
        elif key in (curses.KEY_UP, ord('k')):
            cursor_y = (cursor_y - 1) % y_max
        elif key in (curses.KEY_DOWN, ord('j')):
            cursor_y = (cursor_y + 1) % y_max
        elif key in (curses.KEY_LEFT, ord('h')):
            cursor_x = (cursor_x - 1) % x_max
        elif key in (curses.KEY_RIGHT, ord('l')):
            cursor_x = (cursor_x + 1) % x_max
