# ПЗ 9. Множество
# Множество (set) - набор элементов без повторов и без порядка.


# Задача 1
print("Задача 1")
x = [5, 3, 6, 8, 3, 4, 6, 2, 1, 4, 5, 6, 7, 7]
y = [12, 1, 6, 7, 3, 22, 6, 2, 17, 4, 5, 67, 3, 9]

# Удаляем повторы из списка x: переносим в новый список только то, чего там ещё нет
new_x = []
for el in x:
    if el not in new_x:
        new_x.append(el)
x = new_x
print("x без повторов:", x)

# Превращаем списки во множества
x = set(x)
y = set(y)
print("x:", x)
print("y:", y)

# Число элементов
print("Элементов в y:", len(y))

# Проверка, входит ли элемент во множество
for el in [5, 8, 12, 9]:
    print(el, "входит в x:", el in x)

# Добавление элемента
x.add(9)
print("Добавили 9:", x)

# Удаление двумя способами:
# remove() - выдаст ошибку, если элемента нет
# discard() - ошибки не будет, если элемента нет (12 в x как раз нет)
x.remove(8)
x.discard(12)
print("Удалили 8 и 12:", x)

# Объединение - все элементы из x и из y
w = x | y
print("w = x | y:", w)

# Пересечение - общие элементы
print("Общие x & y:", x & y)

# Разность - есть в x, но нет в y
print("Только в x (x - y):", x - y)

# Симметричная разность - есть только в одном из двух
print("В x или y, но не в обоих (x ^ y):", x ^ y)

# Подмножество: все элементы x есть в w?
print("x подмножество w:", x.issubset(w))
print("y подмножество x:", y.issubset(x))

# Равенство множеств
print("x равно y:", x == y)

# x > y значит: x содержит все элементы y и ещё что-то (x строго больше y)
print("x > y:", x > y)
print("В x элементов больше, чем в y:", len(x) > len(y))

# frozenset - "замороженное" множество, его нельзя менять
fx = frozenset(x)
try:
    fx.add(19)
except AttributeError as e:         # у frozenset нет метода add, будет ошибка
    print("Добавить 19 в frozenset нельзя:", e)
print()


# Задача 2
# *dicts - функция принимает любое количество словарей, внутри это кортеж (список) словарей

# Если ключ повторяется - берём максимальное значение
def max_dct(*dicts):
    result = {}
    for d in dicts:                     # перебираем словари
        for key in d:                   # перебираем ключи в словаре
            if key not in result:
                result[key] = d[key]    # ключ встретился первый раз - просто переносим
            elif d[key] > result[key]:
                result[key] = d[key]    # нашли значение больше - заменяем
    return result


# Если ключ повторяется - складываем значения
def sum_dct(*dicts):
    result = {}
    for d in dicts:
        for key in d:
            if key not in result:
                result[key] = d[key]
            else:
                result[key] += d[key]
    return result


d1 = {"a": 5, "b": 2, "c": 7}
d2 = {"a": 9, "b": 1}
d3 = {"b": 4, "d": 3}
print("Задача 2")
print("max_dct:", max_dct(d1, d2, d3))
print("sum_dct:", sum_dct(d1, d2, d3))
print()


# Задача 3
# Создаём 2 текстовых файла с разным текстом
with open("file1.txt", "w", encoding="utf-8") as f:
    f.write("Кот сидит на окне. Кот смотрит на улицу и ждёт хозяина.")
with open("file2.txt", "w", encoding="utf-8") as f:
    f.write("Собака сидит у двери и ждёт хозяина. Собака любит гулять на улице.")


# Читаем файл и делаем множество слов
def read_words(filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    words = set()
    for word in text.lower().split():   # lower() - всё маленькими буквами, split() - режем на слова по пробелам
        word = word.strip(".,!?:;")     # убираем знаки препинания по краям слова
        if word != "":
            words.add(word)             # повторы множество само отбросит
    return words


w1 = read_words("file1.txt")
w2 = read_words("file2.txt")
print("Задача 3")
print("Уникальные слова файла 1:", w1)
print("Уникальные слова файла 2:", w2)
print("Слова из обоих файлов вместе (|):", w1 | w2)
print("Только в файле 1 (-):", w1 - w2)
print("Только в одном из файлов (^):", w1 ^ w2)
print("Есть в обоих файлах (&):", w1 & w2)

# Подмножества: возьмём из каждого файла только короткие слова (до 3 букв)
sub1 = set()
for word in w1:
    if len(word) <= 3:
        sub1.add(word)
sub2 = set()
for word in w2:
    if len(word) <= 3:
        sub2.add(word)
print("Подмножество файла 1:", sub1, "это подмножество:", sub1.issubset(w1))
print("Подмножество файла 2:", sub2, "это подмножество:", sub2.issubset(w2))
print("Подмножества равны:", sub1 == sub2)
print()


# Задача 4
# Для каждого числа a ищем пару b = X - a.
# Проверка "b in s" у множества очень быстрая, поэтому весь поиск - один проход.
def find_pair(s, target):
    for a in s:
        b = target - a
        if b != a and b in s:           # числа должны быть разные
            return a, b
    return 0, 0                         # пары нет


nums = [1, 10, 2, 4, 16, 7, 1, 2, 10, 7, 3]
s = set(nums)
print("Задача 4")
print("N =", len(nums), "X = 6")
print("Множество:", s)
print("Пара:", find_pair(s, 6))
print("Пара для X = 100:", find_pair(s, 100))
print()


# Задача 5*
# Своё множество на хеш-таблице из 10 ячеек.
# Номер ячейки = последняя цифра числа (число % 10).
# В каждой ячейке лежит список чисел (если у чисел одна последняя цифра - они в одной ячейке).
class MySet:
    def __init__(self):
        self.table = []
        for i in range(10):
            self.table.append([])       # 10 пустых ячеек

    # Номер ячейки для числа
    def index(self, number):
        return abs(number) % 10         # abs - чтобы у -25 тоже была ячейка 5

    # Добавление (без повторов, как и положено множеству)
    def add(self, number):
        cell = self.table[self.index(number)]
        if number not in cell:
            cell.append(number)

    # Все элементы одной ячейки
    def get_cell(self, key):
        return self.table[key]

    # Есть ли число в множестве: смотрим только в его ячейку, а не во все
    def contains(self, number):
        return number in self.table[self.index(number)]

    # Удаление
    def remove(self, number):
        cell = self.table[self.index(number)]
        if number in cell:
            cell.remove(number)
            return True
        return False

    # Все элементы множества одним списком
    def items(self):
        result = []
        for cell in self.table:
            for number in cell:
                result.append(number)
        return result

    def show(self):
        for i in range(10):
            print(" ", i, self.table[i])


print("Задача 5")
ms = MySet()
for n in [3456, 16, 21, 101, 7, 3456, 47, 90]:
    ms.add(n)
ms.show()
print("Ячейка 6:", ms.get_cell(6))
print("Есть 101:", ms.contains(101))
print("Есть 55:", ms.contains(55))
ms.remove(16)
print("Удалили 16, ячейка 6:", ms.get_cell(6))
print()


# Задача 6*
# Задача 4, но на своём множестве
def find_pair_myset(ms, target):
    for a in ms.items():
        b = target - a
        if b != a and ms.contains(b):
            return a, b
    return 0, 0


ms = MySet()
for n in nums:
    ms.add(n)
print("Задача 6")
print("Пара для X = 6:", find_pair_myset(ms, 6))
print("Пара для X = 100:", find_pair_myset(ms, 100))
