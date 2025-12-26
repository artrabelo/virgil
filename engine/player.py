from .inventory import Inventory

class Player:

    def __init__(self):
        self.name = None
        self.hp = 100
        self.class_type = None
        self.strength = 70
        self.agility = 50
        self.stealth = 40
        self.intelligence = 45
        self.status = "Normal"

        self.x = 0
        self.y = 0

        self.inventory = Inventory()
        self.custom_stats = {}

    def change_name(self, name=None):
        if name:
            self.name = name
        else:
            self.name = input("Digite o nome do seu personagem: ")

    def show_player_info(self):
        print(f"\n{self.name}\n{'-'*len(self.name)}\n")
        print(f"Classe: {self.class_type or 'Nenhuma'}")
        print(f"HP: {self.hp}")
        print(f"Força: {self.strength}")
        print(f"Agilidade: {self.agility}")
        print(f"Furtividade: {self.stealth}")
        print(f"Inteligência: {self.intelligence}")
        print(f"Status: {self.status}")

    def change_health(self, value):
        self.hp += value
        if value > 0:
            print(f"{self.name}'s health increased by {value}!")
        elif value < 0:
            print(f"{self.name}'s health reduced by {value}!")

    def open_inventory(self):
        self.inventory.show_inventory()

    def use_item(self, index):
        self.inventory.use_item(index, self)

    def remove_item(self, index):
        self.inventory.remove_item(index)

    def add_item(self, item):
        self.inventory.add_item(item)
