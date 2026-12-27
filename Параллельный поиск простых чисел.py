import threading
import time
import math

def sieve_sequential(N):
    if N < 2: return 0
    is_prime = bytearray(b'\x01') * (N + 1)
    is_prime[0] = is_prime[1] = 0
    limit = int(math.isqrt(N))
    for p in range(2, limit + 1):
        if is_prime[p]:
            start = p * p
            is_prime[start:N+1:p] = b'\x00' * (((N - start) // p) + 1)
    return sum(is_prime)

def small_primes(limit):
    is_prime = bytearray(b'\x01') * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for p in range(2, int(math.isqrt(limit)) + 1):
        if is_prime[p]:
            start = p * p
            is_prime[start:limit+1:p] = b'\x00' * (((limit - start) // p) + 1)
    return [i for i in range(2, limit + 1) if is_prime[i]]

def segmented_worker(seg_start, seg_end, primes, result, idx):
    size = seg_end - seg_start + 1
    mark = bytearray(b'\x01') * size
    for p in primes:
        start = max(p * p, ((seg_start + p - 1) // p) * p)
        for multiple in range(start, seg_end + 1, p):
            mark[multiple - seg_start] = 0
    if seg_start == 1:
        mark[0] = 0
    result[idx] = sum(mark)

def sieve_parallel(N, num_threads):
    if N < 2: return 0
    limit = int(math.isqrt(N))
    primes = small_primes(limit)
    segment_size = max(1, (N - 1 + num_threads - 1) // num_threads)
    segments = []
    for t in range(num_threads):
        start = 2 + t * segment_size
        end = min(N, start + segment_size - 1)
        if start <= end:
            segments.append((start, end))

    results = [0] * len(segments)
    threads = []
    for i, (s, e) in enumerate(segments):
        th = threading.Thread(target=segmented_worker, args=(s, e, primes, results, i))
        threads.append(th)
        th.start()
    for th in threads:
        th.join()
    return sum(results)

if __name__ == "__main__":
    for N in [1_000_000, 5_000_000, 10_000_000]:
        print(f"\nN = {N}")
        t0 = time.time()
        count_seq = sieve_sequential(N)
        t_seq = time.time() - t0
        print(f"Время работы: {t_seq:.4f} s, Кол-во={count_seq}")

        for threads in [1, 2, 4, 8]:
            t0 = time.time()
            count_par = sieve_parallel(N, threads)
            t_par = time.time() - t0
            ok = (count_par == count_seq)
            print(f"Потоков={threads}: {t_par:.4f} s, Совпадение ={ok}, Кол-во={count_par}")