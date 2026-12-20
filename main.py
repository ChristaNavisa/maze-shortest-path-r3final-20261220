import os
from heapq import heappop, heappush

TABLE = bytes(1 if i in (35, 10) else 0 for i in range(256))


def bfs(grid, stride, start, goal):
    grid[start] = 1
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            q = p - stride
            if not grid[q]:
                if q == goal:
                    return dist
                grid[q] = 1
                append(q)
            q = p + stride
            if not grid[q]:
                if q == goal:
                    return dist
                grid[q] = 1
                append(q)
            q = p - 1
            if not grid[q]:
                if q == goal:
                    return dist
                grid[q] = 1
                append(q)
            q = p + 1
            if not grid[q]:
                if q == goal:
                    return dist
                grid[q] = 1
                append(q)
        frontier = nxt
    return -1


def bibfs(grid, stride, start, goal):
    grid[start] = 2
    grid[goal] = 3
    dist_a = {start: 0}
    dist_b = {goal: 0}
    front_a = [start]
    front_b = [goal]
    da = 0
    db = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            da += 1
            nxt = []
            append = nxt.append
            for p in front_a:
                for q in (p - stride, p + stride, p - 1, p + 1):
                    v = grid[q]
                    if v == 3:
                        return da + dist_b[q]
                    if not v:
                        grid[q] = 2
                        dist_a[q] = da
                        append(q)
            front_a = nxt
        else:
            db += 1
            nxt = []
            append = nxt.append
            for p in front_b:
                for q in (p - stride, p + stride, p - 1, p + 1):
                    v = grid[q]
                    if v == 2:
                        return db + dist_a[q]
                    if not v:
                        grid[q] = 3
                        dist_b[q] = db
                        append(q)
            front_b = nxt
    return -1


def guided(grid, stride, start, goal, er, ec, cap):
    seen = {start: 0}
    sr, sc = divmod(start, stride)
    heap = [(abs(sr - er) + abs(sc - ec), 0, start)]
    expansions = 0
    while heap:
        _, neg_g, p = heappop(heap)
        g = -neg_g
        if seen.get(p) != g:
            continue
        if p == goal:
            return g
        expansions += 1
        if expansions > cap:
            return None
        ng = g + 1
        for q in (p - stride, p + stride, p - 1, p + 1):
            if grid[q]:
                continue
            old = seen.get(q)
            if old is not None and old <= ng:
                continue
            seen[q] = ng
            r, c = divmod(q, stride)
            heappush(heap, (ng + abs(r - er) + abs(c - ec), -ng, q))
    return -1


def solve(maze):
    nl = maze.find(b"\n")
    cols = len(maze) if nl < 0 else nl
    stride = cols + 1
    rows = (len(maze) + 1) // stride
    s = maze.find(b"S")
    e = maze.find(b"E")
    sr, sc = divmod(s, stride)
    er, ec = divmod(e, stride)
    manhattan = abs(sr - er) + abs(sc - ec)
    if manhattan == 1:
        return 1
    walls = maze.count(b"#")
    if not walls:
        return manhattan
    if sr == er:
        lo, hi = (s, e) if s < e else (e, s)
        if b"#" not in maze[lo:hi]:
            return manhattan
    elif sc == ec:
        lo, hi = (s, e) if s < e else (e, s)
        if all(maze[i] != 35 for i in range(lo, hi, stride)):
            return manhattan
    border = b"\x01" * stride
    grid = bytearray(border)
    grid += maze.translate(TABLE)
    grid += b"\x01"
    grid += border
    start = s + stride
    goal = e + stride
    cells = rows * cols
    if cells > 2000 and walls * 100 < cells * 28:
        cap = cells // 25
        if cap < 8000:
            cap = 8000
        ans = guided(grid, stride, start, goal, er + 1, ec, cap)
        if ans is not None:
            return ans
        return bfs(grid, stride, start, goal)
    if cells > 20000 and cells * 30 < walls * 100 < cells * 45:
        return bibfs(grid, stride, start, goal)
    return bfs(grid, stride, start, goal)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(maze)) for maze in data.rstrip(b"\n").split(b"\n\n")]
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


main()
