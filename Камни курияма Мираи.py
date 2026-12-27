import sys
import io

def solve():
    test_input = """4
5 5 2 3
10
1 2 4
2 1 4
1 1 1
2 1 4
2 1 2
1 1 1
1 3 3
1 1 3
1 4 4
1 2 2
"""
    sys.stdin = io.StringIO(test_input)

    data = sys.stdin.read().split()
    if not data:
        return

    idx = 0
    n = int(data[idx]); idx += 1

    v = [0] * (n + 1)
    for i in range(1, n + 1):
        v[i] = int(data[idx]); idx += 1

    pref1 = [0] * (n + 1)
    for i in range(1, n + 1):
        pref1[i] = pref1[i - 1] + v[i]

    u = sorted(v[1:])
    pref2 = [0] * (n + 1)
    for i in range(1, n + 1):
        pref2[i] = pref2[i - 1] + u[i - 1]

    m = int(data[idx]); idx += 1
    out = []
    for _ in range(m):
        t = int(data[idx]); idx += 1
        l = int(data[idx]); idx += 1
        r = int(data[idx]); idx += 1

        if t == 1:
            ans = pref1[r] - pref1[l - 1]
        else:
            ans = pref2[r] - pref2[l - 1]
        out.append(str(ans))

    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    solve()