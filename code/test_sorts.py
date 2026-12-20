"""Проверка корректности и устойчивости реализаций."""

import random

from datagen import GENERATORS
from sorts import ALGORITHMS, quick_sort_naive


class Item:
    """Ключ + исходная позиция: для проверки устойчивости."""
    __slots__ = ("k", "pos")

    def __init__(self, k, pos):
        self.k, self.pos = k, pos

    def __lt__(self, other):
        return self.k < other.k


def check_all():
    rng = random.Random(1)
    fails = 0
    cases = 0
    sizes = [0, 1, 2, 3, 5, 16, 17, 31, 63, 64, 65, 100, 257, 1000, 5000]
    for name, f in list(ALGORITHMS.items()) + [("quick_naive", quick_sort_naive)]:
        for gname, gen in GENERATORS.items():
            for n in sizes:
                if n == 0:
                    data = []
                else:
                    data = gen(n, rng)
                a = data[:]
                f(a)
                cases += 1
                if a != sorted(data):
                    fails += 1
                    print("FAIL", name, gname, n)
    # устойчивость
    for name in ("merge", "tim"):
        for n in (10, 100, 1000, 5000):
            keys = [rng.randrange(20) for _ in range(n)]
            items = [Item(k, i) for i, k in enumerate(keys)]
            ALGORITHMS[name](items)
            ok = all(not (items[i + 1].k == items[i].k and items[i + 1].pos < items[i].pos)
                     for i in range(n - 1))
            cases += 1
            if not ok:
                fails += 1
                print("UNSTABLE", name, n)
    print(f"проверено случаев: {cases}, ошибок: {fails}")
    return fails


if __name__ == "__main__":
    raise SystemExit(check_all())
