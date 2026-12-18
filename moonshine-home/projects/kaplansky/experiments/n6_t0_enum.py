# DOMAIN: |A|=3,|B|=6,t=0 support-profile enumeration; subject to the retraction that support sets are not intrinsic objects in the flat class (see notes/kaplansky_content_ledger.md).
"""
Enumeration for the (|A|=3, |B|=6, t=0) profile of the Kaplansky zero-divisor problem.

Setting: G torsion-free, A = {x1,x2,x3} (normalised x1 = 1), B = {columns 0..5},
a = sum alpha_i x_i, b = sum beta_y y, a*b = 0, all coefficients nonzero.
Profile t = 0: every product value X = x_i y has exactly mu_X = 2 cells.

Structure (derived by hand):
  * a block (= product value) has distinct rows and distinct columns;
  * each of the 6 columns carries exactly 3 cells (rows 1,2,3), each in a distinct block;
  * hence each column is incident to exactly 3 blocks  =>  the 9 blocks pair up the
    6 columns into 9 edges of a 3-regular simple graph on 6 vertices;
  * at each column the three incident blocks have the three colour pairs
    {1,2}, {1,3}, {2,3} exactly once  =>  the colouring is a proper 3-edge-colouring
    and each colour class is a perfect matching (3 edges).

The only simple 3-regular graphs on 6 vertices are the triangular prism and K_{3,3}.

Coefficient system: for a block with cells (i,u) and (i',v) (roles i at u, i' at v):
    alpha_i beta_u + alpha_{i'} beta_v = 0   =>   beta_v = -(alpha_i/alpha_{i'}) beta_u.
So each oriented edge contributes a ratio of the form -alpha_i/alpha_{i'}, i.e. a
sign (-1) and an exponent vector e_i - e_{i'} on (alpha_1, alpha_2, alpha_3).

The system (9 equations, 6 unknowns, connected graph) has a nonzero solution iff every
cycle condition is satisfied.  For coefficients that are algebraically independent
(= "generic", e.g. alpha_1 = 1, alpha_2 = t, alpha_3 = t^2 with t transcendental),
a cycle condition holds iff its exponent vector is 0 AND its sign is +1.

We enumerate: graph x colouring (3 perfect matchings partitioning the edge set)
x colour labelling x admissible orientation (roles at each vertex = {1,2,3}),
and count configurations all of whose cycle conditions are generic-trivial.

Additionally, for each configuration we record the cycle conditions as
(sign, exponent vector) so that the exact coefficient conditions are visible.
"""

from itertools import combinations, permutations

VERTICES = list(range(6))
COLOURS = [(1, 2), (1, 3), (2, 3)]  # rows are 1,2,3


def canon(e):
    a, b = e
    return (a, b) if a < b else (b, a)


def perfect_matchings(vs):
    if not vs:
        yield ()
        return
    u = vs[0]
    for k in range(1, len(vs)):
        v = vs[k]
        rest = vs[1:k] + vs[k + 1:]
        for m in perfect_matchings(rest):
            yield ((u, v),) + m


def prism_edges():
    return frozenset(canon(e) for e in
                     [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
                      (0, 3), (1, 4), (2, 5)])


def k33_edges():
    return frozenset(canon((i, j)) for i in range(3) for j in range(3, 6))


def decompositions(edges, pms):
    """All ways to write the edge set as a disjoint union of 3 perfect matchings."""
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


def role_ok(colour_of_edge, orient, edges):
    """orient[e] = 0 means the smaller endpoint plays the role of the first colour member.
    Check that at every vertex the three incident roles are exactly {1,2,3}."""
    for v in VERTICES:
        roles = []
        for e in edges:
            if v not in e:
                continue
            i, ip = colour_of_edge[e]
            u, w = e  # u < w
            first_role, second_role = (i, ip)
            if orient[e] == 1:
                first_role, second_role = second_role, first_role
            roles.append(first_role if v == u else second_role)
        if sorted(roles) != [1, 2, 3]:
            return False
    return True


def ratio(colour, orient_bit):
    """Ratio beta_v / beta_u for an edge whose smaller endpoint u plays 'first' role
    if orient_bit == 0.  Returns (sign, exponent vector) meaning  sign * prod alpha^exp."""
    i, ip = colour
    if orient_bit == 1:
        i, ip = ip, i
    exp = [0, 0, 0]
    exp[i - 1] += 1
    exp[ip - 1] -= 1
    return (-1, tuple(exp))


def cycles(edges, adj):
    """Fundamental cycles w.r.t. a fixed spanning tree; returns list of edge lists."""
    # build spanning tree by BFS
    parent = {}
    order = []
    seen = {VERTICES[0]}
    stack = [VERTICES[0]]
    tree = set()
    while stack:
        v = stack.pop()
        order.append(v)
        for w in sorted(adj[v]):
            if w not in seen:
                seen.add(w)
                parent[w] = v
                tree.add(canon((v, w)))
                stack.append(w)
    assert len(seen) == 6 and len(tree) == 5, (seen, tree)
    cyc = []
    for e in sorted(edges):
        if e in tree:
            continue
        # path in tree from e[1] to e[0]
        u, v = e
        path = []
        # walk v up to root
        up = []
        x = v
        while x in parent:
            up.append(canon((x, parent[x])))
            x = parent[x]
        down = []
        y = u
        while y in parent:
            down.append(canon((y, parent[y])))
            y = parent[y]
        # walk up from v and from u until they meet (simple approach: find LCA via sets)
        ancs_v = []
        x = v
        while True:
            ancs_v.append(x)
            if x not in parent:
                break
            x = parent[x]
        ancs_u = []
        x = u
        while True:
            ancs_u.append(x)
            if x not in parent:
                break
            x = parent[x]
        lca = next(z for z in ancs_v if z in ancs_u)
        p1 = []
        x = v
        while x != lca:
            p1.append(canon((x, parent[x])))
            x = parent[x]
        p2 = []
        x = u
        while x != lca:
            p2.append(canon((x, parent[x])))
            x = parent[x]
        cyc.append([e] + p1 + p2)
    return cyc


def cycle_condition(cyc, edges_orient, colour_of_edge):
    """Product of ratios around the closed walk cyc, must equal 1.
    Returns (sign, exponent vector) for 'product must equal +1'."""
    sign = 1
    exp = [0, 0, 0]
    # orient the walk: we need consecutive edges; simply multiply each edge ratio with
    # the exponent taken with the correct direction along the walk.  We reconstruct the
    # walk as a vertex sequence.
    # Build vertex walk from edge list cyc: cyc[0] is the non-tree edge (u,v), then the
    # tree path from v to u.
    u, v = cyc[0]
    walk = [u, v]
    for e in cyc[1:]:
        # e connects walk[-1] to the next vertex
        a, b = e
        nxt = b if walk[-1] == a else a
        walk.append(nxt)
    assert walk[0] == walk[-1], walk
    for k in range(len(walk) - 1):
        a, b = walk[k], walk[k + 1]
        e = canon((a, b))
        s, ex = ratio(colour_of_edge[e], edges_orient[e])
        if a > b:  # traversed against the stored direction u->v (u<v): invert the ratio
            s = s  # (-1)^(-1) = -1
            ex = tuple(-x for x in ex)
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
        print("=" * 70)
        print(name, ": edges =", len(edges), " decompositions into 3 perfect matchings:",
              len(decs))
        total_cfg = 0
        generic_ok = []
        consistent_examples = []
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
                    total_cfg += 1
                    cyc = cycles(edges, adj)
                    conds = [cycle_condition(c, orient, colour_of_edge) for c in cyc]
                    # generic (algebraically independent) coefficients: condition holds
                    # only if exponent vector is 0 and sign is +1
                    all_trivial = all(ex == (0, 0, 0) and s == 1 for s, ex in conds)
                    if all_trivial:
                        generic_ok.append((dec, lab, dict(orient)))
                    if len(consistent_examples) < 5:
                        consistent_examples.append((dec, lab, dict(orient), conds))
        print("admissible configurations (colouring x labelling x orientation):", total_cfg)
        print("of these, all cycle conditions generic-trivial:", len(generic_ok))
        for dec, lab, orient in generic_ok[:5]:
            print("   SURVIVOR colouring:", dec, "labelling:", lab)
            print("     orientation:", sorted(orient.items()))
        # show a couple of typical condition sets for orientation
        for dec, lab, orient, conds in consistent_examples[:3]:
            print("   example conditions:", conds)


if __name__ == "__main__":
    main()
