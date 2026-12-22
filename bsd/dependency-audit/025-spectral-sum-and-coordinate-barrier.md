# 025 — Spectral sum and coordinate barrier
Date: 2026-12-21; continuation of audit 024. Pure-mathematics only.

## Sources and scope
Read current charter, latest log, and audit 024 before proceeding. [AR], *Arithmetic tensor geometry*, dated 2026-12-11, source pinned at [25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Relevant lines: 232–248, 294–299 and 609–641 (ordinary spectrum and restriction); 2030–2063 (modular approximation theorem); 2495–2523 (coordinate-barrier corollary); 2638–2702 (accelerator statement); 5069–5100 (final assembly); 5102–5220 (controller comparison); 5326–5345 (second comparison); 5371 onward (remaining task/identity construction and contradiction). Freshly checked uploaded BSD manuscript SHA-256: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Candidate claims kept separate from pre-Dec-19 historical baseline.

Historical dependency checked: V. Strassen, *The asymptotic spectrum of tensors*, J. reine angew. Math. 384 (1988), 102–152, publisher [volume record](https://www.degruyterbrill.com/journal/key/crll/1988/384/html); and J. Zuiddam, *Algebraic complexity, asymptotic spectra and entanglement polytopes*, doctoral thesis, [§1.2 p. 7 and discussion of Strassen](https://staff.fnwi.uva.nl/j.zuiddam/diss/diss_v2.pdf#page=15). The latter independently states restriction monotonicity, multiplicativity, direct-sum additivity and diagonal normalization. This confirms the ordinary axioms used below; it does not establish [AR]'s placement-specific compatibility, modular comparison, or existence of flats. No historical baseline edits.

## 1. Finite spectral sum lemma
Let S be a finite point placement with positive common scale Δ=Δ(S). Assume ordinary H=Δ log_2 φ, where φ is nonnegative, restriction-monotone, additive on direct sums and φ(0)=0. At each point group all its leg spaces, so a tensor is an element of a product of local vector spaces. For tensors A_i of the same format and arbitrary field scalars c_i,
    φ(sum_i c_i A_i) <= sum_{i:c_i != 0} φ(A_i).
Proof: for each point use the linear block-fold map from its direct sum of copies to the original space, inserting c_i at just one point in block i. The direct sum has only matching-block tensors, so the image is precisely the sum. Monotonicity and additivity give the inequality. Invertible arbitrary nonzero scalar multiplication on one factor is a restriction both ways, hence leaves φ and H unchanged. A permutation of indices confined to one terminal, where all factors are grouped, is an invertible linear operation and likewise preserves H. A permutation *between* distinct terminals is not covered. If A_i=0 or c_i=0 that term may be omitted; if the sum vanishes the value is -infinity. For N>=1 terms with uniformly H(A_i)<=M, H(sum_i c_i A_i)<=M+Δ log_2 N. Taking the supremum over H preserves this uniform inequality; one cannot instead assume the supremum is a semiring homomorphism.

Consequently the last spectral aggregation across a fixed number of descents is valid if all discarded summands really have value <=2E-δE on the same grouped terminals, Δ fixed, and their total number is 2^(V^o(1)). Since E=2^(h+o(h)), V=2^h, Δ log_2 N=o(E). A uniform δ>0 independent of descriptors and pin assignments is indispensable.

## 2. Weighted comparison on fixed exterior indices
Abstract [AR] 5203–5220. Suppose for each admissible pair (d,w) the fixed-exterior-index comparison is C_i+G_i+L_i in one common tensor space with H(C_i)<=2E-d_*E for every ordinary H, dyadic denominators dividing 2^B0, G_i entrywise in 2^(1000E) Z and |L_i|<=2^(-1000E). Assume the maps identifying exterior tensors only permute legs within each terminal, preserve rail end orientation, and apply the identical permutation to all three errors. This gives entrywise error preservation and exact ordinary spectral invariance by §1. Suppose |j_i|<=100E, N<=2^(m+1+lambda), m=o(E) and Δ lambda<d_*E/4. For the sum weighted by 2^j_i define C,G,L by linearity. Then
    denominator(C) divides 2^(B0+100E);
    G belongs entrywise to 2^(900E) Z;
    |L| <= 2^(-900E+m+1+lambda);
    H(C) <= 2E-d_*E+Δ(m+1+lambda).
The denominator assertion uses nesting of dyadic denominator lattices, not multiplication of denominators on addition. The upper bound for N follows since binary strings of length at most m have count 2^(floor(m)+1)-1 and a free string of at most lambda bits contributes at most 2^lambda possibilities *for each d* if its length is fixed by d. Here lambda<E/100 and m=o(E), so the low bound is <=2^(-100E); the high divisibility is stronger than 2^(100E). With Δ(m+1)<=d_*E/4 eventually, the upper bound is <=2E-d_*E/2. These statements do not certify computation of the admissible pairs or the fixed-index premise.

## 3. Independent entropy estimate for coordinate barrier (conditional)
The modular shared-label theorem [AR 2030–2063] assumes a modular k-flat and supplies
    θ(w-P_k(Z)) <= α K_L+β K_G+Δ h(θ,α,β)
with α=log_2(1+3||L||_F/||Y||_F), β=B/(B+Q), θ=1-α-β. For a product I of E binary equalities at opposite unit coordinate terminals, w=2E, support size 2^E, total coefficient count 2^(2E), hence ||I||_F=2^(E/2). Taking the origin as common point makes the theorem's geometric excess χ=0, so K_L=K_G=0 under that theorem. If L is entrywise <=2^(-4E), its norm ratio <=2^(-7E/2), so α<= (3/ln 2)2^(-7E/2). Put Q=4E and γ=1-β=Q/(Q+B). Assume log_2(B+1)=o(E); then γ=2^(-o(E)) or bounded away from zero, and α/γ tends to zero exponentially. For large E, θ=γ-α>=γ/2>0. Expand normalized entropy:
    h(θ,α,β)/θ = log_2(1/θ) + α log_2(1/α)/θ + β log_2(1/β)/θ,
using 0 log 0=0. First term <=1+log_2(1+B/Q). For the second, a log_2(1/a) increases on (0,1/exp(1)), so the explicit bound for α yields O(E 2^(-7E/2)/γ)=o(1), including α=0. For the last, -β ln β <=1-β (from ln x<=x-1 with x=1/β, and continuity at zero), hence <=2/ln 2. Thus for fixed k,
    P_k(Z) >= 2E-Δ[1+log_2(1+B/(4E))+2/ln 2+o(1)].
The estimate handles B=0 as well as superlinear B with log B=o(E); replacing entropy with a crude constant before dividing by θ would not recover the logarithmic bound. This proves the stated corollary's numerical implication from the modular approximation theorem; it is not independent proof of that theorem.

## 4. Final contradiction as an implication, not a construction
Assume the two comparisons at 5204 and 5342 and an exact identity Z(u)=I+F(u) for one permitted u. Add Z(u)-Zhat(u) and Zhat(u)-F(u), reversing signs of the numerical errors in the second if necessary. The high error remains divisible by 2^(20E); low absolute magnitude <=2^(-100E)+2^(-19E)<=2^(-18E) for E>=1. Thus I-C meets the coordinate barrier with Q=4E and error <=2^(-4E). With B<=e h^O(1), E=Θ(e)=2^(h+o(h)), log_2(1+B/(4E))=O(log h), so §3 gives P_k(C)>=2E-O_k(log h). This contradicts P_k(C)<=2E-d_*E/2 for fixed positive d_* and sufficiently large h. The algebraic argument of contradiction is valid; it is conditional on the two comparisons and exact identity, plus the previously assumed modular theorem and uniform constants.

The compressor cutoff arithmetic in [AR] 5326–5345 also checks: N=ceil(log_2(256 C_S S/lambda)) yields lambda/512<X_*<=lambda/256. Since lambda<E/100, X_*+o(X_*)<9E eventually; with absolute path-weight bound 2^(X_*+o(X_*)), discard terms of exponent below -30E with absolute error <=2^(-21E). Exponents >=20E give multiples of 2^(20E) if unscaled terms are integral. This does not prove that absolute weight bound or the construction of the side sum.

## 5. Exact finite tests
Python standard library, synthetic scalar and 2x2 matrix examples, no security targets. This tests only finite algebra, not any spectral flat or BSD.

```python
from itertools import product
from fractions import Fraction as F
def rank2(A):
    a,b,c,d=A
    return 2 if a*d-b*c else int(any(A))
M=list(product((-1,0,1),repeat=4))
sums=0
for A,B in product(M,repeat=2):
    assert rank2(tuple(a+b for a,b in zip(A,B)))<=rank2(A)+rank2(B)
    sums+=1
perm=0
for A in M:
    for a,b in product((0,1),repeat=2):
        for j in range(-3,4):
            C=tuple(F(2)**j*A[2*(i^a)+(k^b)] for i,k in product((0,1),repeat=2))
            assert rank2(C)==rank2(A)
            perm+=1
# Scalar high/low arithmetic; B0=10E, exponent range +/-E,
# up to 2E binary summation bits (scaled-down illustrative constants).
windows=0
for E in range(1,13):
    for j in range(-E,E+1):
        for l in range(2*E+1):
            high=F(2)**(10*E+j)
            low=F(2)**(-10*E+j+l)
            assert (high/F(2)**(8*E)).denominator==1
            assert low<=F(2)**(-7*E)
            windows+=1
print("matrix sums",sums,"rank invariances",perm,"dyadic windows",windows)
```
Observed: matrix sums 6561; rank invariances 2268; dyadic windows 2924. All passed.

## 6. Remaining obligations
The ordinary spectral sum property and coordinate entropy estimate are now independently reconstructed at the axiomatic/conditional level. A decisive counterexample to the candidate has not been established. The final fixed-exterior-index realization, one admissible program giving the exact identity with canonical multiplicities, precision-independent work and absolute path bounds, and the modular shared-label theorem and its local geometric premises remain unverified. Next: isolate the *mathematical* self-application/finite signed contraction identity and review the modular-flat dimension induction's dependency graph for circularity; then trace Part IV field-extension descent and the BSD packet law (4.108), including general [36] comparisons. Historical baseline unchanged; no BSD proof asserted.
