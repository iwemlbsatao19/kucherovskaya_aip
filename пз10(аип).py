# ПЗ 10. Бинарное дерево поиска
# Правило дерева поиска: слева от узла - значения меньше, справа - больше.


# Задача 2

# Узел дерева
class Node:
    def __init__(self, value, parent=None):
        self.value = value          # значение узла
        self.link_left = None       # левый потомок (меньше)
        self.link_right = None      # правый потомок (больше)
        self.link_parent = parent   # родитель (нужен для поиска последователя)


class BSTree:
    def __init__(self):
        self.root = None            # корень дерева. None - дерево пустое

    # Поиск узла по значению
    def find(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return node                 # нашли
            if value < node.value:
                node = node.link_left       # искомое меньше - идём влево
            else:
                node = node.link_right      # искомое больше - идём вправо
        return None                         # дошли до пустого места - значения нет

    # Минимум: идём влево до упора (по умолчанию от корня)
    def find_min(self, node=None):
        if node is None:
            node = self.root
        if node is None:
            return None
        while node.link_left is not None:
            node = node.link_left
        return node

    # Максимум: идём вправо до упора
    def find_max(self, node=None):
        if node is None:
            node = self.root
        if node is None:
            return None
        while node.link_right is not None:
            node = node.link_right
        return node

    # Вставка
    def insert(self, value):
        if self.root is None:               # дерево пустое - новый узел станет корнем
            self.root = Node(value)
            return
        node = self.root
        while True:
            if value == node.value:         # такое значение уже есть - не добавляем
                return
            if value < node.value:
                if node.link_left is None:  # слева пусто - сюда и ставим
                    node.link_left = Node(value, node)
                    return
                node = node.link_left
            else:
                if node.link_right is None:
                    node.link_right = Node(value, node)
                    return
                node = node.link_right

    # Последователь - узел со следующим по величине значением
    def successor(self, value):
        node = self.find(value)
        if node is None:
            return None
        # 1) Если есть правое поддерево - последователь это минимум в нём
        if node.link_right is not None:
            return self.find_min(node.link_right)
        # 2) Иначе поднимаемся вверх, пока идём из правого потомка.
        #    Первый родитель, к которому пришли слева, и будет последователем.
        parent = node.link_parent
        while parent is not None and node is parent.link_right:
            node = parent
            parent = parent.link_parent
        return parent                       # None, если это было самое большое значение

    # Поставить узел child на место узла node (нужно при удалении)
    def replace(self, node, child):
        parent = node.link_parent
        if parent is None:                  # node был корнем
            self.root = child
        elif node is parent.link_left:
            parent.link_left = child
        else:
            parent.link_right = child
        if child is not None:
            child.link_parent = parent

    # Удаление узла
    def delete(self, value):
        node = self.find(value)
        if node is None:
            print("Узла", value, "нет в дереве")
            return False

        if node.link_left is None and node.link_right is None:
            # Случай 1: нет потомков - просто убираем узел
            print("Удаляем", value, ": нет потомков")
            self.replace(node, None)
        elif node.link_left is None or node.link_right is None:
            # Случай 2: один потомок - он встаёт на место удаляемого
            print("Удаляем", value, ": один потомок")
            if node.link_left is not None:
                self.replace(node, node.link_left)
            else:
                self.replace(node, node.link_right)
        else:
            # Случай 3: два потомка.
            # Берём последователя (минимум в правом поддереве), переписываем его значение
            # в удаляемый узел, а самого последователя удаляем (у него нет левого потомка).
            succ = self.find_min(node.link_right)
            print("Удаляем", value, ": два потомка, на его место встаёт", succ.value)
            node.value = succ.value
            self.replace(succ, succ.link_right)
        return True

    # Обход по порядку (левое поддерево, узел, правое) - даёт значения по возрастанию
    def inorder(self, node, result):
        if node is None:
            return
        self.inorder(node.link_left, result)
        result.append(node.value)
        self.inorder(node.link_right, result)

    def to_list(self):
        result = []
        self.inorder(self.root, result)
        return result

    # Вывод дерева в консоль.
    # Дерево "лежит на боку": корень слева, правые ветки сверху, левые снизу.
    def show(self):
        self.print_node(self.root, 0)

    def print_node(self, node, level):
        if node is None:
            return
        self.print_node(node.link_right, level + 1)    # сначала правое поддерево (будет выше)
        print("      " * level + str(node.value))      # сам узел с отступом по уровню
        self.print_node(node.link_left, level + 1)     # потом левое поддерево (будет ниже)


# Исходные данные (вариант 1, поменяй на свой)
add_list = [27, 34, 17, 20, 10, 5, 15, 11, 14, 12, 16, 40, 33, 37]
delete_list = [33, 15, 14]

tree = BSTree()
for v in add_list:
    tree.insert(v)

print("Дерево после добавления:")
tree.show()
print("По возрастанию:", tree.to_list())

print("Поиск 14:", tree.find(14) is not None)
print("Поиск 100:", tree.find(100) is not None)
print("Минимум:", tree.find_min().value)
print("Максимум:", tree.find_max().value)
print("Последователь 10:", tree.successor(10).value)   # есть правое поддерево
print("Последователь 16:", tree.successor(16).value)   # нужно подниматься вверх
print("Последователь 40:", tree.successor(40))         # 40 - самое большое, последователя нет
print()

for v in delete_list:
    tree.delete(v)
    tree.show()
    print()
print("По возрастанию:", tree.to_list())
