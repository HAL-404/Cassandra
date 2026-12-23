# 062 — Trivial-valuation scaling, functional closure and a sharp cut-product obstruction
2026-12-23 | Continuation of 061 | Addison James / Cassandra BSD reproducibility

Read research charter, current log checkpoint 061, audits 038–040 and 061 before selecting the remaining tensor-functional interface. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is a paper-level dependency audit; no Lean/lake installed or kernel certification. Pre-2026-12-19 baseline unchanged.

## 1. Source and hypotheses

Pinned newer candidate revision [6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- New/Seed/Tensor/Hull.lean (under src/): blob 584e93ebf4dec2a1d668e6388f4c5123d1e3439e, lines 107–120 quantified strict threshold, 278–302 scaleLogBound and ImagesInHull.scale.
- New/Seed/Tensor/AsymptoticRestriction.lean: 3011972b598a97b05960c1d308049d67a91c8da6, 93–94 finite witness, 263–277 scale.
- New/Seed/Tensor/Functional.lean: 2e08247811e179e559ff15815c1ae2f38b7cc198, 55–90 monotonicity/closure, 113–117 definition, 184–187 scalar bound, 288–299 sum inequality, 314–334 positive powers, 339–357 cut-product warning.
- Lib/AsymptoticSpectrum/Tensor/Mass.lean: 21cff2b37c7b94d5fd3d1ea7a60c296a3e956d2c, 24–35 mass/product, 58–70 finite sum. The seminorm is the house (maximum of the moduli of the complex embeddings) for algebraic integers, not the trivial absolute value that is used in the hull threshold. Finite sums and maxima of the embedding bounds yield triangle and product submultiplicativity. Nonzero algebraic integers have house ≥1 by the integer norm; no claim that house is multiplicative. Thus mass obeys the assumptions used in 039 and 040 with exactly these distinct roles. Their common-factor and finite-price arguments do not require house to be a nonarchimedean absolute value.

Historical comparator (separate): A. Wigderson and J. Zuiddam, *Asymptotic Spectra: Theory, Applications and Extensions*, 2025, Example 2.20 (p.27), §§3.1–3.6 [author-hosted PDF](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf#page=27). Verified that this develops Strassen's preorder closure and compactness for semirings. The present price-hull uses weighted samples and finite alternatives, not that semiring theorem verbatim. No historical baseline edit.

## 2. Exact finite threshold equivalence, including empty witnesses

Let R be a domain with the trivial absolute value (nonzero elements have value 1). For fixed merged image S and fixed witness images R_j with prices y_j, target price x, loss e and exponent δ, fix a form φ of mass ≤exp(c), c≥0. Set A=x+e+δc. The condition in Hull:107–120 for every real s is equivalent to:
    (∀ j with y_j≤A, φ(R_j)=0) ⇒ φ(S)=0.
Forward: use s=−A. Cheap witness values are zero, strictly below every positive exponential; expensive witness values are ≤1<exp(y_j−A). The conclusion is |φ(S)|<1, hence zero. Reverse: if φ(S)=0 any threshold works. If φ(S)≠0 and the witness tests hold, then for s≤−A each cheap witness is forced to vanish (its threshold ≤1); contradiction. Hence s>−A and |φ(S)|=1<exp(A+s). Empty witness families and equality at the cutoff are included. Crucially this equivalence fixes φ and c only AFTER choosing witness images, so no witness is chosen depending on the form.

For t≥0 multiply every price by t (same images and form mass). Choose E≥max(e,t e). Every old cheap term y_j≤x+e+δc satisfies t y_j≤t x+E+tδc. Vanishing on all new cheap terms thus implies old vanishing and target vanishing. Number of witnesses remains ≤exp(e)≤exp(E). This proves ImagesInHull.scale, including t=0 and negative e with empty witnesses. It works even for negative δ; c≥0 is needed only when later enlarging an exponent. No numerical approximation.

For t<0 the implication fails: a scalar unit priced 0 lies below the same unit priced −1 with δ=e=0; rescale by −1 and the sole alternative costs 1, above cutoff 0. The singleton identity image and form 1 violate its vanishing implication. Even arbitrarily many alternative images are expensive, so H(0,0) fails. Nontrivial valuations also invalidate the proof: on Q with 2-adic absolute value, a scalar 2 priced log(1/2) is in H(0,0) of the scalar 1 priced 0 (linear scaling multiplies value by 1/2; use zero coefficient seminorm if desired). At t=2 the target price is log(1/4). For the identity image, φ=1, s=log(sqrt(2)), every unit image satisfies its threshold, but 1/2 is not <sqrt(2)/4. Thus the scaled finite assertion really fails, independently of witness choice.

## 3. Uniform asymptotic scaling and inverse

Write R_δ(B,C) for the source set relation: a fixed finite C0⊆C satisfies H(δ+η,η k+D; p,k C0) for all k≥0 and p∈k B, with D depending only on η>0. For every requested ε>0 and t≥0 take η=ε/max(1,t)>0. Then η≤ε and tη≤ε. Put D'=max(D,tD); for every k,
    ε k+D' ≥ max(η k+D,t(η k+D)).
Apply the just-proved finite result and exponent monotonicity (δ'≥tδ, c≥0). Since scale commutes with addition, the witness subset is t C0, fixed before ε,k, and each alternative is a product of exactly k scaled elements. Therefore R_{δ'}(t B,t C) holds; this generalizes source's singleton statement to arbitrary B with unchanged assumptions. Set-product notation t B here means scaling prices only, NOT tensor power. If t>0 scaling by 1/t recovers the original relation for δ'=tδ, so equivalence holds at matched exponents. At t=0 only forward implication holds: prices 0 and 1 of unit give a failed relation (for rate ε<1 and large k) that succeeds after zero scaling.

**Functional scaling.** For a functional F≥0, multiplicative under tensor products and F(unit)=1, and α>0, set G=F^α pointwise. If G(b)≤exp(y) for every pair in B, then F(b)≤exp(y/α) by strict monotonicity of the positive real power function on [0,∞), including F(b)=0. Apply price scaling t=1/α to R_0(p,B); the implication defining F proves F(a)≤exp(x/α). Hence G(a)≤exp(x). Normalization and multiplicativity follow from nonnegative powers, even with zero values. GHZ wire values are ≥1 by 039, so logs are defined and d_G=α d_F. Comap commutes with scaling by evaluation. Thus the magnification primitive is verified, not its later limit geometry. The requirement α>0 is essential to this argument; for α=0 the constant-one map is not a functional, since the zero-weight scalar has only zero images, hence has empty witnesses at any price for positive powers (or use scalar bound). In nontrivial valuations a unit γ with |γ|≠1 necessarily has F(γ)=|γ|: scalar upper bounds for γ and its inverse multiply to 1, and F(γ)F(γ^-1)=1. Positive powers α≠1 violate that forced value.

## 4. Limits, zero cases, and admissibility reconciliation

A common shift s of all prices of p and C preserves R_0 directly: in the kth hull increase the target and every alternative cost by ks, and replace the real test threshold by its old value minus ks (equivalently translate the old threshold by ks). Images, witness cardinality and mass are unchanged. Thus no positivity assumption on prices. Consequently any nonnegative function satisfying monotonicity just for strict finite alternative bounds satisfies full monotonicity: restrict to the fixed finite witness subset, raise all prices by h>0, apply strict implication, and send h↓0. For a net of functionals converging pointwise to real F, F is nonnegative and multiplicative, with unit value one by continuity of finite products. For any p≼C, fix C0 finite; if each F(b)≤exp y then all approximants eventually obey F_i(b)≤exp(y+h) simultaneously (positive margin at every b, finite intersection of eventual sets). Shift prices by h and invoke monotonicity. Pointwise convergence yields F(a)≤exp(x+h), then send h↓0. This proves source closedness, for nets rather than only sequences, including zero values. An infinite alternative family without finite witnesses would not justify simultaneous eventual bounds.

New corollary: for α→0+ the scaled maps converge pointwise to I_F(a)=1 if F(a)>0 and 0 otherwise. By the preceding closure it is itself a functional; wire distances all vanish. Do not confuse it with the inadmissible map setting 0^0=1. No need for uniform convergence. Audit 039's exact transfer inequality also shows that if two placements are at zero wire distance on every participating leg, their functional values coincide, including zero; the inequality in both directions gives the result without taking logs. Thus passing to the metric quotient is justified on a fixed tensor and is compatible with the source's Lipschitz extension primitive; a uniform construction of an ambient geodesic limit remains a separate issue.

## 5. Sharper obstruction to multiplying cut ranks

The source's comment (Functional:348–354) rules out treating the product of two square cut ranks as a functional. Here the ranks can be computed exactly, giving a smaller witness. Take m≥2, basis e_0,...,e_{m−1} at four vertices A,B,C,D, and over any field let
    X = Σ_i e_i⊗e_i⊗e_0⊗e_0,
    Y = Σ_i e_0⊗e_i⊗e_i⊗e_0.
For cut AB|CD, X has the nonzero column (C,D)=(0,0) with rows (i,i); Y has m independent columns with rows (0,i). In X+Y the columns (i,0), i>0, are e_(0,i), while column (0,0) contains the coefficient 1 at row (1,1) (not touched by Y). Thus the sum has rank m exactly, even in characteristic 2 where the (0,0) entry cancels. For cut AD|BC, the transposed flattening has the identical structure with X and Y interchanged: rows (A,D)=(i,0), i>0, are e_(i,0) on BC, while row (0,0) includes coefficient 1 at BC=(1,1). Again rank m. The individual ranks are (1,m) and (m,1). The product P therefore has P(X)=P(Y)=m and P(X+Y)=m². For binary GHZ on all four vertices, P=2·2=4, hence ghzRate=2 if P were a functional. The already reconstructed source sum bound (040, Functional:288–299) on two terms would imply P(X+Y)≤m·4. Contradiction for m≥5 (m=5 gives 25>20), improving the conservative m≥6 example. This proves the obstruction to the proposed product without presuming either cut rank separately satisfies the candidate's full functional axioms. It is not a counterexample to the non-tree seed or BSD.

## 6. Reproducible finite checks

Python 3 standard library, exact rational and modular arithmetic, no cryptographic targets. The finite checks below supplement the general proofs (not a general proof by enumeration).

```python
from fractions import Fraction as Q
from itertools import product
scales=thresholds=0
for t,d,e,x,c,y in product([Q(0),Q(1,3),Q(1),Q(3)],range(-2,3),range(-2,3),range(-2,3),range(4),range(-4,5)):
    E=max(e,t*e)
    if y<=x+e+d*c:
        assert t*y<=t*x+E+t*d*c
        thresholds+=1
    scales+=1
rates=0
for t,eps,D,k in product([Q(0),Q(1,3),Q(1),Q(3)], [Q(1,7),Q(2,3),Q(3)], range(-3,4),range(25)):
    eta=eps/max(1,t)
    E=eps*k+max(D,t*D)
    assert E>=max(eta*k+D,t*(eta*k+D))
    assert t*eta<=eps
    rates+=1
def rank(A,p):
    A=[list(row) for row in A]; r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if i is None: continue
        A[i],A[r]=A[r],A[i]
        inv=pow(A[r][j]%p,-1,p)
        A[r]=[x*inv%p for x in A[r]]
        for i in range(r+1,len(A)):
            a=A[i][j]
            if a: A[i]=[(x-a*y)%p for x,y in zip(A[i],A[r])]
        r+=1
    return r
ranks=0
for m,p in product(range(2,9),[2,3,5,7,11]):
    I=list(product(range(m),repeat=2))
    for cut in [(0,1),(0,3)]:
        opp=tuple(i for i in range(4) if i not in cut)
        matrices=[[[] for _ in I] for _ in range(3)]
        for i,u in enumerate(I):
            for v in I:
                a,b,c,d=[dict(zip(cut+opp,u+v))[i] for i in range(4)]
                X=int(a==b and c==d==0); Y=int(b==c and a==d==0)
                for M,val in zip(matrices,[X,Y,X+Y]): M[i].append(val)
        expected=(1,m,m) if cut==(0,1) else (m,1,m)
        assert tuple(rank(M,p) for M in matrices)==expected
        ranks+=3
print(scales,thresholds,rates,ranks)
```
Observed: `18000 9832 2100 210` — all checks passed, zero arithmetic error; 9,832 active cheap-term implications among 18,000 cases, 2,100 uniform rate checks and 210 exact flattening-rank calculations.

## 7. Next obligation and status

The earlier finite-price and transfer audits 038–040 now connect to the scale/pointwise closure interface, with trivial valuation versus house explicitly separated. No source constants were changed. Next, reconcile source Geodesic/ValuedPoints adelic log bounds and exponent removal with the finite-set positive-exponent limit, then check magnification/spreading and rank/analytic dependency chain. This run did not independently certify every upstream seed circuit or implementation; no unconditional non-tree seed, ERH, or BSD is asserted. No decisive global gap established. No professor decision needed.
