# 079 — Fraction pencil law: primitive division, exact prime overlap, and smaller uniform error

2026-12-25 Central. Continued checkpoint 078; HEAD 2c70304c2c2e87fe3c939b4ccae6fd201fb59371, charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log c40482b4d5295d29cd1999b1d494edb5d071e854, audit 078 blob 77c821447f3e7853753f7d8795a124de97ca799c. The previous attempt ended before committing; reran the exact experiments and rechecked the current remote state. Uploaded BSD manuscript SHA-256 remains 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; re-extracted text (e.g. manuscript's denominator-clearing and height comparison discussion). No identification of the candidate's pencil with the manuscript's registers without a proved bridge. Historical baseline unchanged.

## 1. Pinned sources and scope

Candidate revision https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16, audited source files:
- src/New/Model/Adelic/Pencil/FarPoint.lean bbc47563903938a1e8bfd794d4eaad6be8604851 and Law.lean 5e47df2ef758083173003743e866403ea0376677; Capacity.lean f867a7dc02e044ed7b976bf6d3987c235ea721b8 (078).
- src/Lib/Polynomial/ProjectiveLine/JetMatrix.lean eb5b51a1a7687137cfc0ea2551ab97ae81784364; Expansion.lean 8eafadd9b1280e536c5d777d602f200779bcbf67; src/Lib/PowerSeries/Majorant.lean db55fcf1b6db59504cd6a6f9255565b1ea2c5a97; src/Lib/NumberField/House/MeanLogNorm.lean e0eb6e9a96ac85fb30e06245da00265237525782.
- src/New/Foundations/Place/Pairing.lean a8c1e6e6702cdf6beac4515db7f42cd6152d02f8; src/New/Foundations/Filtration/FiltrationPairing.lean 2e5808483c4507cc50483df6fed788901572bc9e; src/New/Foundations/Sections/HarderNarasimhan.lean 462deb2e49b711c7c19a665c742f24a06b53c9d2.

Historical references (separate pre-Dec-19 baseline): MIT 18.785 Number Theory I, Fall 2021 Lecture 3, §§3.1–3.2, https://math.mit.edu/classes/18.785/2021fa/LectureNotes3.pdf (localization and unique factorization of fractional ideals); Fall 2016 Lecture 6 §6.4, https://math.mit.edu/classes/18.785/2016fa/LectureNotes6.pdf (principal ideal norm); Stacks Project tags 034W and 034X, https://stacks.math.columbia.edu/tag/034W and https://stacks.math.columbia.edu/tag/034X (Dedekind ideal factorization and DVR localization). Classical arithmetic below is proved directly; historical sources do not establish the abstract adelic model.

Standing assumptions: K number field, O its ring of integers, t∈O and positive integer Q with (t,Q)=O and house(t)≤Q/2; positive integer a dividing a power of Q. Mark nodes ∞,-1,...,-k with integer jump bounds R_v≥0, definable steps, normalized dimension W=1, ρ=Σ R_v, E=2ρ. The HN fibre w at t/Q has integer jumps in [-ρ,ρ] and mean(w)=Σ mean(y_v) by the source HN interface, assumed here, not proved from scratch. Use the conditional adelic/Rees/height hypotheses of 076–078. Set e_p(c)=ord_p(c) for nonzero c; ν(c)=log|N_{K/Q}c|/[K:Q]=Σ w_p e_p(c), w_p positive normalized prime weights. All sums here are finite in prime support. For a rational positive integer c, ν(c)=log c. No use of ν(0). No Lean kernel run.

## 2. Arithmetic of marked moduli: exact gcd rather than factorial

Write u_0=aQ (node infinity), u_i=t+iQ for 1≤i≤k. At each complex embedding, (i−1/2)Q≤|σ(u_i)|≤(i+1/2)Q, hence u_i nonzero, x=t/Q is unmarked, and
 log(i−1/2)≤ν(u_i)−log Q≤log(i+1/2).
The principal norm identity includes all complex embeddings with multiplicity, so the inequalities hold for their mean. The source uses the looser [−1,k] enclosure.

The ideal (u_i,Q)=O because u_i−iQ=t. As a divides Q^m, also (u_i,aQ)=O by Bézout or disjoint prime supports. For 1≤i<j≤k, the exact ideal identity is
 (u_i,u_j)=(u_i,(j−i)Q)=(u_i,j−i).
Indeed (u_i,Q)=O gives c u_i+dQ=1; multiply by j−i to see j−i∈(u_i,(j−i)Q), and the other containment is obvious. Consequently
 min(e_p(u_i),e_p(u_j))=min(e_p(u_i),e_p(j−i)).
This strengthens the source factorial_mem_span: (j−i) itself suffices, rather than k!. In particular every overlapping prime lies over a rational prime ≤k−1. No overlap with infinity. For k≤1 there are no overlapping primes at all.

Choose one near index of maximal e_p(u_v), with arbitrary tie-breaking. If i≥1 is not near, then either near=0 and e_p(u_i)=0, or near=j finite and e_p(u_i)≤e_p(|j−i|). Define D_i=lcm(1,...,max(i−1,k−i)), empty lcm 1, and D_0=1. Then for every omitted node i, e_p(u_i)≤e_p(D_i). Even if near changes with p, positive weights and nonzero rational D_i give
 Σ_p w_p Σ_{i≠near(p)} R_i e_p(u_i) ≤ Σ_{i=1}^k R_i log D_i.
This is uniform in the number field, coprime t,Q and a, depending only on k,R. In particular D_i divides k!, and the inequality is sharper than the source's blanket factorial estimate. An even more data-specific bound replaces D_i by the gcd-valuation with the actual nearest index, but the displayed bound needs no choice outside each prime.

## 3. Local Taylor and primitive integral division

Law.homogeneousEvalMatrix_mem_reesHom: at an integral finite node b, write u=t−bQ and homogeneous Taylor expansion f=Σ_j j_b(f) (X−bY)^j Y^(d−j). At infinity swap the coordinate roles, u=Q. The section constraints say j_b(f) lies in y_(R−j), or in (y−R)_(-j). If e=e_p(u) then its e-scaled step at −ej contains the image, also for e=0 where the zero flag is whole at step 0. Pairing.mem_reesHom_of_map_le upgrades this generic image condition to Rees-hom from α(y−R) to ((α+e)(y−R)).shift(ej). Explanation: at depth n the reduced image lies in the e-scaled step, and integral row maps preserve the α-Rees step. Intersecting these steps and the cone-sum inclusion gives the required shifted target. Multiplication by u^j preserves the reduced flag and translates the adic coordinate by −ej (the ball-annihilation premise from 076), canceling the shift. The remaining local-unit power is integral, so summing the finitely many Taylor terms preserves the same target. This argument uses the all-depth Rees-hom definition, not an assumption that every reduced image is the reduction of the image.

Law.coeff_mem_reesHom: let ℓ=QX−tY, primitive by coprimality, degree n multiplier i:f↦ℓ^n f from degree d to d+n. Pick A,B∈O with At+BQ=1. Put L=QX−tY, M=AX+BY. The change of variables has determinant 1 and integral inverse X=BL+tM, Y=−AL+QM. In (L,M) coordinates, multiplication by L^n shifts x-exponents by n, so projecting to coefficients with exponent≥n, lowering n, and substituting back gives an integral left inverse g of i (g i=1). This is an alternative direct proof of JetMatrix.exists_mul_mulMatrix_pow_eq_one_of_isCoprime over any commutative ring with the stated Bézout identity; no division by nonunits. In generic fibre the image of ℓ^n equals that of (X−(t/Q)Y)^n because Q≠0. Under the actual integral substitution (X,Y)=(t+Z,Q), ℓ becomes QZ, hence coefficient n of ℓ^n f is exactly Q^n f(t,Q). No missing factorial (jets are coefficients, not derivatives).

To descend from the domain to the image, use Pairing.mem_reesHom_map_of_mul_eq_one: for a reduced vector v of iS, lax reduction gives gv in red(S), and integral g preserves the source Rees flag. The row r acts as rig on v because (r−rig)i=0; laxness sends that difference to zero. Thus an all-depth Rees-hom bound for ri gives one for r on iS, even if red fails to commute with images generally. Finally the factor Q^n shifts the target by −n e_p(Q) via the scalar annihilation property. This is why primitivity is needed: absent an integral g, mere generic divisibility does not give the all-depth lattice condition. For example over Z_p multiplication by p is injective over Q_p but has no integral left inverse and its reduction mod p is zero.

## 4. Improved monomial disc bound and sub-pair error

For ρ=0 all flags and fibre are zero by the assumed support theorem, and the law is trivial; hence work with E=2ρ≥2. Set L=max(3/2,k+1) and w_i=i log L for monomials X^i Y^(E−1−i), i=0,...,E−1. At finite node −j radius one use coordinates (−j+Z,1); coefficient absolute-value majorant at r=1 is (j+1)^i≤L^i. At infinity take (1,Z), so it is 1. At centre t/Q take (t+Z,Q) with radius Q, yielding majorant ≤(house(t)+Q)^i Q^(E−1−i)≤L^i Q^(E−1). The local parameter has order one (X−tY/Q becomes Z) and local unit constant Q≠0. These follow from the submultiplicative majorant in the source, not from a bound on each embedding that was improperly swapped with a sum of houses. Thus log sizes fit the exact capacity hypotheses with centre log capacity γ=2 log Q (one radius log Q and one finite-prime term Σ w_p e_p(Q)=log Q). Include all primes dividing Q; additional primes do not change γ. Since (ρ−1/2)γ=(E−1)log Q the centre constraint is exactly met. At the marked points log radius is zero. The source chose the single much larger common weight σ=(E−1)(k+1); per-monomial weights are permitted in Capacity.

From 078 improved conditional capacity, the sub-pair inequality in Law retains all its height, pairing and log Q terms but the error 40ρ²(k+1)² is replaceable by
 C_cap=E(E−1)/2 log L + E log E + C_nodes,
 C_nodes=Σ_v Σ_{j=0}^{2R_v−1} H(dim (y_v)_(R_v−j))≤E log 2.
Here H is binary entropy with endpoints zero, and E positive. This follows by summing w_i, not by changing box radii, node conditions or integral row hypotheses. The monomial basis is the coefficient identity.

## 5. Nearest-node lattice and quantitative overlap loss

Let w⁺=w.shift(ρ), y_v⁻=y_v.shift(−R_v), set β_p(z)=localPair_p(w⁺,z), z_v=e_p(u_v) y_v⁻. The source exists_mem_reesHom_and_pair_le takes ζ_p=z_near. If near is infinity, the source θ=e_p(a)y_0⁻ and the local parameter Q adds e_p(Q), giving ζ_p exactly. If near is finite, e_p(a)=0 because (aQ,u_near)=O and e(aQ)≤e(u_near); when e(u_near)=0, all vanish as well. Then θ=0 and the Taylor argument at −near gives the correct ζ_p. Thus every section evaluation with the source lattice maps to ζ_p; no need to assume simultaneous membership in all different Rees flags or to sum their lattice conditions.

The pairing has |β_p(z)|≤||w⁺|| ||z||, and support yields ||w⁺||≤2ρ, ||y_v⁻||≤2R_v. Therefore
 β_p(ζ_p)−Σ_v β_p(z_v)≤4ρ Σ_{v≠near} R_v e_p(u_v)
even without assuming the sign of any summand. Summing over the union of supports of a,Q,u_v gives the original target sum plus an overlap error
 C_overlap=4ρ Σ_{i=1}^k R_i log D_i.
This uses §2, replaces the source's 4ρ²(k+1)² bound, and vanishes for k≤2 (D_i=1 for k=1,2). For k≥3 a common prime can occur, e.g. Q=5,t=1,k=3 gives u_1=6,u_3=16 sharing 2; prime overlap cannot be discarded. The support of a and Q does not create additional overlap with finite nodes. The bound need not be tight.

## 6. Exact shift cancellation and sharper one-sided error

Let μ_v=mean(y_v), μ=mean(w)=Σ μ_v (source HN mean theorem conditional), |μ_v|≤R_v. Set g_v=R_v μ+ρ(R_v−μ_v). Then Σ_v g_v=ρ². By FiltrationPairing.shift_left and shift_right, pairing weight ν(c), and mean shift for dimension 1:
 b_{u_v}(w⁺,y_v⁻)=b_{u_v}(w,y_v)−ν(u_v)g_v.
For source lattice along infinity, sum shifts similarly give
 Σ_v b_a(y_v.shift(R_v),y_0⁻)=Σ_v b_a(y_v,y_0)−log(a)g_0.
Thus the translated targets minus translated sources plus ρ²log Q differ from unshifted targets minus sources by exactly
 Σ_{i=1}^k (log Q−ν(u_i)) g_i.
The infinity term cancels since ν(aQ)=log a+log Q, and Σg_v=ρ² cancels the principal term. This recovers Law.sum_pair_shift_le without uniformity issues or division by ρ.

New sharper g-envelope: write g_i=ρR_i+R_i Σ_{v≠i} μ_v−(ρ−R_i)μ_i. Since the two deviations have absolute sum at most 2R_i(ρ−R_i),
 2R_i²−ρR_i≤g_i≤3ρR_i−2R_i².
In particular g_i need not be nonnegative: take R_i=1, other total R=3, μ_i=1, other means −3, yielding g_i=−2. Do not simply drop negative log differences. By the embedding bound of §2, δ_i=log Q−ν(u_i) lies in [−log(i+1/2),−log(i−1/2)]. For i≥2, δ_i<0, so δ_i g_i≤log(i+1/2) max(0,ρR_i−2R_i²). For i=1, δ_1 may have either sign; using the g-envelope, its maximum is at most log 2 (3ρR_1−2R_1²), as the potentially positive contribution from two negatives is ≤log(3/2) max(0,ρR_1−2R_1²). Thus define
 C_shift=log 2 (3ρR_1−2R_1²)+Σ_{i=2}^k log(i+1/2) max(0,ρR_i−2R_i²)
when k≥1, and C_shift=0 when k=0. The mean inequality ensures all quantities nonnegative where used; no hidden independence assumption. This refines the source's 3ρ²(k+1) bound. The g-envelope itself is attained for independently extremized μ_v in the abstract numerical box, not asserted attainable for actual sections.

## 7. Conditional combined law

Add §4 sub-pair bound and §5 local targets; use §6 exact translations and move log Q ||w||² to the left. Under the complete hypotheses of the source Law.height_fibre_harderNarasimhanFiltration_le one obtains
 height(w)+log Q ||w||² ≤ Σ_v [height(y_v)−b_a(y_v,y_0)] + Σ_v b_{u_v}(w,y_v) + C_cap+C_overlap+C_shift.
The explicit error replaces 47ρ²(k+1)²; it is independent of K,t,Q,a for fixed k,R (using E=2ρ), including ramified primes. It is at most
 ρ(2ρ−1) log(max(3/2,k+1)) + 2ρ log(4ρ)
 +4ρ Σ_i R_i log D_i + C_shift.
For example k=1,R_0=R_1=1: E=4, L=2, D_1=1, C_cap≤6 log2+4 log8, C_shift≤4 log2, total ≤22 log2 (about 15.25), compared with 47·4·4=752. This is a conditional upper bound, not a measured height and not a proof of the whole candidate. The source's old coarser error can always be retained by taking the minimum of both separately proved bounds. Main improvement: arithmetic overlaps are logarithmic in the relevant least common multiples, no all-prime unbounded residual. No claim of convergence or BSD consequence merely from improving this constant.

## 8. Exact finite tests

Reproducible ordinary arithmetic only: integer and Gaussian integer gcd, exact coefficient transforms and jets, mean shift envelopes, rational monomial majorants. No cryptographic targets. Gaussian integer checks compare norms of gcds (corroboration only; equal norms alone do not prove ideal equality), while §2 proves the ideal statement generally.

```python
from itertools import product, combinations
from math import gcd, lcm, comb
from fractions import Fraction as F
def vp(n,p):
    assert n
    n=abs(n); k=0
    while n%p==0:n//=p;k+=1
    return k
def factors(n):
    n=abs(n);p=2; out=[]
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.append(n)
    return out
ct=om=0
for Q in range(1,31):
  for t in range(-(Q//2),Q//2+1):
    if gcd(t,Q)!=1:continue
    for k in range(0,9):
      u=[Q**3]+[t+j*Q for j in range(1,k+1)]
      for i,j in combinations(range(len(u)),2):
        assert gcd(u[i],u[j])==(1 if i==0 else gcd(u[i],j-i))
        ct+=1
      for p in set(p for n in u for p in factors(n)):
        e=[vp(n,p) for n in u]
        near=max(range(len(e)),key=e.__getitem__)
        for i in range(len(e)):
          if i==near:continue
          D=1 if i==0 else lcm(*range(1,max(i-1,k-i)+1))
          assert e[i]<=vp(D,p)
          om+=1
print("rational ideal gcd cases",ct,"omitted valuation cases",om)
def N(a):return a[0]**2+a[1]**2
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def gg(a,b):
    while N(b):
        x=mul(a,(b[0],-b[1]))
        q=tuple(round(F(j,N(b))) for j in x)
        r=sub(a,mul(q,b))
        assert N(r)<N(b)
        a,b=b,r
    return a
ct=0
for Q in range(1,14):
  for x,y in product(range(-6,7),repeat=2):
    t=(x,y)
    if 4*N(t)>Q*Q or N(gg(t,(Q,0)))!=1:continue
    for i,j in combinations(range(1,7),2):
        u=(x+i*Q,y);v=(x+j*Q,y)
        assert N(gg(u,v))==N(gg(u,(j-i,0)))
        assert N(gg((Q**3,0),u))==1
        ct+=1
print("Gaussian gcd ideal cases",ct)
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def ppow(a,n):
    c=[1]
    for _ in range(n):c=pmul(c,a)
    return c
def subst(f,L,M):
    d=len(f)-1;g=[0]*(d+1)
    for i,v in enumerate(f):
        for j,w in enumerate(pmul(ppow(L,i),ppow(M,d-i))):g[j]+=v*w
    return g
ct=0
for Q in range(1,12):
  for t in range(-(Q//2),Q//2+1):
    if gcd(t,Q)!=1:continue
    A=next(a for a in range(Q) if (1-a*t)%Q==0)
    B=(1-A*t)//Q
    for d,n in product(range(5),range(5)):
      for j in range(d+1):
        f=[int(i==j) for i in range(d+1)]
        p=pmul(ppow([-t,Q],n),f)
        frame=subst(p,[t,B],[Q,-A])
        assert all(v==0 for v in frame[:n])
        assert subst(frame[n:],[-t,Q],[B,A])==f
        jet=sum(p[i]*comb(i,n)*t**(i-n)*Q**(d+n-i) for i in range(n,d+n+1))
        assert jet==Q**n * t**j * Q**(d-j)
        ct+=1
print("primitive division and jet cases",ct)
ct=0
for R in product(range(4),repeat=3):
  rho=sum(R)
  for m in product(*(range(-r,r+1) for r in R)):
    g=[r*sum(m)+rho*(r-mi) for r,mi in zip(R,m)]
    assert sum(g)==rho*rho
    for r,z in zip(R,g):
        assert 2*r*r-rho*r<=z<=3*rho*r-2*r*r
        ct+=1
print("shift envelope cases",ct)
ct=0
for k in range(6):
  L=max(F(3,2),F(k+1))
  for E in range(1,10):
    for i in range(E):
      for j in range(1,k+1):
        assert (j+1)**i<=L**i
      for Q in range(1,16):
        for t in range(-(Q//2),Q//2+1):
            assert (abs(t)+Q)**i*Q**(E-1-i)<=L**i*Q**(E-1)
            ct+=1
print("monomial majorant cases",ct)
```

Observed stdout: rational ideal gcd cases 33480; omitted valuation cases 82572; Gaussian gcd ideal cases 6735; primitive division and jet cases 3225; shift envelope cases 12288; monomial majorant cases 34290. All passed. Tests are not exhaustive over fields or arbitrary abstract lattices.

## 9. Status and next task

Conditional PASS of the FarPoint/Law arithmetic and Rees interface through the listed hypotheses; exact ideal identity, primitive integral division, improved node-dependent errors and uniform combined law are the bounded new contributions. HN mean/support/section and centered-point realization remain conditional upstream interfaces; Lean unavailable and no kernel verification. Next: centered-point realization (ModP.CenteredPoint.Main, SelfSimilar, HN-fibre orthogonality and centered closure), then absorption/digit/spectral interface. Non-tree seed, ERH and BSD remain independently unestablished, no decisive global gap established. No changes to historical baseline or manuscript.
