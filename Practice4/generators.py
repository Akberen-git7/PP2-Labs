def squares(N):
    for i in range(1, N + 1):
        yield i ** 2

N = int(input())
for num in squares(N):
    print(num)










def even(n):
    for i in range(0, n + 1):
        if i % 2 == 0:
            yield i 

n = int(input())
print(",".join(str(x) for x in even(n)))












def divisible_by_3_and_4(n):
    for i in range(0, n + 1):
        if i % 12 == 0:
            yield i


n = int(input())
for num in divisible_by_3_and_4(n):
    print(num)









def squares(a, b):
    for i in range(a, b + 1):
        yield i ** 2

a = int(input())
b = int(input())

for num in squares(a, b):
    print(num)










def countdown(n):
    while n >= 0:
        yield n
        n -= 1

n = int(input())
for num in countdown(n):
    print(num)