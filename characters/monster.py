from characters.character import Character
from combat.combat_system import attack
from inventory.item import Item
import random

class Monster(Character):
    def __init__(self, name, hp, attack_bonus, defense, xp_reward=0, gold_reward=0, loot_table=None, attack_type="Melee"):
        super().__init__(name, hp, attack_bonus, defense)
        self.xp_reward = xp_reward
        self.gold_reward = gold_reward
        self.loot_table = loot_table or [] # List of tuples (Item, drop_chance)
        self.attack_type = attack_type
        self.monster_class = self.__class__

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

    def drop_loot(self):
        gold = 0
        if self.gold_reward > 0:
            low = max(0, self.gold_reward // 2)
            gold = random.randint(low, self.gold_reward)

        loot = []
        if self.loot_table and random.random() < 0.6:
            dropped = random.choice(self.loot_table)
            loot_items.append(dropped)

        return gold, loot

    def total_defense(self):
        return self.defense

    def total_attack_bonus(self):
        return self.attack_bonus

class Goblin(Monster):
    def __init__(self):
        super().__init__(name="Goblin", hp=20, attack_bonus=3, defense=10, xp_reward=50)

class Skeleton(Monster):
    def __init__(self):
        super().__init__(name="Skeleton", hp=25, attack_bonus=5, defense=12, xp_reward=75)

class Wolf(Monster):
    def __init__(self):
        super().__init__(name="Wolf", hp=10, attack_bonus=4, defense=9, xp_reward=60)

