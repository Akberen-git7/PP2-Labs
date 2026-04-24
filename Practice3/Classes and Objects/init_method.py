# 1-мысал: Пайдаланушы мәліметтері
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

u1 = User("Асхат", 25)
print(f"Есімі: {u1.name}, Жасы: {u1.age}")







# 2-мысал: Көлік сипаттамасы
class Vehicle:
    def __init__(self, type, max_speed):
        self.type = type
        self.max_speed = max_speed








# 3-мысал: Әдепкі мәні бар конструктор
class Laptop:
    def __init__(self, brand, ram=8):
        self.brand = brand
        self.ram = ram








# 4-мысал: Тізімді қабылдайтын конструктор
class Store:
    def __init__(self, items):
        self.items = items

shop = Store(["Нан", "Сүт", "Май"])