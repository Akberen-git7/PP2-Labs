# 1-мысал: Объект туралы ақпарат шығару
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):
        return f"{self.name}: Гав-гав!"







# 2-мысал: Математикалық амалдар әдісі
class Calculator:
    def add(self, a, b):
        return a + b








# 3-мысал: Объектінің күйін өзгерту
class Smartphone:
    def __init__(self, model):
        self.model = model
        self.battery = 100
    
    def use_app(self, percent):
        self.battery -= percent










# 4-мысал: Сәлемдесу әдісі
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    
    def info(self):
        print(f"Студент: {self.name}, Курс: {self.grade}")

s1 = Student("Диана", 2)
s1.info()