from .style import style
from .event import execute_event

class Inventory:

    def __init__(self):
        self.items = []

    def add_item(self, item, quant=1, show_message=True):
        if item is None:
            raise ValueError("Tentativa de adicionar item inválido ao inventário.")
        item_copy = item.copy()
        item_copy["quant"] = quant
        self.items.append(item_copy)
        if show_message:
            print(f"Você encontrou: {style(item_copy['title'], fg=32)}")

    def remove_item(self, index):
        if 0 <= index < len(self.items):
            removed = self.items.pop(index)
            print(f"Item removido: {removed['title']}")
        else:
            print("Índice de item inválido.")

    def use_item(self, item_id, player):
        item = self.items[item_id]

        if item is None:
            print("Item não encontrado ou índice inválido.")
            return

        if not item.get("usable"):
            print("Este item não pode ser usado.")
            return

        effects = item.get("effects")
        if effects:
            execute_event(effects)

        if item.get("disposable"):
            self.remove_item(index)

    def show_inventory(self):
        print(f"\n=== {style('INVENTÁRIO', st=1)} ===")
        if not self.items:
            print("(vazio)\n")
            return

        for idx, item in enumerate(self.items):
            print(f"{idx}: {item['title']} (x{item['quant']})")
