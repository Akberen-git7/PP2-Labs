# 1-мысал: Ең қарапайым бос класс
class MyClass:
    pass






# 2-мысал: Қасиеті бар класс
class Car:
    brand = "Toyota"






# 3-мысал: Объект жасау (Instance)
c1 = Car()
print(f"Көлік бренді: {c1.brand}")







# 4-мысал: Класс ішіндегі қарапайым функция
class Robot:
    def say_hello(self):
        print("Сәлем! Мен роботпын.")

r1 = Robot()
r1.say_hello()