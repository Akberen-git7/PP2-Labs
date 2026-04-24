# 1-мысал: Сөздерді ұзындығы бойынша сұрыптау
words = ["алма", "банан", "ши", "апельсин"]
sorted_words = sorted(words, key=lambda s: len(s))
print(f"Ұзындығы бойынша: {sorted_words}")








# 2-мысал: Сөздіктер тізімін бағасы бойынша сұрыптау
products = [
    {"name": "Нан", "price": 150},
    {"name": "Сүт", "price": 400},
    {"name": "Май", "price": 800}
]
sorted_products = sorted(products, key=lambda x: x["price"])
print(f"Арзаннан қымбатқа: {sorted_products}")








# 3-мысал: Кортеждерді екінші элементі бойынша сұрыптау
points = [(1, 5), (3, 2), (4, 10)]
sorted_points = sorted(points, key=lambda p: p[1])
print(f"Екінші сан бойынша: {sorted_points}")







# 4-мысал: Студенттерді жасы бойынша кері бағытта сұрыптау
students = [("Әлі", 20), ("Сара", 18), ("Болат", 22)]
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print(f"Ең үлкеннен кішіге: {sorted_students}")