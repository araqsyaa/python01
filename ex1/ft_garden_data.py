class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"
              )


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant1 = Plant("rose", 25, 30)
    plant1.show()
    plant2 = Plant("Sunflower", 80, 45)
    plant2.show()
    plant3 = Plant("CaCTUS", 15, 120)
    plant3.show()
