import threading
import time
import random
import sys

def generate_array(n=5_000_000, low=0, high=10000):
    return [random.randint(low, high) for _ in range(n)]

def sequential_stats(arr, L, R):
    total = 0
    mn = arr[0]
    mx = arr[0]
    count_in_range = 0
    for x in arr:
        total += x
        if x < mn: mn = x
        if x > mx: mx = x
        if L <= x <= R: count_in_range += 1
    return total, mn, mx, count_in_range

def worker_stats(arr, start, end, L, R, result, idx):
    total = 0
    mn = arr[start]
    mx = arr[start]
    cnt = 0
    for i in range(start, end):
        x = arr[i]
        total += x
        if x < mn: mn = x
        if x > mx: mx = x
        if L <= x <= R: cnt += 1
    result[idx] = (total, mn, mx, cnt)

def parallel_stats(arr, L, R, num_threads):
    n = len(arr)
    chunk = (n + num_threads - 1) // num_threads
    results = [None] * num_threads
    threads = []
    for t in range(num_threads):
        start = t * chunk
        end = min(n, start + chunk)
        if start >= n:
            break
        th = threading.Thread(target=worker_stats, args=(arr, start, end, L, R, results, t))
        threads.append(th)
        th.start()
    for th in threads:
        th.join()

    total = 0
    mn = float('inf')
    mx = float('-inf')
    cnt = 0
    for res in results:
        if res is None: continue
        total += res[0]
        if res[1] < mn: mn = res[1]
        if res[2] > mx: mx = res[2]
        cnt += res[3]
    return total, mn, mx, cnt

if __name__ == "__main__":
    N = 5_000_000
    L, R = 1000, 5000
    arr = generate_array(N)

    t0 = time.time()
    seq_res = sequential_stats(arr, L, R)
    t_seq = time.time() - t0
    print(f"Время работы: {t_seq:.4f} s, Результат={seq_res}")

    for threads in [1, 2, 4, 8, 16]:
        t0 = time.time()
        par_res = parallel_stats(arr, L, R, threads)
        t_par = time.time() - t0
        ok = (par_res == seq_res)
        print(f"Потоков ={threads}: {t_par:.4f} s, Совпадение={ok}, Результат={par_res}")