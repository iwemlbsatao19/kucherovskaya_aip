# ПЗ 6. Связный список
import time
import threading


# Задача 1. Однонаправленный связный список

# Узел списка. В нём лежит само значение и ссылка на следующий узел.
class Node:
    def __init__(self, value):
        self.value = value          # значение узла
        self.link_next = None       # ссылка на следующий узел (пока его нет)


class SingleList:
    def __init__(self):
        # head - первый узел списка (голова).
        # Если head = None, значит список пустой.
        self.head = None

    # Чтение всех элементов
    def read_all(self):
        values = []
        current = self.head                 # начинаем с первого узла
        while current is not None:          # пока не дошли до конца списка
            values.append(current.value)    # запоминаем значение
            current = current.link_next     # переходим к следующему узлу
        return values

    # Вставка в конец
    def append(self, value):
        new_node = Node(value)
        if self.head is None:               # список пустой - новый узел станет первым
            self.head = new_node
            return
        current = self.head
        while current.link_next is not None:    # идём до последнего узла
            current = current.link_next
        current.link_next = new_node            # последний узел теперь ссылается на новый

    # Вставка в начало
    def prepend(self, value):
        new_node = Node(value)
        new_node.link_next = self.head      # новый узел ссылается на старый первый
        self.head = new_node                # и сам становится первым

    # Удаление с конца (возвращает удалённое значение)
    def pop_end(self):
        if self.head is None:               # список пустой - удалять нечего
            return None
        if self.head.link_next is None:     # в списке только один узел
            value = self.head.value
            self.head = None
            return value
        # Ищем предпоследний узел: у него следующий узел - последний
        current = self.head
        while current.link_next.link_next is not None:
            current = current.link_next
        value = current.link_next.value
        current.link_next = None            # отрезаем последний узел
        return value

    # Удаление с начала
    def pop_start(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.link_next     # первым становится второй узел
        return value

    # Поиск элемента. Возвращает номер узла (с 0) или -1, если не нашли
    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.link_next
            index += 1
        return -1

    # Вставка нового значения после указанного
    def insert_after(self, after_value, value):
        current = self.head
        while current is not None:
            if current.value == after_value:        # нашли нужный узел
                new_node = Node(value)
                new_node.link_next = current.link_next  # новый ссылается на тот, что был после найденного
                current.link_next = new_node            # найденный ссылается на новый
                return True
            current = current.link_next
        return False                                # такого значения нет в списке

    # Удаление указанного элемента
    def remove(self, value):
        if self.head is None:
            return False
        if self.head.value == value:                # удаляем первый узел
            self.head = self.head.link_next
            return True
        current = self.head
        while current.link_next is not None:
            if current.link_next.value == value:
                # "перепрыгиваем" удаляемый узел: текущий ссылается сразу на узел после него
                current.link_next = current.link_next.link_next
                return True
            current = current.link_next
        return False


print("Задача 1. Однонаправленный список")
s = SingleList()
s.append(10)
s.append(11)
s.append(12)
print("Добавили 10, 11, 12 в конец:", s.read_all())
s.prepend(9)
print("Добавили 9 в начало:", s.read_all())
print("Удалили с конца:", s.pop_end(), "->", s.read_all())
print("Удалили с начала:", s.pop_start(), "->", s.read_all())
print("Поиск 11: номер", s.find(11))
print("Поиск 50: номер", s.find(50))
s.insert_after(10, 15)
print("Вставили 15 после 10:", s.read_all())
s.remove(10)
print("Удалили 10:", s.read_all())
print()


# Задача 2. Двунаправленный связный список
# Тут у узла две ссылки: на следующий и на предыдущий узел.
# Поэтому можно ходить по списку в обе стороны.

class DNode:
    def __init__(self, value):
        self.value = value
        self.link_next = None       # ссылка на следующий узел
        self.link_prev = None       # ссылка на предыдущий узел


class DoubleList:
    def __init__(self):
        self.head = None    # первый узел
        self.tail = None    # последний узел (хвост) - чтобы не искать конец каждый раз

    # Чтение всех элементов от начала к концу
    def read_all(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.link_next
        return values

    # Чтение от конца к началу (идём по ссылкам назад)
    def read_back(self):
        values = []
        current = self.tail
        while current is not None:
            values.append(current.value)
            current = current.link_prev
        return values

    # Вставка в конец
    def append(self, value):
        new_node = DNode(value)
        if self.head is None:               # список пустой - узел и первый, и последний
            self.head = new_node
            self.tail = new_node
            return
        new_node.link_prev = self.tail      # новый узел смотрит назад на старый последний
        self.tail.link_next = new_node      # старый последний смотрит вперёд на новый
        self.tail = new_node                # теперь новый - последний

    # Удаление с конца
    def pop_end(self):
        if self.tail is None:
            return None
        value = self.tail.value
        if self.head is self.tail:          # был один узел - список станет пустым
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.link_prev     # последним становится предпоследний
            self.tail.link_next = None          # у него больше нет следующего
        return value

    # Вставка в начало
    def prepend(self, value):
        new_node = DNode(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.link_next = self.head
        self.head.link_prev = new_node
        self.head = new_node

    # Удаление с начала
    def pop_start(self):
        if self.head is None:
            return None
        value = self.head.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.link_next     # первым становится второй
            self.head.link_prev = None          # у него больше нет предыдущего
        return value

    # Поиск: номер узла или -1
    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.link_next
            index += 1
        return -1

    # Найти сам узел по значению (нужно для вставки и удаления)
    def find_node(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.link_next
        return None

    # Вставка после указанного значения
    def insert_after(self, after_value, value):
        node = self.find_node(after_value)
        if node is None:
            return False
        if node is self.tail:               # вставка после последнего = вставка в конец
            self.append(value)
            return True
        new_node = DNode(value)
        # связываем новый узел с соседями: node <-> new_node <-> следующий
        new_node.link_prev = node
        new_node.link_next = node.link_next
        node.link_next.link_prev = new_node
        node.link_next = new_node
        return True

    # Удаление указанного значения
    def remove(self, value):
        node = self.find_node(value)
        if node is None:
            return False
        if node is self.head:
            self.pop_start()
        elif node is self.tail:
            self.pop_end()
        else:
            # соседи узла теперь ссылаются друг на друга, минуя удаляемый узел
            node.link_prev.link_next = node.link_next
            node.link_next.link_prev = node.link_prev
        return True


print("Задача 2. Двунаправленный список")
d = DoubleList()
d.append(1)
d.append(2)
d.append(3)
print("Добавили 1, 2, 3 в конец:", d.read_all())
print("Читаем с конца:", d.read_back())
print("Удалили с конца:", d.pop_end(), "->", d.read_all())
d.prepend(0)
print("Добавили 0 в начало:", d.read_all())
print("Удалили с начала:", d.pop_start(), "->", d.read_all())
print("Поиск 2: номер", d.find(2))
d.insert_after(1, 5)
print("Вставили 5 после 1:", d.read_all(), "с конца:", d.read_back())
d.remove(1)
print("Удалили 1:", d.read_all(), "с конца:", d.read_back())
print()


# Задача 3. Циклический (круговой) связный список
# Последний узел ссылается не на None, а обратно на первый узел.
# Поэтому конец списка ищем так: следующий узел - это снова head.

class CircleList:
    def __init__(self):
        self.head = None

    # Найти последний узел (тот, что ссылается на head)
    def get_last(self):
        current = self.head
        while current.link_next is not self.head:
            current = current.link_next
        return current

    # Чтение всех элементов: идём, пока не вернёмся к первому узлу
    def read_all(self):
        values = []
        if self.head is None:
            return values
        current = self.head
        while True:
            values.append(current.value)
            current = current.link_next
            if current is self.head:        # сделали круг - стоп
                break
        return values

    # Вставка в конец
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            new_node.link_next = new_node   # один узел ссылается сам на себя
            return
        last = self.get_last()
        last.link_next = new_node           # старый последний ссылается на новый
        new_node.link_next = self.head      # новый замыкает круг на первый

    # Вставка в начало: вставляем в конец круга и сдвигаем head на новый узел
    def prepend(self, value):
        self.append(value)
        self.head = self.get_last()

    # Удаление с конца
    def pop_end(self):
        if self.head is None:
            return None
        if self.head.link_next is self.head:    # один узел
            value = self.head.value
            self.head = None
            return value
        # ищем предпоследний узел
        current = self.head
        while current.link_next.link_next is not self.head:
            current = current.link_next
        value = current.link_next.value
        current.link_next = self.head           # предпоследний теперь замыкает круг
        return value

    # Удаление с начала
    def pop_start(self):
        if self.head is None:
            return None
        value = self.head.value
        if self.head.link_next is self.head:    # один узел
            self.head = None
            return value
        last = self.get_last()
        self.head = self.head.link_next         # первым становится второй
        last.link_next = self.head              # последний ссылается на новый первый
        return value

    # Поиск: номер узла или -1
    def find(self, value):
        if self.head is None:
            return -1
        current = self.head
        index = 0
        while True:
            if current.value == value:
                return index
            current = current.link_next
            index += 1
            if current is self.head:
                return -1

    # Вставка после указанного значения
    def insert_after(self, after_value, value):
        if self.head is None:
            return False
        current = self.head
        while True:
            if current.value == after_value:
                new_node = Node(value)
                new_node.link_next = current.link_next
                current.link_next = new_node
                return True
            current = current.link_next
            if current is self.head:
                return False

    # Удаление указанного значения
    def remove(self, value):
        if self.head is None:
            return False
        if self.head.value == value:
            self.pop_start()
            return True
        current = self.head
        while current.link_next is not self.head:
            if current.link_next.value == value:
                current.link_next = current.link_next.link_next
                return True
            current = current.link_next
        return False


print("Задача 3. Циклический список")
c = CircleList()
c.append("A")
c.append("B")
c.append("C")
print("Добавили A, B, C в конец:", c.read_all())
print("После последнего узла снова идёт:", c.get_last().link_next.value)
print("Удалили с конца:", c.pop_end(), "->", c.read_all())
c.prepend("Z")
print("Добавили Z в начало:", c.read_all())
print("Удалили с начала:", c.pop_start(), "->", c.read_all())
print("Поиск B: номер", c.find("B"))
c.insert_after("B", "D")
print("Вставили D после B:", c.read_all())
c.remove("A")
print("Удалили A:", c.read_all())
print()


# Задача 4. Очередь через связный список
# Ставим в конец (tail), забираем из начала (head) - принцип FIFO.

class LinkedQueue:
    def __init__(self):
        self.head = None    # начало очереди - отсюда забираем
        self.tail = None    # конец очереди - сюда добавляем

    def is_empty(self):
        return self.head is None

    # Поставить в очередь (в конец)
    def enqueue(self, value):
        new_node = Node(value)
        if self.tail is None:           # очередь пустая
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.link_next = new_node
            self.tail = new_node

    # Забрать из очереди (из начала)
    def dequeue(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.link_next
        if self.head is None:           # забрали последний элемент - очередь пустая
            self.tail = None
        return value

    # Показать очередь (только для вывода на экран)
    def show(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.link_next
        return values


print("Задача 4.1")
nums = [5, 12, 7, 3, 9, 14, 1, 8, 6, 11, 2, 10]
q = LinkedQueue()
for x in nums:
    q.enqueue(x)
count = 0
while not q.is_empty():
    print(q.dequeue())
    count += 1
print("Извлечено N =", count)

print("Задача 4.2")
q1 = LinkedQueue()
q2 = LinkedQueue()
for x in [1, 2, 3]:
    q1.enqueue(x)
for x in [10, 20]:
    q2.enqueue(x)
while not q1.is_empty():            # пока в первой что-то есть
    q2.enqueue(q1.dequeue())        # берём из начала первой и ставим в конец второй
print("Первая:", q1.show(), "Вторая:", q2.show())


print("Задача 4.3")
# Перенести n первых элементов из q1 в конец q2
def move_n(q1, q2, n):
    k = 0
    while k < n and not q1.is_empty():  # остановимся, если перенесли n или q1 кончилась
        q2.enqueue(q1.dequeue())
        k += 1


q1 = LinkedQueue()
q2 = LinkedQueue()
for x in [1, 2, 3, 4, 5]:
    q1.enqueue(x)
for x in [10, 20]:
    q2.enqueue(x)
move_n(q1, q2, 3)
print("Переносим 3: первая", q1.show(), "вторая", q2.show())
move_n(q1, q2, 10)
print("Переносим 10 (а там всего 2): первая", q1.show(), "вторая", q2.show())
print()


# Задача 5*. Обработка заявок одним обработчиком
# Все заявки стоят в очереди. Обработчик берёт заявку из начала,
# "работает" над ней (time.sleep) и берёт следующую.
print("Задача 5")
requests = LinkedQueue()
for i in range(1, 6):
    requests.enqueue("Заявка " + str(i))

start = time.time()                 # запоминаем время начала
while not requests.is_empty():
    r = requests.dequeue()
    print("Обработчик взял:", r)
    time.sleep(0.5)                 # имитация работы - 0.5 сек
    print("Готово:", r)
print("Общее время:", round(time.time() - start, 2), "сек")
print()


# Задача 6*. Три обработчика работают одновременно
# Каждый обработчик запускаем в отдельном потоке (thread) - так они работают параллельно.
# Когда обработчик свободен, он сам берёт следующую заявку из общей очереди.
# lock (замок) нужен, чтобы два обработчика не схватили одну и ту же заявку одновременно.
print("Задача 6")
requests = LinkedQueue()
for i in range(1, 21):                  # 20 заявок
    requests.enqueue("Заявка " + str(i))

lock = threading.Lock()
done = {1: 0, 2: 0, 3: 0}               # сколько заявок сделал каждый обработчик


def handler(number, work_time):
    while True:
        with lock:                      # пока один берёт заявку, остальные ждут
            if requests.is_empty():
                return                  # заявок нет - обработчик заканчивает работу
            r = requests.dequeue()
        print("Обработчик", number, "взял", r)
        time.sleep(work_time)           # имитация работы
        done[number] += 1


start = time.time()
t1 = threading.Thread(target=handler, args=(1, 1.00))
t2 = threading.Thread(target=handler, args=(2, 1.01))
t3 = threading.Thread(target=handler, args=(3, 2.00))
t1.start()                              # запускаем всех трёх
t2.start()
t3.start()
t1.join()                               # ждём, пока все трое закончат
t2.join()
t3.join()

print("Обработчик 1 сделал:", done[1])
print("Обработчик 2 сделал:", done[2])
print("Обработчик 3 сделал:", done[3])
print("Общее время обработки 20 заявок:", round(time.time() - start, 2), "сек")
