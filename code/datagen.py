"""Генераторы тестовых наборов данных разной структуры."""

import random

import numpy as np


def random_uniform(n, rng):
    return [rng.randrange(0, 10 * n) for _ in range(n)]


def sorted_data(n, rng):
    return sorted(random_uniform(n, rng))


def reversed_data(n, rng):
    return sorted(random_uniform(n, rng), reverse=True)


def nearly_sorted(n, rng, frac=0.01):
    """Отсортированный массив, в котором frac*n случайных пар переставлены."""
    a = sorted_data(n, rng)
    for _ in range(max(1, int(frac * n))):
        i, j = rng.randrange(n), rng.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a


def sorted_with_tail(n, rng, frac=0.01):
    """Отсортированный массив, к концу которого дописаны frac*n случайных
    значений (типичный журнал, в который пришли новые записи)."""
    k = max(1, int(frac * n))
    return sorted_data(n - k, rng) + random_uniform(k, rng)


def few_unique(n, rng, k=10):
    """Значения только из k различных."""
    return [rng.randrange(k) for _ in range(n)]


def zipf(n, rng, s=1.5):
    """Распределение Ципфа с параметром s: несколько значений встречаются
    очень часто, длинный хвост редких."""
    g = np.random.default_rng(rng.randrange(2**32))
    return g.zipf(s, n).tolist()


def sawtooth(n, rng, runs=20):
    """Конкатенация runs отсортированных отрезков (например, выгрузки от
    нескольких датчиков, каждая упорядочена по времени)."""
    a = []
    size = n // runs
    for r in range(runs):
        m = size if r < runs - 1 else n - size * (runs - 1)
        a.extend(sorted(random_uniform(m, rng)))
    return a


def organ_pipe(n, rng):
    """Сначала возрастание, затем убывание."""
    a = sorted_data(n, rng)
    return a[0::2] + a[1::2][::-1]


def sensor_walk(n, rng):
    """Показания датчика: случайное блуждание с небольшим положительным
    дрейфом и шумом измерения, округлённое до целых (много близких и
    равных значений, локальные колебания на фоне общего роста)."""
    x = 200.0
    a = []
    for _ in range(n):
        x += rng.gauss(0.02, 1.0)
        a.append(int(round(x + rng.gauss(0, 0.5))))
    return a


GENERATORS = {
    "random": random_uniform,
    "sorted": sorted_data,
    "reversed": reversed_data,
    "nearly": nearly_sorted,
    "tail": sorted_with_tail,
    "few_unique": few_unique,
    "zipf": zipf,
    "sawtooth": sawtooth,
    "organ": organ_pipe,
    "sensor": sensor_walk,
}

NAMES_RU = {
    "random": "Случайные",
    "sorted": "Отсортированные",
    "reversed": "Обратно упорядоченные",
    "nearly": "Почти упорядоченные (1 % перестановок)",
    "tail": "Упорядоченные + 1 % новых в конце",
    "few_unique": "10 различных значений",
    "zipf": "Распределение Ципфа (s = 1,5)",
    "sawtooth": "20 упорядоченных серий",
    "organ": "«Органная труба»",
    "sensor": "Показания датчика (блуждание)",
}

SHORT_RU = {
    "random": "Случайные",
    "sorted": "Упорядоченные",
    "reversed": "Обратные",
    "nearly": "Почти упоряд.",
    "tail": "Упоряд. + хвост",
    "few_unique": "10 значений",
    "zipf": "Ципф",
    "sawtooth": "20 серий",
    "organ": "Органная труба",
    "sensor": "Датчик",
}


# --- меры упорядоченности --------------------------------------------------
def count_inversions(a):
    """Число инверсий за O(n log n) (слиянием)."""
    def rec(x):
        if len(x) < 2:
            return x, 0
        m = len(x) // 2
        l, il = rec(x[:m])
        r, ir = rec(x[m:])
        res, inv, i, j = [], il + ir, 0, 0
        while i < len(l) and j < len(r):
            if r[j] < l[i]:
                res.append(r[j]); j += 1; inv += len(l) - i
            else:
                res.append(l[i]); i += 1
        res += l[i:]; res += r[j:]
        return res, inv
    return rec(list(a))[1]


def count_runs(a):
    """Число неубывающих серий."""
    if not a:
        return 0
    return 1 + sum(1 for i in range(1, len(a)) if a[i] < a[i - 1])


def distinct_ratio(a):
    return len(set(a)) / len(a)
