# DOMAIN: small-product/NUP search in explicit torsion-free groups; Kemperman bound is a labelled conjecture.
"""Search for (a) violations of the small-product (Kemperman-type) bound

        |AB| >= |A| + |B| - 1

and (b) finite sets A,B with NO uniquely represented product (NUP pairs),

inside explicit torsion-free groups.

Rationale.  A zero-divisor pair (a,b) in F[G] forces |AB| <= |A||B|/2 (the counting
obstruction: no product can have multiplicity 1).  Joined with the small-product
bound this forces (|A|-2)(|B|-2) >= 2, hence rules out |A|=|B|=3 and |A|=2.
So it matters whether the small-product bound is actually true in torsion-free
groups; it is a theorem for abelian groups and is NOT proved in general.

The pools here are de-duplicated ordered tuples of genuinely distinct group
elements, and A, B are forced to be sets, so the reported sizes are honest.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nup_probe as P  # noqa: E402

_orig_matpow = P.matpow
_cache = {}


def cached_matpow(M, n):
    if n not in _cache:
        _cache[n] = _orig_matpow(M, n)
    return _cache[n]


P.matpow = cached_matpow  # Prom.mul resolves this global at call time


def prod_mult(G, A, B):
    A = sorted(set(A))
    B = sorted(set(B))
    d = {}
    for x in A:
        for y in B:
            t = G.mul(x, y)
            d[t] = d.get(t, 0) + 1
    return d


def slack(G, A, B):
    """Returns (slack, |AB|, has_unique_product, |A|, |B|) with A,B read as sets."""
    A = sorted(set(A))
    B = sorted(set(B))
    d = prod_mult(G, A, B)
    return (len(d) - (len(A) + len(B) - 1), len(d),
            any(v == 1 for v in d.values()), len(A), len(B))


def dedup_pool(seq):
    return sorted(set(seq), key=repr)


def random_search(G, pool, sizes, samples, rng, tag=""):
    print("-" * 72)
    print(f"[random] {G.name}{tag}: pool={len(pool)} distinct, samples/size={samples}")
    res = {}
    for k in sizes:
        for l in sizes:
            if l < k or len(pool) < l:
                continue
            best = None
            nup = 0
            nup_ex = None
            for _ in range(samples):
                A = rng.sample(pool, k)
                B = rng.sample(pool, l)
                s, n, uniq, ka, kb = slack(G, A, B)
                if best is None or s < best[0]:
                    best = (s, sorted(A), sorted(B), n)
                if not uniq:
                    nup += 1
                    if nup_ex is None:
                        nup_ex = (sorted(A), sorted(B), n)
            res[(k, l)] = (best, nup, nup_ex)
            print(f"  ({k},{l}): min slack={best[0]} |AB|={best[3]} NUP={nup}/{samples}")
    return res


def hill_climb(G, pool, k, l, rng, steps=80, restarts=6):
    best_global = None
    for _ in range(restarts):
        A = rng.sample(pool, k)
        B = rng.sample(pool, l)
        cur = slack(G, A, B)[0]
        for _ in range(steps):
            cand = []
            for i in range(len(A)):
                for x in pool:
                    if x in A:
                        continue
                    A2 = list(A)
                    A2[i] = x
                    s = slack(G, A2, B)
                    cand.append((s[0], A2, list(B), s[1], s[2]))
            for j in range(len(B)):
                for x in pool:
                    if x in B:
                        continue
                    B2 = list(B)
                    B2[j] = x
                    s = slack(G, A, B2)
                    cand.append((s[0], list(A), B2, s[1], s[2]))
            if not cand:
                break
            cand.sort(key=lambda t: t[0])
            s0, A2, B2, n, uniq = cand[0]
            if s0 < cur:
                cur, A, B = s0, A2, B2
            else:
                break
        full = slack(G, A, B)
        if best_global is None or full[0] < best_global[0]:
            best_global = (full[0], sorted(set(A)), sorted(set(B)), full[1], full[2])
    return best_global


def main():
    rng = random.Random(424242)
    groups = {
        "Heis": (P.Heis(), P.Heis().ball(2)),
        "F2": (P.F2(), P.F2().ball(2)),
        "BS12": (P.BS12(), P.BS12().ball(2)),
        "KB": (P.KB(), P.KB().ball(2)),
        "Prom": (P.Prom(), P.Prom().ball(2)),
    }
    for key, (G, raw) in groups.items():
        pool = dedup_pool(raw)[:64]
        random_search(G, pool, [3, 4], 600, rng)
        print(f"[hill-climb] {G.name}: pool={len(pool)}")
        for (k, l) in [(3, 3), (3, 4), (4, 4)]:
            b = hill_climb(G, pool, k, l, rng)
            print(f"  ({k},{l}): best slack={b[0]} |AB|={b[3]} unique={b[4]}")
    # larger-size NUP hunt in the Promislow group (cited to be non-UP)
    print("=" * 72)
    G = P.Prom()
    pool = dedup_pool(G.ball(2))[:64]
    random_search(G, pool, [5, 6, 7, 8], 400, rng, tag=" [NUP hunt]")


if __name__ == "__main__":
    main()
