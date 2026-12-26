import sys
sys.setrecursionlimit(300000)
import io

def solve():
    test_input = """5
2 8 0 6 0
6
1 4
1 3
2 4
3 4
4 5
5 1
"""
    sys.stdin = io.StringIO(test_input)

    input_data = sys.stdin.read().split()
    idx = 0
    n = int(input_data[idx]); idx += 1

    cost = [0] * (n + 1)
    for i in range(1, n + 1):
        cost[i] = int(input_data[idx]); idx += 1

    m = int(input_data[idx]); idx += 1

    graph = [[] for _ in range(n + 1)]
    rev_graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = int(input_data[idx]); idx += 1
        v = int(input_data[idx]); idx += 1
        graph[u].append(v)
        rev_graph[v].append(u)

    visited = [False] * (n + 1)
    order = []

    def dfs1(u):
        visited[u] = True
        for v in graph[u]:
            if not visited[v]:
                dfs1(v)
        order.append(u)

    for i in range(1, n + 1):
        if not visited[i]:
            dfs1(i)

    comp = [-1] * (n + 1)
    comp_id = 0

    def dfs2(u, cid):
        comp[u] = cid
        for v in rev_graph[u]:
            if comp[v] == -1:
                dfs2(v, cid)

    for u in reversed(order):
        if comp[u] == -1:
            dfs2(u, comp_id)
            comp_id += 1

    MOD = 10**9 + 7
    min_cost_in_comp = [float('inf')] * comp_id
    count_min_in_comp = [0] * comp_id

    for i in range(1, n + 1):
        cid = comp[i]
        if cost[i] < min_cost_in_comp[cid]:
            min_cost_in_comp[cid] = cost[i]
            count_min_in_comp[cid] = 1
        elif cost[i] == min_cost_in_comp[cid]:
            count_min_in_comp[cid] += 1

    total_cost = 0
    total_ways = 1
    for cid in range(comp_id):
        total_cost += min_cost_in_comp[cid]
        total_ways = (total_ways * count_min_in_comp[cid]) % MOD

    print(total_cost, total_ways)

solve()