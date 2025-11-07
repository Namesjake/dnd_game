from characters.player import Player
from characters.monster import Goblin
from combat.combat_system import combat
from skills.slayer import SlayerMaster, SlayerTask
from save_manager import save_player, load_player

def main():
    # Try to load a saved player
    player = load_player(Player, SlayerTask)
    if not player:
        player = Player("Jake")
        player.starting_gear()
        print("Starting new game with default gear.")

    master = SlayerMaster("Turael", ["Goblin", "Skeleton", "Wolf"])

    # Assign a Slayer task if none exists
    if not player.slayer_task:
        player.assign_slayer_task(master)

    print(f"Slayer Task: Kill {player.slayer_task.amount} {player.slayer_task.monster_type}(s)")

    # Example battle
    goblin = Goblin()
    combat(player, goblin)

    # Save after each major event
    save_player(player)


if __name__ == "__main__":
    main()
