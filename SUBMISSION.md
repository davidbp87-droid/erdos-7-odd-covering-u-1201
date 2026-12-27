Subject: Erdős Problem #7 — PARTIAL — exact u(M) for odd M=803..1201 (OEIS A399152 n=401..600)

Dear Erdős Problem a Day team,

I submit a finite partial result on Erdős Problem #7 (Erdős–Selfridge
odd covering systems; $25 prize for a verifiable resolution). The
problem remains open; this is not a complete solution and claims no
prize (all values are positive).

Result: exact u(M) for all 200 odd M with 803<=M<=1201, with witnessing
residue choices, extending OEIS A399152 (n<=64), Bendkule's Dec 2026
table (n<=205) and my previous table M=413..801 (VERIFIED, sbyabr).
Spot values u(819)=282, u(855)=266, u(945)=191,
u(1035)=330, u(1071)=386, u(1155)=300, u(1197)=438; smallest ratio
u/M is 191/945 (reviewer-confirmed 27 Dec 2026, see correction).

Package (code, data, logs, verification): https://github.com/davidbp87-droid/erdos-7-odd-covering-u-1201

Method: elementary formulas for prime powers and pq; proved formula
u(pqr)=phi(M)-p-q-r+2; exact MILP (HiGHS, symmetry-broken) for 37
values, optimality solver-trusted with no dual certificate; M=1155
by Bendkule's 3qrs formula (aiXiv:2612.03873, unrefereed, dual-MILP
verified there) with exhibited witness; M=945 by Fang's formula
(aiXiv:2611.03542, unrefereed) with exhibited witness and MILP
incumbent matching but optimality not proved in 900s — those two
rows were conditional as submitted and are now confirmed by the
reviewer's own search (verdict q711e3). The other 3^a*q*r
rows were MILP-proved here and agree with Fang's formula.
Independent stdlib verifier checks all witnesses/formulas and
reproduces OEIS by brute force to M<=75; a second MILP encoding
(maximise covered, translation symmetry only) agrees on 8 MILP rows.
Negative control included. Novelty checked 27 Dec 2026 (OEIS incl.
b-file/Links searches, Zenodo/DataCite, EPAD Dec-2026): no u(M)
table beyond M=801 located; dated negative search, not priority proof.
Superseded: issue #797 had listed M<=9007; novelty withdrawn.

Outcome class: PARTIAL (finite table).
Consent to publish this submission and the package: yes.

Disclosure: this work was prepared with AI assistance (Muse Spark 1.3,
Meta) at my direction. I authorised the work and this submission but
did not personally check the mathematics. It has not been peer
reviewed.

David Balsa <davidbp87@gmail.com>

---
Correction (27 Dec 2026): see README correction section. Novelty
withdrawn (teorth/erdosproblems issue #797, 24 Dec 2026, listed every
odd M <= 9007); values cross-checked against it with
check_issue797.py, 0 mismatches. Signed David Balsa
<davidbp87@gmail.com>, consent to publish yes, AI disclosure Muse
(Meta) Spark 1.3, David authorised and did not personally check the
mathematics, no peer review.
