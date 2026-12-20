# ПЗ 11. АВЛ-дерево
# АВЛ-дерево - дерево поиска, у которого в каждом узле
# высоты левого и правого поддеревьев отличаются не больше чем на 1.
# Если после вставки или удаления разница стала 2 - делаем повороты.


# Задача 3

class AVLNode:
    def __init__(self, value):
        self.value = value
        self.link_left = None
        self.link_right = None
        self.height = 0             # высота узла: у листа 0


class AVLTree:
    def __init__(self):
        self.root = None

    # Высота узла. У пустого места высота -1, чтобы у листа получилось 0
    def height(self, node):
        if node is None:
            return -1
        return node.height

    # Пересчитать высоту узла по его детям
    def update_height(self, node):
        node.height = 1 + max(self.height(node.link_left), self.height(node.link_right))

    # Показатель баланса = высота правого поддерева - высота левого
    def balance(self, node):
        return self.height(node.link_right) - self.height(node.link_left)

    # Правый поворот вокруг узла a:
    #       a            b
    #      /            / \
    #     b     ->     x   a
    #    / \              /
    #   x   y            y
    def rotate_right(self, a):
        b = a.link_left
        a.link_left = b.link_right      # правое поддерево b (y) переходит к a слева
        b.link_right = a                # a становится правым потомком b
        self.update_height(a)           # сначала a (он теперь ниже), потом b
        self.update_height(b)
        return b                        # b - новый корень этого поддерева

    # Левый поворот - зеркально правому
    def rotate_left(self, a):
        b = a.link_right
        a.link_right = b.link_left
        b.link_left = a
        self.update_height(a)
        self.update_height(b)
        return b

    # Проверить баланс узла и при необходимости повернуть.
    # mode - "вставка" или "удаление", чтобы правильно назвать случай в выводе.
    def rebalance(self, node, mode):
        self.update_height(node)
        b = self.balance(node)

        if b == 2:      # правое поддерево выше на 2 (левое стало ниже)
            if self.balance(node.link_right) >= 0:
                if mode == "вставка":
                    print("  Опорный узел", node.value, ": случай ПП -> левый поворот")
                else:
                    print("  Опорный узел", node.value, ": случай 1a -> левый поворот")
                return self.rotate_left(node)
            else:
                if mode == "вставка":
                    print("  Опорный узел", node.value, ": случай ЛП -> поворот направо, потом налево")
                else:
                    print("  Опорный узел", node.value, ": случай 1b -> поворот направо, потом налево")
                node.link_right = self.rotate_right(node.link_right)
                return self.rotate_left(node)

        if b == -2:     # левое поддерево выше на 2 (правое стало ниже)
            if self.balance(node.link_left) <= 0:
                if mode == "вставка":
                    print("  Опорный узел", node.value, ": случай ЛЛ -> правый поворот")
                else:
                    print("  Опорный узел", node.value, ": случай 2a -> правый поворот")
                return self.rotate_right(node)
            else:
                if mode == "вставка":
                    print("  Опорный узел", node.value, ": случай ПЛ -> поворот налево, потом направо")
                else:
                    print("  Опорный узел", node.value, ": случай 2b -> поворот налево, потом направо")
                node.link_left = self.rotate_left(node.link_left)
                return self.rotate_right(node)

        return node     # баланс в порядке, ничего не меняем

    # Поиск узла по значению (как в обычном дереве поиска)
    def find(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return node
            if value < node.value:
                node = node.link_left
            else:
                node = node.link_right
        return None

    # Вставка
    def insert(self, value):
        print("Добавляем", value)
        self.root = self.insert_node(self.root, value)

    # Рекурсивная вставка. Возвращает новый корень поддерева (после поворотов он может смениться).
    def insert_node(self, node, value):
        if node is None:
            return AVLNode(value)       # дошли до пустого места - создаём узел
        if value < node.value:
            node.link_left = self.insert_node(node.link_left, value)
        elif value > node.value:
            node.link_right = self.insert_node(node.link_right, value)
        else:
            return node                 # такое значение уже есть
        # На обратном пути (от нового узла к корню) проверяем баланс каждого узла
        return self.rebalance(node, "вставка")

    # Удаление
    def delete(self, value):
        print("Удаляем", value)
        if self.find(value) is None:
            print("  Узла", value, "нет в дереве")
            return
        self.root = self.delete_node(self.root, value)

    def delete_node(self, node, value):
        if node is None:
            return None
        if value < node.value:
            node.link_left = self.delete_node(node.link_left, value)
        elif value > node.value:
            node.link_right = self.delete_node(node.link_right, value)
        else:
            # Нашли узел. Удаляем как в обычном дереве поиска:
            # нет потомков или один потомок - на место узла встаёт его потомок (или None)
            if node.link_left is None:
                return node.link_right
            if node.link_right is None:
                return node.link_left
            # два потомка - берём последователя (минимум справа), переписываем его значение сюда,
            # а самого последователя удаляем из правого поддерева
            succ = node.link_right
            while succ.link_left is not None:
                succ = succ.link_left
            node.value = succ.value
            node.link_right = self.delete_node(node.link_right, succ.value)
        # На обратном пути к корню проверяем баланс
        return self.rebalance(node, "удаление")

    # Вывод дерева "на боку": корень слева, правые ветки сверху
    def show(self):
        self.print_node(self.root, 0)

    def print_node(self, node, level):
        if node is None:
            return
        self.print_node(node.link_right, level + 1)
        print("      " * level + str(node.value))
        self.print_node(node.link_left, level + 1)


# Исходные данные (замени на свой вариант из ПЗ 13)
add_list = [27, 34, 17, 20, 10, 5, 15, 11, 14, 12, 16, 40, 33, 37]

tree = AVLTree()
for v in add_list:
    tree.insert(v)
print("АВЛ-дерево после добавления:")
tree.show()
print()

print("Поиск 14:", tree.find(14) is not None)
print("Поиск 100:", tree.find(100) is not None)
print()

tree.delete(5)
tree.show()
print()


# Пример всех 4 случаев балансировки при удалении (для задачи 2).
# На маленьких деревьях видно, какой поворот делается в каждом случае.
def demo(title, values, to_delete):
    print(title)
    t = AVLTree()
    for v in values:
        t.root = t.insert_node(t.root, v)   # строим без лишнего вывода
    print("До удаления:")
    t.show()
    t.delete(to_delete)
    print("После:")
    t.show()
    print()


demo("Случай 1a (слева стало ниже, у правого сына правая ветка не ниже левой)", [10, 5, 15, 20], 5)
demo("Случай 1b (слева стало ниже, у правого сына левая ветка выше)", [10, 5, 15, 12], 5)
demo("Случай 2a (справа стало ниже, у левого сына левая ветка не ниже правой)", [10, 5, 15, 3], 15)
demo("Случай 2b (справа стало ниже, у левого сына правая ветка выше)", [10, 5, 15, 7], 15)
