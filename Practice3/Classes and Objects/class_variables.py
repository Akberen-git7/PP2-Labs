# 1-мысал: Ортақ айнымалы (Барлық көлікте 4 дөңгелек)
class Auto:
    wheels = 4  # Класс айнымалысы
    def __init__(self, model):
        self.model = model # Объект айнымалысы








# 2-мысал: Объект санын санау
class Employee:
    count = 0  # Жұмысшылар саны
    def __init__(self, name):
        self.name = name
        Employee.count += 1










# 3-мысал: Тұрақты коэффициент (Салық пайызы)
class Product:
    tax = 0.12
    def __init__(self, price):
        self.price = price
    
    def get_final_price(self):
        return self.price + (self.price * self.tax)









# 4-мысал: Класс айнымалысын өзгерту
class Bank:
    bank_name = "Halyk"

b1 = Bank()
b2 = Bank()
Bank.bank_name = "Kaspi" # Екеуінде де өзгереді
print(b1.bank_name)
print(b2.bank_name)