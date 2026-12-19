import os
import sys
from heapq import heappush, heappop, heapify


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    t = nums[0]
    out = []
    push = heappush
    pop = heappop
    INF = 1 << 62
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        # sliced zip beats index arithmetic; self-loops are harmless
        # (nd >= dist[u] always), so no branch to skip them
        for u, v, w in zip(nums[pos:end:3], nums[pos + 1:end:3],
                           nums[pos + 2:end:3]):
            adj[u].append((w << 13) | v)
        pos = end
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        # heap entries are packed: (dist << 13) | node, node < 8192
        # adjacency entries are packed: (weight << 13) | target
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            for e in adj[u]:
                v = e & 8191
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return ("\n".join(out) + "\n").encode()


def main():
    name = None
    try:
        for entry in os.listdir("/input"):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is not None:
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open("/output/" + name[:-3] + ".out", "wb") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
