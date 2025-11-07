import json
from characters.player import Player
from skills.slayer import SlayerTask
from inventory.item import Item
from inventory.bag import Bag

SAVE_FILE = "player_save.json"

def save_player(player, Player):
    data = {
        "name": player.name,
        "hp": player.hp,
        "max_hp": player.max_hp,
        "gold": player.gold,
        "xp": player.xp,
        "level": player.level,
        "skills": player.skills,
        "bags": [
            {
                "name": bag.name,
                "size": bag.size,
                "items": [
                    {
                        "name": item.name,
                        "type": item.type,
                        "attack_bonus": item.attack_bonus,
                        "damage_bonus": item.damage_bonus,
                        "defense_bonus": item.defense_bonus,
                        "effect": item.effect
                    } for item in bag.items
                ]
            } for bag in player.bags
        ],
        "slayer_task": None
    }

    if player.slayer_task:
        data["slayer_task"] = {
            "monster_type": player.slayer_task.monster_type,
            "amount": player.slayer_task.amount,
            "kills_done": player.slayer_task.kills_done
        }

    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print(f"Game saved to {SAVE_FILE}.")

def load_player() -> Player:
    try:
        with open(SAVE_FILE) as f:
            data = json.load(f)
    except FileNotFoundError:
        print("No save file found. Starting a new game.")
        return None

    player = Player(data["name"])
    player.hp = data["hp"]
    player.max_hp = data["max_hp"]
    player.gold = data["gold"]
    player.xp = data["xp"]
    player.level = data["level"]
    player.skills = data["skills"]

    # Load bags
    player.bags = []
    for bag_data in data["bags"]:
        bag = Bag(name=bag_data["name"], size=bag_data["size"])
        for item_data in bag_data["items"]:
            item = Item(
                name=item_data["name"],
                type_=item_data["type"],
                attack_bonus=item_data.get("attack_bonus", 0),
                damage_bonus=item_data.get("damage_bonus", 0),
                defense_bonus=item_data.get("defense_bonus, 0"),
                effect=item_data.get("effect")
            )
            bag.add_item(item)
        player.bags.append(bag)

    # Load Slayer Task
    slayer_data = data.get("slayer_task")
    if slayer_data:
        task = SlayerTask(
            monster_type=slayer_data["monster_type"],
            amount=slayer_data["amount"]
        )
        task.kills_done = slayer_data["kills_done"]
        player.slayer_task = task

    print(f"Game loaded from {SAVE_FILE}.")
    return player