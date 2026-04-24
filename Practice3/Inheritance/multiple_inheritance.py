# 1-мысал: Екі ата-ана
class Father:
    f_name = "Әкесі"

class Mother:
    m_name = "Анасы"

class Son(Father, Mother):
    pass









# 2-мысал: Функционалды біріктіру
class Camera:
    def take_photo(self):
        print("Фото түсірілді")

class Player:
    def play_music(self):
        print("Музыка қосылды")

class Smartphone(Camera, Player):
    pass











# 3-мысал: Құстар мен ұшақтар
class Flyer:
    def fly(self):
        print("Ұша алады")

class Swimmer:
    def swim(self):
        print("Жүзе алады")

class Duck(Flyer, Swimmer):
    pass











# 4-мысал: Күрделі робот
class Moveable:
    def move(self):
        print("Қозғалуда")

class Talkable:
    def speak(self):
        print("Сөйлеуде")

class Android(Moveable, Talkable):
    pass

# Тест:
iphone = Smartphone()
iphone.take_photo()
iphone.play_music()