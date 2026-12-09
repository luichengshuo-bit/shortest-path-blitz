import os, heapq

def solve():
    in_dir = os.environ.get('SP_INPUT_DIR', '/input')
    out_dir = os.environ.get('SP_OUTPUT_DIR', '/output')
    name = None
    for f in os.listdir(in_dir):
        if f.endswith('.in'):
            name = f
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    if not nums:
        return
    N, M, Q = nums[0], nums[1], nums[2]
    # === SOLVER BODY ===
    raw_edges = nums[3:3 + 3 * M]
    raw_queries = nums[3 + 3 * M:3 + 3 * M + 2 * Q]

    head = [-1] * N
    to = [0] * M
    weight = [0] * M
    nxt = [0] * M
    max_w = max(raw_edges[2::3]) if M > 0 else 0

    edge_idx = 0
    it = iter(raw_edges)
    for u, v, w in zip(it, it, it):
        to[edge_idx] = v
        weight[edge_idx] = w
        nxt[edge_idx] = head[u]
        head[u] = edge_idx
        edge_idx += 1

    queries_by_src = {}
    itq = iter(raw_queries)
    q_idx = 0
    for s, t in zip(itq, itq):
        lst = queries_by_src.get(s)
        if lst is None:
            lst = []
            queries_by_src[s] = lst
        lst.append((t, q_idx))
        q_idx += 1

    ans = [0] * Q
    INF = 10**18
    dist = [INF] * N
    touched = []

    use_dial = (max_w <= 8)
    if use_dial:
        B = max_w + 1
        buckets = [[] for _ in range(B)]

    heappush = heapq.heappush
    heappop = heapq.heappop

    for s, qs in queries_by_src.items():
        need = set()
        for t, q_idx in qs:
            if s != t:
                need.add(t)

        if not need:
            for t, q_idx in qs:
                ans[q_idx] = 0
            continue

        remaining = len(need)
        dist[s] = 0
        touched.append(s)

        if use_dial:
            for b in buckets:
                b.clear()
            inqueue = 1
            cur = 0
            buckets[0].append(s)

            while inqueue > 0 and remaining > 0:
                b = buckets[cur % B]
                if not b:
                    cur += 1
                    continue
                u = b.pop()
                inqueue -= 1
                d = cur
                if d != dist[u]:
                    continue

                if u in need:
                    need.remove(u)
                    remaining -= 1
                    if remaining == 0:
                        break

                e = head[u]
                while e != -1:
                    v = to[e]
                    w = weight[e]
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        buckets[nd % B].append(v)
                        inqueue += 1
                    e = nxt[e]
        else:
            hq = [(0, s)]
            while hq and remaining > 0:
                d, u = heappop(hq)
                if d != dist[u]:
                    continue

                if u in need:
                    need.remove(u)
                    remaining -= 1
                    if remaining == 0:
                        break

                e = head[u]
                while e != -1:
                    v = to[e]
                    w = weight[e]
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(hq, (nd, v))
                    e = nxt[e]

        for t, q_idx in qs:
            ans[q_idx] = 0 if s == t else (dist[t] if dist[t] != INF else -1)

        for v in touched:
            dist[v] = INF
        touched.clear()

    out_path = os.path.join(out_dir, name[:-3] + '.out')
    with open(out_path, 'w') as fh:
        fh.write('\n'.join(map(str, ans)) + '\n')

if __name__ == '__main__':
    solve()
