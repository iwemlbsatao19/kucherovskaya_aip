# Практическое задание № 15. Работа с файлами
Сначала создаю файлы, с которыми работают задачи.
# режим 'w' - запись, файл создаётся заново
# encoding='utf-8' - чтобы русский текст нормально читался на Windows
with open('text.txt', 'w', encoding='utf-8') as f:
    f.write('Сегодня хорошая погода.\n')
    f.write('Мы пойдём гулять в парк.\n')
    f.write('Вечером будем читать и смотреть телевизор.\n')

# \t - символ табуляции, разделяет колонки
with open('prices.txt', 'w', encoding='utf-8') as f:
    f.write('Хлеб\t2\t50\n')
    f.write('Молоко\t3\t90\n')
    f.write('Сыр\t1\t400\n')

with open('forbidden_words.txt', 'w', encoding='utf-8') as f:
    f.write('hello email python the exam wor is')

with open('input.txt', 'w', encoding='utf-8') as f:
    f.write('Hello, world! Python IS the programming language of thE future. '
            'My EMAIL is....PYTHON is awesome!!!!')

with open('file.txt', 'w', encoding='utf-8') as f:
    f.write('Beautiful is better than ugly.\n')
    f.write('Explicit is better than implicit.\n')
    f.write('Simple is better than complex.\n')
    f.write('Complex is better than complicated.\n')

print('файлы созданы')
## Задача 1. Вывести содержимое файла построчно
with open('text.txt', encoding='utf-8') as f:   # with сам закроет файл
    for line in f:                # файл можно перебирать по строкам
        print(line.rstrip())      # rstrip убирает \n в конце строки
## Задача 2. Самое длинное слово
def longest_words(file):
    with open(file, encoding='utf-8') as f:
        words = f.read().split()          # read - весь текст, split - режем на слова
    words = [w.strip('.,!?:;') for w in words]   # убираем знаки препинания
    max_len = max(len(w) for w in words)         # длина самого длинного слова
    result = [w for w in words if len(w) == max_len]  # все слова такой длины
    if len(result) == 1:
        print(result[0])     # одно слово - выводим его
    else:
        print(result)        # несколько - выводим список


longest_words('text.txt')
## Задача 3. Стоимость заказа
total = 0
with open('prices.txt', encoding='utf-8') as f:
    for line in f:
        name, count, price = line.strip().split('\t')   # три колонки через табуляцию
        total = total + int(count) * int(price)         # количество * цена
        print(name, count, 'шт. по', price, 'руб.')
print('Итого:', total, 'руб.')
## Задача 4. Замена запрещённых слов
with open('forbidden_words.txt', encoding='utf-8') as f:
    forbidden = f.read().split()          # список запрещённых слов

file_name = input('Имя файла: ')
with open(file_name, encoding='utf-8') as f:
    text = f.read()

low = text.lower()       # копия в нижнем регистре, в ней и ищем слова
for w in forbidden:
    pos = low.find(w)                     # find возвращает -1, если не нашёл
    while pos != -1:
        stars = '*' * len(w)
        # заменяем кусок и в тексте, и в копии, чтобы позиции совпадали
        text = text[:pos] + stars + text[pos + len(w):]
        low = low[:pos] + stars + low[pos + len(w):]
        pos = low.find(w, pos + len(w))   # ищем дальше

print(text)
## Задача 5. Статистика по файлу
letters = 0
words = 0
lines = 0
with open('file.txt', encoding='utf-8') as f:
    for line in f:
        lines = lines + 1
        words = words + len(line.split())
        for ch in line:
            if 'a' <= ch.lower() <= 'z':   # только латинские буквы
                letters = letters + 1

print('Input file contains:')
print(letters, 'letters')
print(words, 'words')
print(lines, 'lines')