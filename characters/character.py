class Character:
    def __init__(self, name, hp, attack_bonus, defense, level=1):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack_bonus = attack_bonus
        self.defense = defense
        self.level = level
        self.xp = 0
        self.skills = {} # {skill_name: level}
        self.inventory = []

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

    def gain_xp(self, amount):
        self.xp += amount
        self.check_level_up()

    def check_level_up(self):
        xp_needed = 100 * (2 ** (self.level - 1))
        while self.xp >= xp_needed:
            self.xp -= xp_needed
            self.level += 1
            self.max_hp += 10
            self.attack_bonus += 2
            self.defense += 1
            self.hp = self.max_hp
            print(f"{self.name} leveled up to {self.level}!")

