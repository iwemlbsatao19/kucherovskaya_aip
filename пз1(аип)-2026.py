#ЗАДАНИЕ 1
# Процесс - выполняющаяся программа, исполнение алгоритма
# Алгоритм - описание последовательности действий для реализации программы конечность присутствует
# Программа - реализация алгоритма

#ЗАДАНИЕ 2
# Решение квадратичных уравнений - строго по алгоритму по сути
# Сборка мебели по инструкции - по сути сама инструкция является алгоритмом сборки чего-либо

#ЗАДАНИЕ 3
#нет конечного результата

#ЗАДАНИЕ 4
# а.Известна фамилия, нужно найти номер в телефонной книге.
# можно применить бинарный поиск. O ( log n ).
# b. Известен номер, нужно найти фамилию в телефонной книге (Подсказка: Вам придется провести поиск по всей книге).
# O (n)
# c. Нужно прочитать телефоны всех людей в телефонной книге.
# O (n)

#ЗАДАНИЕ 5
# Для списка из 2048 элементов
# Простой (линейный) поиск в худшем случае: 2048 шагов
# Бинарный поиск в худшем случае: log₂(2048) = 11 шагов

# Если размер списка увеличился вдвое (стал 4096)
# Простой поиск: 4096 шагов (удвоилось)
# Бинарный поиск: log₂(4096) = 12 шагов (увеличился на 1)

#ЗАДАНИЕ 6
# a = [0,0,0,0,0,0,0,0,0,1,1,1,1,1]
# left = -1
# right = len(a)
# step = 1
# print("Исходный массив:", a)
# print("Ищем первую единицу...\n")
# while right - left > 1:
#     mid = (left + right) // 2
#     print(f"Шаг {step}: left={left}, right={right}, mid={mid}, a[mid]={a[mid]}")
#     if a[mid] == 0:
#         left = mid
#         print("  a[mid] == 0")
#     else:
#         right = mid
#         print("  a[mid] == 1")
#     step += 1
#
# print(f"\nпервая единица на индексе {right}")

#ЗАДАНИЕ 7
# a) Найти первое число, равное X
# def first_occurrence(arr, x):
#     left, right = 0, len(arr) - 1
#     result = -1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == x:
#             result = mid
#             right = mid - 1
#         elif arr[mid] < x:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return result
# arr = [1, 2, 2, 2, 3, 4, 5, 5, 6]
# X = 2
# print("первое вхождение 2:", first_occurrence(arr, X))
# b) найти последнее число, равное х
# python
# def last_occurrence(arr, x):
#     left, right = 0, len(arr) - 1
#     result = -1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == x:
#             result = mid
#             left = mid + 1    # ищем справам
#         elif arr[mid] < x:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return result
# print("последнее хождение 2:", last_occurrence(arr, X))  # 3
# c) Посчитать, сколько раз встречается X
# python
# def count_occurrences(arr, x):
#     first = first_occurrence(arr, x)
#     if first == -1:
#         return 0
#     last = last_occurrence(arr, x)
#     return last - first + 1
# print("количество вхождений 2:", count_occurrences(arr, X))  # 3
# d) найти индекс, с которого все числа чётные
# def first_even_index(arr):
#     left, right = 0, len(arr) - 1
#     result = len(arr)  # если чётные или пусто
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] % 2 == 0:  # чётное
#             result = mid
#             right = mid - 1
#         else:
#             left = mid + 1
#     return result
#
# arr = [1, 3, 5, 7, 2, 4, 6, 8]
# print("индекс первой чётной:", first_even_index(arr))  # 4
#
# #ЗАДАНИЕ 8
# import bisect
# def find_closest(A, x):
#     A_asc = A[::-1]
#     pos = bisect.bisect_left(A_asc, x)
#     candidates = []
#     if pos < len(A_asc):
#         candidates.append(A_asc[pos])
#     if pos > 0:
#         candidates.append(A_asc[pos-1])
#     if not candidates:
#         return None
#     min_diff = min(abs(c - x) for c in candidates)
#     result = [c for c in candidates if abs(c - x) == min_diff]
#     return sorted(result, reverse=True)
# A = [65, 43, 23, 11, 7]
# B = [3, 54, 23, 9, 65]
# for b in B:
#     closest = find_closest(A, b)
#     print(f"{b} -", " ".join(map(str, closest)) if closest else "нет")
