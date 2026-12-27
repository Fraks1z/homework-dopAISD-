import sys
import io

def solve():
    test_input = """3 3
2 2 3
"""
    sys.stdin = io.StringIO(test_input)

    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    t = int(data[1])
    a = [int(x) for x in data[2:2 + n]]

    l = 0
    current_sum = 0
    ans = 0

    for r in range(n):
        current_sum += a[r]
        while current_sum > t:
            current_sum -= a[l]
            l += 1
        ans = max(ans, r - l + 1)

    print(ans)

if __name__ == "__main__":
    solve()