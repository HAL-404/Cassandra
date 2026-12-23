# 064 — Fermionic crossing decomposition and sharpened squared-distance convexity
2026-12-23 | Continuation of 063 | Addison James / Cassandra independent BSD reproducibility

Read research charter, current log, audit 063 and earlier geometry checkpoint summaries. This is a new reconstruction of the algebraic crossing decomposition underlying uniform convexity, identified as an open dependency in audit 036. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No edits to historical baseline or candidate source; Lean/lake not available, no kernel certification.

## 1. Source map and historical literature

Newer candidate [pinned 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths below relative to src/:
- Lib/Combinatorics/Fermion.lean (143456a4ef7ace763e180b2aec6c41ed4fad9e2b), 41–94 CAR, 119–194 energy/telescoping, 205–260 low-energy count and entropy maximum.
- Lib/Combinatorics/FermionSplit.lean (656dbcecacbfb95d0c9297d51a4ce778d38d3422), 36–84 partial transpose and word operator, 91–113 identity, 118–166 two rank bounds, 176–end crossing decomposition.
- Lib/LinearAlgebra/Rank/Factorization.lean (fde30e1d95788c8db1ae9662b30a05382b4274a8), 52–55 PID rank decomposition.
- New/Model/Geodesic/Convexity.lean (975144d28d0cd39b2ce91cf4148810102e82e50b), 105–155 tensor/partial transpose/rank comparisons, 164–222 estimate, 232–263 uniform convexity, 268–313 log-convexity and Busemann inequality.
- New/Model/Geodesic/NormedPlane/Existence.lean (0b12002bd624891c21ec2f3bf85eb708868f003d) consumes the convexity, and Minimal.lean (8b77c2ec60eb939d1ed12acf5463509d79cc85b1) consumes the squared-distance result.

Historical comparator (separate): M. Zirnbauer, *Quantum Field Theory I*, winter 2023–24 [lecture notes, Ch. IV.1, p.50](https://www.thp.uni-koeln.de/zirn/011_Website_Martin_Zirnbauer/3_Teaching/LectureNotes/All-Lectures-QFT1_WS23-24.pdf#page=50), explicitly states the canonical anticommutators on exterior algebra. The source's crossing result is NOT the classical CAR itself; below prove the finite cutoff, rank and entropy consequences using integer matrices, independent of physics assumptions or the cited newer Claude/Khoruzhii claims.

## 2. Independent integer ladder calculation

Order a finite set of modes. On basis states h (subsets of occupied modes), creation C_i fills absent i and annihilation A_i empties present i, multiplying the result by (-1)^(number of occupied modes before i). Otherwise the result is zero. For distinct i,j both sequences of switches have identical admissibility and resulting state. Exactly one of the orders toggles the count of preceding modes for the other operator; hence their signs differ by -1. For equal modes two identical switches vanish; different switches act in exactly one of the orders and return the original state with squared sign 1. Thus any two switches anticommute except {A_i,C_i}=I, where {P,Q}=PQ+QP. These are integer identities, valid after mapping to any commutative ring, including characteristic two (the cancellation is still a sum of opposite coefficients). No division by 2.

Take modes (k,x), k=0,...,2M, x∈{0,1}, M≥1. Define energy E(h) as the sum of |k−M| for modes whose occupancy differs from the baseline filled at k<M and empty otherwise. At k=M either occupancy has zero energy. If C_(k,x) has a nonzero transition h→g, the energy change is k−M: filling below M removes an energy penalty M−k, filling above M adds k−M, and filling at M costs zero. Set
    A_x=Σ_{k=0}^{2M} A_(k,x),
    D_j(y)=C_(j+1,y)−C_(j,y),   0≤j<2M.
By CAR, {A_x,C_(k,y)}=δ_xy I for all k, hence {A_x,D_j(y)}=0 exactly. Any nonzero entry of D_j shifts the energy by j−M or j+1−M.

For both endpoints g,h with E(g),E(h)<M, telescope Σ_j D_j(y)=C_(2M,y)−C_(0,y). In A_x C_(2M,y)=δ_xy I−C_(2M,y) A_x, the latter product has zero row entry at g because highest-level creation increases energy by M. A_x C_(0,y) has zero column at h because lowest-level creation would force a negative energy. Thus on these low-energy rows and columns Σ_j A_x D_j(y)=δ_xy I. This statement is about the full operators restricted only on the external rows/columns: projecting every intermediate state onto the low-energy subspace is invalid in general. The strict energy cutoff matters: for M=1, h=g the empty state has E=2, and A_x D_j(x) telescoped on this state is zero (both boundary creations followed by removal give identity), not one. Also an equality-boundary example: M=1 and a baseline state with only the bottom mode of species x left empty has energy exactly M. The top is empty and bottom x is empty; both boundary compositions have diagonal one for x=y, so the difference is zero. Thus replacing <M by ≤M in the local lemma is false.

## 3. Word construction and the two ranks

For N positions use ordinary (not graded) Kronecker products over Z. States are N-tuples, total energy E=sum of coordinate energies. Choose A to be the lists with E≤m for m<M, W={0,1}^N. For y∈W put C_K(y)=Σ_{Σ j_i=K}⊗_i D_(j_i)(y_i). A nonzero entry from h to b has total energy change in [K−NM,K+N−NM]: at least one summand is nonzero, for each factor its shift lies in a unit interval, then sum. Define T_K((g,x),(h,y)) as the entry at g,h of (⊗_i A_(x_i)) C_K(y). For N≥1 only 0≤K≤N(2M−1) can occur. Summing all K factors into the product over positions of Σ_j A_x D_j(y) on low-energy endpoints; each coordinate energy≤m<M. The result is I_(A×W), as in the source, with equality over Z. Padding by zeros to (N+1)^4 terms is allowed when M=N², since N(2M−1)+1≤(N+1)^4. The nonzero terms have a sharper cubic cardinality bound 2N³−N+1.

For fixed K, view the rank over Q (the integer rank). Since C_K(y) acts first on external h with E(h)≤m, the intermediate state b must satisfy E(b)≤e=m+K+N−NM. The matrix T_K factors through the free space indexed by those b; its two factors have entries [⊗ A_x]_(g,b) and [C_K(y)]_(b,h). If e<0 then T_K=0. The partial transpose exchanges g,h but not x,y. In every tensor summand anticommute A_x and D_j, so T_K entries are also those of C_K(y)(⊗ −A_x). Taking ordinary matrix transpose of that product reverses its order. Thus T_K^PT factors through states b with [C_K(y)]_(g,b)≠0, now using the LOWER energy-change bound: E(b)≤e'=m+NM−K. If e'<0 then T_K^PT=0 hence T_K=0 (PT involutive). For nonzero terms both e,e'≥0 and e+e'=2m+N. Therefore rank(T_K)≤a(e), rank(T_K^PT)≤a(e'), with a(k)=number of states of total energy≤k. This proof needs no restrictions on the signs of entries beyond the preceding exact identities. For zero terms, use rank zero and treat their log estimates with the source Real.log(0)=0 convention; in ordinary logarithms they simply contribute nothing.

## 4. Improved entropy bound and alphabet size

For τ>0 independent occupations give the exact finite partition sum
    Z(τ)=Σ_h exp(−τ E(h)) = [4 ∏_{d=1}^M (1+exp(−τ d))^4]^N.
There are two zero-energy modes per position and four modes of each positive distance d. Then a(k) exp(−τ k)≤Z(τ); hence S(k)=log a(k)≤τ k+log Z(τ). Put f(x)=log(1+exp(−x)), which is positive decreasing. For each d≥1, τ f(τd)≤∫_{(d−1)τ}^{dτ} f(x) dx. Therefore log Z(τ)≤N(2 log 2+4 I/τ), I=∫_0^∞ f(x)dx. A purely elementary bound is I≤31/36: for 0≤u≤1, log(1+u)≤u−u²/2+u³/3 (difference derivative u³/(1+u)≥0), and integrate at u=exp(−x), yielding 1−1/4+1/9=31/36. Also log 2<3/4 by strict convexity of 1/t on [1,2] and the trapezoid bound. Thus for τ=β/2 with 0<β≤1:
    S(k) ≤ βk/2 + N(2 log 2+8I/β).
Pick m maximizing S(k)−βk on integers 0≤k≤2M+N. Since S(0)≥0, we have βm≤S(m), and combining inequalities yields
    S(m) ≤ N(4 log 2+16I/β) < (17/β) N.
Indeed 4 log 2+16*(31/36)<3+124/9=151/9<17, and β≤1. Consequently m≤17N/β². With M=N² and N>17/β², m<M. The nonzero terms have e,e'≤2m+N≤2M+N; maximizing S−βk proves
    log rank T_K + log rank T_K^PT ≤ S(e)+S(e') ≤ 2 S(m)+βN.
This independently proves the candidate's crossing decomposition with **17 replacing 24** in log |A|≤17N/β, retaining the same βN rank excess. Bound is conservative, not claimed optimal. Even if zero ranks are given log 0=0 by the source, RHS≥0 and zero terms satisfy its inequality. No asymptotic approximation involved; explicit finite threshold N>17/β².

## 5. Conditional convexity interface and sharper constant

Integer rank factorization used in Convexity:131–155 follows directly over Z: the column subgroup of Z^n is free, by induction on n using projection onto the first coordinate, whose image is an ideal dZ. If d=0 reduce dimension; otherwise pick a generator lift and split off its infinite cyclic group, leaving the kernel subgroup in Z^(n−1). A free basis of this subgroup is independent also over Q (clear denominators) and spans the columns, so its size is the ordinary rank R. Express columns in this basis to get integer factorization through R, sum of R outer products. For ring K of the source, images and relations respect integer matrices, |n|≤1 for integers by the ultrametric inequality. When each vector has its leg at a single point, 040 supplies value≤1 (after gathering); applying the labelled sum inequality (040) to the R outer products gives F(M placed as a two-leg matrix)≤R^d, d=wire distance. Rank zero gives a zero matrix, value zero, separately. Crossing identity dominates the product of two wires via the diagonal injection lemma 039. Partial transpose exactly swaps first row and column indices, hence swaps the corresponding placements by sample permutation. These facts establish the rank-to-functional interface, subject to the previous functional axioms.

Let 0≤r≤1, two candidates c,c' with d(p,c),d(p,c')≤rD and d(c,q),d(c',q)≤(1−r)D. Here D≥0 and Δ=D−d(p,q)≥0. Suppose the mean extension G for F exists (038) with the random along-point m and constant points preserving distances and mean upper bounds. For a single c denote u=G.dist(of c,m). The two readings in Convexity give each log rank coefficient r(1−r)D, because endpoint distance bounds multiply the complementary probability weights. Write α=log|A|. The large wire length ℓ satisfies d(p,q)≤r²D+ℓ+(1−r)²D by the triangle path through its endpoints; equivalently 2r(1−r)D−ℓ≤Δ. The crossing decomposition and sum rule give
    αℓ + N u log 2 ≤ r(1−r)D(2α+βN) + 4 g log(N+1),
where g=G.ghzRate of the fixed four leg placement, independent of N. Subtract αℓ, divide by N, use α/N≤17/β and send N→∞; loss ≤4g log(N+1)/N→0. Thus
    u log 2 ≤ (17/β)Δ + r(1−r)βD.
This retains r(1−r) rather than the source weakening to 1. Apply the bound twice and triangle through m. For δ=d(c,c')>0, necessarily D>0 and 0<r<1; by the two original triangle paths δ≤2min(r,1−r)D. Set β=δ log 2/(4r(1−r)D). Then 0<β≤log 2/(2 max(r,1−r))<1. Substituting gives δ log 2≤34Δ/β + δ log 2/2. Rearrangement yields
    δ² ≤ [272 r(1−r)/(log 2)²] D Δ
         ≤ [68/(log 2)²] D Δ < 144 D Δ  if DΔ>0.
For nonnegative DΔ the final non-strict 144 bound holds always; the zero case follows from the same argument by contradiction if δ>0. To check the numerical constant without floating point, log 2=2∫_0^(1/3) (1−t²)^(-1)dt>2(1/3+1/81)=56/81, and 68·81²<144·56². Thus squared-distance constant 144 (12²) suffices instead of the source's 1024 (32²), with an explicit r-dependent version; do not assert optimality. If r=0 or 1, δ=0 directly by triangle; D=0 also forces δ=0.

For exact geodesic placement (Δ=0), the single-c bound forces u=0 on sending β↓0, even without using the squared-distance estimate. By zero-wire-distance leg substitution (039, 062), F at that placement equals G at random placement. The mean upper bound in the extension proves the stated geometric mean inequality for all tensors. If target value zero, the inequality is automatic; if positive, the finite leg-transfer bound implies every compared placement has positive value (otherwise the transfer bound forces zero), so logarithms are valid. Applying to GHZ yields Busemann convexity of distances. Conditional on the actual mean-extension existence and functional axioms, this closes the squared-distance and log-convexity interface that was left open in 036. It does not assert a normed plane, seed, or analytic theorem unconditionally.

## 6. Exact reproducible checks

Python 3 standard library only, small algebraic occupation bases and rational Gaussian elimination. State count deliberately bounded; no security data or real cryptographic targets. Test all pairs of switches and creation energy changes for M=1,2; compute whole folded crossing matrices for three small (M,N,m) cases; verify summed identity and both ranks against the independent energy histograms.

```python
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

def ladder(s,i,b):
    if (s>>i)&1==b: return None
    return s^(1<<i), (-1)**((s&((1<<i)-1)).bit_count())
def two(s,i,b,j,c):
    z=ladder(s,j,c)
    if z is None: return None
    t=ladder(z[0],i,b)
    return None if t is None else (t[0],z[1]*t[1])
def plus(terms):
    D=Counter()
    for z in terms:
        if z is not None: D[z[0]]+=z[1]
    return {s:a for s,a in D.items() if a}
def E(s,M):
    return sum(abs(k-M) for k,x in product(range(2*M+1),range(2))
               if bool(s>>(2*k+x)&1)!=(k<M))
def rank(A):
    A=[[Q(x) for x in row] for row in A]; r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]
        for i in range(r+1,len(A)):
            if A[i][j]:
                t=A[i][j]/A[r][j]
                A[i]=[x-t*y for x,y in zip(A[i],A[r])]
        r+=1
    return r
car=energy=tel=rankchecks=entries=0
for M in (1,2):
    d=2*(2*M+1)
    for s in range(1<<d):
        for i,b in product(range(d),(0,1)):
            z=ladder(s,i,b)
            if b and z is not None:
                assert E(z[0],M)-E(s,M)==i//2-M
                energy+=1
            for j,c in product(range(d),(0,1)):
                assert plus([two(s,i,b,j,c),two(s,j,c,i,b)])==({s:1} if i==j and b!=c else {})
                car+=1

@lru_cache(None)
def local(M,g,x,h,y,j):
    result=0
    for k in range(2*M+1):
        for l,sign in ((j+1,1),(j,-1)):
            z=two(h,2*k+x,0,2*l+y,1)
            if z is not None and z[0]==g: result+=sign*z[1]
    return result

for M,N,m in ((1,1,0),(2,1,1),(1,2,0)):
    states=list(range(1<<(2*(2*M+1))))
    es={s:E(s,M) for s in states}
    hist=Counter(sum(es[s] for s in a) for a in product(states,repeat=N))
    A=[a for a in product(states,repeat=N) if sum(es[s] for s in a)<=m]
    W=list(product(range(2),repeat=N))
    I=list(product(A,W)); size=len(I); maxK=N*(2*M-1)
    T=[[[0]*size for _ in I] for K in range(maxK+1)]
    for a,(g,x) in enumerate(I):
        for b,(h,y) in enumerate(I):
            for js in product(range(2*M),repeat=N):
                v=1
                for u in range(N): v*=local(M,g[u],x[u],h[u],y[u],js[u])
                T[sum(js)][a][b]+=v
            assert sum(t[a][b] for t in T)==int(a==b)
            entries+=1
    for K,t in enumerate(T):
        pt=[[t[I.index((h,x))][I.index((g,y))] for h,y in I] for g,x in I]
        r,rp=rank(t),rank(pt)
        if r:
            e=m+K+N-N*M; ep=m+N*M-K
            assert min(e,ep)>=0
            assert r<=sum(v for k,v in hist.items() if k<=e)
            assert rp<=sum(v for k,v in hist.items() if k<=ep)
        else: assert rp==0
        rankchecks+=2
    print(M,N,m,size,len(T))
print(car,energy,entries,rankchecks)
```

Observed:
```
1 1 0 8 2
2 1 1 40 4
1 2 0 64 3
418816 5312 5760 18
```
All checks passed: 418,816 anticommutator basis checks, 5,312 energy shifts, 5,760 exact matrix entry sums, 18 exact rank calculations. All arithmetic exact. The four numbers on the first three lines are M,N,m followed by matrix dimension and level count (five entries per line). Finite experiments supplement, not replace, the general finite proofs. The zero-slack count, r-dependent inequality, and constants above are proved algebraically, not inferred from the sampled matrices.

## 7. Next obligation

Now check the polar-coordinate Lipschitz construction and non-tree-to-strip implication in NormedPlane/Existence.lean, then magnification and translation/sliding to the normed-plane geometry. Reconcile curvature normalization with the strengthened constant, then follow spreading gain/rank/analytic chain. Do not update downstream constants yet; the source's weaker 1024 remains valid. Non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap established and no professor decision needed.
