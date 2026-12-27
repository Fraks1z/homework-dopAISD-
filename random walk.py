import sys
import io

MOD = 998244353

def solve():
    test_input = """4
1
2
3
114514
"""
    sys.stdin = io.StringIO(test_input)

    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    ns = [int(x) for x in data[1:1 + t]]
    max_n = max(ns)

    inv2 = (MOD + 1) // 2
    inv4 = inv2 * inv2 % MOD

    A = [0] * (max_n + 1)
    A[0] = 1
    for k in range(1, max_n + 1):
        A[k] = A[k - 1] * (2 * k - 1) % MOD * pow(2 * k, MOD - 2, MOD) % MOD

    pref = [0] * (max_n + 1)
    if max_n >= 1:
        pref[1] = 1
    if max_n >= 2:
        pref[2] = (pref[1] + 3 * inv4) % MOD
    for k in range(3, max_n + 1):
        P_k = 2 * A[k - 1] % MOD
        pref[k] = (pref[k - 1] + P_k) % MOD

    out = []
    for n in ns:
        ans = (1 + pref[n]) % MOD
        out.append(str(ans))

    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    solve()