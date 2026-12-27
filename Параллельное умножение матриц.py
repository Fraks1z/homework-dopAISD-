import threading
import time
import random

def generate_matrix(n):
    return [[random.randint(-100, 100) for _ in range(n)] for _ in range(n)]

def multiply_sequential(A, B, n):
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            Bk = B[k]
            for j in range(n):
                Ci[j] += aik * Bk[j]
    return C

def worker_multiply(A, B, C, start_row, end_row, n):
    for i in range(start_row, end_row):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            Bk = B[k]
            for j in range(n):
                Ci[j] += aik * Bk[j]

def multiply_parallel(A, B, n, num_threads):
    C = [[0] * n for _ in range(n)]
    rows_per_thread = (n + num_threads - 1) // num_threads
    threads = []
    for t in range(num_threads):
        start = t * rows_per_thread
        end = min(n, start + rows_per_thread)
        if start >= n: break
        th = threading.Thread(target=worker_multiply, args=(A, B, C, start, end, n))
        threads.append(th)
        th.start()
    for th in threads:
        th.join()
    return C

if __name__ == "__main__":
    for N in [100, 300, 500]:
        print(f"\nMatrix size: {N}x{N}")
        A = generate_matrix(N)
        B = generate_matrix(N)

        t0 = time.time()
        C_seq = multiply_sequential(A, B, N)
        t_seq = time.time() - t0
        print(f"Время работы: {t_seq:.4f} s")

        for threads in [1, 2, 4, 8, 16]:
            t0 = time.time()
            C_par = multiply_parallel(A, B, N, threads)
            t_par = time.time() - t0
            ok = (C_par == C_seq)
            print(f"Потоков={threads}: {t_par:.4f} s, Совпадение={ok}")