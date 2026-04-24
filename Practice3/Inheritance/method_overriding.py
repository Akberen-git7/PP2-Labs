# 1-мысал: Дыбыстар
class Bird:
    def speak(self):
        print("Құс сайрайды")

class Duck(Bird):
    def speak(self): # Қайта анықтау (Override)
        print("Бақ-бақ!")










# 2-мысал: Фигуралар ауданы
class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side










# 3-мысал: Төлем жүйесі
class Payment:
    def pay(self):
        print("Төлем өңделуде")

class Cash(Payment):
    def pay(self):
        print("Қолма-қол төлем жасалды")












# 4-мысал: Сәлемдесу
class Greeting:
    def hello(self):
        print("Hello!")

class KazakhGreeting(Greeting):
    def hello(self):
        print("Сәлем!")