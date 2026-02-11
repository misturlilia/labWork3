age = int(input("Введіть ваш вік: "))

if age > 17:
    print("Вже не школяр")
elif age >= 16:
    print("Старша школа")
elif age >= 10:
    print("Середня школа")
elif age >= 6:
    print("Початкова школа")
else:
    print("Ще не школяр")