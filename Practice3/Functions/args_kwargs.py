# 1-мысал: *args - Барлық сандардың қосындысын табу
def barlyk_qosundy(*sandar):
    return sum(sandar)






# 2-мысал: *args - Тізімдегі элементтерді біріктіру
def sozderdi_qosy(*sozder):
    return " ".join(sozder)






# 3-мысал: **kwargs - Пайдаланушы профилін жасау
def profil_jasau(**maliymat):
    for kilt, man in maliymat.items():
        print(f"{kilt}: {man}")





# 4-мысал: *args және **kwargs бірге қолдану
def dukan_tizimi(dukan_aty, *zattar, **bagalar):
    print(f"Дүкен: {dukan_aty}")
    print(f"Тауарлар: {zattar}")
    print(f"Бағалары: {bagalar}")

# Шақыру:
print(f"Қосынды: {barlyk_qosundy(10, 20, 30, 40)}")
print(sozderdi_qosy("Python", "өте", "керемет", "тіл"))
profil_jasau(aty="Әли", jasy=21, qalasy="Астана")
dukan_tizimi("Magnum", "Нан", "Сүт", nan=200, sut=450)