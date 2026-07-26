class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float = 0.8) -> None:
        self.name = name
        self.height = height
        self.days = days
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self.height = round((self.height + self.growth_rate), 1)

    def age(self) -> None:
        self.days += 1

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: {self.height}cm, {self.days} days old"
            )


if __name__ == "__main__":
    plant = Plant("Rose", 25.0, 30, 0.8)
    print("=== Garden Plant Growth ===")
    plant.show()

    start_height = plant.height

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.age()
        plant.grow()
        plant.show()

    print(f"Growth this week: {round(plant.height - start_height, 1)}cm")
