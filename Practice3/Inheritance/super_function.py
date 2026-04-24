# 1-мысал: Конструкторды толықтыру
class Parent:
    def __init__(self, name):
        self.name = name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name) # Ата-ананың __init__ шақыру
        self.age = age










# 2-мысал: Әдісті кеңейту
class Admin:
    def login(self):
        print("Жүйеге кіру...")

class SuperAdmin(Admin):
    def login(self):
        super().login()
        print("Барлық құқықтар тексерілді!")









# 3-мысал: Қызметкерлер
class Employee:
    def work(self):
        return "Жұмыс істеуде"

class Manager(Employee):
    def work(self):
        return super().work() + " және басқаруда"











# 4-мысал: Электронды хат
class Message:
    def send(self):
        print("Хат жіберілуде")

class EncryptedMessage(Message):
    def send(self):
        print("Хат шифрланды")
        super().send()