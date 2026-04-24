# 1-мысал: Жануарлар иерархиясы
class Animal:
    def eat(self):
        print("Бұл жануар тамақ жеп жатыр")

class Dog(Animal): # Мұрагерлік
    def bark(self):
        print("Ит үріп жатыр")









# 2-мысал: Қарапайым мұрагерлік
class Person:
    def breathe(self):
        print("Тыныс алу...")

class Student(Person):
    pass










# 3-мысал: Көліктер
class Vehicle:
    brand = "Белгісіз"

class Car(Vehicle):
    model = "Седан"










# 4-мысал: Техника
class Device:
    def turn_on(self):
        print("Құрылғы қосылды")

class Phone(Device):
    pass

# Тест:
rex = Dog()
rex.eat()  # Ата-анасынан алған әдіс
rex.bark() # Өз әдісі