# ПЗ 12. Левостороннее красно-чёрное дерево (ЛКЧ-дерево)
# Правила ЛКЧ-дерева:
# - новый узел всегда красный, корень всегда чёрный;
# - красный узел может быть только ЛЕВЫМ потомком;
# - два красных узла подряд быть не может.
# Красный узел вместе с родителем - это один узел с двумя значениями в 2-3 дереве.

RED = True
BLACK = False


# Задача 2

class RBNode:
    def __init__(self, value):
        self.value = value
        self.link_left = None
        self.link_right = None
        self.color = RED            # новый узел всегда красный


class LLRBTree:
    def __init__(self):
        self.root = None

    # Красный ли узел. Пустое место (None) считается чёрным
    def is_red(self, node):
        if node is None:
            return False
        return node.color == RED

    # Левый поворот: нужен, когда красный узел оказался справа.
    # a - узел, b - его правый красный потомок. b поднимается наверх, a уходит влево.
    def rotate_left(self, a):
        print("  левый поворот у узла", a.value)
        b = a.link_right
        a.link_right = b.link_left
        b.link_left = a
        b.color = a.color           # b получает цвет a (встал на его место)
        a.color = RED               # a становится красным
        return b

    # Правый поворот: нужен, когда слева два красных узла подряд.
    def rotate_right(self, a):
        print("  правый поворот у узла", a.value)
        b = a.link_left
        a.link_left = b.link_right
        b.link_right = a
        b.color = a.color
        a.color = RED
        return b

    # Перекраска: у узла оба потомка красные.
    # Узел становится красным, потомки - чёрными.
    def flip_colors(self, node):
        print("  перекраска у узла", node.value)
        node.color = RED
        node.link_left.color = BLACK
        node.link_right.color = BLACK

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
        self.root.color = BLACK     # корень всегда чёрный

    # Рекурсивная вставка, возвращает новый корень поддерева
    def insert_node(self, node, value):
        if node is None:
            return RBNode(value)    # новый красный узел
        if value < node.value:
            node.link_left = self.insert_node(node.link_left, value)
        elif value > node.value:
            node.link_right = self.insert_node(node.link_right, value)
        else:
            return node             # такое значение уже есть

        # Балансировка на обратном пути к корню, по трём правилам:
        # 1) красный справа, а слева не красный -> левый поворот
        if self.is_red(node.link_right) and not self.is_red(node.link_left):
            node = self.rotate_left(node)
        # 2) слева два красных подряд -> правый поворот
        if self.is_red(node.link_left) and self.is_red(node.link_left.link_left):
            node = self.rotate_right(node)
        # 3) оба потомка красные -> перекраска
        if self.is_red(node.link_left) and self.is_red(node.link_right):
            self.flip_colors(node)
        return node

    # Вывод дерева "на боку": корень слева, правые ветки сверху.
    # (К) - красный узел, (Ч) - чёрный
    def show(self):
        self.print_node(self.root, 0)

    def print_node(self, node, level):
        if node is None:
            return
        self.print_node(node.link_right, level + 1)
        if node.color == RED:
            mark = "(К)"
        else:
            mark = "(Ч)"
        print("        " * level + str(node.value) + mark)
        self.print_node(node.link_left, level + 1)

    # Показать то же дерево как 2-3 дерево (поможет нарисовать задачу 1).
    # Если у узла левый потомок красный - это один узел 2-3 дерева с двумя значениями.
    # Выводим по уровням, слева направо.
    def show_23(self):
        level = [self.root]
        number = 0
        while len(level) > 0:
            line = ""
            next_level = []
            for node in level:
                if self.is_red(node.link_left):
                    # узел с двумя значениями и тремя потомками
                    red = node.link_left
                    line += "[" + str(red.value) + " " + str(node.value) + "] "
                    children = [red.link_left, red.link_right, node.link_right]
                else:
                    # узел с одним значением и двумя потомками
                    line += "[" + str(node.value) + "] "
                    children = [node.link_left, node.link_right]
                for child in children:
                    if child is not None:
                        next_level.append(child)
            print("  уровень", number, ":", line)
            level = next_level
            number += 1


# Пример из методички: 10, 15, 9, 11, 16, 17, 18
add_list = [10, 15, 9, 11, 16, 17, 18]

tree = LLRBTree()
for v in add_list:
    tree.insert(v)
    tree.show()
    print()

print("Итоговое ЛКЧ-дерево:")
tree.show()
print("Оно же в виде 2-3 дерева:")
tree.show_23()
print()

print("Поиск 11:", tree.find(11) is not None)
print("Поиск 100:", tree.find(100) is not None)
