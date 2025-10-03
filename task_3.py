# task_3
import random, timeit, statistics as stats
from typing import List, Callable, Dict
import argparse

# --- Алгоритми  ---

def insertion_sort(a: List[int]) -> List[int]:
    arr = a[:]  # копія
    for i in range(1, len(arr)):
        key = arr[i]; j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]; j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(a: List[int]) -> List[int]:
    n = len(a)
    if n <= 1: return a[:]
    m = n // 2
    left = merge_sort(a[:m]); right = merge_sort(a[m:])
    i = j = 0; out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    if i < len(left): out.extend(left[i:])
    if j < len(right): out.extend(right[j:])
    return out

def timsort(a: List[int]) -> List[int]:
    return sorted(a)  # вбудований Timsort

ALGOS: Dict[str, Callable[[List[int]], List[int]]] = {
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Timsort": timsort,
}

# --- Генератори даних ---

def gen_random(n: int, seed=0):
    rnd = random.Random(seed); return [rnd.randint(0, 10**9) for _ in range(n)]

def gen_sorted(n: int): return list(range(n))

def gen_nearly_sorted(n: int, swaps=None, seed=0):
    if swaps is None: swaps = max(1, n // 100)  # ~1% випадкових перестановок
    rnd = random.Random(seed)
    arr = list(range(n))
    for _ in range(swaps):
        i = rnd.randrange(n); j = rnd.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

DATASETS = {
    "random": gen_random,
    "sorted": gen_sorted,
    "nearly_sorted": gen_nearly_sorted,
}

def bench_one(func, data, repeats=5):
    t = timeit.Timer(lambda: func(data))
    runs = t.repeat(repeat=repeats, number=1)
    return stats.median(runs)

def main():
    ap = argparse.ArgumentParser(description="Порівняння Insertion/Merge/Timsort через timeit")
    ap.add_argument("--repeats", type=int, default=5, help="кількість повторів медіани")
    args = ap.parse_args()

    sizes = {
        "random": [1000, 3000, 6000],
        "sorted": [1000, 5000, 10000],
        "nearly_sorted": [5000, 10000, 20000]
    }

    seed0 = 123
    print(f"{'dataset':<15}{'n':>8}  {'Insertion':>12}  {'Merge':>12}  {'Timsort':>12}")
    for dname, gens in DATASETS.items():
        for n in sizes.get(dname, []):
            # генеруємо один і той же масив для порівняння
            if dname == "random":
                data = gens(n, seed=seed0 + n)
            elif dname == "nearly_sorted":
                data = gens(n, swaps=max(1, n//100), seed=seed0 + n)
            else:
                data = gens(n)

            res = {}
            for name, algo in ALGOS.items():
                res[name] = bench_one(algo, data, repeats=args.repeats)

            print(f"{dname:<15}{n:>8}  {res['Insertion']:>12.6f}  {res['Merge']:>12.6f}  {res['Timsort']:>12.6f}")

if __name__ == "__main__":
    main()
