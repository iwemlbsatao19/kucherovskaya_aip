"""Реализации алгоритмов сортировки для курсовой работы.

Все функции сортируют список на месте и сравнивают элементы только
оператором «<». Благодаря этому одну и ту же реализацию можно запускать
на обычных числах (замер времени) и на объектах-обёртках, которые
считают вызовы __lt__ (подсчёт сравнений).
"""

import sys

sys.setrecursionlimit(10000)

INSERTION_CUTOFF = 16  # порог перехода на вставки в быстрой сортировке


# ---------------------------------------------------------------------------
# Вспомогательная сортировка вставками (используется быстрой сортировкой)
# ---------------------------------------------------------------------------
def _insertion_sort(a, lo, hi):
    """Сортирует a[lo..hi] включительно простыми вставками."""
    for i in range(lo + 1, hi + 1):
        x = a[i]
        j = i - 1
        while j >= lo and x < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x


# ---------------------------------------------------------------------------
# 1. Быстрая сортировка: медиана трёх + разбиение Хоара
# ---------------------------------------------------------------------------
def _median_of_three(a, lo, hi):
    mid = (lo + hi) // 2
    if a[mid] < a[lo]:
        a[lo], a[mid] = a[mid], a[lo]
    if a[hi] < a[lo]:
        a[lo], a[hi] = a[hi], a[lo]
    if a[hi] < a[mid]:
        a[mid], a[hi] = a[hi], a[mid]
    return a[mid]


def quick_sort(a):
    """Быстрая сортировка Хоара с выбором опорного элемента как медианы
    трёх и досортировкой коротких отрезков вставками. Рекурсия идёт
    только в меньшую часть, поэтому глубина стека не превышает log2(n)."""
    lo, hi = 0, len(a) - 1
    _quick(a, lo, hi)


def _quick(a, lo, hi):
    while hi - lo + 1 > INSERTION_CUTOFF:
        pivot = _median_of_three(a, lo, hi)
        i, j = lo - 1, hi + 1
        while True:
            i += 1
            while a[i] < pivot:
                i += 1
            j -= 1
            while pivot < a[j]:
                j -= 1
            if i >= j:
                break
            a[i], a[j] = a[j], a[i]
        # a[lo..j] <= pivot <= a[j+1..hi]
        if j - lo < hi - j - 1:
            _quick(a, lo, j)
            lo = j + 1
        else:
            _quick(a, j + 1, hi)
            hi = j
    _insertion_sort(a, lo, hi)


# ---------------------------------------------------------------------------
# 1a. «Наивная» быстрая сортировка (разбиение Ломуто, опорный — последний)
#     Нужна только для демонстрации вырождения в O(n^2).
# ---------------------------------------------------------------------------
def quick_sort_naive(a):
    stack = [(0, len(a) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi] = a[hi], a[i]
        stack.append((lo, i - 1))
        stack.append((i + 1, hi))


# ---------------------------------------------------------------------------
# 2. Сортировка слиянием (нисходящая, с одним буфером)
# ---------------------------------------------------------------------------
def merge_sort(a):
    buf = a[:]
    _merge_sort(a, buf, 0, len(a))


def _merge_sort(a, buf, lo, hi):
    if hi - lo < 2:
        return
    mid = (lo + hi) // 2
    _merge_sort(a, buf, lo, mid)
    _merge_sort(a, buf, mid, hi)
    buf[lo:hi] = a[lo:hi]
    i, j, k = lo, mid, lo
    while i < mid and j < hi:
        if buf[j] < buf[i]:      # строго меньше: равные берём слева -> устойчивость
            a[k] = buf[j]
            j += 1
        else:
            a[k] = buf[i]
            i += 1
        k += 1
    while i < mid:
        a[k] = buf[i]
        i += 1
        k += 1
    # хвост правой половины уже стоит на месте


# ---------------------------------------------------------------------------
# 3. Пирамидальная сортировка (построение кучи по Флойду)
# ---------------------------------------------------------------------------
def _sift_down(a, start, end):
    """Просеивание a[start] вниз в куче a[0..end)."""
    root = start
    x = a[root]
    while True:
        child = 2 * root + 1
        if child >= end:
            break
        if child + 1 < end and a[child] < a[child + 1]:
            child += 1
        if x < a[child]:
            a[root] = a[child]
            root = child
        else:
            break
    a[root] = x


def heap_sort(a):
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):
        _sift_down(a, start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _sift_down(a, 0, end)


# ---------------------------------------------------------------------------
# 4. Timsort (собственная реализация по описанию Т. Питерса)
# ---------------------------------------------------------------------------
MIN_GALLOP = 7


def _compute_minrun(n):
    r = 0
    while n >= 64:
        r |= n & 1
        n >>= 1
    return n + r


def _count_run_and_make_ascending(a, lo, hi):
    """Длина серии, начинающейся в lo. Строго убывающая серия
    разворачивается на месте."""
    run_hi = lo + 1
    if run_hi == hi:
        return 1
    if a[run_hi] < a[lo]:                       # строго убывающая
        run_hi += 1
        while run_hi < hi and a[run_hi] < a[run_hi - 1]:
            run_hi += 1
        a[lo:run_hi] = a[lo:run_hi][::-1]
    else:                                       # неубывающая
        run_hi += 1
        while run_hi < hi and not (a[run_hi] < a[run_hi - 1]):
            run_hi += 1
    return run_hi - lo


def _binary_insertion_sort(a, lo, hi, start):
    """a[lo:start] уже отсортирован; вставляем a[start:hi] двоичным поиском."""
    for i in range(start, hi):
        x = a[i]
        left, right = lo, i
        while left < right:
            mid = (left + right) >> 1
            if x < a[mid]:
                right = mid
            else:
                left = mid + 1
        a[left + 1:i + 1] = a[left:i]
        a[left] = x


def _gallop_right(key, a, base, length, hint):
    """Позиция, куда вставить key в a[base:base+length] правее всех равных.
    Экспоненциальный поиск от позиции hint, затем двоичный."""
    last_ofs, ofs = 0, 1
    if key < a[base + hint]:
        max_ofs = hint + 1
        while ofs < max_ofs and key < a[base + hint - ofs]:
            last_ofs = ofs
            ofs = (ofs << 1) + 1
        if ofs > max_ofs:
            ofs = max_ofs
        last_ofs, ofs = hint - ofs, hint - last_ofs
    else:
        max_ofs = length - hint
        while ofs < max_ofs and not (key < a[base + hint + ofs]):
            last_ofs = ofs
            ofs = (ofs << 1) + 1
        if ofs > max_ofs:
            ofs = max_ofs
        last_ofs += hint
        ofs += hint
    last_ofs += 1
    while last_ofs < ofs:
        m = last_ofs + ((ofs - last_ofs) >> 1)
        if key < a[base + m]:
            ofs = m
        else:
            last_ofs = m + 1
    return ofs


def _gallop_left(key, a, base, length, hint):
    """Позиция, куда вставить key в a[base:base+length] левее всех равных."""
    last_ofs, ofs = 0, 1
    if a[base + hint] < key:
        max_ofs = length - hint
        while ofs < max_ofs and a[base + hint + ofs] < key:
            last_ofs = ofs
            ofs = (ofs << 1) + 1
        if ofs > max_ofs:
            ofs = max_ofs
        last_ofs += hint
        ofs += hint
    else:
        max_ofs = hint + 1
        while ofs < max_ofs and not (a[base + hint - ofs] < key):
            last_ofs = ofs
            ofs = (ofs << 1) + 1
        if ofs > max_ofs:
            ofs = max_ofs
        last_ofs, ofs = hint - ofs, hint - last_ofs
    last_ofs += 1
    while last_ofs < ofs:
        m = last_ofs + ((ofs - last_ofs) >> 1)
        if a[base + m] < key:
            last_ofs = m + 1
        else:
            ofs = m
    return ofs


class _TimState:
    def __init__(self, a):
        self.a = a
        self.runs = []          # стек серий: [начало, длина]
        self.min_gallop = MIN_GALLOP

    # --- слияние двух соседних серий ---------------------------------------
    def merge_at(self, i):
        a = self.a
        base1, len1 = self.runs[i]
        base2, len2 = self.runs[i + 1]
        self.runs[i] = [base1, len1 + len2]
        del self.runs[i + 1]

        # элементы A, которые меньше B[0], уже на месте
        k = _gallop_right(a[base2], a, base1, len1, 0)
        base1 += k
        len1 -= k
        if len1 == 0:
            return
        # элементы B, которые больше A[-1], уже на месте
        len2 = _gallop_left(a[base1 + len1 - 1], a, base2, len2, len2 - 1)
        if len2 == 0:
            return
        if len1 <= len2:
            self.merge_lo(base1, len1, base2, len2)
        else:
            self.merge_hi(base1, len1, base2, len2)

    def merge_lo(self, base1, len1, base2, len2):
        """Слияние, когда левая серия короче: копируем её во временный
        буфер и заполняем массив слева направо. Включает режим галопа."""
        a = self.a
        tmp = a[base1:base1 + len1]
        i, j, dest = 0, base2, base1
        end2 = base2 + len2
        min_gallop = self.min_gallop
        while True:
            count1 = count2 = 0
            # обычный режим: по одному элементу
            while True:
                if a[j] < tmp[i]:
                    a[dest] = a[j]
                    dest += 1
                    j += 1
                    count2 += 1
                    count1 = 0
                    if j == end2:
                        a[dest:dest + len1 - i] = tmp[i:]
                        self.min_gallop = max(1, min_gallop)
                        return
                else:
                    a[dest] = tmp[i]
                    dest += 1
                    i += 1
                    count1 += 1
                    count2 = 0
                    if i == len1:
                        self.min_gallop = max(1, min_gallop)
                        return
                if count1 >= min_gallop or count2 >= min_gallop:
                    break
            # режим галопа: копируем целые блоки
            min_gallop += 1
            while True:
                if min_gallop > 1:
                    min_gallop -= 1
                k = _gallop_right(a[j], tmp, i, len1 - i, 0)
                count1 = k
                if k:
                    a[dest:dest + k] = tmp[i:i + k]
                    dest += k
                    i += k
                    if i == len1:
                        self.min_gallop = max(1, min_gallop)
                        return
                a[dest] = a[j]
                dest += 1
                j += 1
                if j == end2:
                    a[dest:dest + len1 - i] = tmp[i:]
                    self.min_gallop = max(1, min_gallop)
                    return
                k = _gallop_left(tmp[i], a, j, end2 - j, 0)
                count2 = k
                if k:
                    a[dest:dest + k] = a[j:j + k]
                    dest += k
                    j += k
                    if j == end2:
                        a[dest:dest + len1 - i] = tmp[i:]
                        self.min_gallop = max(1, min_gallop)
                        return
                a[dest] = tmp[i]
                dest += 1
                i += 1
                if i == len1:
                    self.min_gallop = max(1, min_gallop)
                    return
                if count1 < MIN_GALLOP and count2 < MIN_GALLOP:
                    break
            min_gallop += 1   # штраф за выход из режима галопа

    def merge_hi(self, base1, len1, base2, len2):
        """Слияние, когда правая серия короче: копируем её в буфер и
        заполняем массив справа налево. Зеркальный вариант merge_lo,
        тоже с режимом галопа."""
        a = self.a
        tmp = a[base2:base2 + len2]
        i = base1 + len1 - 1    # последний ещё не размещённый элемент A
        j = len2 - 1            # последний ещё не размещённый элемент B (в tmp)
        dest = base2 + len2 - 1
        min_gallop = self.min_gallop
        while True:
            count1 = count2 = 0
            while True:
                if tmp[j] < a[i]:
                    a[dest] = a[i]
                    dest -= 1
                    i -= 1
                    count1 += 1
                    count2 = 0
                    if i < base1:
                        a[base1:base1 + j + 1] = tmp[:j + 1]
                        self.min_gallop = max(1, min_gallop)
                        return
                else:
                    a[dest] = tmp[j]
                    dest -= 1
                    j -= 1
                    count2 += 1
                    count1 = 0
                    if j < 0:
                        self.min_gallop = max(1, min_gallop)
                        return
                if count1 >= min_gallop or count2 >= min_gallop:
                    break
            min_gallop += 1
            while True:
                if min_gallop > 1:
                    min_gallop -= 1
                # сколько элементов A строго больше tmp[j]
                p = _gallop_right(tmp[j], a, base1, i - base1 + 1, i - base1)
                k = (i - base1 + 1) - p
                count1 = k
                if k:
                    a[dest - k + 1:dest + 1] = a[i - k + 1:i + 1]
                    dest -= k
                    i -= k
                    if i < base1:
                        a[base1:base1 + j + 1] = tmp[:j + 1]
                        self.min_gallop = max(1, min_gallop)
                        return
                a[dest] = tmp[j]
                dest -= 1
                j -= 1
                if j < 0:
                    self.min_gallop = max(1, min_gallop)
                    return
                # сколько элементов B не меньше a[i]
                p = _gallop_left(a[i], tmp, 0, j + 1, j)
                k = j + 1 - p
                count2 = k
                if k:
                    a[dest - k + 1:dest + 1] = tmp[p:j + 1]
                    dest -= k
                    j -= k
                    if j < 0:
                        self.min_gallop = max(1, min_gallop)
                        return
                a[dest] = a[i]
                dest -= 1
                i -= 1
                if i < base1:
                    a[base1:base1 + j + 1] = tmp[:j + 1]
                    self.min_gallop = max(1, min_gallop)
                    return
                if count1 < MIN_GALLOP and count2 < MIN_GALLOP:
                    break
            min_gallop += 1

    # --- поддержание инвариантов стека серий --------------------------------
    def merge_collapse(self):
        r = self.runs
        while len(r) > 1:
            n = len(r) - 2
            if (n > 0 and r[n - 1][1] <= r[n][1] + r[n + 1][1]) or \
               (n > 1 and r[n - 2][1] <= r[n - 1][1] + r[n][1]):
                if r[n - 1][1] < r[n + 1][1]:
                    n -= 1
            elif r[n][1] > r[n + 1][1]:
                break
            self.merge_at(n)

    def merge_force_collapse(self):
        r = self.runs
        while len(r) > 1:
            n = len(r) - 2
            if n > 0 and r[n - 1][1] < r[n + 1][1]:
                n -= 1
            self.merge_at(n)


def tim_sort(a):
    n = len(a)
    if n < 2:
        return
    st = _TimState(a)
    minrun = _compute_minrun(n)
    lo = 0
    while lo < n:
        run_len = _count_run_and_make_ascending(a, lo, n)
        if run_len < minrun:
            force = min(minrun, n - lo)
            _binary_insertion_sort(a, lo, lo + force, lo + run_len)
            run_len = force
        st.runs.append([lo, run_len])
        st.merge_collapse()
        lo += run_len
    st.merge_force_collapse()


# ---------------------------------------------------------------------------
# Эталон: встроенная сортировка CPython (Timsort/Powersort на C)
# ---------------------------------------------------------------------------
def builtin_sort(a):
    a.sort()


ALGORITHMS = {
    "quick": quick_sort,
    "merge": merge_sort,
    "heap": heap_sort,
    "tim": tim_sort,
}

NAMES_RU = {
    "quick": "Быстрая",
    "merge": "Слиянием",
    "heap": "Пирамидальная",
    "tim": "Timsort",
    "builtin": "list.sort (CPython)",
    "quick_naive": "Быстрая (наивная)",
}
