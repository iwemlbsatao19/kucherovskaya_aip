# ПЗ 4. Быстрая сортировка. Сортировка слиянием
import random


# Задача 1
# 1) Вывод каждого элемента массива         - O(n)
# 2) Удвоение каждого элемента массива      - O(n)
# 3) Удвоение только первого элемента       - O(1)
# 4) Таблица умножения для всех элементов   - O(n^2)


# Задача 2
# Рекурсивный подсчёт элементов в списке
def count(arr):
    if len(arr) == 0:
        return 0
    return 1 + count(arr[1:])


print("Задача 2:", count([5, 8, 1, 9, 3]))


# Задача 3
# Рекурсивный поиск наибольшего числа
def find_max(arr):
    if len(arr) == 1:           # один элемент - он и есть максимум
        return arr[0]
    m = find_max(arr[1:])       # максимум среди остальных
    if arr[0] > m:
        return arr[0]
    return m


print("Задача 3:", find_max([5, 8, 1, 9, 3]))


# Задача 4
# Шаги сортировок и стек вызовов печатаются программой в задаче 5.
# Отступ слева = уровень рекурсии (чем больше отступ, тем глубже вызов в стеке).


# Задача 5
# Быстрая сортировка
# pivot_type: 1 - первый элемент, 2 - последний, 3 - случайный
# reverse: False - по возрастанию, True - по убыванию
def quick_sort(arr, pivot_type, reverse, level=0):
    space = "    " * level
    print(space + "массив:", arr)

    if len(arr) < 2:            # 0 или 1 элемент - уже отсортировано
        return arr

    # выбираем опорный элемент
    if pivot_type == 1:
        i = 0
    elif pivot_type == 2:
        i = len(arr) - 1
    else:
        i = random.randint(0, len(arr) - 1)
    pivot = arr[i]

    # делим на меньшие (и равные) и большие
    less = []
    greater = []
    for j in range(len(arr)):
        if j == i:
            continue
        if arr[j] <= pivot:
            less.append(arr[j])
        else:
            greater.append(arr[j])

    print(space + "опорный:", pivot, "меньше:", less, "больше:", greater)

    # сортируем обе части и собираем
    left = quick_sort(less, pivot_type, reverse, level + 1)
    right = quick_sort(greater, pivot_type, reverse, level + 1)
    if reverse:
        result = right + [pivot] + left
    else:
        result = left + [pivot] + right

    print(space + "собрали:", result)
    return result


# Сортировка слиянием
def merge_sort(arr, reverse, level=0):
    space = "    " * level
    print(space + "делим:", arr)

    if len(arr) < 2:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid], reverse, level + 1)
    right = merge_sort(arr[mid:], reverse, level + 1)

    # слияние: берём меньший (или больший при убывании) из двух
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if reverse:
            take_left = left[i] >= right[j]
        else:
            take_left = left[i] <= right[j]
        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # что осталось - просто дописываем в конец
    result += left[i:]
    result += right[j:]

    print(space + "слили:", left, "+", right, "->", result)
    return result


# Исходные данные (вариант 1, поменяй на свой)
my_data = [45, 67, 79, 40, 40, 23, 15, 29, 47]

tests = [
    my_data,
    random.sample(range(0, 101), 10),                       # 10 чисел без повторов [0; 100]
    [random.randint(0, 100) for _ in range(20)],            # 20 чисел с повторами [0; 100]
    [random.randint(-100, 100) for _ in range(30)],         # 30 чисел [-100; 100]
    [random.randint(-1000, 1000) for _ in range(50)],       # 50 чисел [-1000; 1000]
]

pivot_type = int(input("Опорный элемент (1 - первый, 2 - последний, 3 - случайный): "))
order = int(input("Сортировка (1 - по возрастанию, 2 - по убыванию): "))
reverse = order == 2

for arr in tests:
    print()
    print("Исходный массив:", arr)

    print("Быстрая сортировка:")
    res1 = quick_sort(arr, pivot_type, reverse)
    print("Результат:", res1)

    print("Сортировка слиянием:")
    res2 = merge_sort(arr, reverse)
    print("Результат:", res2)

    # проверка через встроенную сортировку
    print("Верно:", res1 == sorted(arr, reverse=reverse) and res2 == sorted(arr, reverse=reverse))


# Задача 6
# Отсортированный массив отсортировать по модулю.
# Отрицательные числа по модулю идут в обратном порядке, положительные - в прямом.
# Ставим один указатель на последний отрицательный (идёт влево),
# второй на первый неотрицательный (идёт вправо) и сливаем, как в сортировке слиянием.
# Время O(n) - один проход.
def sort_by_abs(arr):
    k = 0
    while k < len(arr) and arr[k] < 0:     # ищем первый неотрицательный
        k += 1

    i = k - 1      # отрицательные
    j = k          # положительные
    result = []
    while i >= 0 and j < len(arr):
        if abs(arr[i]) <= arr[j]:
            result.append(arr[i])
            i -= 1
        else:
            result.append(arr[j])
            j += 1

    while i >= 0:
        result.append(arr[i])
        i -= 1
    while j < len(arr):
        result.append(arr[j])
        j += 1
    return result


print()
print("Задача 6:", sort_by_abs([-8, -5, -2, 0, 1, 3, 6]))
