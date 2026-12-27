# Erdős Problem #7 — exact u(M) for odd M = 803,…,1201 (OEIS A399152, n = 401,…,600)

## Problem

Erdős Problem #7 (https://www.erdosproblems.com/7), the Erdős–Selfridge
question: does there exist a covering system with distinct odd moduli?
For odd M, let u(M) be the minimum, over choices of one residue class
r_d mod d for each divisor d > 1 of M, of the number of residues mod M
covered by none of the classes (OEIS A399152: a(n) = u(2n+1)). An odd
covering system with moduli dividing M exists iff u(M) = 0. The problem
is open; a $25 prize is listed for a verifiable resolution (a
counterexample would be such a system). This package is a **finite
partial result** and claims no prize: every u(M) below is positive.


## Correction (27 Dec 2026, reviewer verdict q711e3)

**VERIFIED, conditions removed, novelty withdrawn.** The Erdős
Problem a Day reviewer verified all 200 values and their own search
confirms u(945) = 191 and u(1155) = 300, so the two conditional rows
below are no longer conditional; the other rows need no solver
beyond the disclosed MILP trust assumption. The values are **not
new**: teorth/erdosproblems issue #797 (24 Dec 2026) listed u(M) for
every odd M ≤ 9007 and all values here agree with it. We re-checked
that agreement adversarially on 27 Dec 2026: `check_issue797.py`
reconstructs the issue's values from its search-free bound T(M) plus
its 398 listed exceptions and matches every row of `u_values.csv`
(see `check_issue797.log`). This package is an independent
recomputation with witnesses, not an extension. Check that
repository's issues before extending any u(M) table further.

## Result (27 Dec 2026)

`u_values.csv` gives u(M) for all 200 odd M with 803 ≤ M ≤ 1201
(n = 401,…,600 in A399152), with a witnessing choice of residues for
each M in `witnesses.jsonl`. Originally presented as extending the
OEIS page values, Bendkule's table and the author's M = 413,…,801
table; see the correction above (issue #797 already listed this
range). Spot values: u(819) = 282, u(855) = 266, u(945) = 191,
u(1035) = 330, u(1071) = 386, u(1155) = 300, u(1197) = 438. The
smallest ratio u(M)/M in the range is 191/945 ≈ 0.2021 at M = 945
(now reviewer-confirmed, no longer conditional). In particular
there is no odd covering system all of whose moduli divide some
M ≤ 1201 (modulo the disclosed MILP trust assumption below).

## Method, by factorisation type

Counts: 78 values M = pq, 60 prime powers, 23 values M = pqr,
37 values by MILP, 1 value M = 1155 = 3·5·7·11 by Bendkule's formula,
1 value M = 945 = 3³·5·7 by Fang's formula (both rows since
confirmed by the reviewer's own search, 27 Dec 2026).

- **Prime power p^a:** u = p^a − (p^a−1)/(p−1) (OEIS A399152 formula;
  the classes mod p, p², …, p^a can be chosen pairwise disjoint and
  no choice covers more, since Σ_{j=1}^a p^{a−j} = (p^a−1)/(p−1)).
- **M = pq, distinct primes:** u = φ(M) − 1 (OEIS formula; witness
  r_d = 0 for d < M covers every non-unit, r_M covers one unit).
- **M = pqr, distinct primes p<q<r:** u = φ(M) − p − q − r + 2.
  Proof: translating all chosen classes by a common amount does not
  change the number of uncovered residues. Given prime classes
  r_p, r_q, r_r, translate by t with t ≡ −r_p (mod p), t ≡ −r_q
  (mod q), t ≡ −r_r (mod r) (CRT); after translation the prime
  classes are 0 mod p, 0 mod q, 0 mod r, covering exactly the
  non-units and no units. Only the classes mod pq, pr, qr, M can then
  cover units, at most r−1, q−1, p−1 and 1 respectively, so at least
  φ(M) − (p+q+r) + 2 units stay uncovered. Construction:
  r_p = r_q = r_r = 0, r_{pq} ≡ (1,1), r_{pr} ≡ (2 mod p, 1 mod r),
  r_{qr} ≡ (2 mod q, 2 mod r) via CRT; the three unit sets are
  pairwise disjoint (separated by the residues mod p, q, r; p,q,r
  odd so 1 ≠ 2 mod each), of sizes r−1, q−1, p−1, and r_M covers one
  further unit. ∎
- **M = 1155 = 3qrs (q,r,s = 5,7,11):** Bendkule's formula
  (aiXiv:2612.03873, Dec 2026, not peer reviewed)
  u = 2qrs − 3(qr+qs+rs) + 2q + r + s + 3 = 300, with an exhibited
  annealing witness attaining it. Bendkule dual-verified this value
  by SCIP and HiGHS MILP; our own MILP did not prove optimality
  within 240 s in a pilot. **Update 27 Dec 2026:** the Erdős Problem
  a Day reviewer's own search confirms u(1155) = 300, so this row is
  no longer conditional on the formula's lower bound.
- **M = 945 = 3³·5·7:** Fang's formula (aiXiv:2611.03542, Nov 2026,
  not peer reviewed) gives u = 191; an annealing witness attains it
  and our MILP incumbent also reached 191 but did not prove
  optimality in 900 s. **Update 27 Dec 2026:** the reviewer's own
  search confirms u(945) = 191, so this row is no longer conditional
  on Fang's lower bound. (The other 3^a·q·r rows in range —
  819, 855, 1035, 1071, 1197 — were proved optimal by MILP here and
  agree with Fang's formula, an independent cross-check.)
- **Remaining 37 values:** exact MILP (HiGHS via scipy), minimising
  uncovered residues over divisors d < M (then u = optimum − 1, the
  class mod M covering one more residue), with translation symmetry
  (r_{d_0} = 0) and unit-scaling symmetry (r_p ∈ {0,1} for prime
  divisors p ≠ d_0, simultaneously valid by CRT) used to break
  symmetry. **Optimality is solver-trusted**: no dual/DRAT
  certificate is exported. Witnesses (upper bounds) are checked
  independently, and `verify_milp2.py` re-solves a subset of 8 MILP rows
  (833, 845, 891, 925, 1029, 1089, 1125, 1175; the full second-encoding
  sweep was too slow on the hardest rows) with
  a second, differently structured encoding (maximise covered,
  class mod M included as a variable, only translation symmetry); see `verify_milp2.log`.

## Verification

`check_issue797.py` (stdlib only, added 27 Dec 2026): reconstructs
issue #797's values (bound T(M) + 398 exceptions) and matches all
200 rows; negative control included. See `check_issue797.log`.

`verify7.py` (stdlib only): brute-force DFS recomputes u(M) for odd
M ≤ 75 and matches OEIS A399152; checks completeness of the range,
recomputes uncovered residues from every witness, checks all formula
rows against the formulas above (including Fang's formula as a
cross-check on the MILP-proved 3^a·q·r rows), u(M) > 0 throughout,
and rejects a perturbed value (negative control). See `verify.log`
and `solve.log`. MILP optimality for the 37 hard rows is the remaining trust
assumption (the M = 945 and M = 1155 conditions were removed by the
reviewer's confirmation, 27 Dec 2026); everything else is proved or
brute-force checked.

## Novelty check (27 Dec 2026, before computing)

EPAD board/submissions for #7 (own table to M = 801 VERIFIED 25 Dec;
no u(M) table beyond 801 located), OEIS A399152 (64 terms on the
page; Bendkule to M = 411; no b-file/Links terms beyond 801 found in
searches), Zenodo/DataCite December 2026 #7 deposits (min-modulus /
distortion results, no u(M) tables), aiXiv Bendkule/Fang as cited.
Dated negative search, not a proof of priority. **Superseded
27 Dec 2026:** the search missed teorth/erdosproblems issue #797
(24 Dec 2026), which listed every odd M ≤ 9007; novelty is
withdrawn (see correction above).

## Caveats

- Finite table only; the Erdős–Selfridge question remains open.
- 37 rows solver-trusted (HiGHS optimality, no certificate).
  M = 945 and M = 1155 were conditional on unrefereed formulas as
  submitted; both are now confirmed by the reviewer's own search.

## Reproduce

```
python3 solve7.py 803 1201   # needs scipy; checkpoints into u_values.csv
python3 verify7.py           # stdlib only
python3 check_issue797.py    # cross-check vs issue #797, stdlib only
python3 verify_milp2.py 833 845 891 925 1029 1089 1125 1175  # 2nd encoding
```

## Disclosure

Prepared with AI assistance (Muse Spark 1.3, Meta) at the direction
of David Balsa, who authorised the work and the submission but did
not personally check the mathematics. No peer review.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
