"""Эксперименты: время работы и число сравнений.

Запуск:  python3 bench.py  -> results/*.json
"""

import gc
import json
import os
import platform
import random
import statistics
import sys
import time
import tracemalloc

import datagen
from sorts import ALGORITHMS, builtin_sort, quick_sort, quick_sort_naive

REPS = 7
N_FIX = 50000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
os.makedirs(OUT, exist_ok=True)

ALL = dict(ALGORITHMS)
ALL["builtin"] = builtin_sort

_counter = [0]


class Counted:
    """Обёртка над числом, считающая вызовы «<»."""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v

    def __lt__(self, other):
        _counter[0] += 1
        return self.v < other.v


def measure_time(f, data, reps):
    times = []
    for _ in range(reps):
        a = data[:]
        gc.disable()
        t0 = time.perf_counter()
        f(a)
        t1 = time.perf_counter()
        gc.enable()
        times.append(t1 - t0)
    return min(times)


def count_cmp(f, data):
    a = [Counted(x) for x in data]
    _counter[0] = 0
    f(a)
    return _counter[0]


def run_case(data, algs, reps):
    res = {}
    for name in algs:
        f = ALL[name] if name in ALL else quick_sort_naive
        r = reps * 2 if name == "builtin" else reps
        res[name] = {"time": measure_time(f, data, r), "cmp": count_cmp(f, data)}
    return res


def log(*a):
    print(*a, flush=True)


def exp1_sizes():
    sizes = [1000, 2000, 5000, 10000, 20000, 50000, 100000]
    out = []
    for gname, gen in datagen.GENERATORS.items():
        for n in sizes:
            rng = random.Random(1000 + n)
            data = gen(n, rng)
            res = run_case(data, list(ALL), reps=REPS)
            out.append({"type": gname, "n": n, "res": res})
            log("E1", gname, n, {k: round(v["time"], 4) for k, v in res.items()})
    return out


def exp_presortedness_profile(n=N_FIX):
    out = {}
    for gname, gen in datagen.GENERATORS.items():
        data = gen(n, random.Random(1000 + n))
        inv = datagen.count_inversions(data)
        out[gname] = {
            "inv_ratio": inv / (n * (n - 1) / 2),
            "runs": datagen.count_runs(data),
            "distinct": len(set(data)),
        }
    return out


def exp2_disorder(n=N_FIX):
    fracs = [0, 0.0005, 0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
    out = []
    for fr in fracs:
        rng = random.Random(7)
        if fr == 0:
            data = datagen.sorted_data(n, rng)
        else:
            data = datagen.nearly_sorted(n, rng, frac=fr)
        res = run_case(data, list(ALL), reps=REPS)
        out.append({
            "frac": fr,
            "inv_ratio": datagen.count_inversions(data) / (n * (n - 1) / 2),
            "runs": datagen.count_runs(data),
            "res": res,
        })
        log("E2", fr, {k: round(v["time"], 4) for k, v in res.items()})
    return out


def exp3_distinct(n=N_FIX):
    ks = [1, 2, 10, 100, 1000, 10000, 100000]
    out = []
    for k in ks:
        data = datagen.few_unique(n, random.Random(11), k=k)
        res = run_case(data, list(ALL), reps=REPS)
        out.append({"k": k, "distinct": len(set(data)), "res": res})
        log("E3", k, {k_: round(v["time"], 4) for k_, v in res.items()})
    return out


def exp4_zipf(n=N_FIX):
    ss = [1.1, 1.3, 1.5, 2.0, 3.0]
    out = []
    for s in ss:
        data = datagen.zipf(n, random.Random(13), s=s)
        top = max(data.count(v) for v in set(data[:200]))
        res = run_case(data, list(ALL), reps=REPS)
        out.append({"s": s, "distinct": len(set(data)), "top_share": top / n, "res": res})
        log("E4", s, {k: round(v["time"], 4) for k, v in res.items()})
    return out


def exp5_naive():
    sizes = [500, 1000, 2000, 4000]
    out = []
    for n in sizes:
        for gname, gen in (("random", datagen.random_uniform),
                           ("sorted", datagen.sorted_data),
                           ("few_unique", lambda n, r: datagen.few_unique(n, r, k=2))):
            data = gen(n, random.Random(5))
            row = {"n": n, "type": gname}
            for nm, f in (("quick_naive", quick_sort_naive), ("quick", quick_sort)):
                row[nm] = {"time": measure_time(f, data, 3), "cmp": count_cmp(f, data)}
            out.append(row)
            log("E5", n, gname, row["quick_naive"]["time"], row["quick"]["time"])
    return out


def exp6_memory(n=20000):
    data = datagen.random_uniform(n, random.Random(3))
    out = {}
    for name, f in ALL.items():
        a = data[:]
        gc.collect()
        tracemalloc.start()
        f(a)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        out[name] = peak
        log("E6", name, peak)
    return out


def exp7_reversed(n=N_FIX):
    """Обратный порядок без повторов и с повторами: влияние равных
    соседей на поиск убывающих серий в Timsort."""
    out = []
    rng = random.Random(17)
    variants = {
        "distinct": list(range(n, 0, -1)),
        "dups_5pct": datagen.reversed_data(n, rng),
        "dups_pairs": sorted([i // 2 for i in range(n)], reverse=True),
    }
    for name, data in variants.items():
        res = run_case(data, list(ALL), reps=REPS)
        out.append({"variant": name, "runs_strict_desc": 1 + sum(1 for i in range(1, n) if not data[i] < data[i - 1]), "res": res})
        log("E7", name, {k: (round(v["time"], 4), v["cmp"]) for k, v in res.items()})
    return out


def env_info():
    cpu = platform.processor()
    try:
        with open("/proc/cpuinfo") as fh:
            for line in fh:
                if line.startswith("model name"):
                    cpu = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass
    return {"python": sys.version.split()[0], "platform": platform.platform(),
            "cpu": cpu, "cores": os.cpu_count()}


def main():
    which = sys.argv[1:] or ["env", "profile", "e1", "e2", "e3", "e4", "e5", "e6", "e7"]
    jobs = {
        "env": env_info, "profile": exp_presortedness_profile,
        "e1": exp1_sizes, "e2": exp2_disorder, "e3": exp3_distinct,
        "e4": exp4_zipf, "e5": exp5_naive, "e6": exp6_memory,
        "e7": exp7_reversed,
    }
    for w in which:
        t0 = time.time()
        res = jobs[w]()
        with open(os.path.join(OUT, f"{w}.json"), "w") as fh:
            json.dump(res, fh, ensure_ascii=False, indent=1)
        log(f"== {w} done in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
