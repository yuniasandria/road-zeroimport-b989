import os
from _json import make_scanner
from _heapq import heappop, heappush


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = staticmethod(lambda x: x)
    strict = True

    def __init__(self):
        self.memo = {}


_scan = make_scanner(_Ctx())
_TR = bytes.maketrans(b" \n", b",,")


def parse(data):
    try:
        return _scan("[" + data[:-1].translate(_TR).decode() + "]", 0)[0]
    except Exception:
        return list(map(int, data.split()))


def solve(nums):
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        seg = nums[i:i + 3 * m]
        i += 3 * m
        adj = [[] for _ in range(n)]
        wmax = 0
        for u, v, w in zip(seg[::3], seg[1::3], seg[2::3]):
            adj[u].append((v << 20) | w)
            if w > wmax:
                wmax = w
        inf = 1 << 62
        dist = [inf] * n
        for h in hubs:
            dist[h] = 0
        if wmax <= 128:
            c = wmax + 1
            buckets = [[] for _ in range(c)]
            for h in hubs:
                buckets[0].append(h)
            cur = 0
            pending = s
            while pending:
                b = buckets[cur % c]
                if not b:
                    cur += 1
                    continue
                while b:
                    u = b.pop()
                    pending -= 1
                    if dist[u] != cur:
                        continue
                    for e in adj[u]:
                        v = e >> 20
                        nd = cur + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd % c].append(v)
                            pending += 1
        else:
            heap = list(hubs)
            while heap:
                x = heappop(heap)
                u = x & 8191
                d = x >> 13
                if dist[u] != d:
                    continue
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        cnt = 0
        tot = 0
        for d in dist:
            if d != inf:
                cnt += 1
                tot += d
        out.append(str(cnt) + " " + str(tot))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        text = solve(parse(data))
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "w") as f:
            f.write(text)
    else:
        import sys
        data = sys.stdin.buffer.read()
        if data.strip():
            os.write(1, solve(parse(data)).encode())


main()
os._exit(0)
