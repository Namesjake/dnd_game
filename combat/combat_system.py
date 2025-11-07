from utils.dice import roll_d20, roll_damage
from inventory.item import Item  # make sure to import Item class

COMBAT_TRIANGLE = {
    "Melee": "Ranged",  # Melee > Ranged
    "Ranged": "Magic",  # Ranged > Magic
    "Magic": "Melee"    # Magic > Melee
}

CRIT_CHANCE = 0.05
CRIT_BONUS = 0.5


def get_combat_modifier(attacker_type, defender_type):
    if attacker_type not in COMBAT_TRIANGLE or defender_type not in COMBAT_TRIANGLE:
        return 0
    if COMBAT_TRIANGLE[attacker_type] == defender_type:
        return 2
    elif COMBAT_TRIANGLE[defender_type] == attacker_type:
        return -2
    return 0


def attack(attacker, defender, weapon: Item):
    attack_type = weapon.type
    skill_bonus = attacker.skills.get(attack_type, 0)
    triangle_mod = get_combat_modifier(attack_type, getattr(defender, 'attack_type', 'Melee'))

    roll = roll_d20()
    total_attack = roll + attacker.total_attack_bonus() + skill_bonus + weapon.attack_bonus + triangle_mod

    print(f"{attacker.name} rolls {roll} + {attacker.attack_bonus} + {skill_bonus} + "
          f"{weapon.attack_bonus} + {triangle_mod} = {total_attack} vs {defender.name}'s defense {defender.defense}")

    crit = (roll == 20)  # Natural 20 = crit

    if total_attack >= defender.total_defense():
        damage = roll_damage(base=6, bonus=skill_bonus + weapon.damage_bonus)
        if crit:
            damage = int(damage * (1 + CRIT_BONUS))
            print("Critical hit!")

        defender.take_damage(damage)
        print(f"Hit! {defender.name} takes {damage} damage. "
              f"({defender.hp}/{defender.max_hp} HP left)")
        return True
    else:
        print(f"{attacker.name} misses!")
        return False


def combat(player, monster):
    print(f"\n⚔️ {player.name} encounters {monster.name}!")

    while player.is_alive() and monster.is_alive():

        # Find the first weapon in the player’s bags
        weapon = None
        for bag in player.bags:
            if bag.items:
                weapon = bag.items[0]
                break

        if weapon is None:
            print("No weapon to attack with!")
            break

        # Player attacks monster
        attack(player, monster, weapon)
        if not monster.is_alive():
            print(f"{monster.name} defeated! You gain {monster.xp_reward} XP.")
            player.gain_xp(monster.xp_reward)

            #---------- Loot drops integration ----------
            gold, loot_items = monster.drop_loot()
            player.gold += gold
            print(f"You loot {gold} gold from the {monster.name}!")

            if loot_items:
                for item in loot_items:
                    print(f"You found: {item.name} ({item.type})")
                    player.bags[0].add_item(item)
            else:
                print("No items found this time.")

            #---------- Slayer Progress ----------
            if player.slayer_task and monster.name == player.slayer_task.monster_type:
                player.slayer_task.record_kill()

            break

        # Monster counterattacks (as Item)
        monster_weapon = Item(name="Claws", type="Melee", attack_bonus=2, damage_bonus=1)
        attack(monster, player, monster_weapon)

        if not player.is_alive():
            print(f"{player.name} has been defeated...")
            break

        if player.slayer_task and monster.name ==  player.slayer_task.monster_type:
            player.slayer_task.record_kill()