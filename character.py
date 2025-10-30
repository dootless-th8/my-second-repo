import random

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def attack(self, other):
        deal_damage = int(self.attack_power * random.randint(30, 90)/100)
        other.hp -= deal_damage
        print(f"{self.name} attacks {other.name} for {deal_damage} damage!")

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return f"{self.name}: {self.hp} HP"
