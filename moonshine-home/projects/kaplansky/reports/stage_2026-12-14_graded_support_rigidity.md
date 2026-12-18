# Stage report — graded support-rigidity line, session of 2026-12-14

## Bottom line

No project-level result. The Kaplansky target is unresolved; `verify_overall(scope="final")` is **not** warranted.
What changed: the branch acquired a *structural* constraint on small-support zero divisors (Theorem DESC)
and a precise, honest statement of where that constraint is blind.

## The research target (unchanged)

Does there exist a finitely generated torsion-free `H` with `Hom(H,Z) = 0` (i.e. `H^ab` finite) such that
`F[H]`, over a field `F`, has `0 != alpha, beta` with `alpha*beta = 0` and `|supp alpha| = 3`?
Sharpest cell: `|A| = 3`, `sigma = -1`, `char F != 2`, `k = 5`, content `(2,3)`.

## Verified conclusions from this session

### 1. Theorem GSR-Q (graded support-rigidity, general finite quotient)
`K` normal in `H`, `Q = H/K` finite, `F[K]` a domain. For `0 != alpha, beta` in `F[H]` with
`alpha*beta = 0`, writing `A(gamma)` for the set of `K`-cosets meeting `supp(gamma)`:
`|A(alpha)| * |A(beta)| >= 2 * |A(alpha) + A(beta)|`, sumset in `Q`.
*Proof:* transversal + factor set `t_q t_q' = c(q,q') t_{q+q'}`; a uniquely represented degree cannot
cancel because `x (t_q y t_q^{-1}) c` is a product of three nonzero elements of the domain `F[K]`.
No torsion-freeness, no orderability, no condition on `char F`. Passed 0.94/0.98/0.98 on first submission.
Supersedes/strengthens the earlier `Q = Z/p` version (which recovered the Cauchy–Davenport bound
`min(p, |A|+|B|-1)`).

### 2. Theorem SD' (coset structure of the sumset)
`Q` finite abelian, `A, B` nonempty, `|A|, |B| <= 3`, `|A||B| >= 2|A+B|`. Then, with `H0 = Stab(A+B)`:
`|A+B| = |H0|`, so `A+B` is a *single coset* of `H0`; and `A`, `B` each lie in a single coset of `H0`.
If additionally `0` lies in `A` and in `B`, then `A+B = H0` is a subgroup.
*Proof:* Kneser `|A+B| >= (m+n-1)h`; `h = 1` impossible by the finite check `ab < 2(a+b-1)` for
`a,b <= 3` (closest: `9 < 10` at `(3,3)`); `h >= 2` gives `m+n <= 3`; `m >= 2` forces `n = 1` hence
`|B| <= h` and `|A||B| <= 3h < 4h`, contradiction; so `m = n = 1` and both `A`, `B` sit in one coset.
Passed 0.97/0.99/0.98 after one repair.

### 3. Theorem DESC (descent of small-support zero divisors)
With `K` normal, `Q = H/K` finite abelian, `F[K]` a domain, and `0 != alpha, beta`, `alpha*beta = 0`,
`|supp alpha| <= 3`, `|supp beta| <= 3`: either `|Q| <= 4`, or `H0 = Stab(A(alpha)+A(beta))` is a proper
subgroup of `Q` and the pair, after a one-sided shift, lies *entirely inside* `F[chi^{-1}(H0)]` for a
proper subgroup `chi^{-1}(H0) < H` of index `>= 2`.
Passed 0.95/0.95/0.94 after two repairs (see retractions below).
Sharp boundary example: `H = Q = Z/4`, `K = 1`, `alpha = 1+t^2`, `beta = 1-t^2`, both supports of size 2,
`|Q| = 4` exactly.

Earlier verified results still standing and reused: Lemma GSR (`Q = Z/p`), Corollary DC
(`|supp alpha| <= 3 => |supp beta| >= 4` for `p >= 5` quotients with domain kernel).

## Retractions made this session (all real, all caught by adversarial review)

1. **"3-vs-3 impossible for every prime `p`"** — false at `p = 3` (`9 >= 2*min(3,5) = 6`). Withdrawn by me.
2. **"`|A(beta)| >= 4` for all `|A(alpha)| = a >= 1`"** — false. Decisive counterexample: `H = C_p`, `K = 1`,
   `alpha = 1+t+...+t^{p-1}`, `beta = t-1`: `F[K] = F` is a domain, `alpha*beta = 0`, `|A(beta)| = 2`.
   The configuration `(a,b) = (p,2)` attains equality in the bound; `(4,3)` at `p = 5` has slack (`12 >= 10`).
3. **"`A+B` is a subgroup of `Q`"** (unconditional) — false. Refutation by the reviewer:
   `Q = Z/4`, `A = {1,3}`, `B = {0,2}`: `|A||B| = 4 = 2|A+B|`, but `A+B = {1,3} = 1 + {0,2}` is only a
   coset of `Stab = {0,2}`. Also `Q = Z/6`, `A = B = {1,4}`: `A+B = {2,5}`, `Stab = {0,3}`.
   The constant `3` is not the issue; the *coset*, not subgroup, language is.
4. **`(alpha t_a^{-1}) beta = (alpha beta) t_a^{-1}`** — false in a noncommutative group ring. This is the
   classic left/right asymmetry trap recorded in the `noncommutative-algebra-correctness` skill. Repair:
   left factor shifted by LEFT multiplication `t_a^{-1} alpha` (legitimate, associativity only), right factor
   by RIGHT multiplication `beta t_b^{-1}`; normality keeps both coefficient systems inside `F[K]`.

## Structural findings (evidence, not proof)

- **Every quotient of `T = <u,v | u^2 v^3>` has cyclic abelianization.** `T^ab = Z^2 / <(2,3)> ~ Z`
  (the map `(p,q) -> 3p - 2q` is surjective with that kernel). So `H^ab` is cyclic for every quotient `H`,
  and *all* abelian gradings available to the target are cyclic `Z/d`. Consequence: non-cyclic Kneser
  refinements are mathematically clean but inapplicable to this family.
- **The blind spot is real, not an artefact.** `DESC` bites when `|Q| >= 5`. Quotients with
  `|Q|` of the form `2^k 3^l` can still have `|Q| >= 5` (e.g. `8, 9, 16, ...`), so DESC is *not* silent
  there — but the earlier prime-based `DC` argument was silent. Recomputing: with `Q = Z/8`
  (`h` and subgroup structure `{0,4}`), `Kneser` allows configurations that Cauchy–Davenport at `p = 2`
  missed, e.g. `A = B = {0,4}` in `Z/8` survives (`|A+B| = 2`, `4 >= 4`) and is exactly the `(1+t^4)(1-t^4) = 0`
  pattern of `F[C_8]`. So the 2-power strata are genuinely populated by coset-of-subgroup configurations.
- **Census** (`scratch/census_sumsets.py`; genuine sets, `N <= 40`; illustration only, not proof):
  in *every* surviving configuration, `|A+B| = |Stab(A+B)|`. This is precisely Theorem SD' and is the
  reason SD' was worth proving.
- **Descent cannot be iterated naively into a contradiction.** Each descent step replaces `H` by a proper
  finite-index subgroup `chi^{-1}(H0)`, but the hypothesis `F[K]` a domain is not preserved, and index
  descent alone does not terminate in a contradiction. Recording this as a *blocked* route, not a plan.

## Honest limitation

`DESC` requires `|supp beta| <= 3`. The target constrains only `|supp alpha| = 3`; `beta` may be arbitrarily
spread out. So DESC constrains the 2-vs-3 and 3-vs-3 sub-cases and says nothing when `|supp beta| >= 4`.
The canonical torsion example `(g-1)(1+g+g^2)` is 2-vs-3 and is consistent with DESC because there
`F[ker chi]` is *not* a domain (the kernel contains the order-3 element) — DESC's hypothesis fails exactly
as it must.

## Next actions

1. **Bookkeeping (owed):** append `verified_conclusion` records for GSR-Q, SD', DESC (and still for
   TORS/LO/SLE from the prior session); record retractions 1-4 above as `failed_path` / superseding notes;
   run `scratch/reconcile_verification.py` and read the `CONFLICT` lines rather than counting them.
2. **Mathematics, highest value:** extend DESC to `|supp beta|` unbounded by using a *support-spreading*
   form of GSR-Q — i.e. drop SD' (which needs `|B| <= 3`) and instead combine GSR-Q with the full
   Kneser bound to get a lower bound `|A(beta)| >= f(|Q|, |A(alpha)|)` for arbitrary `beta`. Concretely,
   for cyclic `Q = Z/d` and `|A(alpha)| = 3`, Kneser gives `|A+B| >= |A+H0| + |B+H0| - |H0|`; the
   question is which `(A, B)` with `B` large can satisfy `3|B| >= 2|A+B|`. This is a bounded
   additive-combinatorics computation, tractable by census plus a Kneser-based argument.
3. **Then** revisit the `k = 5`, content `(2,3)` cell with the resulting spread bound.
