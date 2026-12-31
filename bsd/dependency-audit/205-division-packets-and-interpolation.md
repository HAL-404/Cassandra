# Audit 205 — division packets, collision deletion, and elliptic interpolation

2026-12-30 Central. Continued audit 204 at §7.5.9 pp.465–466, opening §7.5.10 p.467 of uploaded candidate. Charter, current log and prior proof audit read. PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-read Defs.3.20/3.22, Lemmas 3.21/3.23 pp.40–44, Defs.7.42/7.43. Ordinary geometry and probability arguments below independent; candidate-specific atlas and arithmetic realization remain conditional.

## 1. Exact canonical-height identity before taking standard parts

Historical Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed. 2009, VIII Thm.9.3(a–d), pp.248–249, https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=264 (theorem also checked in searchable full text lines 12195–12218): quadraticity, multiplication by m scales by m², nonnegative, vanishes on torsion. Normalization warning: author explicitly notes some conventions double the height; use the candidate's one fixed theta height consistently across both collision identity and r_i. No factor change from switching conventions is allowed mid-proof.

Let finite symmetric law have weights π_j≥0 summing to one, with mass at z equal mass at −z in the original dyadic module (not merely after quotient by Euclidean nullspace). For r_i=η hhat(z_i)/n and r_ij=η hhat(z_i−z_j)/n, the parallelogram law gives
sum_j π_j r_ij = (η/(2n)) sum_j π_j [hhat(z_i−z_j)+hhat(z_i+z_j)] = r_i+sum_j π_j r_j.
Indeed symmetry permits replacing the first sum by half of it plus its reflected sum, with no independence assumption on z and F. This equality is exact at the internal level if lifts respect negation and probabilities; independently follows from writing quadratic form hhat(z)=Q(z) and sum weighted vectors zero. Canonical height unchanged by torsion T since kT=0 implies k² hhat(z+T)=hhat(kz)=k²hhat(z) for some integer k≥1. Thus distinct translated base points can retain the same height moments even when their exact lifted law no longer symmetric.

Why exact matters: replacing actual r by standard part incurs error e; multiplying by a score B increasing with scale can leave O(Be) nonnegligible (e=1/B). Therefore preserve the identity for the original lifted weights, then use torsion invariance for translated packets. No claim that null vectors in Euclidean quotient automatically preserve the internal equality.

## 2. Ordinary interpolation on genus-one curves — independently proved

For a smooth projective elliptic curve E over algebraically closed field, L a degree-w line bundle, and w distinct points t_1,...,t_w, evaluation H^0(E,L)→direct sum L|_t has kernel H^0(L(−sum t_j)). By Riemann–Roch h^0(L)=w for w>0. Kernel is zero iff degree-zero twist nontrivial; otherwise trivial degree-zero bundle has one-dimensional sections, so rank exactly w−1. By Abel–Jacobi E≅Pic⁰(E), L class is determined by degree and group sum of its divisor. Hence evaluation is invertible iff group sum of the w points differs from the class sum of L. For k-rational points and L defined over k this criterion after algebraic closure descends by linear algebra/base change. No restriction on fields except smooth genus one and rational origin; count of multiplication fibers below also needs separability.

In candidate Lemma 3.21, w=m²/2, L=H(t)+P(p,mt), and claimed class sum is −b−mp. The ordinary slots form a subgroup (preimage of Γ under [D] as in Def.3.10; Γ is subgroup), p ordinary, and b outside that subgroup by auxiliary 5/7 torsion. Thus −b−mp is not ordinary whereas any sum of w distinct slots is. Assuming the Poincaré sign convention and non-ordinary b assertions, every w-slot evaluation is an isomorphism. For any smaller list of k≤w slots choose w−k other distinct slots, possible since core has N=2w points (some may already used), prescribe arbitrary values on full list; restriction to k is surjective. This is exact for ordinary algebraic scalar code. Extension to spectral arrays over k and legal V copies is conditional on candidate matrix realization, height bounds and inverses.

Packet size N=m² follows from deg[m]=m² and separability in characteristic zero; if field char divides m, geometric fiber may have fewer distinct points, so not unconditional. Historical sources: Silverman II Thm.5.4/Cor.5.5, III Prop.3.4/Cor.3.5 (degree-zero principal divisor iff point sum zero), https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf , also III.3 pp.62–63; MIT 18.783 Fall 2025 LectureSlides5 p.18, https://math.mit.edu/classes/18.783/2025/LectureSlides5.pdf (degree and separability). Separately, Lemma 3.21's half-code diagonalization, height-zero row corrections, cardinal section log norm and translation invariance rely on candidate isometric theta frames and Fourier pairings; ordinary Riemann–Roch alone proves none of these height statements.

Independent matrix-height check (opening p.467): for square M with entries in ordinary number field, h(det M)≤log(w!)+sum_{ab}h(M_ab). At finite places bound determinant by max of monomial absolute values ≤product over all entries max(1,|M_ab|); at infinity multiply by w!. If det nonzero, each inverse entry is cofactor/det. Since h(x^-1)=h(x), h(inverse entry)≤2[log(w!)+sum h(entries)], with zero cofactors separately zero. More generally matrix entries form legal family if dimensions and normalized total heights moderate and all chosen determinants nonzero, with uniform bound. This verifies inverse-height arithmetic, not legality of realizing inverse in generalized category.

## 3. Collision masses, explicit error and torsion separation

Candidate Lemma 3.23 (3.8), p.42: weighted sum of local collision depths δ_ab,v equals hhat(t_b−t_a) up to O((1+log L)^C) for fixed C, with exceptional cutoffs included. Given [m]t_a=z_i+torsion and [m]t_b=z_j+torsion, quadraticity yields hhat(t_b−t_a)=hhat(z_j−z_i)/m². Divide by n, put T=ηN, N=m²:
mass_ab = r_ij/T + e_ab, |e_ab|≤C_0(1+log L)^C/n.
For core i=0 write r_0=0, r_0j=r_j. This traces normalization exactly, no extra factor 2 (height convention held fixed). If L grows internally, need uniform bound C_0 across packet/spectral/place indices and aggregate N² error negligible at R, i.e. R^k N²(1+log L)^C/n→0 for every standard k. If only each individual mass has standard-part error zero, the sum over O(N²) pairs need not have it. For r_i finite standard parts, r_ij bounded by 2(r_i+r_j), so total mass before deletion ≤binom(K,2)N²[max r_ij/T+E] for fixed K packets including core, E=C_0(1+log L)^C/n.

At good reduction places of residue characteristic not dividing D, reduction injective on D-torsion implies no two distinct slots differing by D-torsion can both lie in the same reduction class. Source Silverman VII Prop.3.1, p.192 (2009), https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=208 : good reduction and prime-to-residue characteristic explicitly required. At exceptional finite places, formal group bound (VII.3.4 proof p.194 in same edition) shows torsion of exact p^a order in formal disk has normalized parameter valuation ≤v(p)/(p^a−p^(a−1)); mixed order torsion cannot lie in formal disk unless p-primary. Thus a sufficiently small disk contains no nonzero torsion at fixed characteristic, but conversion to candidate metric depth threshold requires its local frames. At archimedean place fixed complex uniformization E(C)=C/Λ: a nonzero D-torsion lift distance to Λ ≥min_{λ≠0}|λ|/D, because D times every representative is a nonzero lattice vector. Combined with smooth local coordinate comparable to distance near O, a depth cutoff O(log D) separates D-torsion. Candidate Lemma 3.23 uses polynomial log threshold and fixed exceptional charts; their exact uniform metric constants and all-place mass errors remain unverified, as do the local transport bounds for rows and translation factors. No ordinary reduction theorem at p|D without such a cutoff.

## 4. Quantitative overlap deletion (proved as an abstract finite probability lemma)

Let K packets each with N sheets, independent uniform translations by full Q-torsion (Q power of two, divides D), with nonnegative collision depths supported on places. Assume for fixed endpoint x, place v, and other sheet t, at most one Q-torsion shift makes depth(x,t+shift)>0. This follows from torsion separation above in ordinary good reduction and from candidate Lemma 3.23 in general; also assume per-place disjointness within each packet. Condition on translations of packets i,j for pair of sheets x,y. Pair mass m_xy is now fixed. A third packet k has N sheets; union bound yields probability ≤N/Q² of collision at v with x, and ≤N/Q² with y. Thus probability that this edge's v-weight is discarded for overlap at either endpoint with any third packet ≤2(K−2)N/Q². Multiply by fixed nonnegative v-depth and sum places to get
E[lost mass for edge | translations i,j] ≤2(K−2)N/Q² × m_xy.
Sum edges and remove conditioning: E total loss ≤2(K−2)N/Q² × M_total_upper.
Even if individual depths depend on translations, this conditional argument suffices; no unjustified independence of edges. Remove all incident overlapping place weights, not one arbitrarily chosen edge; this establishes pairwise disjointness at each endpoint, with double counting only improving upper bound.

Base points collide iff m(shift difference) equals prescribed difference; equation on E[Q] has ≤|ker([m]|E[Q])|≤m²=N solutions. Union bound probability of any base collision p_bad≤binom(K,2)N/Q². If p_bad<1, conditional expected lost mass on the event of distinct bases is ≤E total loss/(1−p_bad) since loss nonnegative. Consequently a particular distinct-base simultaneous translation exists with loss bounded by
2(K−2)N/Q² × M_total_upper/(1−p_bad).
Explicit selection uses finite internal counting and a legal minimizer if applied to candidate. Subtracting the core translation simultaneously from all packets preserves pair differences/depths exactly and restores the original core. Labels must also remain ordinary, and torsion shifts must satisfy candidate divisibility margins involving M,m,Q,D; this is an atlas condition, not implied by probability.

With N≈R², η=1/R, T≈R, r_ij bounded, and aggregate E negligible, M_total_upper=O_K(R³) (N²/T=R³, not O(R)). Therefore total deletion bound O_K(R⁵/Q²), negligible if Q dominates every standard power of R (as claimed by candidate). This conservative power count is essential; using only a fixed pair mass O(1/R) would miss N² pairs. Base collision probability is O_K(R²/Q²). No union bound over number of all places required: integrate weighted mass first. When collision mass is later multiplied by scores up to B and moderate list sizes, arbitrary inverse-power negligibility at R absorbs them if B has required power bound. Finite positive total mass and exact legal expectation are additional candidate hypotheses. If shifts not independent, or torsion separation only holds away from finitely many unweighted places, the same estimate need not hold. Example: translations forced equal can preserve base collisions with probability one; independence is substantive.

## 5. Sampling and threshold identity (ordinary flag lemma, p.466)

Recover H and tests after insertion, apply torsion gate (claimed zero bound) and invert resulting gi to get Ui representing Fi. This uses audits 202/204 and Lemma 3.24 gate cancellation, not proved by packet argument. With cap [−B,B], Wi=(π_i/τ)(Ui−B) lies in [−2Bπ_i/τ,0]. Ai=gi Wi preserves scores if gi length-isometric. Set n_i=ceil(2BTπ_i/τ). Then n_i/T≥2Bπ_i/τ and ≤2Bπ_i/τ+1/T. Sum n_i≤2BT/τ+K; divided by w=N/2 gives ≤4Bη/τ+2K/N=o(1), so n_i≤N and all n_i samples plus one distinct fresh slot fit into ≤w. Ceiling does not destroy coverage. τ standard positive and Bη infinitesimal are required; if τ allowed to shrink with R, count need not fit.

For a split or arbitrary ordinary filtration A with scores in [−L,0], define D(q) score 0 on upper cut A_q and −1 on quotient. For any second flag Z, pairing bilinear in their common-apartment score coordinates (for two ordinary vector-space flags a common adapted basis exists). A score x∈[−L,0] gets −1 precisely when q>x, except measure-zero endpoints. Hence integral over q∈[−L,0] of record score equals x. Coordinatewise integrate to obtain L E_q< D(q),Z >=<A,Z>. Here L=n_i/T, factor n_i independent thresholds and division by T recover expected full weight. If L=0, all A scores zero and empty record distribution can be omitted; candidate π_i>0, B,T>0 so n_i≥1. For a finite flag law no analytic measurability obstacle: q only chooses finite cut intervals. This equality requires Z fixed independent of q, or conditioned on other data with q still uniform. Counterexample to direct use for random Z(q): one-dimensional A score −1/2, L=1, Z(q)=1_{q>−1/2}; then E(D(q)Z(q))=−1/2, whereas E(A Z(q))=−1/4. This is why deletion of the record in next subsection is necessary; cannot simply exchange expectation at the random optimizer.

Sampling without replacement: for fixed list of N sheet quantities y_s, expected sum of values at n_i uniformly selected distinct sheets is (n_i/N)sum y_s from inclusion probabilities; variance correction is not used here. When y_s depends on chosen sample this equality may fail; next task needs conditional cavity comparison, not only uniform marginal selection.

## 6. Exact bounded verification

Toy elliptic curve y²=x³+5x+1 over F29, nonsingular, 32 rational points, all 16 points of E[4] rational, P=(0,1) outside E[4]. Degree-eight line L=O(7[O]+[P]), group sum P; basis 1,x,y,x²,xy,x³,x²y,(y+1)/x: first seven have pole at O of distinct orders 0,2,3,4,5,6,7, last has simple pole at P and no pole at −P (numerator vanishes, denominator simple) and at most simple pole at O. At O in frame t^7 with t=−x/y, x²y evaluates to −1 and others zero. All 12,870 subsets of eight of 16 E[4] slots have rank eight. Negative control degree-eight O(8[O]), same first seven and x⁴, at O frame t^8 gives x⁴=1; all 12,870 subsets checked, 822 sum-zero subsets rank seven, rest rank eight. This is actual matrix rank, not only a test of divisor sums, and confirms necessity of auxiliary class separation. Finite field arithmetic geometry model only, no security target.

Additional exact checks: 1,600 finite torsion-translation counts in (Z/QZ)^2 with Q=4,8,16 and m=2,4; 18,225 symmetric quadratic-height identities in toy rational positive definite form (not computed Néron–Tate heights); 6,615 threshold-integration cases with ordinary two-dimensional flags, both same and distinct upper lines. Total 52,180 parameter cases (including 25,740 rank cases). No floating-point error; no Lean run.

```python
from itertools import combinations, product
from fractions import Fraction as F
p=29; A=5; B=1
assert (4*A**3+27*B**2)%p
pts=[None]+[(x,y) for x in range(p) for y in range(p) if (y*y-x**3-A*x-B)%p==0]
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;X,Y=Q
    if x==X and (y+Y)%p==0:return None
    l=((3*x*x+A)*pow(2*y,-1,p) if P==Q else (Y-y)*pow(X-x,-1,p))%p
    z=(l*l-x-X)%p
    return z,(l*(x-z)-y)%p
def mul(k,P):
    R=None
    while k:
        if k&1:R=add(R,P)
        P=add(P,P);k//=2
    return R
G=[P for P in pts if mul(4,P) is None]
P=(0,1);assert len(pts)==32 and len(G)==16 and P not in G
def row(Q,good):
    if Q is None:return [0,0,0,0,0,0,-1,0] if good else [0,0,0,0,0,0,0,1]
    x,y=Q
    return [1,x,y,x*x,x*y,x**3,x*x*y,(y+1)*pow(x,-1,p) if good else x**4]
def rank(a):
    a=[[v%p for v in r] for r in a];k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        a[k]=[x*pow(a[k][j],-1,p)%p for x in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]
            a[i]=[(x-c*y)%p for x,y in zip(a[i],a[k])]
        k+=1
    return k
mds=bad=0
for S in combinations(G,8):
    s=None
    for Q in S:s=add(s,Q)
    assert rank([row(Q,True) for Q in S])==8
    r=rank([row(Q,False) for Q in S])
    assert r==(7 if s is None else 8)
    mds+=1;bad+=r==7
# Abstract torsion-translation count, local coincidence in a group with injective Q-torsion.
collision=0
for q,m in ((4,2),(8,2),(8,4),(16,4)):
    T=list(product(range(q),repeat=2));H=list(product(range(0,q,q//m),repeat=2))
    for x,y in product(T[::max(1,q//2)],repeat=2):
        hits=sum(any(((y[0]+s[0]+t[0])%q,(y[1]+s[1]+t[1])%q)==x for s in H) for t in T)
        assert hits==m*m
        # Base-point collision under multiplication by m.
        hits2=sum(((m*(y[0]+t[0]-x[0]))%q,(m*(y[1]+t[1]-x[1]))%q)==(0,0) for t in T)
        assert hits2==m*m
        collision+=1
# Symmetric finite quadratic-height laws, with a free torsion coordinate ignored.
height=0
def h(z):x,y=z;return 2*x*x+2*x*y+3*y*y
for z,u,v,w1,w2 in product(product(range(-2,3),repeat=2),product(range(-1,2),repeat=2),product(range(-1,2),repeat=2),range(1,4),range(1,4)):
    J=[u,(-u[0],-u[1]),v,(-v[0],-v[1])]
    W=[F(w1,2*(w1+w2))]*2+[F(w2,2*(w1+w2))]*2
    assert sum(w*h((z[0]-j[0],z[1]-j[1])) for w,j in zip(W,J))==h(z)+sum(w*h(j) for w,j in zip(W,J))
    height+=1
# Two-dimensional split pairings: matched high lines versus distinct lines.
def pairing(A,Z):
    lo,hi,j=A;x,y,k=Z
    return lo*x+hi*y if j==k else lo*y+hi*x
threshold=0
for lo,hi,j,x,y,k,n in product(range(-4,1),range(-4,1),range(3),range(-2,3),range(-2,3),range(3),range(1,6)):
    if not -n<=lo<=hi<=0 or x>y:continue
    # Integrate on [−n,0] by exact unit intervals; boundaries measure zero.
    accum=0
    for t in range(-n,0):
        q=F(2*t+1,2)
        # record score 0 on cut, −1 on quotient
        D=(0,0,j) if q<lo else (-1,0,j) if q<hi else (-1,-1,j)
        accum+=pairing(D,(x,y,k))
    assert accum==pairing((lo,hi,j),(x,y,k))
    threshold+=1
print("curve points",len(pts),"mds subsets each model",mds,"negative-control deficient",bad)
print("collision counts",collision,"height identities",height,"threshold integration",threshold)
print("total",2*mds+collision+height+threshold)
```

## 7. Disposition and next task

Independent genus-one interpolation criterion, exact height-moment identity, collision overlap probability with corrected aggregate bound O(R⁵/Q²), matrix inverse height bounds and threshold integral proved under explicit ordinary assumptions. Conditional reconstruction §7.5.9 completed. Candidate's arithmetic collision depths, torsion metrics, integral/legal matrices, atlas row transport, representative recovery and generalized category remain prerequisites. Next §7.5.10 pp.467–469 onward: random vs deterministic centered-code optimizer, sign averaging/splitting, core pairing normalization, deletion trace and fresh-sheet cavity estimates (Def.7.44); then collision degree gains and (7.7). No decisive global contradiction; all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Historical baseline unchanged.
