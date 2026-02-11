symbol = input("Введіть символ-дужку: ")

if symbol == "(" or symbol == ")":
    print("Кругла дужка")
elif symbol == "[" or symbol == "]":
    print("Квадратна дужка")
elif symbol == "{" or symbol == "}":
    print("Фігурна дужка")
else:
    print("Неправильний формат вхідних даних")