class Item:
    def __init__(self, name, type, attack_bonus=0, damage_bonus=0, defense_bonus=0, effect=None, size=1, gold_amount=0):

        self.name = name
        self.type = type
        self.attack_bonus = attack_bonus
        self.damage_bonus = damage_bonus
        self.defense_bonus = defense_bonus
        self.effect = effect
        self.size = size
        self.gold_amount = gold_amount

    def __str__(self):
        return f"{self.name} ({self.type})"

    def __repr__(self):
        if self.gold_amount > 0:
            return f"{self.gold_amount} gold"
        return f"{self.name} ({self.type})"
