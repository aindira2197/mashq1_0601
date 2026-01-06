class Fruit:
    def __init__(self, name, price_per_kg, weight):
        self.name = name
        self.price_per_kg = price_per_kg
        self.weight = weight

    def total_price(self):
        return self.price_per_kg * self.weight

    def info(self):
        print(f"Meva: {self.name}")
        print(f"1 kg narxi: {self.price_per_kg} so'm")
        print(f"O'g'irligi: {self.weight} kg")
        print(f"Umumiy narx: {self.total_price()} so'm")


# Obyekt
apple = Fruit("Olma", 8000, 2)
apple.info()
