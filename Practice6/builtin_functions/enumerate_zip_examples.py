names = ["Ali", "Aruzhan", "Dias"]
scores = [85, 90, 78]

# enumerate
for i, name in enumerate(names):
    print(i, name)

# zip
for name, score in zip(names, scores):
    print(name, score)






x = "10"
y = int(x)

print(type(x))
print(type(y))