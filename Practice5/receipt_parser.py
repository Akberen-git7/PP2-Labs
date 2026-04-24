import re
import json


with open("raw.txt", "r", encoding="utf-8") as f:
    text = f.read()





products = re.findall(r"\d+\.\s*\n(.+)", text)





prices_raw = re.findall(r"\d{1,3}(?:\s\d{3})*,\d{2}", text)

prices = []
for p in prices_raw:
    try:
        value = float(p.replace(" ", "").replace(",", "."))
        prices.append(value)
    except:
        pass






total_match = re.search(r"ИТОГО:\s*\n?\s*([\d\s]+,\d{2})", text)

total = None
if total_match:
    total = float(total_match.group(1).replace(" ", "").replace(",", "."))







datetime_match = re.search(
    r"Время:\s*(\d{2}\.\d{2}\.\d{4})\s*(\d{2}:\d{2}:\d{2})", text
)

date = None
time = None

if datetime_match:
    date = datetime_match.group(1)
    time = datetime_match.group(2)







payment = None

if re.search(r"Банковская карта", text):
    payment = "Bank Card"
elif re.search(r"Наличные", text):
    payment = "Cash"
else:
    payment = "Unknown"







data = {
    "date": date,
    "time": time,
    "payment_method": payment,
    "products": products,
    "prices": prices,
    "total": total
}







print(json.dumps(data, indent=4, ensure_ascii=False))