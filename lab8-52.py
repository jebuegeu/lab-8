from lab8_52 import is_prime, is_perfect, factorize

number = int(input("Введите целое число: "))

print("Простое число:", is_prime(number))
print("Совершенное число:", is_perfect(number))
print("Разложение на множители:", factorize(number))

