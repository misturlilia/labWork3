num1 = int(input("Введіть перше число: "))
num2 = int(input("Введіть друге число: "))
num3 = int(input("Введіть третє число: "))

if num1 == num2 == num3:
    print("Всі числа збігаються (3)")
elif num1 == num2 or num2 == num3 or num1 == num3:
    print("Два числа збігаються (2)")
else:
    print("Всі числа є різними (0)")