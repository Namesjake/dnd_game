class SlayerTask:
    def __init__(self, monster_class, required_kills, slayer_level=1):
        self.monster_class = monster_class
        self.required_kills = required_kills
        self.kills_done = 0
        self.slayer_level = slayer_level
        self.completed = False

    def register_kill(self):
        if not self.completed:
            self.kills_done += 1
            if self.kills_done >= self.required_kills:
                self.completed = True
                print(f"Slayer task complete! Killed {self.kills_done} {self.monster_class.name}s.")
            else:
                print(f"{self.kills_done}/{self.required_kills} {self.monster_class.name}s killed.")
