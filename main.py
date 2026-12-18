import os
import sys


def solve_maze(chunk):
    """Shortest path in moves from S to E in one maze (bytes, LF-separated
    rows of '#', '.', 'S', 'E'), or -1. Bidirectional BFS, always expanding
    the smaller frontier one level at a time."""
    nl = chunk.find(b'\n')
    if nl < 0:
        width = len(chunk)
        body = chunk + b'\n'
    else:
        width = nl
        body = chunk if chunk.endswith(b'\n') else chunk + b'\n'
    stride = width + 1
    # Pad with a wall row above and below and turn each row-ending LF into
    # a wall, so left/right moves can never wrap to the next row.
    grid = b'#' * stride + body.replace(b'\n', b'#') + b'#' * stride
    start = grid.find(b'S')
    goal = grid.find(b'E')
    if start < 0 or goal < 0:
        return -1
    rows = len(body) // stride
    if grid.count(35) == 2 * stride + rows:
        # No walls at all: the answer is the Manhattan distance.
        sr, sc = divmod(start, stride)
        gr, gc = divmod(goal, stride)
        return abs(sr - gr) + abs(sc - gc)
    # dist[i] > 0: distance+1 from S; dist[i] < 0: -(distance+1) from E.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[goal] = -1
    front_a = [start]
    front_b = [goal]
    da = 0
    db = 0
    best = -1
    while front_a and front_b:
        if best >= 0 and da + db + 1 >= best:
            break
        if len(front_a) <= len(front_b):
            da += 1
            nxt = []
            append = nxt.append
            mark = da + 1
            for cell in front_a:
                nb = cell - 1
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d < 0:
                    cand = da - d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + 1
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d < 0:
                    cand = da - d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell - stride
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d < 0:
                    cand = da - d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + stride
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d < 0:
                    cand = da - d - 1
                    if best < 0 or cand < best:
                        best = cand
            front_a = nxt
        else:
            db += 1
            nxt = []
            append = nxt.append
            mark = -db - 1
            for cell in front_b:
                nb = cell - 1
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d > 0:
                    cand = db + d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + 1
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d > 0:
                    cand = db + d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell - stride
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d > 0:
                    cand = db + d - 1
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + stride
                d = dist[nb]
                if d == 0:
                    if grid[nb] != 35:
                        dist[nb] = mark
                        append(nb)
                elif d > 0:
                    cand = db + d - 1
                    if best < 0 or cand < best:
                        best = cand
            front_b = nxt
    return best


def main():
    names = []
    try:
        names = [f for f in os.listdir('/input') if f.endswith('.in')]
    except OSError:
        pass
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as fh:
            data = fh.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    data = data.strip(b'\n')
    answers = []
    if data:
        for chunk in data.split(b'\n\n'):
            chunk = chunk.strip(b'\n')
            if chunk:
                answers.append(str(solve_maze(chunk)))
    text = '\n'.join(answers)
    if text:
        text += '\n'
    if name is not None:
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + name[:-3] + '.out', 'w') as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
