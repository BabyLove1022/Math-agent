# DOMAIN: |A|=3,|B|=6,t=0 support-profile enumeration (v2); same flat-class support-set caveat as n6_t0_enum.py.
"""
Enumeration for the (|A|=3, |B|=6, t=0) profile -- version 2 (fixed cycle walks).

Structure (derived by hand, see notes):
  * blocks pair up the 6 columns into 9 edges of a simple 3-regular graph;
  * the three colour classes {12},{13},{23} are perfect matchings;
  * the only such graphs are the triangular prism and K_{3,3}.

Coefficient system: block with cells (i,u),(i',v) gives alpha_i beta_u + alpha_i' beta_v = 0,
i.e. beta_v = -(alpha_i/alpha_i') beta_u.  Cycle conditions are monomials \\pm1.

A configuration is "generic-consistent" iff every cycle condition is trivial
(exponent vector 0, sign +1), which is what algebraically independent
(alpha_1,alpha_2,alpha_3) would require.
"""

from itertools import combinations, permutations

VERTICES = list(range(6))
COLOURS = [(1, 2), (1, 3), (2, 3)]


def canon(e):
    a, b = e
    return (a, b) if a < b else (b, a)


def perfect_matchings(vs):
    if not vs:
        yield ()
        return
    u = vs[0]
    for k in range(1, len(vs)):
        rest = vs[1:k] + vs[k + 1:]
        for m in perfect_matchings(rest):
            yield ((u, vs[k]),) + m


def prism_edges():
    return frozenset(canon(e) for e in
                     [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
                      (0, 3), (1, 4), (2, 5)])


def k33_edges():
    return frozenset(canon((i, j)) for i in range(3) for j in range(3, 6))


def decompositions(edges, pms):
    out = []
    for trip in combinations(range(len(pms)), 3):
        es = []
        for idx in trip:
            es.extend(canon(e) for e in pms[idx])
        if len(es) != 9 or len(set(es)) != 9:
            continue
        if frozenset(es) != edges:
            continue
        out.append([tuple(canon(e) for e in pms[idx]) for idx in trip])
    return out


def incident_edges(edges, v):
    return [e for e in edges if v in e]


def role_at(e, v, colour, orient_bit):
    """Role (1,2 or 3) played by vertex v in edge e."""
    i, ip = colour
    if orient_bit == 1:
        i, ip = ip, i
    u, w = e
    return i if v == u else ip


def role_ok(colour_of_edge, orient, edges):
    for v in VERTICES:
        roles = [role_at(e, v, colour_of_edge[e], orient[e])
                 for e in incident_edges(edges, v)]
        if sorted(roles) != [1, 2, 3]:
            return False
    return True


def ratio(colour, orient_bit):
    """beta_v/beta_u for the edge, u<v, returned as (sign, exponent vector):
    value = sign * alpha_1^e1 * alpha_2^e2 * alpha_3^e3."""
    i, ip = colour
    if orient_bit == 1:
        i, ip = ip, i
    exp = [0, 0, 0]
    exp[i - 1] += 1
    exp[ip - 1] -= 1
    return (-1, tuple(exp))


def fundamental_cycles(edges, adj):
    """Return list of closed vertex walks (each a list of vertices, first == last)."""
    parent = {}
    seen = {0}
    stack = [0]
    tree = set()
    while stack:
        v = stack.pop()
        for w in sorted(adj[v]):
            if w not in seen:
                seen.add(w)
                parent[w] = v
                tree.add(canon((v, w)))
                stack.append(w)
    assert len(seen) == 6 and len(tree) == 5
    walks = []
    for e in sorted(edges):
        if e in tree:
            continue
        u, v = e
        # ancestors chains
        chain_v = [v]
        while chain_v[-1] in parent:
            chain_v.append(parent[chain_v[-1]])
        chain_u = [u]
        while chain_u[-1] in parent:
            chain_u.append(parent[chain_u[-1]])
        lca = next(z for z in chain_v if z in chain_u)
        walk = [u]
        # from u up to lca
        x = u
        while x != lca:
            x = parent[x]
            walk.append(x)
        # from lca down to v
        down = []
        x = v
        while x != lca:
            down.append(x)
            x = parent[x]
        walk.extend(reversed(down))
        walk.append(v)
        assert walk[0] == u and walk[-1] == v
        walks.append(walk)
    return walks


def cycle_condition(walk, orient, colour_of_edge):
    """Product of ratios along the closed walk; must equal 1.
    Return (sign, exponent vector) of the product."""
    sign = 1
    exp = [0, 0, 0]
    for k in range(len(walk) - 1):
        a, b = walk[k], walk[k + 1]
        e = canon((a, b))
        s, ex = ratio(colour_of_edge[e], orient[e])
        if a > b:            # traversed backwards relative to u -> v (u<v)
            ex = tuple(-x for x in ex)   # sign unchanged: (-1)^{-1} = -1
        sign *= s
        for t in range(3):
            exp[t] += ex[t]
    return (sign, tuple(exp))


def main():
    pms = list(perfect_matchings(VERTICES))
    print("perfect matchings on 6 vertices:", len(pms))

    for name, edges in [("prism", prism_edges()), ("K33", k33_edges())]:
        adj = {v: set() for v in VERTICES}
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        decs = decompositions(edges, pms)
        print()
        print("=" * 72)
        print(name, "| edges:", len(edges), "| decompositions into 3 perfect matchings:",
              len(decs))
        total = 0
        survivors = []
        examples = []
        for dec in decs:
            for lab in permutations(COLOURS):
                colour_of_edge = {}
                for mi in range(3):
                    for e in dec[mi]:
                        colour_of_edge[e] = lab[mi]
                elist = sorted(edges)
                for bits in range(2 ** 9):
                    orient = {elist[t]: (bits >> t) & 1 for t in range(9)}
                    if not role_ok(colour_of_edge, orient, elist):
                        continue
                    total += 1
                    walks = fundamental_cycles(edges, adj)
                    conds = [cycle_condition(w, orient, colour_of_edge) for w in walks]
                    trivial = all(ex == (0, 0, 0) and s == 1 for s, ex in conds)
                    if trivial:
                        survivors.append((dec, lab, dict(orient), conds))
                    if len(examples) < 3:
                        examples.append((dec, lab, dict(orient), conds))
        print("admissible configurations:", total)
        print("generic-consistent (all cycle conditions trivial):", len(survivors))
        for dec, lab, orient, conds in survivors[:3]:
            print("  SURVIVOR:", dec, lab, sorted(orient.items()))
        for dec, lab, orient, conds in examples[:2]:
            print("  sample cycle conditions:", conds)


if __name__ == "__main__":
    main()
