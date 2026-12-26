import sys
import io

def solve():
    test_input = """3
1 1
2 2
3 3
10 20 30
1 1 1
"""
    sys.stdin = io.StringIO(test_input)

    input_data = sys.stdin.read().split()
    idx = 0
    n = int(input_data[idx]); idx += 1

    x = [0] * (n + 1)
    y = [0] * (n + 1)
    for i in range(1, n + 1):
        x[i] = int(input_data[idx]); idx += 1
        y[i] = int(input_data[idx]); idx += 1

    c = [0] * (n + 1)
    for i in range(1, n + 1):
        c[i] = int(input_data[idx]); idx += 1

    k = [0] * (n + 1)
    for i in range(1, n + 1):
        k[i] = int(input_data[idx]); idx += 1

    INF = float('inf')
    in_mst = [False] * (n + 1)
    min_edge = [INF] * (n + 1)
    parent = [-1] * (n + 1)
    min_edge[0] = 0

    total_cost = 0
    power_plants = []
    connections = []

    for _ in range(n + 1):
        u = -1
        for v in range(n + 1):
            if not in_mst[v] and (u == -1 or min_edge[v] < min_edge[u]):
                u = v

        in_mst[u] = True
        total_cost += min_edge[u]

        if u != 0:
            if parent[u] == 0:
                power_plants.append(u)
            else:
                connections.append((parent[u], u))

        for v in range(n + 1):
            if not in_mst[v]:
                if u == 0:
                    w = c[v]
                elif v == 0:
                    w = c[u]
                else:
                    w = (k[u] + k[v]) * (abs(x[u] - x[v]) + abs(y[u] - y[v]))

                if w < min_edge[v]:
                    min_edge[v] = w
                    parent[v] = u

    out = []
    out.append(str(total_cost))
    out.append(str(len(power_plants)))
    out.append(' '.join(map(str, power_plants)))
    out.append(str(len(connections)))
    for a, b in connections:
        out.append(f"{a} {b}")

    print('\n'.join(out))

solve()