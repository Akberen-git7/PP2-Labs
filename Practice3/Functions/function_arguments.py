# 1-мысал: Позициялық аргументтер (Реті маңызды)
def darje_esep(san, darje):
    print(f"{san} -ның {darje} дәрежесі: {san**darje}")







# 2-мысал: Әдепкі мәні бар аргумент (Default argument)
def el_tanu(el="Қазақстан"):
    print(f"Менің Отаным - {el}")






# 3-мысал: Тізімді аргумент ретінде беру
def tizim_korsetu(taomdar):
    for tamaq in taomdar:
        print(f"Мәзірде: {tamaq}")






# 4-мысал: Кілтті сөздер арқылы беру (Keyword arguments)
def sabaq_kestesi(pany, uaqyty):
    print(f"{pany} сабағы сағат {uaqyty}-да басталады.")

# Шақыру:
darje_esep(5, 2)
el_tanu()           # Әдепкі мәнді алады
tizim_korsetu(["Плау", "Манты", "Шұжық"])
sabaq_kestesi(uaqyty="09:00", pany="Математика")