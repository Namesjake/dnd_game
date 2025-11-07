from characters.character import Character
from inventory.item import Item
from inventory.bag import Bag

class Player(Character):
    def __init__(self, name):
        super().__init__(name, hp=30, attack_bonus=5, defense=12)

        self.skills = {
            "Attack": 1,
            "Strength": 1,
            "Defense": 1,
            "Hitpoints": 10,
            "Ranged": 1,
            "Magic": 1,
            "Slayer": 1
        }

        self.bags = []  # A list of Bag objects

        self.equipment = {
            "weapon": None,
            "armor": None,
            "shield": None
        }

        self.gold = 0
        self.slayer_task = None
        self.exp = 0
        self.level = 1

    def starting_gear(self):
        """Give default starting equipment if beginning a new game."""
        if not self.bags:
            self.bags.append(Bag(name="Small Bag", size=10))  # Assuming numeric slot size

        # Create starting items
        sword = Item(name="Iron Sword", type="weapon")
        bow = Item(name="Short Bow", type="weapon")
        armor = Item(name="Leather Armor", type="armor")

        # Add items to inventory
        self.add_item(sword)
        self.add_item(bow)
        self.add_item(armor)

        # Auto-equip best gear
        self.equip_item(sword)
        self.equip_item(armor)

        print("✅ Starting gear equipped and stored in inventory.")

    def total_inventory_slots(self):
        """Return total available inventory slots across all bags."""
        return sum(bag.size for bag in self.bags)

    def add_item(self, item):
        """Try to place item into first available bag."""
        for bag in self.bags:
            if bag.add_item(item):
                print(f"Added {item.name} to {bag.name}")
                return True
        print("❌ No free space in any bag!")
        return False

    def list_inventory(self):
        """Return a flat list of all items in all bags."""
        items = []
        for bag in self.bags:
            items.extend(bag.list_items())
        return items

    def equip_item(self, item):
        """Equip the item to the correct equipment slot."""
        slot = item.type.lower()

        if slot not in self.equipment:
            print(f"❌ {item.name} cannot be equipped.")
            return False

        if self.equipment[slot]:
            print(f"Unequipped {self.equipment[slot].name}.")

        self.equipment[slot] = item
        print(f"✅ Equipped {item.name} as {slot}.")
        return True

    def total_attack_bonus(self):
        """Calculate total attack power including weapon bonuses."""
        weapon = self.equipment["weapon"]
        weapon_bonus = weapon.attack_bonus if weapon and hasattr(weapon, "attack_bonus") else 0
        return self.attack_bonus + weapon_bonus

    def total_defense(self):
        """Calculate total defense including armor and shield bonuses."""
        armor = self.equipment["armor"]
        shield = self.equipment["shield"]
        armor_bonus = armor.defense_bonus if armor and hasattr(armor, "defense_bonus") else 0
        shield_bonus = shield.defense_bonus if shield and hasattr(shield, "defense_bonus") else 0
        return self.defense + armor_bonus + shield_bonus

    def assign_slayer_task(self, master):
        self.slayer_task = master.assign_task()
        print(f"🎯 New Slayer Task Assigned: {self.slayer_task}")

    def record_slayer_kill(self, monster_name):
        if self.slayer_task and self.slayer_task.monster_type == monster_name:
            completed = self.slayer_task.complete_kill()
            if completed:
                print("🏁 Slayer Task Complete!")
                self.slayer_task = None
            else:
                print(f"Slayer Task Progress: {self.slayer_task.remaining} remaining.")

    def gain_xp(self, amount):
        self.exp += amount
        print(f"+{amount} XP (Total: {self.exp})")

        if self.exp >= self.level * 100:
            self.level += 1
            print(f"🎉 LEVEL UP! You are now level {self.level}.")
