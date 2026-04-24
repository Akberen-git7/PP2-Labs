data = [12, 7, 20, 15, 8, 3, 50]

# 1-мысал: Тек жұп сандарды іріктеу
evens = list(filter(lambda x: x % 2 == 0, data))
print(f"Жұп сандар: {evens}")







# 2-мысал: 10-нан үлкен сандарды қалдыру
over_ten = list(filter(lambda x: x > 10, data))
print(f"10-нан үлкендері: {over_ten}")







# 3-мысал: "А" әрпінен басталатын сөздерді табу
fruits = ["Алма", "Банан", "Апельсин", "Шие"]
a_fruits = list(filter(lambda f: f.startswith("А"), fruits))
print(f"А-дан басталатын жемістер: {a_fruits}")








# 4-мысал: Тізімнен бос емес (None емес) мәндерді алу
values = [0, 1, False, True, "", "Сәлем"]
filtered_values = list(filter(lambda x: bool(x), values))
print(f"Маңызды мәндер: {filtered_values}")