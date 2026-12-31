# Audit 200 — scalar divisor clearing, Fourier denominator and clipped degree

2026-12-30 Central. Continued audit 199 at §7.5.2 of uploaded BSD candidate, printed pp.453–454, Defs.7.33–7.34 and proof opening of Thm.7.29; checked §7.5.1 pp.450–452, §3.3.1.3–4 pp.34–35, §6.1 p.353 and §7.5.3 start p.455. PDF SHA256 reverified 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. All newer candidate claims conditional except explicitly proved ordinary algebra/number theory lemmas. No historical baseline edit.

## 1. Divisor approximation — verified classical arithmetic lemma

Let K be an ordinary number field of degree D=r1+2r2, discriminant Δ_K, root discriminant rd=|Δ_K|^(1/D). Use |p|_v=p^(-1), usual absolute value at each real or complex embedding and weights w_v=[K_v:Q_p]/D (at infinity use 1/D or 2/D). Sum of arch weights=1. Fix n>0, divisor b=(b_v) with finite support at finite places and n b_v in the corresponding log value group; infinite b_v arbitrary real. Write bdeg=sum_v w_v b_v. Full product formula is sum_v w_v log|x|_v=0 for x∈K^×.

Define fractional ideal I by finite inequalities log|x|_v≤n b_v. At a finite place over p, e_v ramification index, f_v residue degree, b_v=−m_v log p/(n e_v), m_v integral. Then I=product P_v^(m_v), log N(I)=sum_v m_v f_v log p=−Dn sum_finite w_v b_v. In the real/complex embedding with unscaled Lebesgue area in complex coordinates, covol(I)=2^(−r2) sqrt(|Δ_K|) N(I). Form the symmetric convex body with real intervals and complex disks of radius exp(n b_v) at each arch place. Its volume divided by 2^D covol(I) is
exp(Dn bdeg − (1/2)log|Δ_K|) (π/2)^(r2).
Thus it suffices that bdeg>log(rd)/(2n); the manuscript's threshold (2+log rd)/n has strict positive slack. Set t=max(0,(2+log rd)/n−bdeg), b'=b+Arch(t). Minkowski gives nonzero u∈I with all arch bounds for b'. Product formula and b'_v−log|u|_v/n≥0 at every place imply the exact weighted defect identity
sum_v w_v |b'_v−log|u|_v/n| = bdeg+t.
Consequently sum_v w_v |b_v−log|u|_v/n|≤bdeg+2t. This is a quantitative ordinary lemma, not merely an asymptotic existence assertion. If bdeg is negligible at f and log(rd)/n is negligible at f, this gives the candidate approximation in residue, conditional on legal internal transfer. Real Minkowski lattice proof applies in finite fields before transfer; no need to assume principal ideals.

Why approximate, not exact: in K=Q(sqrt(−5)), O_K=Z[sqrt(−5)], prime P=(2,1+sqrt(−5)) has norm 2, is ramified above 2, and I=P consists of a+b sqrt(−5) with a≡b mod 2. Every nonzero element has norm a²+5b²≥4; 2 attains 4. Degree-zero divisor with finite bound b_P=−log2/(2n), all other finite b_v=0, arch radius sqrt(2) has no nonzero scalar satisfying all bounds. Increasing arch log by log2/(2n) admits u=2; exact weighted L1 discrepancy wrt original divisor is log2/n. This verifies that eliminating the approximation slack entirely would be false. It is not a counterexample to Def.7.33's approximation claim.

Rounding finite allowances upward to log mesh adds at most sum_{v in support} w_v log p/(ne_v)=sum f_v log p/(Dn). For support over rational primes ≤d0 this is at most d0 log d0/n. The source scale formulas on p.35 give log n∼(log d0)^100 (rounding n dyadically changes log by O(1)), earlier local f scales smaller by power gaps; this crude error is negligible there. Also log rd and log group orders are bounded by polynomial in log M* (p.35: log M*∼J²), so divided by n they are negligible. For arbitrary omitted primes the rounding bound must be checked over actual support, not inferred from retained menu. For exact log-positive-part divisor below no rounding at finite places is needed. Product formula must use **all** places; menu truncation requires separate omitted-error control.

Historical sources checked directly, separate from Dec-19 candidate papers: MIT 18.785 Fall 2019 Lecture 13 (2019-10-21), Lemma 13.19 and Thm.13.21 product formula with weighted normalization, https://math.mit.edu/classes/18.785/2019fa/LectureNotes13.pdf ; Lecture 14 Thm.14.12 Minkowski lattice point theorem for symmetric convex bodies with volume strictly > 2^D covolume, https://math.mit.edu/classes/18.785/2019fa/LectureNotes14.pdf ; University of Texas algebraic number theory notes, Prop.3.16, fractional-ideal covolume in real/complex coordinates, https://web.ma.utexas.edu/users/gdavtor/notes/alg_nt_notes.pdf#page=17 (ordinary pre-baseline source, web index dated ~2019). Volume calculation and constants above independently derived. Note the factor 2^(−r2) depends on unscaled complex coordinates.

## 2. Clearing scalar denominators and spectral arrays

Verified exact typography by raw PDF extraction p.454: a_v=n^(-1) log^+|x|_v (positive part, not signed log); h_x=sum w_v a_v. For x≠0, b=Arch(h_x)−a has degree zero, all finite b_v≤0. Lemma above gives u with |u|_v≤1 and |ux|_v≤1 at finite places. At infinity both log|u|_v/n and log|ux|_v/n are ≤h_x+t (because log|x|/n≤a_v), t=(2+log rd)/n. Thus numerator and denominator are algebraic integers and normalized arch maximum is bounded by the normalized logarithmic height plus t. Product formula gives h(x^(-1))=h(x), h(xy)≤h(x)+h(y), h(x+y)≤h(x)+h(y)+log2/n. Hence scalars with moderate individual normalized heights form a field. For a finite sum of m terms, h(sum)≤sum h(x_i)+log m/n. For general internal moderate lists the field and closure require uniform bounds and legal recurrence operations. Do not replace log^+ by log: x=2 over Q would then give b=−log|x|/n, allow u=1/2 (which is not integral), and fail to guarantee simultaneous integrality. For x=0 use (0,1).

For common zero bound in both directions on an array x_i≠0, assume at each place both normalized signed log values ±log|x_i|/n≤ε_v with E=sum w_v ε_v negligible, allowances rounded outward where needed. Apply lemma to b=Arch(E)−ε. A single u clears finite denominators of both array and entrywise inverse, all resulting entries arch logs ≤n(E+t), and u itself has negligible normalized height; no multiplication of all the individual denominators. This depends on the common placewise allowance; individual small heights alone do not bound the sum of the placewise maxima (e.g. x_i distinct rational primes).

Let G finite abelian of order N, K contains its character values, characteristic 0. With character matrix F=(χ(g)) and F*=transpose of inverse characters (not complex conjugation at nonarch places), F F*=N I by character orthogonality: summing nontrivial character over G vanishes by translating by an element at which its value differs from 1. Spectral operator T_x=F diag(x) F*/N (orientation transposition also works). Ring law T_x T_y=T_{xy}, T_1=I, inverse T_{x^−1} for nowhere-zero array. At finite places roots of unity are units; N T_x integral for integral array. At arch places each entry of N T_x ≤N max|x_i| and row sum ≤N² max|x_i|, normalized logarithmic positive cost ≤max_i log^+|x_i|/n+2log N/n. For T_x itself arch row norm ≤N max|x_i|. Thus the Fourier denominator contributes negligible cost at f under source scales; no exact integral invertibility of F or T_x at primes dividing N follows. Example G=C2, F determinant −2; reduction at 2 has rank 1. Must use the width/vertical rule before asserting isometry in the appropriate residue category.

For arbitrary array of moderate scalars write entrywise x_i=a_i/u_i by the preceding bound (uniform selection); no assertion that the product of all u_i has moderate height when array size is huge. Usual diagonal algebra extends by localization in K-vector spaces; in the candidate category this step still needs the legal action for integral arrays, invertibility of denominator arrays through vertical action, and the width/pole comparison (not a consequence of abstract Fourier inversion). Simultaneous legal selections and all-place bounds are assumptions to be checked in arithmetic realization. For zero-bound arrays, clearing by common scalar plus width acts in both directions; at ordinary linear algebra level this proves invertibility, but exact preservation of degrees/cuts through f is conditional on the manuscript's width rule.

Historical Fourier source: B. Steinberg, *Representation Theory of Finite Groups*, §5.3 Theorem 5.3.3, Fourier inversion, author textbook PDF at university host https://users.metu.edu.tr/sozkap/513-2013/Steinberg.pdf#page=57 (2013 course copy); ordinary character formula independently proved above. No appeal to new claims.

## 3. Clipped degree and nested recovery — ordinary finite proof

Let L finite modular lattice, faithful modular nonnegative length ℓ (normalized ℓ(V)=1), ∆(X,U)=ℓX+ℓU−2ℓ(X∧U). Assume d0 supermodular, d0(0)=0, d0≤ε (ε≥0) uniformly, |d0(V)|≤ε. For f>0 let g(U)=max_X [d0(X)−f∆(X,U)], c=g(0), df=g−c. This is Def.7.34. Then 0≤c≤ε, g(U)≥d0(U), g(U)≤ε; df(0)=0, df≤ε, df(V)≥−2ε. For each maximizing X, triangle inequality gives |g(U)−g(W)|≤f∆(U,W) interchanging U,W, so df Lipschitz.

Joint supermodularity: for X,U,Y,W use modularity to replace sum of marginal lengths by the join and meet sum. The common intersection of (X∧U) and (Y∧W) is X∧Y∧U∧W, while their join is contained in (X∨Y)∧(U∨W). Therefore
∆(X∨Y,U∨W)+∆(X∧Y,U∧W)≤∆(X,U)+∆(Y,W).
Combine with supermodular d0 to prove joint supermodularity of objective d0(X)−f∆. Maximizers for two U,W yield df supermodular by taking corresponding joins/meets. If U≤W and X,Y are respective maximizers, X∧Y and X∨Y are also respective maximizers. For finite lattice, each set of maximizers is closed under join and has a greatest element; greatest maximizers nested for all nested target cuts. For legal internally long lists, cumulative joins from smallest target to largest produce compatible maximizers if operations and maximizer choices legally exist. This proves the algebra used p.454; exact legal attainment is a separate assumption.

For flags U_t and nested maximizing lifts X_t in cap [−B,B], adopt flag height H_d(F)=B d(V)−integral_{−B}^B d(F_t) dt (layering with bottom score −B). Pair law gives d1(U,X)=integral ∆(U_t,X_t) dt. Exact identity
H_df(U) = H_d0(X)+f d1(U,X)+ B(g(V)−d0(V)+c).
The nonnegative last term lies in [0,3Bε]. (This includes the bottom normalization; it cannot be omitted as exact equality.) For any U itself an actual subbundle flag, g(U_t)≥d0(U_t) gives H_df(U)≤H_d0(U)+3Bε. Actual height ≥−3Bε by layering. If H_df(U)≤C for C standard finite, nested maximal recovery gives d1≤(C+3Bε)/f. Since |score difference|≤2B, d2²≤2B d1 ≤2B(C+3Bε)/f; it is the **square** of RMS on the left. Thus to pass to limiting flags require Bε infinitesimal and B/f infinitesimal. Section 7.5.1 fixes B≪R, R moderate at g with f beyond g by power gaps; negligible upper subdegree error at B suffices for Bε negligible. Hence the recovery cost and distance error estimates have the right scale in the intended setting, conditional on all stated degree bounds and legal nested lifts.

On larger finite caps, score clamping removing excess above/below [−B,B] changes height by at most per-cut length of the removed score band times an upper bound on d(U) or on d(U)−d(V); valid when d(V) bounded in absolute value and all subdegrees bounded above. For example from [−C,C] to [−B,B], C≥B, height increase ≤(C−B)(2ε+|d(V)|)≤3(C−B)ε. This is not uniform for arbitrary unbounded C. An invariant bundle automorphism preserving length and original degree preserves g and df since X↦aX bijects maximizers. Algebraic invariance of height is therefore conditional on degree preservation, not merely length isometry.

## 4. Newer source [34] and remaining proof burden

Read pinned public source OpenAI *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, Dec-19-2026, repository openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex. Lines 13510–13537 explicitly assume legal choice of maximizers in degree clipping, derive Lipschitz, separation and additivity; 13539–13563 bound poles via shear and define endpoint tails. Lines 25211–25223 give uniform lower bidiagonal product recurrence using full rank of identity-diagonal blocks. This newer source does not establish independently that the BSD category, Q attainment, legal selection or scalar arrows exist at required scale. Finite lattice proof clarifies hypotheses and gives an independent check of the estimates; not proof of those realization axioms. §7.5.2 now conditionally reconstructed. Do not claim actual scalar-invariant recovering representatives until §7.5.3–4 are audited.

## 5. Exact reproducibility

Python 3 standard library, no floating error. 1,830 rational clearing examples; 95 finite Walsh character-matrix examples (N=2,4,8, including non-invertible arrays); 312 nonzero ideal elements in box; 625 joint modular distance checks; 9,525 clipped-degree Lipschitz/supermod cases; 7,916 nested maximizer checks; 4,572 two-layer flag-recovery identities. Total 24,875 parameter cases. Test proof bounds on toy ordinary fields/lattices, not on any crypto target and not a proof of internal realization.

```python
from itertools import product
from fractions import Fraction as F
from math import gcd
# Rational denominator-clearing and Fourier multiplication in an ordinary Q-vector space.
rat=0
for a,b in product(range(-30,31),range(1,31)):
    x=F(a,b); u=x.denominator
    assert (u*x).denominator==1 and u<=max(abs(x.numerator),x.denominator)
    assert abs(u*x)<=max(abs(x.numerator),x.denominator)
    if x:assert F(u*x,u)==x
    rat+=1
def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def diag(x):return tuple(tuple(v if i==j else 0 for j in range(len(x))) for i,v in enumerate(x))
ft=0
for N in (2,4,8):
    H=tuple(tuple((-1)**((i&j).bit_count()%2) for j in range(N)) for i in range(N))
    assert mm(H,H)==diag([N]*N)
    vals=list(product((-2,1,3),repeat=N)) if N<8 else [tuple((i+j)%5-2 for j in range(N)) for i in range(5)]
    for x in vals:
        T=mm(mm(H,diag(x)),H)
        assert all(abs(a)<=N*max(map(abs,x)) for row in T for a in row)
        assert all(sum(map(abs,row))<=N*N*max(map(abs,x)) for row in T)
        if all(x):
            inv=mm(mm(H,diag([1/F(v) for v in x])),H)
            assert mm(T,inv)==diag([N*N]*N)
        ft+=1
# Ideal (2,1+sqrt(-5)): a,b of same parity; nonprincipal norm-2 obstruction.
ideal=0
for a,b in product(range(-12,13),repeat=2):
    if (a-b)%2==0 and (a,b)!=(0,0):
        assert a*a+5*b*b>=4
        ideal+=1
assert 2**2==4
# F2^2, all integer degrees in [-2,1] on the 3 lines and whole,
# normalized at zero, retain supermodular degrees.
O=frozenset({0}); V=frozenset(range(4))
S=[O]+[frozenset({0,i}) for i in range(1,4)]+[V]
def dim(A):return len(A).bit_length()-1
def jo(A,B):return frozenset(a^b for a in A for b in B)
def de(A,B):return dim(A)+dim(B)-2*dim(A&B)
js=0
for X,U,Y,W in product(S,repeat=4):
    assert de(jo(X,Y),jo(U,W))+de(X&Y,U&W)<=de(X,U)+de(Y,W)
    js+=1
cl=nest=fl=0
for vals in product(range(-2,2),repeat=4):
    d=dict(zip(S,(0,)+vals))
    if not all(d[A]+d[B]<=d[jo(A,B)]+d[A&B] for A,B in product(S,repeat=2)):continue
    eps=max(max(d.values()),abs(d[V]))
    for f in (1,2,3):
        g={U:max(d[X]-f*de(X,U) for X in S) for U in S}
        c=g[O]; df={U:g[U]-c for U in S}
        assert 0<=c<=eps and -2*eps<=df[V]<=eps
        for A,B in product(S,repeat=2):
            assert df[A]+df[B]<=df[jo(A,B)]+df[A&B]
            assert abs(df[A]-df[B])<=f*de(A,B)
            cl+=1
            if A<=B:
                # choose largest maximizer, unique by supermodular join closure
                ma=[X for X in S if d[X]-f*de(X,A)==g[A]]
                mb=[X for X in S if d[X]-f*de(X,B)==g[B]]
                for X,Y in product(ma,mb):
                    assert X&Y in ma and jo(X,Y) in mb
                    nest+=1
                X=max(ma,key=dim);Y=max(mb,key=dim)
                assert X<=Y
                # Two unit intervals, each with respective upper cuts B then A.
                Hf=df[V]-df[B]-df[A]
                H0=d[V]-d[Y]-d[X]
                d1=de(B,Y)+de(A,X)
                err=Hf-H0-f*d1
                assert err==g[V]-d[V]+c and 0<=err<=3*eps
                fl+=1
print("rational",rat,"Fourier",ft,"ideal",ideal,"joint delta",js,"clip",cl,"nest",nest,"flag recovery",fl)
```

## 6. Next obligation

§7.5.3 pp.454–456, Defs.7.35–7.36: completion in residue, uniform grid/clamp and proximal minimizer existence/uniqueness, RMS and L1 contraction, order invariance, commuting energy and height bounds; then §7.5.4 pp.456–458 scalar-invariant simultaneous recovery. Primary unresolved (7.7) arithmetic interpolation pp.459–475. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD not independently established. No decisive global contradiction; nonprincipal example only rules out exact degree-zero approximation without slack. No public publication or historical baseline changes.
