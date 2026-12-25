
from geometry import circle_area, rectangle_area, triangle_area
from power import power_recursive, power_iterative


while True:
    print("\n===== МЕНЮ =====")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("4. Возведение в степень")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        r = float(input("Введите радиус: "))
        print("Площадь круга:", circle_area(r))

    elif choice == "2":
        a = float(input("Введите длину: "))
        b = float(input("Введите ширину: "))
        print("Площадь прямоугольника:", rectangle_area(a, b))

    elif choice == "3":
        a = float(input("Введите основание: "))
        h = float(input("Введите высоту: "))
        print("Площадь треугольника:", triangle_area(a, h))

    elif choice == "4":
        base = float(input("Введите основание: "))
        exp = int(input("Введите показатель степени: "))

        print("Рекурсивный способ:", power_recursive(base, exp))
        print("Итеративный способ:", power_iterative(base, exp))

    elif choice == "0":
        break

    else:
        print("Неверный пункт меню!")
