class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float) -> None:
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
    plants = [Plant("Rose", 25.0, 30, 0.8),
              Plant("Oak", 200.0, 365, 0.8),
              Plant("Cactus", 5.0, 90, 0.8),
              Plant("Sunflower", 80.0, 45, 0.8),
              Plant("Fern", 15.0, 120, 0.8)
              ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
