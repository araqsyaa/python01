class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float) -> None:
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

    def get_name(self) -> str:
        return self._name


class Flower(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, color: str = "unknown") -> None:
        super().__init__(name, height, days, growth_rate)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloomed:
            print(f"{self._name.capitalize()} is blooming beautifully!")
        else:
            print(f"{self._name.capitalize()} has not bloomed yet")

    def get_bloomed(self) -> bool:
        return self._bloomed


class Tree(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, trunk_diameter: float = 5.0) -> None:
        super().__init__(name, height, days, growth_rate)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int, growth_rate: float,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, days, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def grow(self) -> None:
        super().grow()

    def show(self) -> None:
        super().show()
        print(
            f"Harvest season: {self._harvest_season}\n"
            f"Nutritional value: {self._nutritional_value}"
            )


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, 2.1, "red")
    flower.show()
    if not flower.get_bloomed():
        print(f"[asking the {flower.get_name().lower()} to bloom]")
        flower.bloom()
    flower.show()

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 2.1, 5.0)
    tree.show()
    print(f"[asking the {tree.get_name().lower()} to produce shade]")
    tree.produce_shade()

    print("\n=== Vegetable")
    vegetable = Vegetable("Tomato", 5.0, 10, 2.1, "April", 0)
    vegetable.show()
    print(f"[make {vegetable.get_name().lower()} grow and age for 20 days]")
    for _ in range(20):
        vegetable.grow()
        vegetable.age()

    vegetable.show()
