class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float) -> None:
        self._name = name
        self._days = 0
        self._height = 0.0
        self.set_height(height)
        self.set_age(days)
        self._growth_rate = growth_rate
        self._stats = Plant.Stats()

    def grow(self) -> None:
        self._height = round((self._height + self._growth_rate), 1)
        self._stats._grow_count += 1

    def age(self) -> None:
        self._days += 1
        self._stats._age_count += 1

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height}cm, "
            f"{self._days} days old"
            )
        self._stats._show_count += 1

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

    @staticmethod
    def is_older_than_a_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return Plant("Unknown plant", 0.0, 0, 0.0)

    class Stats():
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, {self._show_count} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, color: str) -> None:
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
                 growth_rate: float, trunk_diameter: float) -> None:
        super().__init__(name, height, days, growth_rate)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree.Stats = Tree.Stats()

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self._trunk_diameter}cm wide.")
        self._stats._shade_count += 1

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0

        def display(self) -> None:
            super().display()
            print(f"{self._shade_count} shade")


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
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(
            f"Harvest season: {self._harvest_season}\n"
            f"Nutritional value: {self._nutritional_value}"
            )


class Seed(Flower):
    def __init__(self, name: str, height: float, days: int, growth_rate: float,
                 color: str, seeds: int) -> None:
        super().__init__(name, height, days, growth_rate, color)
        self._seeds = 0
        self._total_seeds = seeds

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._total_seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant._stats.display()


if __name__ == "__main__":
    print("=== Garden Statistics ===")
    print("=== Check year-old")
    days = 30
    if Plant.is_older_than_a_year(days):
        print(f"Is {days} days more than a year? -> True")
    else:
        print(f"Is {days} days more than a year? -> False")

    days = 400
    if Plant.is_older_than_a_year(days):
        print(f"Is {days} days more than a year? -> True")
    else:
        print(f"Is {days} days more than a year? -> False")

    print("\n=== Flower")
    flower = Flower("Rose", 15.0, 10, 8.0, "red")
    flower.show()
    display_statistics(flower)
    print(f"[asking the {flower.get_name().lower()} to grow and bloom]")
    flower.bloom()
    flower.grow()
    flower.show()
    display_statistics(flower)

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 2.1, 5.0)
    tree.show()
    display_statistics(tree)
    print(f"[asking the {tree.get_name().lower()} to produce shade]")
    tree.produce_shade()
    display_statistics(tree)

    # print(f"\n=== Vegetable")
    # vegetable = Vegetable("Tomato", 5.0, 10, 2.1, "April", 0)
    # vegetable.show()
    # print(f"[make {vegetable.get_name().lower()} grow and age for 20 days]")
    # for _ in range(20):
    #     vegetable.grow()
    #     vegetable.age()

    print("\n=== Seed")
    seed = Seed("Sunflower", 80.0, 45, 1.5, "yellow", 42)
    seed.show()
    print(f"[make {seed.get_name().lower()} grow, age and bloom]")
    for _ in range(20):
        seed.grow()
        seed.age()
    seed.bloom()
    seed.show()
    display_statistics(seed)

    print("\n=== Anonymous")
    anonymous_plant = Plant.create_anonymous()
    anonymous_plant.show()
    display_statistics(anonymous_plant)
