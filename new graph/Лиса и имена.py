import sys
import io
from collections import deque

def solve():
    test_input = """10
petr
egor
endagorion
feferivan
ilovetanyaromanova
kostka
dmitriyh
maratsnowbear
bredorjaguarturnik
cgyforever
"""
    sys.stdin = io.StringIO(test_input)

    input_data = sys.stdin.read().split()
    n = int(input_data[0])
    names = input_data[1:1 + n]

    graph = [[] for _ in range(26)]
    indegree = [0] * 26

    for i in range(n - 1):
        s = names[i]
        t = names[i + 1]
        min_len = min(len(s), len(t))
        found = False
        for j in range(min_len):
            if s[j] != t[j]:
                u = ord(s[j]) - ord('a')
                v = ord(t[j]) - ord('a')
                graph[u].append(v)
                indegree[v] += 1
                found = True
                break
        if not found:
            if len(s) > len(t):
                print("Impossible")
                return

    q = deque()
    for i in range(26):
        if indegree[i] == 0:
            q.append(i)

    order = []
    while q:
        u = q.popleft()
        order.append(chr(ord('a') + u))
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    if len(order) != 26:
        print("Impossible")
    else:
        print(''.join(order))

solve()