import sys
import io
from collections import deque

sys.setrecursionlimit(100000)

def solve():
    test_input = """9 9 1
1 2
1 3
2 3
1 5
5 6
6 1
1 8
9 8
7 1
"""
    sys.stdin = io.StringIO(test_input)

    input_data = sys.stdin.read().split()
    idx = 0
    n = int(input_data[idx]); idx += 1
    m = int(input_data[idx]); idx += 1
    s = int(input_data[idx]); idx += 1

    graph = [[] for _ in range(n + 1)]
    rev_graph = [[] for _ in range(n + 1)]
    edges = []

    for _ in range(m):
        u = int(input_data[idx]); idx += 1
        v = int(input_data[idx]); idx += 1
        graph[u].append(v)
        rev_graph[v].append(u)
        edges.append((u, v))

    reachable = [False] * (n + 1)
    stack = [s]
    reachable[s] = True
    while stack:
        u = stack.pop()
        for v in graph[u]:
            if not reachable[v]:
                reachable[v] = True
                stack.append(v)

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

    comp_reachable = [False] * comp_id
    comp_reachable[comp[s]] = True

    q = deque([comp[s]])
    comp_graph = [[] for _ in range(comp_id)]
    for u, v in edges:
        cu, cv = comp[u], comp[v]
        if cu != cv:
            comp_graph[cu].append(cv)

    while q:
        c = q.popleft()
        for nc in comp_graph[c]:
            if not comp_reachable[nc]:
                comp_reachable[nc] = True
                q.append(nc)

    has_incoming = [False] * comp_id
    for u, v in edges:
        cu, cv = comp[u], comp[v]
        if cu != cv and not comp_reachable[cu] and not comp_reachable[cv]:
            has_incoming[cv] = True

    answer = 0
    for cid in range(comp_id):
        if not comp_reachable[cid] and not has_incoming[cid]:
            answer += 1

    print(answer)

solve()