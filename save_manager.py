import json
import os

SAVE_FILE = "save.json"

def save_player(player):
    """Save the current player state to a JSON file."""
    try:
        data = {
            "name": player.name,
            "level": getattr(player, "level", 1),
            "exp": getattr(player, "exp", 0),
            "hp": player.hp,
            "max_hp": player.max_hp,
            "gold": getattr(player, "gold", 0),
            "inventory": [
                {"name": item.name,
                 "type": item.type,
                 "attack_bonus": item.attack_bonus,
                 "damage_bonus": item.damage_bonus,
                 "defense_bonus": item.defense_bonus,
                 "effect": item.effect,
                 "size": item.size,
                 "gold_amount": item.gold_amount
                 }
                for item in getattr(player, "inventory", [])
            ],
            "equipped_weapon": player.equipped_weapon.name if player.equipped_weapon else None,
            "equipped_armor": player.equipped_armor.name if player.equipped_armor else None,
            "slayer_task": {
                "monster_type": player.slayer_task.monster_type,
                "amount": player.slayer_task.amount,
                "kills_done": player.slayer_task.kills_done
            } if getattr(player, "slayer_task", None) else None
        }

        with open(SAVE_FILE, "w") as f:
            json.dump(data, f, indent=4)
        print("💾 Game saved successfully.")

    except Exception as e:
        print(f"⚠️ Failed to save game: {e}")


def load_player(Player, SlayerTask):
    """Load the player state from the save file. Returns a Player or None if not found."""
    if not os.path.exists(SAVE_FILE):
        print("No save file found. Starting a new game.")
        return None

    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        print("⚠️ Save file is missing or corrupted. Starting a new game.")
        return None

    if not data:
        print("⚠️ Empty save file detected. Starting a new game.")
        return None

    # ✅ Reconstruct Player
    player = Player(data["name"])
    player.level = data.get("level", 1)
    player.exp = data.get("exp", 0)
    player.hp = data.get("hp", 10)
    player.max_hp = data.get("max_hp", 10)
    player.gold = data.get("gold", 0)

    # ✅ Restore inventory items
    from inventory.item import Item  # lazy import to avoid circular dependency
    player.inventory = []
    for item_data in data.get("inventory", []):
        item = Item(
            name=item_data["name"],
            type=item_data["type"],
            attack_bonus=item_data.get("attack_bonus", 0),
            damage_bonus=item_data.get("damage_bonus", 0),
            defense_bonus=item_data.get("defense_bonus", 0),
            effect=item_data.get("effect"),
            size=item_data.get("size", 1),
            gold_amount=item_data.get("gold_amount", 0)
        )
        player.inventory.append(item)

    # ✅ Restore equipped items
    weapon_name = data.get("equipped_weapon")
    armor_name = data.get("equipped_armor")

    if weapon_name:
        weapon = next((i for i in player.inventory if i.name == weapon_name), None)
        if weapon:
            player.equip_weapon(weapon)

    if armor_name:
        armor = next((i for i in player.inventory if i.name == armor_name), None)
        if armor:
            player.equip_armor(armor)

    # ✅ Restore Slayer Task
    if data.get("slayer_task"):
        task_data = data["slayer_task"]
        task = SlayerTask(
            monster_type=task_data["monster_type"],
            amount=task_data["amount"]
        )
        task.kills_done = task_data.get("kills_done", 0)
        player.slayer_task = task

    print("✅ Save file loaded successfully!")
    return player
