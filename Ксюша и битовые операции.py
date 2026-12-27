import sys
import io

def solve():
    test_input = """2 4
1 6 3 5
1 4
3 4
1 2
1 2
"""
    sys.stdin = io.StringIO(test_input)

    data = sys.stdin.read().split()
    if not data:
        return

    idx = 0
    n = int(data[idx]); idx += 1
    m = int(data[idx]); idx += 1

    size = 1 << n
    tree = [0] * (2 * size)

    for i in range(size):
        tree[size + i] = int(data[idx]); idx += 1

    for level in range(1, n + 1):
        start = 1 << (n - level)
        end = 1 << (n - level + 1)
        is_or = (level % 2 == 1)
        for i in range(start, end):
            left = tree[2 * i]
            right = tree[2 * i + 1]
            if is_or:
                tree[i] = left | right
            else:
                tree[i] = left ^ right

    out = []
    for _ in range(m):
        p = int(data[idx]); idx += 1
        b = int(data[idx]); idx += 1

        # Обновляем лист
        pos = size + p - 1
        tree[pos] = b

        # Поднимаемся вверх, пересчитывая узлы
        level = 1
        pos //= 2
        while pos >= 1:
            left = tree[2 * pos]
            right = tree[2 * pos + 1]
            if level % 2 == 1:
                tree[pos] = left | right
            else:
                tree[pos] = left ^ right
            pos //= 2
            level += 1

        out.append(str(tree[1]))

    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    solve()