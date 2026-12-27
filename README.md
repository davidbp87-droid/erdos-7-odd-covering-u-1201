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

## Result (27 Dec 2026)

`u_values.csv` gives u(M) for all 200 odd M with 803 ≤ M ≤ 1201
(n = 401,…,600 in A399152), with a witnessing choice of residues for
each M in `witnesses.jsonl`. This extends the OEIS page values
(n ≤ 64, M ≤ 129), Bendkule's December 2026 table (aiXiv:2612.03873,
n = 65,…,205, M ≤ 411) and the author's previous table M = 413,…,801
(github.com/davidbp87-droid/erdos-7-odd-covering-u-table, reviewed
VERIFIED at Erdős Problem a Day, submission sbyabr, 25 Dec 2026).
Spot values: u(819) = 282, u(855) = 266, u(945) = 191 (conditional,
see below), u(1035) = 330, u(1071) = 386, u(1155) = 300,
u(1197) = 438. The smallest ratio u(M)/M in the range is
191/945 ≈ 0.2021 at M = 945 (the conditional row); the smallest
unconditional ratio is 346/1125 ≈ 0.3076 at M = 1125. In
particular there is no odd covering system all of whose moduli divide
some M ≤ 1201 (modulo the two disclosed trust assumptions below).

## Method, by factorisation type

Counts: 78 values M = pq, 60 prime powers, 23 values M = pqr,
37 values by MILP, 1 value M = 1155 = 3·5·7·11 by Bendkule's formula,
1 value M = 945 = 3³·5·7 conditional on Fang's formula.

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
  within 240 s in a pilot. Exactness of this row rests on that
  formula's lower bound.
- **M = 945 = 3³·5·7:** Fang's formula (aiXiv:2611.03542, Nov 2026,
  not peer reviewed) gives u = 191; an annealing witness attains it
  and our MILP incumbent also reached 191 but did not prove
  optimality in 900 s. Exactness of this row is conditional on
  Fang's lower bound. (The other 3^a·q·r rows in range —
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

`verify7.py` (stdlib only): brute-force DFS recomputes u(M) for odd
M ≤ 75 and matches OEIS A399152; checks completeness of the range,
recomputes uncovered residues from every witness, checks all formula
rows against the formulas above (including Fang's formula as a
cross-check on the MILP-proved 3^a·q·r rows), u(M) > 0 throughout,
and rejects a perturbed value (negative control). See `verify.log`
and `solve.log`. MILP optimality for the 37 hard rows, Bendkule's
lower bound for M = 1155 and Fang's lower bound for M = 945 are the
trust assumptions; everything else is proved or brute-force checked.

## Novelty check (27 Dec 2026, before computing)

EPAD board/submissions for #7 (own table to M = 801 VERIFIED 25 Dec;
no u(M) table beyond 801 located), OEIS A399152 (64 terms on the
page; Bendkule to M = 411; no b-file/Links terms beyond 801 found in
searches), Zenodo/DataCite December 2026 #7 deposits (min-modulus /
distortion results, no u(M) tables), aiXiv Bendkule/Fang as cited.
Dated negative search, not a proof of priority.

## Caveats

- Finite table only; the Erdős–Selfridge question remains open.
- 37 rows solver-trusted (HiGHS optimality, no certificate);
  M = 1155 conditional on Bendkule's unrefereed formula;
  M = 945 conditional on Fang's unrefereed formula.

## Reproduce

```
python3 solve7.py 803 1201   # needs scipy; checkpoints into u_values.csv
python3 verify7.py           # stdlib only
python3 verify_milp2.py 833 845 891 925 1029 1089 1125 1175  # 2nd encoding
```

## Disclosure

Prepared with AI assistance (Muse Spark 1.3, Meta) at the direction
of David Balsa, who authorised the work and the submission but did
not personally check the mathematics. No peer review.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
