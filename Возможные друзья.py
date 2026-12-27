import sys
import io

def solve():
    test_input = """4
valera vanya
valera edik
pasha valera
igor valera
"""
    sys.stdin = io.StringIO(test_input)

    input_data = sys.stdin.read().split()
    if not input_data:
        return
    m = int(input_data[0])

    edges = []
    users = set()
    idx = 1
    for _ in range(m):
        a = input_data[idx];
        idx += 1
        b = input_data[idx];
        idx += 1
        edges.append((a, b))
        users.add(a)
        users.add(b)

    user_list = list(users)
    user_id = {name: i for i, name in enumerate(user_list)}
    n = len(user_list)

    friends = [set() for _ in range(n)]
    for a, b in edges:
        u = user_id[a]
        v = user_id[b]
        friends[u].add(v)
        friends[v].add(u)

    result = []
    all_users = set(range(n))

    for x in range(n):
        candidates = all_users - friends[x] - {x}
        if not candidates:
            result.append((user_list[x], 0))
            continue

        max_common = -1
        count_max = 0

        fx = friends[x]
        for y in candidates:
            common = len(fx & friends[y])
            if common > max_common:
                max_common = common
                count_max = 1
            elif common == max_common:
                count_max += 1

        result.append((user_list[x], count_max))

    out = [str(n)]
    for name, cnt in result:
        out.append(f"{name} {cnt}")
    sys.stdout.write('\n'.join(out))


if __name__ == "__main__":
    solve()