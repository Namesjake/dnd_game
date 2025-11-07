from tkinter.font import names


class Bag:
    def __init__(self, name, size):
        self.name = name
        self.size = self._convert_size_to_capacity(size)
        self.items = []

    def _convert_size_to_capacity(self, size):
        size_map = {
            "Small": 5,
            "Medium": 10,
            "Large": 20
        }
        return size_map.get(size, 5)

    def add_item(self, item):
        if len(self.items) < self.size:
            self.items.append(item)
            print(f"Added {item.name} to {self.name}")
        else:
            print(f"{self.name} is full! Could not add {item.name}.")
            return True
        return False

    def list_items(self):
        return [str(item) for item in self.items]