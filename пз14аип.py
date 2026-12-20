# Практическое задание № 14. Исключения
Общая функция для ввода числа с консоли. Если ввели не число или число меньше 1,
выводим ошибку и спрашиваем ещё раз.
def input_positive(text):
    while True:                      # повторяем, пока не введут правильно
        try:
            n = int(input(text))     # если ввели не число - будет ValueError
            if n <= 0:
                raise ValueError     # сами вызываем ошибку для 0 и отрицательных
            return n                 # всё хорошо - выходим из функции
        except ValueError:
            print('Ошибка: нужно целое число больше 0, попробуйте ещё раз')
## Задача 1. Словари с обработкой исключений
def max_dct(*dicts):
    result = {}
    for d in dicts:
        for key in d:
            if key in result:
                if d[key] > result[key]:
                    result[key] = d[key]
            else:
                result[key] = d[key]
    return result


def sum_dct(*dicts):
    result = {}
    for d in dicts:
        for key in d:
            if key in result:
                result[key] = result[key] + d[key]
            else:
                result[key] = d[key]
    return result


dicts = []                                       # сюда сложим введённые словари
count = input_positive('Сколько словарей? ')
for i in range(count):
    print('Словарь', i + 1)
    d = {}
    keys = input_positive('  сколько ключей? ')
    for j in range(keys):
        key = input('  ключ: ')                  # ключ - любая строка, ошибки нет
        d[key] = input_positive('  значение: ')  # значение - проверяем
    dicts.append(d)

print(dicts)
print('max:', max_dct(*dicts))   # *dicts - передаём словари из списка по одному
print('sum:', sum_dct(*dicts))
## Задача 2. Множество с обработкой исключений
def create_set():
    return [[] for i in range(10)]


def add(s, x):
    if x not in s[x % 10]:
        s[x % 10].append(x)


def find(s, x):
    return x in s[x % 10]


def find_pair(s, x):
    for cell in s:
        for a in cell:
            b = x - a
            if b != a and find(s, b):
                return a, b
    return 0, 0


s = create_set()
n = input_positive('N = ')
for i in range(n):
    add(s, input_positive('число: '))   # каждое число вводим с проверкой
x = input_positive('X = ')

print(s)
print('A, B =', find_pair(s, x))
## Задача 3. Треугольник и своё исключение
# свой класс исключения - просто наследуем от Exception
class TriangleError(Exception):
    pass


def check_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        raise TriangleError('стороны должны быть больше 0')
    # каждая сторона должна быть меньше суммы двух других
    if a + b <= c or a + c <= b or b + c <= a:
        raise TriangleError('одна сторона больше или равна сумме двух других')
    return True


for t in [[1, 2, 3], [2, 6, 5], [4, 3, 6], [99, 1, 80]]:
    try:
        check_triangle(t[0], t[1], t[2])
        print(t, '- треугольник существует')
    except TriangleError as e:        # e - текст ошибки, который мы передали в raise
        print(t, '- не существует:', e)
# ввод с консоли, пустая строка - выход
while True:
    line = input('Введите три стороны через пробел (Enter - выход): ')
    if line == '':
        break
    try:
        a, b, c = line.split()        # ValueError, если чисел не три
        a, b, c = float(a), float(b), float(c)   # ValueError, если не числа
        check_triangle(a, b, c)
        print('треугольник существует')
    except ValueError:
        print('Ошибка ввода: нужно три числа через пробел')
    except TriangleError as e:
        print('не существует:', e)
## Задача 4. Калькулятор
# перевод строки в число, со своим понятным текстом ошибки
def to_number(s):
    try:
        return float(s)
    except ValueError:
        raise ValueError('"' + s + '" - это не число')


def calc(line):
    parts = line.split()           # "2 + 6" -> ['2', '+', '6']
    if len(parts) != 3:
        raise ValueError('нужен формат: число знак число (через пробелы)')
    a = to_number(parts[0])
    op = parts[1]
    b = to_number(parts[2])
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b               # при b = 0 будет ZeroDivisionError
    else:
        raise ValueError('неизвестная операция ' + op)


for line in ['2 + 6', '4 / 1', '3 - 10', '5 / 0', '2 +', 'a * 3', '7 % 2']:
    try:
        print(line, '=', calc(line))
    except ZeroDivisionError:
        print(line, '- ошибка: деление на ноль')
    except ValueError as e:
        print(line, '- ошибка:', e)
# то же самое, но ввод с консоли
while True:
    line = input('Выражение (Enter - выход): ')
    if line == '':
        break
    try:
        print('=', calc(line))
    except ZeroDivisionError:
        print('Ошибка: деление на ноль')
    except ValueError as e:
        print('Ошибка:', e)