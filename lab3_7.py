hour = int(input("Введіть час (0-23): "))

if hour < 0 or hour > 23:
    print("Неправильне значення часу. Введіть число від 0 до 23")
else:
    if 0 <= hour < 6:
        print("Ніч")
    elif 6 <= hour < 12:
        print("Ранок")
    elif 12 <= hour < 18:
        print("День")
    else:
        print("Вечір")
