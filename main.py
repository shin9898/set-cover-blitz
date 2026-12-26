import os


def reduce(u, sets):
    # Shrink the instance without changing its optimum:
    # drop dominated sets, take sets forced by an element of degree 1,
    # and drop elements whose covering sets include another element's.
    base = 0
    while True:
        cur = sorted({s & u for s in sets} - {0}, key=int.bit_count, reverse=True)
        sets = []
        for s in cur:
            for t in sets:
                if s & t == s:
                    break
            else:
                sets.append(s)
        occ = []
        b = u
        while b:
            low = b & -b
            b ^= low
            c = 0
            bit = 1
            for s in sets:
                if s & low:
                    c |= bit
                bit <<= 1
            occ.append((c.bit_count(), c, low))
        pick = 0
        for d, c, low in occ:
            if d == 1:
                pick |= c
        if pick:
            base += pick.bit_count()
            i = 0
            while pick:
                if pick & 1:
                    u &= ~sets[i]
                pick >>= 1
                i += 1
            if not u:
                return base, 0, [], []
            continue
        occ.sort()
        kept = []
        order = []
        drop = 0
        for d, c, low in occ:
            for k in kept:
                if k & c == k:
                    drop |= low
                    break
            else:
                kept.append(c)
                order.append(low)
        if drop:
            u &= ~drop
            continue
        return base, u, sets, order


def search(sets, order):
    # Relabel the elements so that bit i is the i-th hardest element to
    # cover (least total size of the sets holding it): the lowest set bit
    # is then a good element to branch on and to start the bound from.
    order = sorted(order, key=lambda low: sum(s.bit_count() for s in sets if s & low))
    k = len(order)
    ns = []
    for s in sets:
        t = 0
        bit = 1
        for low in order:
            if s & low:
                t |= bit
            bit <<= 1
        ns.append(t)
    ns.sort(key=int.bit_count, reverse=True)
    cov = []
    nb = []
    for i in range(k):
        bit = 1 << i
        c = [s for s in ns if s & bit]
        cov.append(c)
        m = 0
        for s in c:
            m |= s
        nb.append(m)
    # need[c]: fewest sets whose sizes can add up to c elements.
    need = [0] * (k + 1)
    j = 0
    tot = 0
    for c in range(1, k + 1):
        while tot < c:
            tot += ns[j].bit_count()
            j += 1
        need[c] = j
    full = (1 << k) - 1

    # Greedy cover: an upper bound.
    u = full
    ub = 0
    while u:
        best = 0
        bc = -1
        for s in ns:
            g = (s & u).bit_count()
            if g > bc:
                bc = g
                best = s
        u &= ~best
        ub += 1

    fail = {}
    get = fail.get

    def bound(u):
        lb = need[u.bit_count()]
        m = u
        c = 0
        while m:
            c += 1
            m &= ~nb[(m & -m).bit_length() - 1]
        return c if c > lb else lb

    def dfs(u, r):
        # True when u can be covered with at most r sets (r >= 2).
        # fail[u] = the largest r known to be too few for u.
        if r > 2 and get(u, 0) >= r:
            return False
        lb = need[u.bit_count()]
        if lb <= r:
            m = u
            lb = 0
            while m:
                lb += 1
                m &= ~nb[(m & -m).bit_length() - 1]
        if lb > r:
            if r > 2:
                fail[u] = lb - 1
            return False
        c = cov[(u & -u).bit_length() - 1]
        if r == 2:
            for s in c:
                v = u & ~s
                if not v:
                    return True
                for t in cov[(v & -v).bit_length() - 1]:
                    if not v & ~t:
                        return True
            return False
        if r > 3 and len(c) > 1:
            c = sorted(c, key=lambda s: (s & u).bit_count(), reverse=True)
        r1 = r - 1
        for s in c:
            v = u & ~s
            if not v or dfs(v, r1):
                return True
        fail[u] = r
        return False

    lb = bound(full)
    if lb < 2:
        if full in ns:
            return 1
        lb = 2
    for r in range(lb, ub):
        if dfs(full, r):
            return r
    return ub


def solve(n, sets):
    full = (1 << n) - 1
    have = 0
    for s in sets:
        have |= s
    if have != full:
        return -1
    base, u, sets, order = reduce(full, sets)
    if not u:
        return base
    return base + search(sets, order)


def run(data):
    it = map(int, data.split())
    out = []
    for _ in range(next(it)):
        n = next(it)
        sets = []
        for _ in range(next(it)):
            s = 0
            for _ in range(next(it)):
                s |= 1 << next(it)
            sets.append(s)
        out.append(solve(n, sets))
    return ''.join('%d\n' % a for a in out)


def main():
    src = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    dst = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    for name in sorted(os.listdir(src)):
        if not name.endswith('.in'):
            continue
        with open(os.path.join(src, name), 'rb') as f:
            data = f.read()
        res = run(data)
        with open(os.path.join(dst, name[:-3] + '.out'), 'w') as f:
            f.write(res)


main()
