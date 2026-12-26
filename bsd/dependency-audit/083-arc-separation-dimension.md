# Audit 083 — Arc separation and an independent interval-dimension proof

Date: 2026-12-25 (America/Chicago). Continuation of audit 082, not a new BSD proof. Read charter, current research log and audit 082 before proceeding; starting main commit 09b61d6483666bf45053a506219c16f26505112a. Status: **conditional mathematical reconstruction and new alternative derivation; ordinary finite examples checked; no Lean kernel run** (neither lean nor lake available in this execution environment).

## Provenance and separation

Uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Theorem 1.1 (p. 1) claims rank equality for every E/Q; introduction cites arithmetic tensor geometry [66, Thm 5.8], [67, Thm 1.3]. This audit concerns the candidate's digit/spectral dependency only.

Historical baseline (pre-2026-12-19; no alteration to baseline files):
- A. Tarski, *A lattice-theoretical fixpoint theorem and its applications*, Pacific J. Math. 5 (1955), 285–309, Theorem 1, p. 286, https://msp.org/pjm/1955/5-2/pjm-v5-n2-s.pdf#page=128 . Publisher PDF checked: requires a complete lattice and monotone self-map; greatest fixed point is supremum of postfixed points. It does not imply completeness of any candidate cone.
- Harvard Math 212a, *Lebesgue measure*, dated October 18, 2001, §1, equation (1), https://abel.math.harvard.edu/archive/212_fall_02/handouts/measuretheory.pdf . Checked countable interval-cover definition and open-interval variant via arbitrarily small enlargements. This classical fact, not a new proof claim, supports the alternative below.

Candidate source (new-claim track): lsernau/abc-lean commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Files read by pinned ref:
- src/New/ModP/Arc/KeepArc.lean blob a70275e9e7bf45908f2c132a3ba5a3c5a10b3d86, lines 76–214.
- src/New/ModP/Arc/ArcPart.lean blob 1dcdcba847d06ed56dbb99fc109f895a83adf52a, lines 50–279.
- src/New/ModP/Family/Indicator.lean blob fbf6e1f0ae6498623dbf2b08eaf72a3aa5746e38, lines 250–336 (rank-nullity, lifting and chase).
- src/New/ModP/Family/Steps.lean blob 89d69eea9b563c2dd121d17fd53004693ef1931d, lines 284–350.
- src/Lib/ValuedLattice/Basic.lean blob 8ecf67febe31013f813dbf6b509b4fca6a3a69f7 (valuation/metric, completeness); Closure.lean blob 1f81a2f9d9bc9a0010b3d47d6780f5ebeffe0dc4 lines 28–47 (closed minimal element).
- src/Lib/ValuedLattice/OuterMeasure.lean blob 5106f7831b52e51348fabc7493e4d2d2fe76b547 lines 26–112.
- src/New/ModP/SpectralMeasure/Main.lean blob c07c4e82beddc816e365632fd2e15393d3662891 lines 93–137.

## 1. Step-pencil intersection: conditional reconstruction

Assumptions retained: complete metric modular indicator lattice, nonnegative strictly increasing modular valuation v, v(0)=0, v(1)=M=n log p; restriction is a join-preserving image with right adjoint, rank-nullity and additive-hom absorption calculus; positivity and threshold calculus of Steps; pencil marginal and shear interfaces of 082; dilation of 081. In particular, ordinary character-group intuition is NOT an identification with the Gaussian indicator lattice.

Write D(Y)=p⋆Y, T(s,t)Y=step_{p^s}(ceil(p^{t−1}Y)), L(s,t)=step_{p^s}(eta_t). D preserves joins, is contracting and D^n=0. T is contracting, monotone in Y and interval inclusion, periodic under simultaneous increment by 1, identity for t≥s+1, zero for t<s. Do not substitute a zero conclusion at t=s before proving endpoint mass.

With c=ceil(p^{t−1}Y), exact candidate pencil marginal im(eta_t)=p c from 082 strengthens KeepArc 154 to equality im L(s+1,t)=T(s,t)Y, using positive step_restrict (Steps 340–350) and step_smul. Kernel is bounded by T(s,t)Y∨D(Y), from ker(eta_t)≤c∔p^{t+1}D(Y) and Steps 289,324 (positive threshold). The coefficient is p^(t+1), not p^t. Step_restrict reverse inclusion uses the source's left-threshold limit, the off-step upper envelope and continuity of restriction; it is not a formal consequence of order monotonicity alone. Retain those hypotheses.

Abstract chase (Indicator 269–336): write I=image of first projection, K=its global kernel, S=shear (contravariantly (x,y)→(x,x+y)), delta=S-id (contravariantly (x,y)→(0,x)). Assume A≤U,V, B≤V, S(B)≤U. Define C=B∧(K∨A), W=(V∧K)∨U. Modularity gives C≤W. Also S(C)≤U≤W. Additive-hom absorption, not merely an arbitrary lattice morphism, gives delta(C)≤W; I(delta(C))=0 gives delta(C)≤K. Therefore delta(C)≤W∧K=(U∧K)∨(V∧K). By rank-nullity and strict valuation, I meets commute if one operand contains global K (Indicator 269–280: the two kernel valuations cancel in modularity of inputs and images). Hence I(C)=I(B)∧I(A); projecting delta(C) to the second coordinate gives I(C), and the RHS projects to ker U∨ker V. This proves the claimed chase with no elementwise lifting assumption in the abstract lattice.

In KeepArc 176–201 set A=L(s+1,t), B=L(s'+1,t'), U=L(s',t), V=L(s+1,t'). For s≤s'≤s+1 and t≤t'≤t+1 all inclusions follow by monotonicity and S(L(s'+1,t+1))≤L(s',t). Outside these four bounds: s'≤s gives first overlap term containing T(s,t); s+1≤s' gives second containing T(s',t'); t'≤t gives first containing T(s',t'); t+1≤t' gives second containing T(s,t) by period shift. Thus
T(s,t)Y∧T(s',t')Y ≤ T(s',t)Y∨T(s+1,t')Y∨D(Y).
Full-turn intersection yields adjacent splitting T(r,t)Y≤T(r,s)Y∨T(s,t)Y∨D(Y). Strict gaps t<s', t'<s+1 yield intersection ≤D(Y).

## 2. Removing carries from fixed points; minimal cover

Let e(s,t)=greatest fixed point of T(s,t). Tarski applies with complete order and monotone T. The fixed class is preserved under D and the e are monotone in the interval. For fixed Y,Z over strictly disjoint closed arcs, monotonicity on Y∨Z gives Y∧Z≤D(Y)∨D(Z). Double induction on nilpotence depths (each at most n): D(Y)∧Z=0 and Y∧D(Z)=0; then modularity gives (D(Y)∨D(Z))∧Y=D(Y)∨(D(Z)∧Y)=D(Y). Meet with Z gives 0. This is a finite exact error removal, not an asymptotic p→∞ argument. It requires fixedness of all iterates; a one-level carry bound alone is insufficient (explicit counterexample below).

Cover lemma (ArcPart 185–199): fix strict enclosure s'<s and t<t'. Choose minimal Z≤T(s,t)Y with T(s,t)Y≤Z∨D(Y). Existence: set of candidates is closed by continuity of join/order; nonempty since T(s,t)Y itself qualifies; every nonempty decreasing chain has infimum therein by metric-order convergence, hence dual Zorn. Z≤Y. The remainder T(t',s'+1)Z lies in T(s,t)Y∧T(t',s'+1)Y and hence D(Y), by the strict gaps. Adjacent splitting of full turn starting s' yields Z≤T(s',t')Z∨D(Y), since D(Z)≤D(Y). Minimality (T contracting) forces Z=T(s',t')Z≤e(s',t'). Therefore T(s,t)Y≤e(s',t')∨D(Y).

**Finite-cover lemma (independent formulation):** if a=a_0≤...≤a_k=b and each [a_(i−1),a_i] is strictly inside [c_i,d_i], then for any Y fixed by T(a,b),
Y≤∨_i e(c_i,d_i).
Indeed repeated adjacent splitting plus the strict-enclosure lemma gives T(a,b)Y≤J∨D(Y), J=∨_i e(c_i,d_i). Apply to each D^j Y (still fixed), j=0,...,n−1 and use D^nY=0 by backward substitution. Same for Y=top and b=a+1. No compactness/pointwise membership in indicators is needed for the finite argument.

## 3. New alternative: exact arc dimension without Besicovitch

Conditional on the checked preceding interfaces, prove for all real s,t:
v(e(s,t)) = M min(1,max(0,t−s)).

Rotation dimension equality follows from source ArcPart 138–152 inequality applied twice, with r and −r. First, if 0≤ell=t−s<1/m (m positive integer), pack m equal arcs with starts s+i/m (i=0,...,m−1). To add their dimensions, use the **enclosing previous arc**: for i≥1 the preceding join lies in e(s,s+(i−1)/m+ell), which is disjoint from e(s+i/m,s+i/m+ell) since ell<1/m and i/m+ell<1. Their meet is zero. Modularity then adds dimension at each stage, so m v(e(s,t))≤M. Pairwise zero meets alone would not suffice (three distinct lines in F_2² are pairwise disjoint but span dimension 2, not 3).

For 0<ell<1 and each m≥1, take k=floor(m ell)+1. Divide [s,t] into k equal pieces, of length ell/k<1/m. Strictly enlarge each piece to length still <1/m. By finite-cover lemma e(s,t) lies in their join, so
v(e(s,t)) ≤ k M/m ≤ M(ell+1/m).
Let m→∞ to get upper bound M ell. If ell=0, packing works for every m giving zero. If ell<0 use T=0 and if ell≥1 use T=id.

For lower bound 0<ell<1 choose any 0<δ<ell/2. Partition the turn [s+δ,s+δ+1] at t−δ. The first piece is strictly contained in [s,t]. The second is strictly contained in [t−2δ,s+1+2δ], length 1−ell+4δ. Apply finite-cover lemma to top, then valuation subadditivity and upper bound (including lengths ≥1):
M ≤ v(e(s,t)) + M(1−ell+4δ).
Hence v(e(s,t)) ≥ M(ell−4δ). Let δ→0. Endpoint cases already proved. Explicit one-sided finite errors: at most M/m for upper and 4Mδ for lower; no floating calculation enters. This proof supplies a stronger intermediate result than dyadic packing alone.

## 4. Alternative outer measure and exact measurable-set formula

Use outerPart exactly as defined in OuterMeasure 39–40: meet of b such that, for every x in U∩[0,1], b bounds e(x−r,x+r) for all sufficiently small positive r. Eligible b form a nonempty downward-directed family (closed under finite meet). Continuity of join and directed-inf convergence show that inequalities of the form y≤b∨w pass to their meet. Applying twice proves outerPart(U∪V)=outerPart(U)∨outerPart(V); bottom for empty set; no lattice distributivity assumed.

Write A=U∩[0,1] and m*=Lebesgue outer measure. For any ε>0, cover A by bounded open intervals (a_i,b_i) with sum lengths≤m*(A)+ε. The join J of e(a_i,b_i) is eligible because each x is interior to some interval and e is monotone; thus outerPart(U)≤J. Increasing finite-join convergence (complete metric lattice) and modular valuation subadditivity give v(J)≤Σ_i v(e(a_i,b_i))≤M(m*(A)+ε). Let ε→0. This replaces source OuterMeasure 73–112's Besicovitch fine-ball step by the interval formula of §3; no claim made that the original Besicovitch invocation is invalid.

To prove outerPart(R)=top without any measure, fix eligible b. For each x∈[0,1] select r_x>0 such that e(x−r_x,x+r_x)≤b. The corresponding open intervals cover [0,1]; compactness gives a Lebesgue number for a finite subcover. Subdivide [0,1] with mesh strictly less than that number. Every closed segment is strictly contained in one selected open interval; finite-cover lemma for top gives top≤b. Thus the meet is top. For measurable U, put ℓ=Lebesgue measure of U∩[0,1]. Union with complement then gives M≤v(outerPart U)+v(outerPart U^c)≤Mℓ+M(1−ℓ)=M. Both individual upper bounds are equalities. Modularity and ordinary measure inclusion-exclusion show that outerPart(U∩V) has the same valuation as outerPart(U)∧outerPart(V); monotonicity plus strict valuation proves equality. Null sets map to zero, so endpoints are immaterial *after* this proof. In particular v(outerPart U)=n log p·ℓ. The step-identification for killed indicators in ArcPart 262–279 follows by splitting [0,1] at s, bounding the two pieces by the two half-interval parts via the same compact-cover argument, and their intersection being a singleton of zero mass. For s outside [0,1], use the full/empty-turn rules, and for equality endpoints use the zero-mass conclusion. This is a conditional reconstruction, not an independent construction of Gaussian models.

Change-of-variable sanity check for next obligation: μ=p^u/h, h>0, p>1 gives dμ/μ=(log p)du; pushforward of n log p times Lebesgue measure on [0,1] is n dμ/μ on [1/h,p/h], with endpoints null. SpectralMeasure.Main 105–137 packages these results into bounded lattice homomorphisms and restriction compatibility; deeper digit laws and Witt action not yet verified.

## 5. Exact finite reproducibility

Ordinary finite abelian toy groups only, not a proof of continuum indicator models. Enumerate all subgroups of (Z/N)^2 via adding cyclic generators until closure; for each ordered pair A,B take minimal U=A+shear(B), V=A+B. Verify image intersection inclusion; enlarging U,V preserves it. N=2,3,4,6 yielded respectively 5,6,15,30 subgroups and 25+36+225+900=1,186 ordered-pair checks, all passed. Also checked the single-level carry counterexample in (Z/4)^2: Y=< (1,0) >, Z=< (1,2) >, Y∩Z=2Y=2Z nonzero even though 4Y=4Z=0; the carry containment at the next iterates fails. Code (Python 3, standard library):

```python
def checks(N):
    G = [(a,b) for a in range(N) for b in range(N)]
    zero = frozenset([(0,0)])
    def add(a,b): return ((a[0]+b[0])%N,(a[1]+b[1])%N)
    def join(A,B): return frozenset(add(a,b) for a in A for b in B)
    def cyclic(g): return frozenset(((i*g[0])%N,(i*g[1])%N) for i in range(N))
    subs = {zero}; todo = [zero]
    while todo:
        A = todo.pop()
        for g in G:
            B = join(A,cyclic(g))
            if B not in subs: subs.add(B); todo.append(B)
    def im(A): return {x for x,y in A}
    def ker(A): return {y for x,y in A if x==0}
    for A in subs:
        for B in subs:
            U = join(A,frozenset((x,(x+y)%N) for x,y in B))
            V = join(A,B)
            assert im(A)&im(B) <= {(u+v)%N for u in ker(U) for v in ker(V)}
    return len(subs), len(subs)**2

for N in (2,3,4,6): print(N,checks(N))
Y={(i,0) for i in range(4)}
Z={(i,2*i%4) for i in range(4)}
D=lambda S: {((2*x)%4,(2*y)%4) for x,y in S}
assert Y&Z==D(Y)==D(Z)=={(0,0),(2,0)}
assert D(D(Y))==D(D(Z))=={(0,0)}
print("single-level carry counterexample verified")
```

No target systems, cryptographic keys, external computations or paid services used.

## Disposition and next bounded obligation

Arc intersection, nilpotent error removal and exact interval/outer measure dimension established **conditional on the explicitly listed abstract cone/geometry interfaces**, by an alternative derivation independent of fine-ball selection. No decisive gap here. Source read is not a kernel check; no claim of Lean build, rank equality, or BSD verification. Next: SpectralMeasure.Defs/Main restriction compatibility (especially exponent-change and period pushforward), then SpectralMeasure.Laws digit inner-product integral and profile order; verify exact assumptions before Witt-action interface. Non-tree seed, ERH and BSD independently unestablished; historical baseline unchanged.
