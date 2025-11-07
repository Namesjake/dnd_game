import random
from faulthandler import register


class SlayerTask:
    def __init__(self, monster_type: str, amount: int):
        self.monster_type = monster_type
        self.amount = amount
        self.kills_done = 0

    @property
    def remaining(self):
        return max(self.amount - self.kills_done, 0)

    @property
    def total_required(self):
        return self.amount

    def register_kill(self):
        """Call this when the player kills a monster of this type."""
        if self.kills_done < self.amount:
            self.kills_done += 1
            print(f"Slayer Task Progress: {self.kills_done}/{self.amount} ({self.amount - self.kills_done})")
        else:
            print(f"Task complete! You've already slain all {self.amount} {self.monster_type}(s).")

    record_kill = register_kill

    def is_complete(self):
        return self.kills_done >= self.amount

    def __repr__(self):
        return f"{self.amount}x {self.monster_type} ({self.remaining} left)"


class SlayerMaster:
    def __init__(self, name: str, task_pool: list):
        self.name = name
        self.task_pool = {
            "Goblin": {"amount_range": (1, 5)},
            "Skeleton": {"amount_range": (1, 3)},
            "Zombie": {"amount_range": (2, 4)}
        }  # list of dicts

    def assign_task(self):
        monster_type = random.choice(list(self.task_pool.keys()))
        amount_range = self.task_pool[monster_type]["amount_range"]
        amount = random.randint(amount_range[0], amount_range[1])
        print(f"New Slayer Task: {amount}x {monster_type}")
        return SlayerTask(monster_type=monster_type, amount=amount)

