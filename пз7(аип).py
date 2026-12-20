# ПЗ 7. Хеш-таблица
import os
import hashlib
import secrets


# Задача 1
# В Python хеш-таблица - это словарь (dict): пары "ключ: значение".
# Функция добавляет элемент, только если такого ключа ещё нет.
def add_item(table, key, value):
    if key in table:                    # проверяем, есть ли уже такой ключ
        print("Ключ", key, "уже есть, не добавляем")
        return False
    table[key] = value                  # ключа нет - добавляем
    print("Добавили", key, "=", value)
    return True


print("Задача 1")
prices = {}
add_item(prices, "яблоко", 50)
add_item(prices, "банан", 70)
add_item(prices, "яблоко", 999)         # такой ключ уже есть
print("Таблица:", prices)
print()


# Задача 2
# Идея: считаем хеш-код содержимого каждого файла (md5).
# У одинаковых по содержанию файлов хеш-код одинаковый, даже если имена разные.
# Складываем в словарь: хеш-код -> список имён файлов с таким хеш-кодом.

# Хеш-код содержимого файла
def file_hash(path):
    with open(path, "rb") as f:         # "rb" - читаем файл как байты (подходит для любых файлов)
        data = f.read()
    return hashlib.md5(data).hexdigest()    # hexdigest() - хеш-код в виде строки


def find_same_files(folder):
    table = {}                          # хеш-код -> список имён
    for name in os.listdir(folder):     # перебираем всё, что лежит в папке
        path = os.path.join(folder, name)   # полный путь: папка + имя файла
        if not os.path.isfile(path):    # пропускаем вложенные папки
            continue
        h = file_hash(path)
        if h not in table:
            table[h] = []
        table[h].append(name)

    # оставляем только группы, где больше одного файла (это и есть одинаковые файлы)
    groups = []
    for names in table.values():
        if len(names) > 1:
            groups.append(names)
    return groups


# Папка "Директория_1" должна лежать рядом с этим файлом
print("Задача 2")
groups = find_same_files("Директория_1")
for g in groups:
    print("Одинаковые файлы:", g)
print()


# Задача 3
# Ищем копию файла в "Директория_1".
# Сравниваем не имена, а хеш-коды содержимого, поэтому:
# - файлы с разными именами, но одинаковым содержимым найдутся;
# - файлы с одинаковыми именами, но разным содержимым НЕ будут считаться копией.
def find_duplicate(file_path, folder="Директория_1"):
    my_hash = file_hash(file_path)      # хеш-код файла, для которого ищем копию
    result = []
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue
        # если проверяемый файл сам лежит в этой папке - это он сам, а не копия
        if os.path.abspath(path) == os.path.abspath(file_path):
            continue
        if file_hash(path) == my_hash:
            result.append(name)
    return result


print("Задача 3")
check_files = [
    "Другая_папка/мой файл.txt",        # имя другое, текст как у текст1.txt -> копия есть
    "Другая_папка/текст1.txt",          # имя как в Директория_1, но текст другой -> копии нет
    "Другая_папка/отчёт.pdf",           # тот же pdf под другим именем -> копия есть
]
for f in check_files:
    dup = find_duplicate(f)
    if len(dup) > 0:
        print(f, "-> есть копия:", dup)
    else:
        print(f, "-> копии нет")
print()


# Задача 4
# Хешируем пароль вместе с солью (salt) - это случайная добавка к паролю.
# sha256 - алгоритм хеширования. encode() переводит строку в байты, т.к. хеш работает с байтами.
def hash_password(password, salt):
    text = password + salt
    return hashlib.sha256(text.encode()).hexdigest()


# Статическая соль - одна и та же для всех паролей
STATIC_SALT = "my_salt_123"


def hash_static(password):
    return hash_password(password, STATIC_SALT)


# Динамическая соль - новая случайная для каждого пароля
def make_salt():
    return secrets.token_hex(8)         # случайная строка из 16 символов


print("Задача 4")
print("Статическая соль (одинаковые пароли -> одинаковые хеши):")
print("  qwerty:", hash_static("qwerty"))
print("  qwerty:", hash_static("qwerty"))

print("Динамическая соль (одинаковые пароли -> разные хеши):")
salt1 = make_salt()
salt2 = make_salt()
print("  qwerty, соль", salt1, ":", hash_password("qwerty", salt1))
print("  qwerty, соль", salt2, ":", hash_password("qwerty", salt2))
# С динамической солью по хешам не видно, что у двух людей одинаковый пароль,
# и перебор по словарю приходится делать для каждого пароля отдельно.
print()


# Задача 5
# Хеш-таблица users: логин -> [соль, хеш пароля].
# Сам пароль нигде не храним.
users = {}


def register(login, password):
    if login in users:
        print("Регистрация", login, ": логин уже занят")
        return False
    salt = make_salt()
    users[login] = [salt, hash_password(password, salt)]
    print("Регистрация", login, ": успешно")
    return True


def authorize(login, password):
    if login not in users:              # такого пользователя нет
        return False
    salt = users[login][0]
    saved_hash = users[login][1]
    # хешируем введённый пароль с той же солью и сравниваем с сохранённым хешем
    return hash_password(password, salt) == saved_hash


print("Задача 5")
register("anna", "12345")
register("ivan", "qwerty")
register("olga", "password1")
register("petr", "qwerty")              # пароль как у ivan, но хеш будет другой
register("maria", "mypass")
register("anna", "00000")               # логин уже есть

print("Что хранится в таблице:")
for login in users:
    print(" ", login, users[login])

print("Вход anna / 12345:", authorize("anna", "12345"))         # верный пароль
print("Вход anna / 11111:", authorize("anna", "11111"))         # неверный пароль
print("Вход petr / qwerty:", authorize("petr", "qwerty"))
print("Вход maria / mypass:", authorize("maria", "mypass"))
print("Вход oleg / 12345:", authorize("oleg", "12345"))         # нет такого пользователя
print()


# Задача 6
# Хеш-таблица на обычном списке из 20 ячеек, без dict.
# В ячейке лежит None (пусто), [название, цена] или метка DELETED (удалено).
# Хеш-функция: длина названия % 20.
# Коллизия (ячейка занята) - идём в следующую ячейку, пока не найдём свободную (линейное пробирование).
SIZE = 20
DELETED = "удалено"


def hash_function(name):
    return len(name) % SIZE


# Найти номер ячейки с ключом или -1
def ht_find(table, key):
    index = hash_function(key)
    for step in range(SIZE):
        cell = table[index]
        if cell is None:                # дошли до пустой ячейки - ключа точно нет
            return -1
        if cell != DELETED and cell[0] == key:
            return index
        index = (index + 1) % SIZE      # следующая ячейка (после 19 идёт 0)
    return -1


# Добавить элемент
def ht_add(table, key, value):
    found = ht_find(table, key)
    if found != -1:                     # такой ключ уже есть - просто меняем цену
        table[found][1] = value
        return found
    index = hash_function(key)
    for step in range(SIZE):
        if table[index] is None or table[index] == DELETED:     # свободная ячейка
            table[index] = [key, value]
            return index
        index = (index + 1) % SIZE
    print("Таблица заполнена, нужно её расширять")
    return -1


# Удалить элемент.
# Ставим метку DELETED, а не None: иначе поиск остановится на этой ячейке
# и не найдёт элементы, которые из-за коллизии лежат дальше.
def ht_delete(table, key):
    index = ht_find(table, key)
    if index == -1:
        return False
    table[index] = DELETED
    return True


# Коэффициент заполнения = заполненные ячейки / все ячейки
def load_factor(table):
    n = 0
    for cell in table:
        if cell is not None and cell != DELETED:
            n += 1
    return n / SIZE


def ht_print(table):
    for i in range(SIZE):
        print(" ", i, table[i])


print("Задача 6 a")
products = [
    ["Водоросли", 280],
    ["Картофель", 260],
    ["Лук-порей", 59],
    ["Манго", 291],
    ["Орехи", 266],
    ["Салями", 225],
    ["Специи", 283],
    ["Сыр сливочный", 152],
    ["Творог", 215],
    ["Тофу", 142],
    ["Хек", 248],
    ["Чай черный", 118],
    ["Чернила каракатицы", 95],
    ["Шампиньоны", 101],
    ["Финик", 104],
]

table = [None] * SIZE                   # 20 пустых ячеек
for p in products:
    index = ht_add(table, p[0], p[1])
    print(p[0], ": хеш", hash_function(p[0]), "-> ячейка", index)
ht_print(table)
print("Коэффициент заполнения:", load_factor(table))

print("Задача 6 b")
for name in ["Орехи", "Водоросли", "Специи", "Манго"]:
    ht_delete(table, name)
    print("Удалили", name)
ht_print(table)
print("Коэффициент заполнения:", load_factor(table))
print("Проверка поиска после удаления: Финик в ячейке", ht_find(table, "Финик"))
