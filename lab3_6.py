a = float(input("Введіть сторону a: "))
b = float(input("Введіть сторону b: "))
c = float(input("Введіть сторону c: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Трикутник рівносторонній")
    elif a == b or b == c or a == c:
        print("Трикутник рівнобедрений")
    else:
        print("Трикутник різносторонній")
else:
    print("Трикутник не існує")
