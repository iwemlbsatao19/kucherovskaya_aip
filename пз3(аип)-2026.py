# ПЗ 3. Рекурсия. Стек


# Задача 1
# Функция считает сумму цифр числа
def funct1(n):
    if n < 10:          # число из одной цифры - просто возвращаем его
        return n
    else:
        return n % 10 + funct1(n // 10)   # последняя цифра + сумма остальных цифр


print("Задача 1:", funct1(230))

# Стек вызовов для funct1(230):
# 3) funct1(2)   -> n < 10, возвращает 2
# 2) funct1(23)  -> 3 + funct1(2)  = 3 + 2 = 5
# 1) funct1(230) -> 0 + funct1(23) = 0 + 5 = 5
# Ответ: 5


# Задача 2
# Функция выводит все числа от k до n через пробел
def funct2(k, n):
    if k < n:
        return str(k) + " " + str(funct2(k + 1, n))
    else:
        return n


print("Задача 2:", funct2(4, 12))

# Стек вызовов для funct2(4, 12):
# 9) funct2(12, 12) -> k = n, возвращает 12
# 8) funct2(11, 12) -> "11 " + "12"
# 7) funct2(10, 12) -> "10 " + "11 12"
# 6) funct2(9, 12)  -> "9 " + "10 11 12"
# 5) funct2(8, 12)  -> "8 " + "9 10 11 12"
# 4) funct2(7, 12)  -> "7 " + "8 9 10 11 12"
# 3) funct2(6, 12)  -> "6 " + "7 8 9 10 11 12"
# 2) funct2(5, 12)  -> "5 " + "6 7 8 9 10 11 12"
# 1) funct2(4, 12)  -> "4 " + "5 6 7 8 9 10 11 12"
# Ответ: 4 5 6 7 8 9 10 11 12


# Задача 3
# а) сумма всех чисел списка
def rec_sum(arr):
    if len(arr) == 0:      # пустой список - сумма 0
        return 0
    return arr[0] + rec_sum(arr[1:])   # первый элемент + сумма остальных


# б) сумма только положительных чисел
def rec_sum_pos(arr):
    if len(arr) == 0:
        return 0
    if arr[0] > 0:
        return arr[0] + rec_sum_pos(arr[1:])
    return rec_sum_pos(arr[1:])   # отрицательное или 0 пропускаем


nums = [3, -2, 5, -7, 1, 4]
print("Задача 3 а:", rec_sum(nums))

if min(nums) < 0:   # по условию в списке должны быть отрицательные числа
    print("Задача 3 б:", rec_sum_pos(nums))
else:
    print("Задача 3 б: в списке нет отрицательных чисел")


# Задача 4
# Подсчёт нечётных чисел циклом
def count_odd_loop(arr):
    count = 0
    for x in arr:
        if x % 2 != 0:
            count += 1
    return count


# Подсчёт нечётных чисел рекурсией
def count_odd_rec(arr):
    if len(arr) == 0:
        return 0
    if arr[0] % 2 != 0:
        return 1 + count_odd_rec(arr[1:])
    return count_odd_rec(arr[1:])


arr = [1, 2, 3]
print("Задача 4 (цикл):", count_odd_loop(arr))
print("Задача 4 (рекурсия):", count_odd_rec(arr))

# Стек вызовов для count_odd_rec([1, 2, 3]):
# 4) count_odd_rec([])        -> список пустой, возвращает 0
# 3) count_odd_rec([3])       -> 3 нечётное: 1 + 0 = 1
# 2) count_odd_rec([2, 3])    -> 2 чётное:   0 + 1 = 1
# 1) count_odd_rec([1, 2, 3]) -> 1 нечётное: 1 + 1 = 2
# Ответ: 2


# Задача 5
# Алгоритм:
# 1. Идём по строке слева направо.
# 2. Открывающую скобку кладём в стек.
# 3. Если скобка закрывающая - смотрим верх стека.
#    Если стек пустой или сверху не её пара - последовательность неправильная.
#    Если пара совпала - убираем скобку из стека.
# 4. В конце стек должен быть пустым, тогда последовательность правильная.
def check_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        else:
            if len(stack) == 0 or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0


print("Задача 5 а:", check_brackets("{}[()](())"))
print("Задача 5 б:", check_brackets("()]()()[]"))


# Задача 6
# Сколько скобок нужно удалить, чтобы последовательность стала правильной.
# Считаем открытые скобки (balance).
# Если пришла ")" а открытых нет - её надо удалить.
# Открытые скобки, которые остались в конце, тоже надо удалить.

# Итеративный вариант (цикл)
def min_delete_loop(s):
    balance = 0
    delete = 0
    for ch in s:
        if ch == "(":
            balance += 1
        elif balance > 0:
            balance -= 1
        else:
            delete += 1
    return delete + balance


# Рекурсивный вариант
def min_delete_rec(s, balance=0):
    if len(s) == 0:
        return balance          # оставшиеся "(" удаляем
    if s[0] == "(":
        return min_delete_rec(s[1:], balance + 1)
    if balance > 0:
        return min_delete_rec(s[1:], balance - 1)
    return 1 + min_delete_rec(s[1:], balance)   # лишняя ")" - удаляем


s6 = "())(()"
print("Задача 6 (цикл):", min_delete_loop(s6))
print("Задача 6 (рекурсия):", min_delete_rec(s6))


# Задача 7
# Наименьшее число скобок, которые нужно добавить, и какие именно.
#
# Решаем задачу для кусков строки: s[i:j] - символы с номера i до j (не включая j).
# Посмотрим на первую скобку куска s[i]. У неё два варианта:
#   1) добавить ей новую парную скобку: это +1, дальше решаем для остатка s[i+1:j];
#   2) если s[i] открывающая - соединить её с подходящей закрывающей s[k] из этого же куска.
#      Тогда отдельно решаем то, что между ними (s[i+1:k]), и то, что после (s[k+1:j]).
# Пробуем все варианты и берём тот, где добавлять нужно меньше всего.
# Ответы для кусков запоминаем в словаре memo, чтобы не считать один кусок много раз.

close = {"(": ")", "[": "]", "{": "}"}      # открывающая -> её закрывающая
opening = {")": "(", "]": "[", "}": "{"}    # закрывающая -> её открывающая


# Сколько скобок нужно добавить к куску s[i:j]
def min_add(s, i, j, memo):
    if i >= j:                      # пустой кусок - ничего добавлять не нужно
        return 0
    if (i, j) in memo:              # этот кусок уже считали - берём готовый ответ
        return memo[(i, j)]

    # вариант 1: добавляем пару для s[i]
    best = 1 + min_add(s, i + 1, j, memo)

    # вариант 2: s[i] открывающая - ищем ей пару среди скобок куска
    if s[i] in close:
        for k in range(i + 1, j):
            if s[k] == close[s[i]]:
                cost = min_add(s, i + 1, k, memo) + min_add(s, k + 1, j, memo)
                if cost < best:
                    best = cost

    memo[(i, j)] = best
    return best


# Собираем исправленную строку, выбирая на каждом шаге тот же лучший вариант.
# В added записываем: какую скобку добавили и перед каким символом исходной строки.
def build(s, i, j, memo, added):
    if i >= j:
        return ""
    best = min_add(s, i, j, memo)

    if s[i] in close:
        # пробуем вариант 2: s[i] в паре с s[k]
        for k in range(i + 1, j):
            if s[k] == close[s[i]]:
                if min_add(s, i + 1, k, memo) + min_add(s, k + 1, j, memo) == best:
                    inside = build(s, i + 1, k, memo, added)    # то, что между парой
                    after = build(s, k + 1, j, memo, added)     # то, что после пары
                    return s[i] + inside + s[k] + after
        # вариант 1 для открывающей: ставим закрывающую сразу после неё
        added.append((close[s[i]], i + 1))
        return s[i] + close[s[i]] + build(s, i + 1, j, memo, added)

    # s[i] закрывающая: ставим открывающую прямо перед ней
    added.append((opening[s[i]], i))
    return opening[s[i]] + s[i] + build(s, i + 1, j, memo, added)


def fix_brackets(s):
    memo = {}
    added = []
    result = build(s, 0, len(s), memo, added)
    return added, result


print("Задача 7")
for s7 in ["([)", "([)]{"]:
    added, result = fix_brackets(s7)
    print(s7, "- нужно добавить скобок:", len(added))
    for b, pos in added:
        if pos == len(s7):
            print("  добавить", b, "в конец")
        else:
            print("  добавить", b, "перед символом номер", pos)
    print("  получится:", result, "правильная:", check_brackets(result))


# Задача 8
# Своя неправильная последовательность
s8 = "{[(])"
added, result = fix_brackets(s8)
print("Задача 8:", s8, "->", result)
print("Добавлено скобок:", len(added), "правильная:", check_brackets(result))
