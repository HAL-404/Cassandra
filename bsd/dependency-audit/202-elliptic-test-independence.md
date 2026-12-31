# Audit 202 — elliptic test independence and the degree-two pencil comparison

2026-12-30 Central. Continuation of audit 201, §7.5.5 printed pp.458–460 of uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*. SHA256 independently rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read Defs.7.24–26, Lemma 3.19 pp.38–40 and (3.7), reference [46]. Charter, latest log and prior audit read. Historical dependencies below are pre-2026-12-19; this candidate argument is not historical fact.

## 1. Ordinary algebraic geometry: pencil multiplication and evaluation frames (proved)

Let E be a smooth projective geometrically integral genus-one curve with a rational origin over a field k. In characteristic zero (the candidate setting), a degree-two nonconstant rational function u is the ratio of a basis of the sections of L=u*O(1), degree two. Riemann–Roch gives h^0(L)=2 and h^0(L(-P))=1 for any geometric point P; apply after algebraic closure and base change. Thus L is globally generated. A nontrivial degree-zero bundle has no nonzero section: its effective zero divisor would have degree zero, so the section would trivialize it. All assertions apply to line bundles defined over k, not arbitrary non-descended geometric classes.

For degree-two L,M with distinct classes, evaluation of the basis of L gives 0→L^(-1)→O_E^2→L→0, with kernel identified by determinant (or locally by the pair of sections). Tensor by M (locally free), then take H^0. The multiplication map H^0(L)⊗H^0(M)→H^0(L⊗M) has kernel H^0(M⊗L^(-1))=0. Both spaces have dimension four, hence it is an isomorphism. If L=M the kernel has dimension one and rank is three, so distinctness is essential; e.g. the functions 1,u,u,u² cannot give four independent sections. The finite field test below also witnesses this failure. No need to invoke a separate surjectivity of H^1.

For finite grid G of k-points where u,v finite and nonzero, write u=s1/s0 and v=t1/t0, with both pairs basis and s0,t0 nowhere zero on G. For each point, multiplication by s0t0 gives a frame for L⊗M. If L'⊗M'≅L⊗M over k, choose such an isomorphism: the four evaluated products are related by an invertible constant 4x4 matrix over k and one nonvanishing scalar per grid point arising from the ratio of frames. For any cut U stable under k-scalar linear combinations, expansion W(U;u,v)=U+uU+vU+uvU is therefore carried to the analogous W for the second pair by an invertible common spectral multiplier. In an ordinary vector space decomposed by grid points this preserves dimension, regardless of repeated points or linear dependence among the evaluated sections. In the candidate category the required frame multiplier must be a legal length-preserving automorphism; evaluate all coefficients in k, bounded-degree formulas, and verify moderate and uniform heights. The equality of frame classes alone is insufficient without this action hypothesis.

Every degree-two k-line bundle admits a basis of sections individually nonzero on G if k is infinite: each point excludes one proper linear subspace, and choose one section outside their finite union, then another avoiding the union and the first span. For an internally finite grid the quantitative root-count construction below is needed, and supplies an explicit scalar candidate rather than appealing to external infinity alone.

Historical sources independently checked: Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed. 2009 (candidate [46]), II Thm.5.4, Cor.5.5(c), Example 5.7: https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf ; author metadata https://www.math.brown.edu/johsilve/AECHome.html . Basepoint-free pencil trick, Schreyer-hosted algebraic geometry text §8.7 Lemma 8.7.7, https://www.math.uni-sb.de/ag/schreyer/images/PDFs/teaching/ws1617ag/book.pdf#page=384 (2016–17 hosting); independent derivation above. ACF model completeness from quantifier elimination, Theorems 3.5 and 4.3 in 2007 UChicago notes https://www.math.uchicago.edu/~may/VIGRE/VIGRE2007/REUPapers/FINALFULL/Ford.pdf ; this applies to embeddings of algebraically closed fields of the same characteristic, not automatically to the non-algebraically closed field k.

## 2. Patch avoidance and leakage bound (proved for ordinary cuts)

For a rational test finite on G, composition with the elliptic group law is regular on its finite locus in the affine coordinate domain (subtract b first, so individual coordinate points avoid infinity). In a finite-type ordinary variety this locus is quasi-compact; choose finitely many polynomial pairs (N_i,D_i), i=0,...,d, with identity N_i=D_i u on that locus and at every grid point some D_i nonzero. The equality extends across the zeros of D_i by regularity and density on the integral domain. For a finite patch identity expressed over k, transfer to an algebraically closed extension of an algebraic closure of k follows from ACF elementary embedding; in particular all patch identities and covering statements remain true. This does not independently show the candidate's atlas embeds k or supplies legal evaluation arrays.

For each grid point g, polynomial ∑t^i D_i(g) is nonzero, has degree≤d, excludes ≤d scalar choices. Thus any d|G|+1 distinct candidates contain one t making the denominator nonzero everywhere. Numerator ∑t^i N_i gives the same values after dividing. If u nonzero on G then numerator is also nonzero. For candidate G=E[M]^r, |G|=M^(2r) in characteristic zero, choose a positive internal integer t≤1+dM^(2r). Explicit ln t≤ln(1+d)+2r ln M for M≥1. For fixed standard d,r, this is moderate normalized height if ln M/n is moderate, and internal integer enumeration is legal. Same count gives nonvanishing sections of a pencil: use t for s0+t s1, adding one excluded t to avoid proportionality to a first chosen section. Model completeness alone does not produce this small-height choice.

Let V ordinary finite-dimensional, cut U, arbitrary linear T, define r_T(U)=rank(U→V/U, x↦Tx+U). This equals dim U−dim(U∩T^(-1)U); for invertible T equals dim(U+TU)−dim U, also r_(T^-1)=r_T. For sum, intersect the two kernels of defect maps; codimension ≤sum; for product TS restrict first to x∈U with Sx∈U and then impose Sx in ker defect of T: at most r_S+r_T conditions. This proves subadditivity even for singular intermediate polynomial terms (important: an intermediate monomial sum may vanish in some grid components). Scalar multipliers have zero leakage on k-invariant cuts. For polynomial P in m elementary multipliers a_i, express as sum of monomials; then r_P(U)≤∑_i C_i(P)r_ai(U), where C_i(P) is the sum of exponents in its nonzero monomials. For P/Q with numerator and denominator invertible on G, add the bounds for P and Q. If expressions have total degree≤D and at most T monomials each, r_(P/Q)≤2DT∑_i r_ai. Coordinates X,Y after subtracting b are polynomials in the basic pair by (3.7), using nonzero scalar 2Y(2b), so fixed composite test has finite leakage bound. This establishes the finite-cost inequality on a simultaneous recovery, conditional on ordinary algebra transfer and legal arithmetic arrays; the constants for a fixed test need not be uniform across growing families. For l=0 the direction evaluates a constant and has zero leakage on invariant cut; above pencil argument still works via frames even if all evaluations coincide.

## 3. Independence of relaxed costs (conditional reconstruction, pp.458–459)

Write J_u(F)=inf over representatives of st(d1(F~,uF~)/(4η)), and r_u(U)=dim(U+uU)−dim U. Layering gives fine J as integrated gain of expansion divided by 2η; this uses equal length of U and uU. Fixed cap B gives d²≤2B d1. On any representative with bounded first fine cost, first expansion and first intersection are each within O(η) d1, so represent the same limiting flag provided Bη infinitesimal. For any pair u,v, the total normalized two-expansion gain has lower bound J_u+J_v (in standard part). If the first gain is unbounded, the lower bound is automatic by nonnegativity. No need to assume the expanded cut itself is a recovery.

On simultaneous recovery of u and v, their commutation implies r_v(uU)=r_v(U). For arbitrary invertible v, r_v is submodular: dim((U+W)+v(U+W)) is the dimension of the sum of U+vU and W+vW, and (U∩W)+v(U∩W) is contained in their intersection; subtract modular identity for dim. Thus r_v(U+uU)+r_v(U∩uU)≤2r_v(U). Both join and meet represent the same limit, so each normalized fine gain has standard part≥J_v. Their sum is ≤2J_v, hence both attain J_v, and total gain is J_u+J_v. Quantitative version if the original recovery's v cost is ≤J_v+δ and meet cost ≥J_v−ε, then join cost ≤J_v+2δ+ε; the lower bounds at finite precision must be supplied separately. This avoids assuming recovery is invariant under arbitrary operations.

For two distinct-class pairs with the same sum, compare gains on a simultaneous invariant recovery for the first pair and then for the second. Section 1 shows identical total gains on each fixed invariant representative; the lower bounds and attained equality show equality of sums of relaxed costs. For same-class tests pair them with a third class distinct from that class to deduce equality within each class; write j(A)≥0 for its finite cost. In the torsor Pic²(E), for D in Pic⁰(E), choose C avoiding A+D and A−D to compare pairs (A+D,C) and (A,C+D). Then j(A+D)−j(A)=j(C+D)−j(C). For any two A choose the same C excluding at most four points; enough classes exist from the dyadic torsion claimed in the atlas. In fact only more than four classes are required and no unbounded order is needed for this functional step. The increment is constant c_D. Iterate n∈Z: j(A+nD)=j(A)+n c_D. Nonnegativity for all integer n forces c_D=0 (if D torsion this also follows by periodicity). Transitivity of Pic⁰ on Pic² yields one constant cost for all degree-two u in the fixed direction. No inference from ordinary Riemann–Roch directly to BSD.

## 4. Three-class recovery and uniformity (pp.459–460)

On one invariant simultaneous recovery for three distinct classes A1,A2,A3, any pair among them has optimal two-expansion total. For arbitrary test of class A, at least one of the three pair sums S differs from 2A (pair sums distinct by cancellation). Choose the complementary degree-two class S−A; it differs from A. Choose an admissible test of that class as in §1–2. The total gain on the original representative is the same as for the already recovered pair; the two lower bounds add to that total, so first expansion for the given test exactly recovers its cost. This proves recovery of every fixed test on the same representative without countable intersection or uncountable repeated proximal steps. Two chosen reference classes alone would not give this argument at A with 2A equal to their sum.

Candidate chooses basic pole divisors 2[b],2[−b],2[2b]; Pic² classes correspond to 2b,−2b,4b. Pair differences are 4b,2b,6b, nonzero if order exceeds six and is prime to six. Also order(2b)=order(b) for odd order. Lemma 3.19 p.38 and proof pp.39–40 assert the zero two-sided bounds for basic tests; with 2b as shift this yields third X(p−2b)−X(4b) subject to same torsion nonvanishing and local bounds. Algebraic distinctness verified; arithmetic atlas/local-height bounds and substitution uniformity are not independently verified here. The argument needs simultaneous finite-test recovery on invariant cuts from audit 201, with height recovery for the three zero-bound reference tests. Arbitrary degree-two tests need not preserve height; for pair comparison only simultaneous cost recovery is used. The fine proximal minimizer of Thm.7.29 then agrees for either test if it is regular and all required recoveries and competing representatives are legal (audit 201). No independent proof of the full minimizer claim in the arithmetic category.

For a legal internal family, uniform infinitesimal error follows if one can choose an internal maximizing index for each error measure, and that selected test is still defined over k with standard degree two and admissible bounds. Pointwise external convergence without this hypothesis is insufficient (example errors e_(n,i)=1 for i=n, 0 otherwise, every fixed i tends to zero but maxima remain one). No silent uniformization from ordinary pointwise estimates.

For growth on p.460, the polynomial leakage lemma gives O(j^6) times coordinate leakage if degree O(j²) and O(j⁴) monomials, numerator and denominator separately. This supplies the claimed error O(η j^6) times the B-moderate factor, with η=1/R and j=O(R^(1/10)), i.e. O(R^(-2/5)); cap B contributes an additional B factor for d². The power gap B≪R (p.451) makes any fixed standard power B negligible against any fixed positive power of R. Actual comparison polynomial degree, height and number-of-gates bounds, moderate list sums, and legal partial products are separate prerequisites, not proved by leakage estimate.

## 5. Exact bounded tests

Ordinary toy elliptic curve y²=x³−x+1 over F101, discriminant nonzero, 100 points including origin by enumeration. Select first 24 lexicographic affine points. Test translated abscissas with finite nonzero entries. For 276 unordered shift pairs, evaluation rank equals four when classes 2A and 2B differ, rank three for five equal-class pairs. For 332 distinct-class pairs of pairs with same group sum, nonvertical chord frame ratio squared identifies the spans: div(line_AB/line_CD)=[A]+[B]−[C]−[D] because same third intersection, so its square adjusts double pole divisor from pair AB to CD. Tested on 28,864 total grid rows; no vacuous rank tests. Also exhaustive 116,964 ordered pairs of nonzero polynomials degree≤2 over F7, each avoiding ≤2 candidates, with common good t in {0,...,4}; and 2,590 ordinary leakage inequalities (all linear endomorphism pairs of F2² and five cuts, plus inversion for invertible maps). Total 120,162 parameter checks (grid rows not added to prevent double counting). Exact integer field arithmetic; no numerical error, no Lean run. Toy arithmetic geometry only, no cryptographic target.

Reproduce with Python 3 (standard library):
```python
from itertools import combinations, product
from collections import defaultdict
p=101
def inv(x): return pow(x%p,-1,p)
def neg(P):return None if P is None else (P[0],-P[1]%p)
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A; X,Y=B
    if x==X and (y+Y)%p==0:return None
    m=((3*x*x-1)*inv(2*y) if A==B else (Y-y)*inv(X-x))%p
    z=(m*m-x-X)%p
    return z,(m*(x-z)-y)%p
def line(A,B,P):
    x,y=A; X,Y=B
    m=(Y-y)*inv(X-x)%p
    return (P[1]-y-m*(P[0]-x))%p
def f(A,P):
    Q=add(P,neg(A))
    return None if Q is None else Q[0]
def rank(rows):
    a=[list(r) for r in rows]; k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[i],a[k]=a[k],a[i]
        a[k]=[x*inv(a[k][j])%p for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                c=a[i][j];a[i]=[(x-c*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
def row(A,B,P):
    u,v=f(A,P),f(B,P)
    return (1,u,v,u*v%p)
pts=[(x,y) for x in range(p) for y in range(p) if (y*y-x**3+x-1)%p==0]
assert (4*(-1)**3+27)%p!=0
S=pts[:24]
groups=defaultdict(list)
pencil=equalclass=frame=rowschecked=0
for A,B in combinations(S,2):
    grid=[P for P in pts if f(A,P) not in (None,0) and f(B,P) not in (None,0)]
    r=rank([row(A,B,P) for P in grid])
    distinct=add(A,A)!=add(B,B)
    assert r==(4 if distinct else 3)
    pencil+=1;equalclass+=not distinct
    if distinct and A[0]!=B[0]:groups[add(A,B)].append((A,B))
# Same-sum frames with nonvertical chords.
for G in groups.values():
    for (A,B),(C,D) in combinations(G,2):
        grid=[P for P in pts if all(f(Q,P) not in (None,0) for Q in (A,B,C,D)) and line(A,B,P) and line(C,D,P)]
        L=[];R=[]
        for P in grid:
            h=(line(A,B,P)*inv(line(C,D,P)))**2%p
            L.append(tuple(h*x%p for x in row(A,B,P)))
            R.append(row(C,D,P))
        assert rank(L)==rank(R)==rank([l+r for l,r in zip(L,R)])==4
        frame+=1;rowschecked+=len(grid)
print("curve points",len(pts)+1,"pencil checks",pencil,"same-class cases",equalclass,"frame checks",frame,"evaluation rows",rowschecked)
# finite grid polynomial avoidance, every nonzero polynomial over F7 of degree <=2
q=7
polys=[c for c in product(range(q),repeat=3) if any(c)]
bad=[{t for t in range(q) if sum(c[i]*t**i for i in range(3))%q==0} for c in polys]
assert max(map(len,bad))==2
checks=0
for A,B in product(bad,repeat=2):
    assert len(A|B)<=4 and any(t not in A|B for t in range(5))
    checks+=1
print("avoidance",checks)
# all linear endomorphisms of F2^2 and its five subspaces
V=frozenset(range(4));Z=frozenset({0})
subs=[Z,V]+[frozenset({0,i}) for i in (1,2,3)]
maps=[(0,a,b,a^b) for a,b in product(range(4),repeat=2)]
def dim(U):return len(U).bit_length()-1
def leak(T,U):return dim(U)-dim(frozenset(x for x in U if T[x] in U))
checks=0
for U,T,W in product(subs,maps,maps):
    assert leak(tuple(a^b for a,b in zip(T,W)),U)<=leak(T,U)+leak(W,U)
    assert leak(tuple(T[W[x]] for x in range(4)),U)<=leak(T,U)+leak(W,U)
    checks+=2
for U,T in product(subs,maps):
    if len(set(T))==4:
        I=tuple(T.index(x) for x in range(4))
        assert leak(T,U)==leak(I,U)
        checks+=1
print("leakage inequalities",checks)
```

## 6. Disposition

Independently proved ordinary pencil trick, evaluation-frame comparison, finite patch selection and general leakage lemma; reconstructed test-independence and three-class recovery conditionally, including explicit uniformity and error-scale requirements. This is new local progress, not a proof of the generalized category or Thm.7.29. Next §7.5.6 pp.460 onward, Def.7.37 Freyd category, pointwise kernels/cokernels, length from clipped degree, and subsequent arithmetic reductions before interpolation (7.7). Check citation [17] and [34, §7.5]. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Historical baseline untouched; no decisive global contradiction.
