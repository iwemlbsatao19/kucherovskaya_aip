# Практическое задание № 13. Словарь. Множество
## Словари. Задание 1
# функция 1: если ключ повторяется, берём максимальное значение
def max_dct(*dicts):          # *dicts - можно передать сколько угодно словарей
    result = {}               # новый словарь
    for d in dicts:           # перебираем словари
        for key in d:         # перебираем ключи текущего словаря
            if key in result:             # такой ключ уже был
                if d[key] > result[key]:
                    result[key] = d[key]  # оставляем большее значение
            else:
                result[key] = d[key]      # ключ новый - просто переносим
    return result


# функция 2: если ключ повторяется, складываем значения
def sum_dct(*dicts):
    result = {}
    for d in dicts:
        for key in d:
            if key in result:
                result[key] = result[key] + d[key]  # ключ уже был - прибавляем
            else:
                result[key] = d[key]                # ключ новый - переносим
    return result


d1 = {'a': 5, 'b': 3, 'c': 7}
d2 = {'a': 9, 'b': 1, 'd': 4}
d3 = {'a': 2, 'e': 6}

print('max:', max_dct(d1, d2, d3))
print('sum:', sum_dct(d1, d2, d3))
## Множества. Задание 1
# множество - это список из 10 ячеек (0..9)
# в ячейку попадают числа с такой же последней цифрой
def create_set():
    return [[] for i in range(10)]


# добавление элемента
def add(s, x):
    cell = x % 10            # последняя цифра числа = номер ячейки
    if x not in s[cell]:     # в множестве не должно быть повторов
        s[cell].append(x)


# вывод всех элементов ячейки
def show_cell(s, cell):
    print('ячейка', cell, ':', s[cell])


# поиск числа - смотрим только в его ячейке
def find(s, x):
    return x in s[x % 10]


# удаление элемента
def remove(s, x):
    cell = x % 10
    if x in s[cell]:
        s[cell].remove(x)
        print(x, 'удалено')
    else:
        print(x, 'нет в множестве')


s = create_set()
for x in [15, 25, 3, 13, 40, 7, 25]:   # 25 два раза, добавится один раз
    add(s, x)

print(s)
show_cell(s, 5)
show_cell(s, 3)
print('13 есть?', find(s, 13))
print('99 есть?', find(s, 99))
remove(s, 13)
remove(s, 99)
print(s)
## Множества. Задание 2
# ищем два разных числа A и B из множества, чтобы A + B = X
def find_pair(s, x):
    for cell in s:            # перебираем ячейки
        for a in cell:        # перебираем числа в ячейке
            b = x - a         # такое число нужно в пару к a
            if b != a and find(s, b):   # числа разные и b есть в множестве
                return a, b
    return 0, 0               # пары не нашлось


nums = [12, 5, 7, 22, 3, 15, 7]   # последовательность, N = 7
s = create_set()
for n in nums:                    # создаём множество из последовательности
    add(s, n)
print(s)

print('X = 10:', find_pair(s, 10))    # 7 + 3
print('X = 34:', find_pair(s, 34))    # 12 + 22
print('X = 100:', find_pair(s, 100))  # пары нет
print('X = 14:', find_pair(s, 14))    # 7 + 7 нельзя, числа должны быть разные