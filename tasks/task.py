

## ЗАДАНИЕ 1. Именованная функция


def format_price(price, currency="руб", discount=0):
    if price < 0 or discount < 0 or discount > 100:
        return "Ошибка: неверные данные"
    
    final_price = price * (1 - discount / 100)
    return f"{final_price:.2f} {currency}"

# Проверка
print(format_price(1500))           # 1500.00 руб
print(format_price(1500, "", 20))   # 1200.00 
print(format_price(-100, "USD", 10)) # Ошибка: неверные данные


## Задание 2. Анонимная функция, filter и map


nums = [-5, 0, 3, 7, -2, 9, 1, -8]

result = list(map(lambda x: x**2, filter(lambda x: x > 0, nums)))
print(result)  # [9, 49, 81, 1]


## Задание 3. Функция как аргумент


def transform_list(data, func):
    return [func(item) for item in data]

# Проверка
print(transform_list(["a", "b", "c"], lambda x: x.upper()))  # ['A', 'B', 'C']
print(transform_list([1, 2, 3], lambda x: x * 2))            # [2, 4, 6]


## Комплексное задание. Обработка списка товаров


products = [
    {"name": "Laptop", "price": 950, "rating": 4.5, "in_stock": True},
    {"name": "Mouse", "price": -10, "rating": 4.8, "in_stock": True},
    {"name": "Keyboard", "price": 120, "rating": 3.9, "in_stock": False},
    {"name": "Monitor", "price": 300, "rating": 4.2, "in_stock": True},
    {"name": "Headphones", "price": 80, "rating": 4.6, "in_stock": True}
]

# 1. Функция проверки
def is_valid(product):
    return product["price"] > 0 and product["rating"] >= 4.0 and product["in_stock"] == True

# 2. Фильтрация
filtered_products = list(filter(is_valid, products))

# 3. Добавление final_price через map
products_with_discount = list(map(lambda p: {**p, "final_price": p["price"] * 0.85}, filtered_products))

# 4. Сортировка по final_price
sorted_products = sorted(products_with_discount, key=lambda p: p["final_price"])

# 5. Функция вывода каталога
def print_catalog(items):
    for item in items:
        print(f"{item['name']} | Цена: {item['price']:.2f} | Итог: {item['final_price']:.2f}")

print_catalog(sorted_products)


## 5. Таблица умножения 10×10


for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} × {j} = {i * j}")


## 6. Угадай число


secret_number = 42
attempts = 0

while True:
    guess = int(input("Угадайте число: "))
    attempts += 1
    
    if guess < secret_number:
        print("Больше")
    elif guess > secret_number:
        print("Меньше")
    else:
        print("Победа!")
        break

print(f"Количество попыток: {attempts}")


## 7. Подсчёт гласных


text = input("Введите строку: ").lower()

vowels = set("aeiouyаеёиоуыэюя")

count = 0
for char in text:
    if char in vowels:
        count += 1

print(f"Количество гласных: {count}")


## 8. Факториал


def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

N = int(input("Введите N: "))
print(f"{N}! = {factorial(N)}")


## 9. Поиск максимума без max()

numbers = [12, -5, 0, 44, 23]

max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num

print(f"Максимальный элемент: {max_num}")


## 10. Последовательность Фибоначчи

python
N = int(input("Введите N: "))

a, b = 0, 1
count = 0

while count < N:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
print()


## Задача про произведение ненулевых цифр


def product_of_nonzero_digits(num):
    product = 1
    for digit_char in str(num):
        digit = int(digit_char)
        if digit != 0:
            product *= digit
    return product

A = int(input("Введите A: "))
B = int(input("Введите B: "))
K = int(input("Введите K: "))

found_numbers = []

for num in range(A, B + 1):
    if product_of_nonzero_digits(num) == K:
        found_numbers.append(num)

if found_numbers:
    print(f"Найдено чисел: {len(found_numbers)}")
    print(f"Минимальное: {min(found_numbers)}")
    print(f"Максимальное: {max(found_numbers)}")
else:
    print("Подходящих чисел не найдено")

