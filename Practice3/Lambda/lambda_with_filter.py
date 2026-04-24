sandar = [1, 2, 3, 4, 5]

# 1-мысал: Барлық сандардың квадратын алу
squares = list(map(lambda x: x**2, sandar))
print(f"Квадраттар: {squares}")






# 2-мысал: Мәтіндер тізімін бас әріпке айналдыру
names = ["асан", "үсен", "әлібек"]
upper_names = list(map(lambda s: s.upper(), names))
print(f"Бас әріптер: {upper_names}")






# 3-мысал: Екі тізімді өзара қосу
list1 = [1, 2, 3]
list2 = [10, 20, 30]
sum_lists = list(map(lambda x, y: x + y, list1, list2))
print(f"Тізімдер қосындысы: {sum_lists}")






# 4-мысал: Валютаны айырбастау (Теңгені долларға, курсы 450)
kzt_prices = [4500, 9000, 22500]
usd_prices = list(map(lambda p: p / 450, kzt_prices))
print(f"Доллармен бағасы: {usd_prices}")