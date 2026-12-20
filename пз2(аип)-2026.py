# Сортировка выбором. Сортировка пузырьком. Оценка итоговой сложности
import numpy as np
#Задача 1
# def showText(text): print(text)-одна операция print
# Итог: O(1)
#Задача2
# Два цикла ПОДРЯД по n элементов: O(n) + O(n) = O(2n)
# Итог: O(n)
#Задача 3
# Два ВЛОЖЕННЫХ цикла по n элементов: O(n) * O(n)
# Итог: O(n^2)
#Задача 4. Сортировка выбором ----------------
# 1) Описание: ищем минимум, ставим его в начало,
#    потом ищем минимум в оставшейся части и т.д.
#    [6, 12, 4, 3, 8] -> [3, 12, 4, 6, 8] -> [3, 4, 12, 6, 8]
#    -> [3, 4, 6, 12, 8] -> [3, 4, 6, 8, 12]
# 2) Только цикл for (через 1 массив - это же пункт 5)
def selection_for(a):
    a = a.copy()
    n = len(a)
    for i in range(n - 1):
        m = i                      # индекс минимума
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]    # обмен
    return a
# 3) Только цикл while
def selection_while(a):
    a = a.copy()
    n = len(a)
    i = 0
    while i < n - 1:
        m = i
        j = i + 1
        while j < n:
            if a[j] < a[m]:
                m = j
            j += 1
        a[i], a[m] = a[m], a[i]
        i += 1
    return a
# 4) Через 2 массива
def selection_two_arrays(a):
    old = a.copy()
    new = []
    while old:
        m = 0
        for j in range(len(old)):
            if old[j] < old[m]:
                m = j
        new.append(old.pop(m))     # переносим минимум в новый массив
    return new
# 5) Через 1 массив - это функция selection_for
#Задача 5
# 1) сравниваем соседей, если левый больше - меняем.
#    За каждый проход самый большой элемент "всплывает" в конец.
#    [6, 12, 4, 3, 8] -> [6, 4, 3, 8, 12] -> [4, 3, 6, 8, 12]
#    -> [3, 4, 6, 8, 12] -> [3, 4, 6, 8, 12]
# 2) Только цикл for
def bubble_for(a):
    a = a.copy()
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
# 3) Только цикл while
def bubble_while(a):
    a = a.copy()
    n = len(a)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
            j += 1
        i += 1
    return a
#Задачи 67
# verbose=True  -> печатать шаги
# reverse=True  -> сортировка по убыванию
def selection_sort(a, verbose=False, reverse=False):
    a = a.copy()
    n = len(a)
    steps = 0
    if verbose:
        print('Исходный массив:', a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if (a[j] > a[m]) if reverse else (a[j] < a[m]):
                m = j
        a[i], a[m] = a[m], a[i]
        steps += 1
        if verbose:
            print('Шаг', steps, ':', a)
    if verbose:
        print('Всего шагов:', steps)
        print('Отсортированный массив:', a)
    return a


def bubble_sort(a, verbose=False, reverse=False):
    a = a.copy()
    n = len(a)
    steps = 0
    if verbose:
        print('Исходный массив:', a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if (a[j] < a[j + 1]) if reverse else (a[j] > a[j + 1]):
                a[j], a[j + 1] = a[j + 1], a[j]
        steps += 1
        if verbose:
            print('Шаг', steps, ':', a)
    if verbose:
        print('Всего шагов:', steps)
        print('Отсортированный массив:', a)
    return a


#Задача 9
# Массив УЖЕ отсортирован -> сразу бинарный поиск.
# Итог: O(log n)
def binary_search(a, x):
    low, high = 0, len(a) - 1
    while low <= high:
        mid = (low + high) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return None
#Задача 10
# Массив НЕ отсортирован -> линейный поиск.
# Итог: O(n)
# (сортировка + бинарный поиск = O(n^2) + O(log n) = O(n^2) - хуже)
def linear_search(a, x):
    for i in range(len(a)):
        if a[i] == x:
            return i
    return None
#Задача 11
# a) первый элемент   O(1)
# b) минимум          O(n)
# c) максимум         O(n)
# d) линейный поиск   O(n)
# Итог: O(1) + O(n) + O(n) + O(n) = O(n)
# (если сначала сортировать, было бы O(n^2) - хуже)
def task11(a):
    print('Первый элемент:', a[0])
    mn = a[0]
    mx = a[0]
    for x in a:
        if x < mn:
            mn = x
        if x > mx:
            mx = x
    print('Минимум:', mn)
    print('Максимум:', mx)
    print('Индекс элемента 10:', linear_search(a, 10))
#Проверка
a = [6, 12, 4, 3, 8]

print('--- Задача 4 ---')
print(selection_for(a))
print(selection_while(a))
print(selection_two_arrays(a))

print('--- Задача 5 ---')
print(bubble_for(a))
print(bubble_while(a))

print('--- Задачи 6, 7: выбором ---')
selection_sort(a, verbose=True)
selection_sort(a, verbose=True, reverse=True)

print('--- Задачи 6, 7: пузырьком ---')
bubble_sort(a, verbose=True)
bubble_sort(a, verbose=True, reverse=True)

print('--- Задача 8 ---')
a20 = np.random.randint(low=0, high=100, size=20).tolist()
a50 = np.random.randint(low=0, high=100, size=50).tolist()
print('20 эл., выбором, по возрастанию:', selection_sort(a20))
print('20 эл., пузырьком, по убыванию: ', bubble_sort(a20, reverse=True))
print('50 эл., выбором, по возрастанию:', selection_sort(a50))
print('50 эл., пузырьком, по убыванию: ', bubble_sort(a50, reverse=True))

print('--- Задача 9 ---')
L1 = sorted(np.random.randint(0, 101, 50).tolist())
print('Индекс элемента 10:', binary_search(L1, 10))

print('--- Задача 10 ---')
L1 = np.random.randint(0, 101, 50).tolist()
print('Индекс элемента 10:', linear_search(L1, 10))

print('--- Задача 11 ---')
task11(L1)