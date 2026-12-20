# ПЗ 5. Очередь
from collections import deque
from queue import Queue, LifoQueue


# Задача 1
# Стек из N чисел, потом достаём все элементы
N = 5
nums = [3, 8, 1, 6, 4]

# через список
stack = []
for x in nums:
    stack.append(x)          # кладём наверх
print("Задача 1 (list):")
k = 0
while len(stack) > 0:
    print(stack.pop())       # берём сверху
    k += 1
print("Извлечено:", k)

# через deque
stack = deque()
for x in nums:
    stack.append(x)
print("Задача 1 (deque):")
k = 0
while len(stack) > 0:
    print(stack.pop())
    k += 1
print("Извлечено:", k)

# через LifoQueue
stack = LifoQueue()
for x in nums:
    stack.put(x)
print("Задача 1 (LifoQueue):")
k = 0
while not stack.empty():
    print(stack.get())
    k += 1
print("Извлечено:", k)


# Задача 2
# Перекладываем все элементы из первого стека во второй
s1 = [1, 2, 3]
s2 = [10, 20]
while len(s1) > 0:
    s2.append(s1.pop())
print("Задача 2:", s1, s2)


# Задача 3
# Из одного стека делаем два: с чётными и с нечётными числами

# через deque
s = deque([1, 2, 3, 4, 5, 6, 7])
even = deque()
odd = deque()
while len(s) > 0:
    x = s.pop()
    if x % 2 == 0:
        even.append(x)
    else:
        odd.append(x)
print("Задача 3 (deque): чётные", list(even), "нечётные", list(odd))

# через LifoQueue
s = LifoQueue()
for x in [1, 2, 3, 4, 5, 6, 7]:
    s.put(x)
even = LifoQueue()
odd = LifoQueue()
while not s.empty():
    x = s.get()
    if x % 2 == 0:
        even.put(x)
    else:
        odd.put(x)
print("Задача 3 (LifoQueue): чётные", list(even.queue), "нечётные", list(odd.queue))


# Задача 4
# Очередь из N чисел (N > 10), потом достаём все
nums = [5, 12, 7, 3, 9, 14, 1, 8, 6, 11, 2, 10]

# через список
q = []
for x in nums:
    q.append(x)              # ставим в конец
print("Задача 4 (list):")
k = 0
while len(q) > 0:
    print(q.pop(0))          # берём из начала
    k += 1
print("Извлечено:", k)

# через deque
q = deque()
for x in nums:
    q.append(x)
print("Задача 4 (deque):")
k = 0
while len(q) > 0:
    print(q.popleft())
    k += 1
print("Извлечено:", k)

# через Queue
q = Queue()
for x in nums:
    q.put(x)
print("Задача 4 (Queue):")
k = 0
while not q.empty():
    print(q.get())
    k += 1
print("Извлечено:", k)


# Задача 5
# Первая очередь - числа с нечётными индексами, вторая - с чётными
nums = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
q_odd = deque()
q_even = deque()
for i in range(len(nums)):
    if i % 2 != 0:
        q_odd.append(nums[i])
    else:
        q_even.append(nums[i])
print("Задача 5: нечётные индексы", list(q_odd), "чётные индексы", list(q_even))


# Задача 6
# Первая очередь - нечётные числа, вторая - чётные
nums = [4, 7, 2, 9, 1, 6, 3, 8, 5, 10]
q_odd = deque()
q_even = deque()
for x in nums:
    if x % 2 != 0:
        q_odd.append(x)
    else:
        q_even.append(x)
print("Задача 6: нечётные", list(q_odd), "чётные", list(q_even))


# Задача 7
# Добавляем D в конец и достаём первый элемент
D = 100
q = deque([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
q.append(D)
first = q.popleft()
print("Задача 7: извлекли", first, "очередь:", list(q))


# Задача 8
# Достаём N первых элементов (или все, если их меньше)
def take_n(q, n):
    k = 0
    while k < n and len(q) > 0:
        print(q.popleft())
        k += 1


q = deque([1, 2, 3, 4, 5])
print("Задача 8:")
take_n(q, 3)
print("Осталось:", list(q))


# Задача 9
# Достаём элементы, пока первый элемент не станет чётным
q = deque([1, 3, 5, 6, 7, 8])
print("Задача 9:")
while len(q) > 0 and q[0] % 2 != 0:     # q[0] - первый в очереди
    print(q.popleft())
print("Осталось:", list(q))


# Задача 10
# Перекладываем всю первую очередь в конец второй
q1 = deque([1, 2, 3])
q2 = deque([10, 20])
while len(q1) > 0:
    q2.append(q1.popleft())
print("Задача 10:", list(q1), list(q2))


# Задача 11
# Перекладываем N первых элементов первой очереди в конец второй

# через deque
def move_n_deque(q1, q2, n):
    k = 0
    while k < n and len(q1) > 0:
        q2.append(q1.popleft())
        k += 1


q1 = deque([1, 2, 3, 4, 5])
q2 = deque([10, 20])
move_n_deque(q1, q2, 3)
print("Задача 11 (deque):", list(q1), list(q2))


# через Queue
def move_n_queue(q1, q2, n):
    k = 0
    while k < n and not q1.empty():
        q2.put(q1.get())
        k += 1


q1 = Queue()
q2 = Queue()
for x in [1, 2, 3, 4, 5]:
    q1.put(x)
for x in [10, 20]:
    q2.put(x)
move_n_queue(q1, q2, 3)
print("Задача 11 (Queue):", list(q1.queue), list(q2.queue))


# Задача 12
# Объединяем две очереди одинаковой длины, элементы чередуются
q1 = deque([1, 3, 5, 7])
q2 = deque([2, 4, 6, 8])
q = deque()
while len(q1) > 0:
    q.append(q1.popleft())
    q.append(q2.popleft())
print("Задача 12:", list(q))


# Задача 13
# Сливаем две упорядоченные очереди в одну упорядоченную

# через deque
def merge_deque(q1, q2):
    q = deque()
    while len(q1) > 0 and len(q2) > 0:
        if q1[0] <= q2[0]:            # сравниваем первые элементы
            q.append(q1.popleft())
        else:
            q.append(q2.popleft())
    while len(q1) > 0:                # дописываем остаток
        q.append(q1.popleft())
    while len(q2) > 0:
        q.append(q2.popleft())
    return q


q1 = deque([1, 4, 6, 9])
q2 = deque([2, 3, 7, 10, 12])
print("Задача 13 (deque):", list(merge_deque(q1, q2)))


# через Queue
# В Queue нельзя посмотреть первый элемент, поэтому
# достаём по одному и держим текущие значения в переменных a и b
def take(q):
    # достаём элемент, если очередь пустая - None
    if q.empty():
        return None
    return q.get()


def merge_queue(q1, q2):
    q = Queue()
    a = take(q1)
    b = take(q2)
    while a is not None and b is not None:
        if a <= b:
            q.put(a)
            a = take(q1)
        else:
            q.put(b)
            b = take(q2)
    while a is not None:              # дописываем остаток первой
        q.put(a)
        a = take(q1)
    while b is not None:              # дописываем остаток второй
        q.put(b)
        b = take(q2)
    return q


q1 = Queue()
q2 = Queue()
for x in [1, 4, 6, 9]:
    q1.put(x)
for x in [2, 3, 7, 10, 12]:
    q2.put(x)
print("Задача 13 (Queue):", list(merge_queue(q1, q2).queue))
