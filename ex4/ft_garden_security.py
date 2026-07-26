class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float = 0.8) -> None:
        self._name = name
        self._days = 0
        self._height = 0.0
        self.set_height(height)
        self.set_age(days)
        self._growth_rate = growth_rate

    def grow(self) -> None:
        self._height = round((self._height + self._growth_rate), 1)

    def age(self) -> None:
        self._days += 1

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: "
            f"{self._height}cm, {self._days} days old"
            )

    def set_height(self, height: float) -> bool:
        if height >= 0:
            self._height = height
            return True
        else:
            print(f"{self._name}: Error, height can't be negative")
            return False

    def set_age(self, days: int) -> bool:
        if days >= 0:
            self._days = days
            return True
        else:
            print(f"{self._name}: Error, age can't be negative")
            return False

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10, 0.8)
    print("Created: ", end="")
    plant.show()
    print()
    if not plant.set_height(25):
        print("Height update rejected")
    else:
        print(f"Height updated: {plant.get_height()}cm")

    if not plant.set_age(30):
        print("Age update rejected")
    else:
        print(f"Age updated: {plant.get_age()} days")

    print()

    if not plant.set_height(-1):
        print("Height update rejected")
    else:
        print(f"Height updated: {plant.get_height()}cm")

    if not plant.set_age(-1):
        print("Age update rejected")
    else:
        print(f"Age updated: {plant.get_age()} days")

    print()
    print("Current state: ", end="")
    plant.show()
