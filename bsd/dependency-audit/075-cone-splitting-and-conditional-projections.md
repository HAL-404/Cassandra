# 075 — Cone splitting, independent copies and conditional projection without ultrapowers

2026-12-23 Central. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log (7dfc8ed9db3ad2bbc36329a18f83958e5098587a), audit 074 (baaec4dafbf25a0c4d769c22069d867fe1e5b54b). Uploaded BSD manuscript SHA-256 unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is a candidate dependency audit, not a proof of BSD. Historical baseline untouched.

## 1. Sources and scope

Pinned candidate revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16, repository https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Paths below relative to that revision, with checked blobs:
- src/New/Model/Gaussian/Model/Laws.lean 98e711b8126f35c1206b8853d40699d58b3f2da3; Basic.lean 8626bcd9710c0331fe5468460d2495abb0677f95; Rotation.lean ee28c81ffe41503934a8cd1dc597d586e67c108d; ConditionalProjection.lean 8b005760a00855569417f3f479f0f8da1a16ab3f.
- src/New/Model/Gaussian/Profile/Copies.lean b915fd3e81d9ad9dcf56780f2ede09c052688762.
- src/Lib/CatZero/Basic.lean 20ec48a4117447b4afca7412e7d46cdfa8f62ae8; Associativity.lean b03e965c792a51e5c0777e8a765e239a377ed8ea; Opposite.lean 184acbf8d0d4fe0b1189b2e7b94f0b55e11b8bea; Flat.lean 57fc22fc1c8debb1fc639f695bf076ef64d36cdf; FiniteSum.lean b2cd325793b354d104f94c98b98caa5b48bb6708; Embedding.lean e2099373b14d79d3348174eb69272cfb3ada0a80.
- src/New/Foundations/Filtration/Split.lean 4da7fb2b5b77da9f83f7b2fbaf39c1573037af52; src/Lib/ValuedLattice/RealFiltration/Inner.lean 1d56cb38939c85b8d1385486af7d8dedfe5dec6f; Sum.lean 462f2b5ef459bfad7d18ba2b06b109db27e71cb0.
- src/Lib/Probability/Independent.lean c97211b21d140e1ab25482633c3fb76e1ed9d44d.

Historical mathematical context (not a newly claimed theorem; separate from candidate): C. Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2) (2018), 3–49, §2.3.5, DOI 10.5802/cml.49, https://numdam.org/articles/10.5802/cml.49/ (published online 2019-03-04). The published scope is modular lattices of finite length, not the full abstract completion or BSD. M. Bačák, *Introduction to CAT(0) spaces*, lecture notes, section “Weak convergence”, https://carmamaths.org/pdf/MB-Cat_lectures.pdf#page=85 (public notes, pre-cutoff; unique asymptotic center of bounded sequences in complete CAT(0) spaces). We independently prove the particular asymptotic-center argument below. Both sources retrieved this run.

Assumptions: complete CAT(0) cone X with apex 0, nonnegative similarities, cone addition x⊕y twice midpoint, cosine pairing I(x,y)=(||x||²+||y||²−d(x,y)²)/2. Use positive homogeneity, superadditivity of I in either variable, norm square sum identity, d(x,x⊕y)=||y||, common-addend contraction; these are the previously audited filtration CAT(0) laws or axioms of Basic. The pairing need not be bilinear globally. All conclusions conditional on existence of the candidate model, not on a classical Gaussian stochastic process.

## 2. Laws, opposite cancellation and coefficient flats

Laws.lean: the valued module action preserves dimensions/intersections and operations; hence pushes each filtration step forward isometrically and respects positive scaling. Since F(0)=0 by scaling at zero, bottom/top are steps F(0)_1 and F(0)_0. Equivariance sends every step to a step. A definable expression in finitely many steps, joins, meets, matrix images and preimages maps to a definable expression by induction (the required preservation is in the action's Hom type, not any arbitrary lattice isometry). For invertible local permutation, reverse inclusion follows from the inverse.

For an additive map f:A→X from an abelian group (here finite-support real coefficient vectors), f(0)=0 implies f(-a)⊕f(a)=0. Opposites n,n' have equal norm and I(z,n)+I(z,n')≤0 by superadditivity. Apply common-addend contraction to f(a+b),0 with f(-b) as the common summand to get
d(f(a),f(-b))² ≤ ||f(a+b)||².
On expanding, this gives I(f(a),f(b))+I(f(a),f(-b))≥0, hence equality. Superadditivity for I(f(a),f(b+c)) and I(f(-a),f(b+c)) together forces additivity on the coefficient image. Positive homogeneity and opposite cancellation establish real bilinearity of the pulled-back form; it is positive semidefinite (may have kernel). Independently addition of any f(c) is an isometry on the image since addition of f(-c) is its inverse and both are contractions. No subtraction or global associativity asserted outside this image.

More generally let S be the points z split by n,n', meaning I(z,n)+I(z,n')=0. For x,y∈S, superadditivity and nonpositivity give x⊕y∈S and I(n,x⊕y)=I(n,x)+I(n,y) (bound the latter expression above using -I(n',·)). Positive scaling preserves S. Associativity for that triple follows from Associativity.lean's shift lemma: d(w,x⊕y)²≤d(w,x)²+||y||²−2(I(w,y)−I(x,y)); thus if d(w,x)≤||y|| and gain at least ||y||² then w=x⊕y. Apply to regrouping (x⊕s n)⊕(y⊕t n) using common-addend contraction and the additive pairing with n, with displacement ≤(s+t)||n|| and gain ≥(s+t)||n||². Therefore (x⊕n)⊕n'=x on S (using the splitting equality for n,n',x and the same regrouping), and not in general. FiniteSum's inequality ∑I(z,u_i)≤I(z,coneSum u_i) is induction in the fixed folding order; no arbitrary regrouping.

## 3. Exact orthogonality and diagonal norms (Rotation.lean)

For profiles x,y, set B(x,y)=I(F(copy0 x),F(copy1 y)). The simultaneous 45-degree rotation of √2 F(x), √2 F(y) yields the sums of the two copies for each profile (self-similarity: rotate after simultaneous local renaming; add coefficients in the two copies; equivariance). Isometric pairing gives exactly 2I(F(x),F(y)). Twice applying superadditivity gives a lower bound by the four pairings; same-copy terms already sum to 2I(F(x),F(y)). Hence B(x,y)+B(y,x)≤0. Finite support permits one local permutation exchanging the two disjoint copies on the relevant sites, so B symmetric and B≤0. Separate local permutations of x,y can be implemented simultaneously in disjoint copies (Copies.lean, exists_smul_copy, exists_smul_copy_eq_copy_rev). Reduce to coefficient profiles; copy of -η is the additive negative *in that coefficient frame*. By §2, B(ξ,η)+B(ξ,-η)=0. Both are nonpositive, hence zero. This is exact, not a Gaussian law.

New explicit consequence for coefficients: different sites can be sent into different copies by a finite site permutation preserving alphabet size, so their basic filtration pairings vanish. For a fixed alphabet q all individual sites have identical squared norms κ_q by site transpositions. Bilinearity on the coefficient image now yields
I(F(ξ),F(η))=∑_n κ_(q_n) ξ_n η_n; ||F(ξ)||²=∑ κ_(q_n) ξ_n².
κ_2=log 2 by normalization; κ_q≥0 for all q. In the particular constructed model from 074, 1/450≤κ_q/log q≤8 before normalization; after multiplying by c with 1/8≤c²≤450 the unconditional conservative bounds are 1/3600≤κ_q/log q≤3600 for q≥2 (the sharper 070-dependent estimate is optional). These bounds do not establish κ_q=log q for all q; later ModP norm-entropy work is needed. Same-frame addition and copy independence give no general bilinearity on unrelated permuted profiles.

## 4. Projection and stability estimate (ConditionalProjection 101–236)

For a finite variable Z, C_Z is the fixed set of its local stabilizer; closed by continuity, convex by unique geodesics, contains 0 and a subcone by scaling equivariance. The same holds for arbitrary Z with this stabilizer definition. If E factors through Z then C_E⊆C_Z (the stabilizer inclusion reverses). The unique nearest point p=P_C u in a nonempty closed convex cone C exists by CAT(0) strong convexity of squared distance and completeness. Minimization along λp, λ≥0, shows I(u,p)=||p||² (if p=0 trivial). The projection inequality d(u,p)²+d(p,w)²≤d(u,w)² for w∈C follows by minimizing along the segment from p to w and dividing the strong convexity inequality by the positive segment parameter before taking it to zero. Expansion gives I(u,w)≤I(p,w). The converse gradient criterion follows from these expansions and the two self-pairing inequalities at p and a proposed v.

New quantitative extension: suppose v∈C, δ,ε≥0, ||v||²≤I(u,v)+δ and I(u,w)≤I(v,w)+ε||w|| for all w∈C. Substituting w=p in the latter and w=v in the exact gradient inequality gives
I(v,p)≥||p||²−ε||p||, I(p,v)≥||v||²−δ.
Add and use cosine identity: d(v,p)²≤δ+ε||p||≤δ+ε||u||. Exact residual zero proves uniqueness; the estimate does not claim a convergence rate without defect bounds. Also ||u||²−||p||²=d(u,p)². Nonexpansiveness follows by adding the two gradient inequalities at p,p' and the CAT(0) four-point (quasilinearization) bound I(u,p)−I(u,p')−I(u',p)+I(u',p')≤d(u,u')d(p,p'); cancel d(p,p') unless zero. Equivariance follows from uniqueness by conjugating the stabilizer. Projection commutes with scaling by uniqueness, and on a closed invariant convex set the nearest point to p is stabilizer-fixed; Pythagoras proves it must be p when the original u belongs to the set (ConditionalProjection 239–255).

Conditional translation: if w∈C and I(p,w)=I(u,w), nonexpansiveness bounds d(P_C(u⊕w),p)≤||w||; the gradient inequality gives I(P_C(u⊕w),w)≥I(u⊕w,w)=I(p,w)+||w||². The displacement/gain criterion in §2 gives P_C(u⊕w)=p⊕w. If all pairings with w are globally negated by another member w' of C, the equality is automatic. Without equality the projection formula fails already on the real line, C=[0,∞), u=-1,w=1. Nested-cone tower is not automatic either: in R² set C=positive x-axis, D={x≥y≥0}, u=(0,1). P_Du=(1/2,1/2), P_C P_Du=(1/2,0), P_Cu=0. This is a generic cone example, not a counterexample to conditional projections under source independence assumptions. For nested C⊆D, the same approximate-gradient bound holds for v=P_C P_Du with ε=0 and δ=max(0,||v||²−I(u,v)), since both projections increase the relevant pairing.

## 5. Alternative proof of far-translate projection (no ultrapower)

ConditionalProjection 278ff, DependsOnVar.le_inner_condProj uses an ultralimit. Reconstruct instead by asymptotic centers in X itself. Dependencies: Independent.lean 172,245–259 defines independence by factoring through a uniform pair with finite support and provides relocation outside any finite set while fixing the other variable. Direct justification: for independent finite variables Z,Z', their joint finite-block distribution is product; copy the support of Z' to fresh sites of the same alphabet sizes, disjoint from the original supports and requested excluded set. The joint pairs (Z,Z') and (Z,fresh Z') have equal finite-cylinder fibre counts after expanding to the union of the finite supports; choose bijections between equal-cardinality fibres for each value pair. This gives a finite-block local permutation preserving Z and sending Z' to the fresh copy (orientation chosen using inverse). Countability of the site set permits a nested exhausting sequence A_k of finite sets containing initial I. For each k choose σ_k fixing Z and moving Z' to sites disjoint from A_k. If E factors through Z, σ_k fixes E. Let u depend on (E,Z'), and u_k=σ_k u. This sequence is bounded with ||u_k||=||u||. Every g fixing E eventually fixes u_k: g's finite support lies in A_k, disjoint from moved Z', and hence g fixes both components on which u_k depends.

Define R(w)=limsup_k d(u_k,w)²; finite for all w. It is continuous on each bounded set by the reverse triangle inequality and uniform boundedness of u_k. CAT(0) strong convexity yields
R(mid(w,v))≤(R(w)+R(v))/2−d(w,v)²/4.
Consequently any minimizing sequence for m=inf R is Cauchy: d(w_i,w_j)²≤2(R(w_i)−m)+2(R(w_j)−m). Completeness and continuity give a unique minimizer a. Eventual invariance of u_k under each g fixing E implies R(gw)=R(w), so a∈C_E. For every w∈C_E, σ_k fixes w, thus R(w)=d(u,w)² exactly. Therefore a=P_Eu.

Now assume the far-translate bound I(u_k,y)≥c eventually, precisely the hypothesis of the source theorem for σ_k. The set H={w:I(w,y)≥c} is closed and convex by continuity, homogeneity and superadditivity of the pairing. It contains every sufficiently late u_k; its metric projection satisfies d(u_k,P_H a)²+d(a,P_H a)²≤d(u_k,a)². Take limsup and use minimality of a to obtain d(a,P_H a)=0, hence a∈H. Thus I(P_Eu,y)≥c exactly, as claimed. No estimate on the rate of convergence of individual u_k is implied; even in Hilbert space orthonormal translates need not approach their asymptotic center in norm. This derivation replaces the ultrapower/nearest-embedding dependency for this theorem only.

If y∈C_Z, all I(u_k,y)=I(u,y). Thus I(u,y)≤I(P_Eu,y) for every y∈C_Z. Since P_Eu∈C_Z and I(u,P_Eu)=||P_Eu||², the exact gradient criterion gives P_Zu=P_Eu. This proves the restricted tower/averaging equality without falsely assuming linear projections.

Two-variable Efron–Stein: with p∈C_Z, q∈C_(E,Z'), write r=P_E q=P_Z q. The CAT(0) quadrilateral bound (from strong convexity twice on the two midpoints) gives
d(y,r)²+d(q,p)²≤d(y,p)²+d(y,q)²+d(q,r)²+d(r,p)².
Pythagoras for P_Z q absorbs the last two terms into d(q,p)². Nearest-point property then yields d(y,P_E y)²≤d(y,p)²+d(y,q)². For independent uniform coordinates together with E, forget coordinates one at a time; in step i choose p_i on all but i, q=P_(E,remaining incl i)y, and base variable (E,remaining excl i), which is a function of all but i. Independence of i from all others gives the preceding bound. Starting at full variables where y is fixed, telescope to obtain the sum of squared errors. Uniformity assumed on the joint pair in the source; no arbitrary correlated coordinates.

## 6. Step splitting (Split.lean; Inner 176ff; Sum 225ff)

Let n=(up,down) with up⊕down=0. If n splits z, the indicator splitting defect vanishes at every step S=z_c: Inner.splits_iff_forall_step integrates the nonnegative indicator defects, giving almost-everywhere zero, and left continuity plus closedness extends to every step. This uses the integrability of the signed Lovász difference established in Sum 184–201, not a pointwise interchange with divergent individual integrals. Sum.restrict_coneAdd_restrict_le gives (up restricted S)⊕(down restricted S)≤(up⊕down) restricted S; equality of mean by indicator split forces equality of filtrations by nonnegative rank difference and left continuity. Hence S≤(S∧up_t)∨(S∧down_-t) by upper bound for the sum at level zero. For t<a, down_-t≤below_a=join_{b>−a} down_b. Let t increase to a by lattice continuity, to show S=(S∧up_a)∨(S∧below_a). Also up_a∧down_b=0 for a+b>0 by the lower bound for sums; right limit of down steps gives up_a∧below_a=0. Applying S=top proves the two pieces complement each other. Modularity gives exact dimension additivity for their intersections with S. This argument needs no common adapted basis in infinite rank. For finite-dimensional F_2² the unsplit third line has positive defect (1 in unnormalized dimension); see test.

Flat.lean's maximal closure is supported by the following Zorn argument: chain union remains flat; if a new point has additive pairing on all pairs of a maximal flat, the shift regrouping lemma in §2 shows adjoining its nonnegative multiples to members preserves flatness, so it already belongs. Inner's indicator test then gives maximal flat membership iff all step indicators belong. Sum of two indicators has join at level 1 and meet at 2, giving a sublattice. Apply Sum.inf_step_coneAdd_le to the three indicators at a=b=1/2 to get S∧(T∨U)≤(S∧T)∨(S∧U); the other inequality is universal. Thus steps of a flat family lie in a distributive sublattice, not the full model lattice.

## 7. Exact small tests

All rational/integer arithmetic; finite toy spaces, not tests of a cryptographic target or proof of the full candidate model.

```python
from fractions import Fraction as F
from itertools import product
omega=list(product(range(2),repeat=3))
def proj(v,keep):
    return tuple(sum((v[j] for j,b in enumerate(omega)
                      if all(a[k]==b[k] for k in keep)),F(0))/2**(3-len(keep))
                 for a in omega)
def d2(v,w): return sum((a-b)**2 for a,b in zip(v,w))/len(v)
def ip(v,w): return sum(a*b for a,b in zip(v,w))/len(v)
nc=ne=0
for raw in product(range(-1,2),repeat=8):
    v=tuple(map(F,raw))
    p=proj(v,(0,))
    assert proj(p,(0,))==p and ip(v,p)==ip(p,p)
    assert d2(v,p)<=d2(v,proj(v,(0,2)))+d2(v,proj(v,(0,1)))
    ne+=1
    # u only on (E,Z'), project to (E,Z) vs E
    u=proj(v,(0,2))
    assert proj(u,(0,1))==proj(u,(0,))
    nc+=1
print("projection and Efron-Stein",nc,ne)
# F_2^2: three lines plus zero and plane; indicator inner product = dim meet
O,A,B,C,T=0,1,2,4,7
S=[O,A,B,C,T]
def dim(a): return 0 if a==O else 2 if a==T else 1
ct=0
for a,b in product([A,B,C],repeat=2):
    if a==b: continue
    for s in S:
        defect=dim(s)-dim(s&a)-dim(s&b)
        sa,sb=s&a,s&b
        join=sa if sb==0 else sb if sa==0 else T
        graded=(s==join)
        assert (defect==0)==graded
        assert defect>=0
        ct+=1
print("graded steps",ct)
# generic nested cone projections can fail tower (Euclidean plane)
u=(F(0),F(1)); pD=(F(1,2),F(1,2)); pC=(F(0),F(0)); twice=(pD[0],F(0))
assert pC!=twice
for i,j in product(range(21),repeat=2):
    x,y=F(i,10),F(j,10)
    if 0<=y<=x: assert d2(u,pD)<=d2(u,(x,y))
    assert d2(u,pC)<=d2(u,(x,F(0)))
print("nested-cone counterexample checked")

```

Observed stdout: projection and Efron-Stein 6561 6561; graded steps 30; nested-cone counterexample checked. The continuous nested-cone minimizer follows analytically by minimizing x²+(1−y)² with x≥y≥0, not by the grid alone. The bitset test represents three lines by their nonzero vectors; lattice join of two different lines is the full plane, not their set union.

## 8. Checkpoint

Conditional PASS on the stated laws, opposite/flat splitting, rotation orthogonality, and conditional projection independent-variable and Efron–Stein implications. New results: explicit diagonal coefficient norm with unspecified per-alphabet κ_q, quantitative gradient-residual bound, and direct asymptotic-center proof replacing the ultrapower step. No Lean runtime present; no independent kernel verification, no unconditional Gaussian model existence claim. Next obligation: local/global adelic model constructions, compatibility of norm normalization with entropy and height interfaces (read current source path and definitions first). Non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap proved.
