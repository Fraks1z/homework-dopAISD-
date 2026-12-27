import sys
import io
from bisect import bisect_left, bisect_right, insort

def solve():
    test_input = """6 7
5 1 4 2 3 6
2 5 3 1 4 6
1 1 2 4 5
2 2 4
1 1 2 4 5
1 2 3 3 5
1 1 6 1 2
2 4 1
1 4 4 1 3
"""
    sys.stdin = io.StringIO(test_input)

    data = sys.stdin.read().split()
    if not data:
        return
    idx = 0
    n = int(data[idx]); idx += 1
    m = int(data[idx]); idx += 1

    a = [0] * (n + 1)
    for i in range(1, n + 1):
        a[i] = int(data[idx]); idx += 1

    b = [0] * (n + 1)
    for i in range(1, n + 1):
        b[i] = int(data[idx]); idx += 1

    posA = [0] * (n + 1)
    for i in range(1, n + 1):
        posA[a[i]] = i

    posB = [0] * (n + 1)
    for i in range(1, n + 1):
        posB[b[i]] = i

    y_by_x = [0] * (n + 1)
    for x in range(1, n + 1):
        y_by_x[x] = posB[a[x]]

    B = 600
    num_blocks = (n + B - 1) // B
    blocks = [[] for _ in range(num_blocks)]
    for x in range(1, n + 1):
        blocks[(x - 1) // B].append(y_by_x[x])
    for blk in blocks:
        blk.sort()

    out = []

    for _ in range(m):
        t = int(data[idx]); idx += 1
        if t == 1:
            la = int(data[idx]); idx += 1
            ra = int(data[idx]); idx += 1
            lb = int(data[idx]); idx += 1
            rb = int(data[idx]); idx += 1

            ans = 0
            bl = (la - 1) // B
            br = (ra - 1) // B

            if bl == br:
                for x in range(la, ra + 1):
                    y = y_by_x[x]
                    if lb <= y <= rb:
                        ans += 1
            else:
                left_end = (bl + 1) * B
                for x in range(la, left_end + 1):
                    y = y_by_x[x]
                    if lb <= y <= rb:
                        ans += 1
                right_start = br * B + 1
                for x in range(right_start, ra + 1):
                    y = y_by_x[x]
                    if lb <= y <= rb:
                        ans += 1
                for blk_i in range(bl + 1, br):
                    blk = blocks[blk_i]
                    ans += bisect_right(blk, rb) - bisect_left(blk, lb)

            out.append(str(ans))

        else:
            x = int(data[idx]); idx += 1
            y = int(data[idx]); idx += 1

            vx = b[x]
            vy = b[y]

            px = posA[vx]
            py = posA[vy]

            old_yx = posB[vx]
            old_yy = posB[vy]

            posB[vx] = y
            posB[vy] = x

            y_by_x[px] = y
            y_by_x[py] = x

            blk_px = (px - 1) // B
            blk_py = (py - 1) // B

            blk = blocks[blk_px]
            pos = bisect_left(blk, old_yx)
            blk.pop(pos)
            insort(blk, y)

            blk = blocks[blk_py]
            pos = bisect_left(blk, old_yy)
            blk.pop(pos)
            insort(blk, x)

            b[x], b[y] = b[y], b[x]

    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    solve()