# Audit 168 — Moreau envelope, binary layers and polynomial maximization
2026-12-29 Central. Continuation of audit 167. Read repository charter, current log and preceding audit before edits. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Definition 5.15, Proposition 5.16 p.318; proof §5.3.5 pp.329–332. Historical baseline through 2026-12-18 untouched. All model-dependent statements below are implications, not evidence that the pool itself exists.

## A. Penalty and layer objective
Assume a modular finite-length subobject calculus (length normalized to 1 on the carrier), an automorphism T, legal flag pair laws/apartments, CAT(0) segments and internal grids. For a cut I, leakage j(I)=|I|-|I intersect T^{-1}I|=|TI+I|-|I|. The map I->TI+I preserves joins and sends meet into meet; length modularity implies its length submodular, hence j submodular. Integrate at thresholds, so J=alpha times leakage is nonnegative, shift invariant and submodular under meet/join. Convexity requires the assumed rectangle interpolation law: the sum of images of the interpolated cuts is contained in the corresponding interpolated sum flag cut, and integrated trace is affine. For automorphism, |TI|=|I|, so J=alpha d1(Tz,z)/2. Clamping scores to center bounds decreases d2 and displacement (scalar clamp 1-Lipschitz in each pair-law apartment). Monotone rounding on grid h alters every score ≤h and hence d2 ≤h, d1≤h. J changes ≤alpha h by triangle/isometry; squared penalty changes ≤(2R+h)h/(2tau) if starting distance ≤R. For both center and competitor rounded, use 2h instead. With tau>0 at P, its inverse and alpha moderate at P; h=1/s makes these errors negligible at P.

After multiplying the objective by tau, maximizing <z,x>-tau J(z)-||z||²/2 is equivalent. For grid gaps of width h_j and midpoint b_j, flag z has nested upper cuts I_j; layer expansion of trace, pairing and integrated leakage gives constant-bottom value plus sum h_j L_bj(I_j), where L_b(I)=<I,x>-tau J(I)-b|I|. Pairing with center equals its bottom score times |I| plus nonnegative score gaps times intersections with its nested cuts. Thus L_b is supermodular (length modular, intersection length with fixed cut supermodular). Norm term is exact: integral of t over each gap equals h_j b_j.

### Approximate nesting lemma (independent)
Write f_b=g-b ell with g supermodular and ell increasing modular. Given b<b', candidate V within e' of optimum for f_b', and arbitrary U,
f_b(U join V)-f_b(U) >= f_b(V)-f_b(U meet V) >= f_b'(V)-f_b'(U meet V) >= -e'.
Hence for a list of individual e_j-optimizers set W_j=join of all I_k with k>=j, no circular dependence on W_{j+1} optimum. Then error of W_j at b_j ≤sum_{k>=j} e_k, by adjoining each ORIGINAL I_k once. Total integrated deficit ≤W M e for range W, M gaps, max e. The candidate takes e=s^-4, M≤s² (P-moderate W, grid spacing 1/s), so integrated deficit ≤W s^-2, negligible at P; division by tau preserves negligibility. No assumption that individual maximizers already nested. Classical comparison: D.M. Topkis, *Minimizing a Submodular Function on a Lattice*, Operations Research 26(2) (1978) 305–321, DOI 10.1287/opre.26.2.305, abstract at https://ideas.repec.org/a/inm/oropre/v26y1978i2p305-321.html confirms isotone parametric optimal solutions under conditions. The above finite-error argument is self-contained and does not invoke the full classical theorem or its existence hypotheses.

## B. Doubled carrier and symmetry
Given original V, |(V⊕V) intersect graph T|=|V intersect T^{-1}V| by projecting graph onto first coordinate. On doubled carrier length 2, replace |V| by |U|/2 and pairing intersections by half doubled center intersections, leaving graph intersection unhalved in leakage. Every term is linear in |U| or a nonnegative coefficient times |U intersect A|. Average over the finite signed permutation group of two coordinates (at most 8 actions), all terms retain these signs; every V⊕V fixed and score unchanged there. Choose normalization K>=1 and >=sum of positive coefficients (P-moderate) and distribute unused probability to zero subobject. Then divided score equals L(U)=h |U|-E|U mod A|, with h a linear coefficient after rewriting intersection length as |U|-|U mod A|. If h<=0, zero maximizes; if h>=1, full maximizes since loss increment on inclusion is bounded by length increment, by quotient image exactness. Clip h to [0,1] internally and include both trivial candidates; do not test residue sign via inaccessible real comparison.

For invariant score F with supremum B (need not attained), let U have F(U)>=B-e. Each translate has same score. Supermodularity and F(meet)≤B imply F(join(U,V))≥F(U)+F(V)-B. Induction gives F(orbit join)≥B-qe, q<=8 distinct translates; approximate max not assumed exact. Strict invariance of join follows by group closure. Since sign S1 changes first coordinate, (1-S1)=2P1; under invertibility of 2 and scalar stability, P1U⊂U, similarly P2, whence U=P1U⊕P2U; swap invariance identifies projected cuts. This requires characteristic not 2 or the explicit odd-unit condition in strict category. Counterexample in F2²: diagonal span(1,1) invariant under signed swaps but not a coordinate double; signs are identity. This is a necessity example, not a violation of the manuscript's odd-unit hypothesis. A finite join of at most eight candidates gives original-carrier error <=8e; all group actions and joins must be legal in families.

## C. Polynomial evaluation lemma (independently reconstructed)
For any finite-length carrier W0 of length d (manuscript d=2), assume polynomial coefficient arrays exist, integer evaluation matrices legal, every nonzero j-i for evaluation indices up to N acts invertibly and preserves all tested subobjects; require scalar action both ways, not just nonzero integer as symbol. Let A_i independent drawn test cuts of W0, B_i independent Bernoulli(h), initial degree bound D0 uniform on 1..M independent of draws. Current bound D_i=D0+sum_{j<=i}B_j. P_i space of polynomials of degree <D_i satisfying evaluations at j<=i in A_j; X_i possible values at i before imposing A_i, using enlarged bound D_i. Let P_i^- be enlarged coefficient space satisfying only earlier tests.
- Imposing A_i gives exact quotient length |X_i mod A_i|: rank of evaluation followed by quotient map. If B_i=0, P_i^-=P_{i-1}. If B_i=1, the kernel of evaluation at i in P_i^- is isomorphic to P_{i-1} by multiplying by (T_var-i). Indeed polynomial division by this monic linear term is a coefficient identity; at earlier point j, multiplication by j-i is invertible and preserves A_j both ways. So |P_i^-|-|P_{i-1}|=|X_i|. Thus potential change actually EQUALS B_i|X_i|-|X_i mod A_i| under exact hypotheses; an upper inequality suffices for comparison.
- A_i independent of X_i. B_i not independent of X_i, so replacing B_i by h unconditionally is invalid. Fix past constraints and increments, let a0,a1 be means of |X_i| over D0 for B_i=0,1. These averages range over the same integer interval translated by one; telescoping cancels all but endpoints, |a1-a0|<=d/M. Therefore conditional mean of (B_i-h)|X_i| is h(1-h)(a1-a0), absolute <=d/(4M), which sharpens manuscript d/M. Expected increment <=E L(X_i)+d/(4M).
- For any candidate U, restrict all final coefficient entries to U. Evaluations lie in U, so length of image in sum of W0/A_i bounded by sum |U mod A_i|, giving |P_N|>=D_N|U|-sum |U mod A_i|. Expectation >=N L(U)+E(D0)|U|>=N L(U). Initial potential E|P0|=d(M+1)/2≤dM. Thus
sup_U L(U) <= max_{i,paths} L(X_i)+ d/(4M)+ d(M+1)/(2N).
This improves endpoint constants, and the manuscript's looser d/M+dM/N follows. No global maximizer required on LHS. For N=ceil(s^20), M=floor(sqrt N), normalized error O(s^-10); restore K moderate at P (so K=o(s) under register gap) and obtain error ≤s^-8 for sufficiently separated scales, then orbit join and nesting error vanish at P. Use all paths in the alphabet; existence of internal maximum/selector still legality assumption, not consequence of finite probability calculus. If h is outside [0,1], include trivial optima from B.

The scalar unit requirement is material: over F2 take past point 1, current point 3, previous bound 1 and earlier A1=0. Old constant solution is zero; after bound increases to 2, multiples of T_var-1 satisfy the old constraint and evaluate to zero also at 3. New evaluation kernel has dimension 1 although old solution has dimension 0. Therefore exact increment identity can fail for repeated points mod p. This is excluded by candidate crossing-prime gap and main-slot scalar rule if those are valid.

### System size and comparison
Each X_i is image of a kernel of explicit polynomial evaluation/quotient equations; membership in A_j may be encoded by a fresh copy of predicate and witnesses. Coefficient i^k bit size O(N log N) since k≤M+N; repeated doubling/addition of scalar matrices and explicit occurrence counts give polynomial in N, M, log N (e.g. O(N(M+N)^2 log N) scalar additions for N evaluations). This is s-moderate, even though NUMBER of all paths may grow exponentially; log path count O(log M+N(1+log alphabet_size)) is s-moderate for s-moderate alphabet. Need actual joint legal scalar representatives, finite sums/expectations, selector and uniformity over paths. On two spaces with matching normalized PP lengths at s, every described X_i, quotient length and pairing intersection has matching score at s uniformly *provided* internal maximal-violation selector is legal. Then maxima over common paths match at s, trivial candidates included. After multiplying moderate-at-P coefficients and summing gap lengths, comparison holds at P; arbitrary maximizers need not be individually identified. This completes the numerical reduction, not the construction of legal spaces.

## D. Moreau minimizer consequences (p.332)
With grid and attained internal candidate at negligible excess, W_j yields an actual F-flag whose residue minimizes H. Uniform internal choice makes dependence legal only under selector premise. CAT(0) strong convexity of d² yields variance H competitor excess >=d²(z,w)/(2tau) exactly by testing segment and taking arbitrary positive step small, hence unique residue w. Convex J and joint convexity squared distance give convex H; sqrt(2tau H) Lipschitz by triangle in pair (sqrt(2tau J(w)), d(x,w)) and swap x,y. Order contraction/trace, hinge and d1 contraction via submodular sorting and shift invariance, as independently derived in audit 166, now with tau J in place of lift cost and common carrier. Equivariance for any commuting length-preserving automorphism S follows by transforming minimizing objective; hence d1(P_H(x),S P_H(x))=d1(P_H(x),P_H(Sx))≤d1(x,Sx). No assertion of commutativity for arbitrary transformations.

## E. Dependency evidence
Fresh check of candidate [34] pinned https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex lines 12087–12295: definition 2c:leakage, joint submodularity via join/meet, integrated convexity by rectangle inclusion and affine traces, d1 Lipschitz and half-displacement equality for automorphism. These arguments assume its legal length calculus, not unrestricted category arithmetic. Historical/classical comparator for monic factor identity: Stacks Project Lemma 15.21.1 https://stacks.math.columbia.edu/tag/052Z uses monic long division by T-alpha; the actual polynomial module identity here is direct (coefficient recurrence) and does not imply categorical legality. Topkis bibliographic comparator independent of newer claims; no use of classical literature to assume the arithmetic model.

## F. Reproducible exact controls
Python 3 standard library; F5² coefficient-vector carrier, 3 evaluation times, initial bound 1 or 2, 3 constraint hyperplanes. Tests use Gaussian elimination mod 5 and rational exact independent path weights. The alphabet lines are kernels of (1,0),(0,1),(1,1); all six lines, zero and full are used in competitor optimum computation. Finite experiment is an algebra control, not a BSD example or external target.
```python
from fractions import Fraction as Q
from itertools import product
p=5; N=3; M=2
# Each A is kernel of one row in F5^2.
A=[(1,0),(0,1),(1,1)]
def rank(rows,n):
    R=[list(r) for r in rows]; k=0
    for c in range(n):
        j=next((j for j in range(k,len(R)) if R[j][c]%p),None)
        if j is None: continue
        R[k],R[j]=R[j],R[k]
        u=pow(R[k][c]%p,-1,p)
        R[k]=[x*u%p for x in R[k]]
        for j in range(k+1,len(R)):
            u=R[j][c]%p
            R[j]=[(x-u*y)%p for x,y in zip(R[j],R[k])]
        k+=1
        if k==len(R): break
    return k
def row(j,a,d):
    return tuple(pow(j,k,p)*v%p for k in range(d) for v in a)
def constraints(Aseq,d):
    return [row(j+1,a,d) for j,a in enumerate(Aseq)]
def potential(Aseq,d):
    return 2*d-rank(constraints(Aseq,d),2*d)
def image_rank(Aseq,d,i,test):
    R=constraints(Aseq,d)
    return rank(R+[row(i,a,d) for a in test],2*d)-rank(R,2*d)
# U: zero, all six lines, full. Quotient image length for each A.
U=[[]]+[[(1,j)] for j in range(p)]+[[(0,1)],[(1,0),(0,1)]]
def loss(U,a): return int(any(sum(x*y for x,y in zip(v,a))%p for v in U))
paths=steps=0
records=[]
for d0,B,As in product(range(1,M+1),product((0,1),repeat=N),product(A,repeat=N)):
    d=d0; scores=[]
    for i,(b,a) in enumerate(zip(B,As),1):
        old=potential(As[:i-1],d)
        d+=b
        pre=potential(As[:i-1],d)
        xi=image_rank(As[:i-1],d,i,[(1,0),(0,1)])
        loses=[image_rank(As[:i-1],d,i,[aa]) for aa in A]
        post=potential(As[:i],d)
        assert pre-old==b*xi and post==pre-loses[A.index(a)]
        scores.append((xi,Q(sum(loses),len(A))))
        steps+=1
    final=potential(As,d)
    for u in U:
        assert final>=d*len(u)-sum(loss(u,a) for a in As)
    records.append((d0,B,As,scores,final))
    paths+=1
checks=0
for h in map(Q,[0,Q(1,4),Q(1,2),Q(3,4),1]):
    opt=max(h*len(u)-Q(sum(loss(u,a) for a in A),len(A)) for u in U)
    best=max(h*x-l for _,_,_,ss,_ in records for x,l in ss)
    expected=Q(0); err=Q(0); avgL=Q(0); mass=Q(0)
    for d0,B,As,ss,P in records:
        w=Q(1,M*len(A)**N)*h**sum(B)*(1-h)**(N-sum(B))
        mass+=w;expected+=w*P
        err+=w*sum((b-h)*x for b,(x,l) in zip(B,ss))
        avgL+=w*sum(h*x-l for x,l in ss)
    assert mass==1
    assert abs(err)<=Q(2*N,M)
    assert expected>=N*opt
    assert expected<=M+1+avgL+Q(2*N,M)
    assert best<=opt<=best+Q(2,M)+Q(2*M,N)
    checks+=1
print("polynomial paths",paths,"exact steps",steps,"probability models",checks)
# Signed swap invariance of diagonal in characteristic two, but no splitting.
diag={(0,0),(1,1)}
assert {(y,x) for x,y in diag}==diag
assert {((-x)%2,y) for x,y in diag}==diag and (1,0) not in diag
print("characteristic-two obstruction confirmed")
```
Executed output:
```
polynomial paths 432 exact steps 1296 probability models 5
characteristic-two obstruction confirmed
```
Additional exact F3² lattice and orbit controls:
```python
from fractions import Fraction as Q
from itertools import product
# F3^2 subspaces: zero, four lines, whole.
p=3
O=frozenset({(0,0)})
units=[(1,j) for j in range(p)]+[(0,1)]
spaces=[O]+[frozenset((k*x%p,k*y%p) for k in range(p)) for x,y in units]+[frozenset(product(range(p),repeat=2))]
def dim(U): return {1:0,3:1,9:2}[len(U)]
def join(U,V): return frozenset(((x+a)%p,(y+b)%p) for (x,y),(a,b) in product(U,V))
def orbit(U):
    return {frozenset(((a*(y if sw else x))%p,(b*(x if sw else y))%p) for x,y in U) for sw,a,b in product((0,1),(1,2),(1,2))}
def J(U): # signed-swap invariant averaged intersection with graph(identity)
    return sum(dim(U & V) for V in orbit(spaces[2]))*Q(1,len(orbit(spaces[2])))
n=m=0
for c in map(Q,[-2,-1,Q(-1,2),0,Q(1,2),1,2]):
    score=lambda U: J(U)+c*dim(U)
    opt=max(map(score,spaces))
    for U,V in product(spaces,repeat=2):
        assert score(U)+score(V)<=score(join(U,V))+score(U&V)
        n+=1
    for U in spaces:
        e=opt-score(U)
        W=O
        for V in orbit(U): W=join(W,V)
        assert opt-score(W)<=len(orbit(U))*e
        assert W in (O,spaces[-1])
        m+=1
# Nested maximizers on a supermodular lattice with a linear trace parameter.
k=0
for b0,b1 in product(map(Q,[-1,0,Q(1,2),1,2]),repeat=2):
    if b0>=b1: continue
    f=lambda U,b: J(U)-b*dim(U)
    best0=max(f(U,b0) for U in spaces)
    best1=max(f(U,b1) for U in spaces)
    for U,V in product(spaces,repeat=2):
        e0=best0-f(U,b0);e1=best1-f(V,b1)
        assert best0-f(join(U,V),b0)<=e0+e1
        k+=1
print("supermodularity",n,"orbit closure",m,"nesting",k)
```
Executed output:
```
supermodularity 252 orbit closure 42 nesting 360
```
All assertions passed, zero floating-point rounding error; no Lean run. Counts are loop-case counts, not independent proofs. Counterexamples excluding bad characteristic/evaluation collision are assumption-necessity diagnostics.

## G. Status
Conditional reconstruction of Proposition 5.16 pp.329–332 completed, including sharper endpoint averaging error and exact increment under explicit units, nesting/orbit bounds and comparison. Still unresolved: existence and legality of required arithmetic model and selector, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH, BSD. No decisive global refutation or independent BSD solution. Next: Theorem 5.18 §5.3.6 pp.332–335, pulse projection, equal-distance lift, matrix-fiber constancy and auxiliary-marker removal, then downstream obligations. No cryptographic target, external publication, spending, or other repository writes.
