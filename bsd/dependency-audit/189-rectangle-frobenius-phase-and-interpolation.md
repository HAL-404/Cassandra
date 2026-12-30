# Audit 189 — rectangle Frobenius phase and interpolation
Date 2026-12-30 (Central). Continues audit 188. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (fresh hash). Scope §6.5.2 pp.407–409 through phase-only Lipschitz bound, plus beginning of small-thickness infimum argument; read ahead p.410, not yet audited. Dependencies: Prop.6.17 (audit 188), Prop.6.16 p.373, Lemma 6.12 pp.360–361, Def.6.18, Example 6.19 and Def.6.20/(6.4) pp.374–375, Def.6.31 p.384.

## 1. Source checks; historical and candidate tracks
Historical pre-Dec.19: Andrew Sutherland, MIT 18.783 Spring 2019 [Lecture 8 Theorem 8.3](https://math.mit.edu/classes/18.783/2019/LectureNotes8.pdf) Hasse trace bound and point count, and 2023 [Lecture 13 Theorem 13.6 proof](https://math.mit.edu/classes/18.783/2023/LectureNotes13.pdf) Frobenius characteristic polynomial, degree q and nonreal roots for prime q. Use only polynomial and trace, not the endomorphism ring assertion beyond its hypotheses. Andrew Snowden, University of Michigan 2013 [Lecture 8, reduction of torsion points](https://websites.umich.edu/asnowden/teaching/2013/679/L08.html) states prime-to-residue-characteristic finite flat group scheme reduction is an isomorphism of Galois modules over the algebraic closures; applies to good reduction elliptic curves and torsion order prime to p. This is a prerequisite, not a theorem about arbitrary grid points or p-torsion. Historical baseline files unchanged.

Candidate [34], Dec.19 *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, pinned [main.tex at commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L12298), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Fresh fetched 12298–12372 (truncated leakage persistence and rank), 12400–12525 (Lipschitz tests, directed hinges and triangle, grading contraction), 12525–12620 (squared excess and optimized triangle, no assumed joint law), which supply exactly the flag calculus used below, conditional on legal category and lengths. Not historical results.

## 2. Rectangle bounds and uniform integrability without a joint law
Fix standard arc length L>0, depth h>0, digit thickness b>0 and station j; all standard parameters as p.407. Stack m equal b rectangles. Take slot thickness mb+c with c>h sup(s_j)/log p and rounding slack (audit 188). By Prop.6.17 vertical exactness of base flags, and compatibility of the actions with grading, each copy gives the same pair. For either directed hinge at any fixed offset, project and grade in unnormalized length: mb h L H_rect <= (mb+c)h L H_slot. Hence H_rect <=(1+c/(mb)) H_slot. For fixed m take the inner limits, then m→∞. Identical inequalities for the squared excess S_R=E[(|Delta|-R)_+²] follow by integrating both directed hinges *internally before standard parts*. In particular S_0 gives squared RMS. No pointwise limiting hinge inequality alone suffices to control escape of second moments. For uniform integrability, E[Delta² 1_{|Delta|>2R}]<=4S_R, and the slot's uniform integrability from the scalar-motion law gives the required limit R→∞. Even m=1 gives a finite multiplicative bound for fixed h,b; the m→∞ argument produces the dimension-independent comparison. All depend on the earlier local diagram and legal exact grading.

Explicit single-axis bound from Def.6.3: for relative time z−z', shear theta=(z−z')/sqrt(s), row log eigenvalues ±2asinh(theta/2); column terms cancel. d² <=2 (z−z')²/inf s_j (since |asinh x|<=|x|). Thus d<=sqrt(2)|z−z'|/sqrt(inf s_j), uniformly in h,b. Compare two shifts by common units after approximate addition on the base, which holds by projecting from a slot with positive limiting ratio. For a finite product of distinct independent spectator axes, commute factors, use isometries and vary one time at a time. This yields continuity and translation invariance of the limiting pseudometric (assuming the stated limits exist), with Lipschitz bound sum_j sqrt(2)|delta z_j|/sqrt(inf s_j). If using subsequential limits first, every such limit obeys these bounds. Repetition of a station is allowed on separate axes; when shifts depend on other axes the commutation requires the specified independent-table layout.

For clarity, the chain UI need not construct a simultaneous probability law for all flags. In an abelian category with nonnegative additive length let r(U|V)=len U−len(U∩V). Exactness gives r(U|W)<=r(U|V)+r(V|W): the loss from U∩V to W is at most the loss from V to W. For upper cuts, define H(X,Y;a)=integral r(X[t+a]|Y[t])dt normalized. Apply the directed inequality via Z[t+b] and translate the first integral: H(X,Y;a+b)<=H(X,Z;a)+H(Z,Y;b). Integrating both signs using S_R=2 integral_0^∞(H(X,Y;R+s)+H(Y,X;R+s))ds yields
S_(R+R')(X,Y)<=S_R(X,Z)/q + S_R'(Z,Y)/(1−q), 0<q<1,
by using q s and (1−q)s. Minimize q, or approximate zero cases, to get sqrt S_(R+R')<=sqrt S_R+sqrt S_R'. For k links, sqrt S_R(endpoints)<=sum_i sqrt S_(R/k)(link_i), hence S_R<=k sum_i S_(R/k). This explicitly establishes UI for finite products via pair laws only, also for mixtures of places using the same splitting parameter. It is an independent elementary length calculation agreeing with [34] 12525ff. Hinge continuity in both endpoints follows from the Lipschitz test result (or directed triangle with zero offset), since d1<=d2. No hidden use of a multi-flag probability law.

## 3. Augmented Frobenius relation, exact kernel and basis
Let p be a prime of good reduction of E/Q, a=a_p, pi root of f(T)=T²−aT+p. Hasse implies a²<=4p; equality impossible for prime p since 4p is not an integer square. Thus Im(pi)≠0. pi^(-1)=(a−pi)/p, so all Laurent powers are rational coordinates in (1,pi), including negative exponents. The map on a finite list of axes z↦(sum z_j pi^j,sum z_j) has a rational 3-row matrix in this basis; rational row elimination gives a rational basis of its real kernel and clearing denominators gives integer vectors spanning it. Repeated j merely adds identical columns.

Stronger independent integral statement: for a finite Laurent polynomial D(T)=sum d_j T^j in Z[T,T^(-1)], D(pi)=0 and D(1)=0 iff
D(T)∈((T−1)(T²−aT+p)) in Z[T,T^(-1)].
Proof: multiply by a power of T to remove negative exponents (pi and 1 nonzero). Divide by the monic f over Z; the remainder has degree <2 and vanishes at the nonreal pi, hence zero. Then f(1)=p+1−a=#E(F_p)>0, so the quotient vanishes at 1 and monic division by T−1 gives the result. Converse immediate. In fact the group of integral Laurent relations is generated by the shifts of this cubic (and its coefficients −p,p+a,−a−1,1). A list with missing exponents imposes the additional support constraint. Relation f alone has zero phase but sum p+1−a not zero: dropping the second coordinate *before* proving its null distance does not justify cancellation of the marker corrections.

For given real (phase w=u+v pi, total time T), the unique times on indices 0,1,2 are
z2=(T−u−v)/(p+1−a), z0=u+p z2, z1=v−a z2.
Thus an explicit inverse basis exists and its denominator is nonzero even at supersingular good primes. For fixed p, Im(pi)≠0 gives |v|<=|w|/|Im(pi)|, |u|<=|w|(1+|Re(pi)|/|Im(pi)|), hence sum |z_i|<=C_p(|w|+|T|) with an explicit finite C_p from these formulas.

Application to gates (conditional): use manuscript convention gamma_j=Phi^(−j)gamma so gamma_j^(-1)=gamma^(-1)Phi^j. Use the common stride a and mesh a/B chosen on p.374 for the stage (not independently rounded at each station). Multiply an integral relation by a common H and a, and shift all exponents until nonnegative. On the reduced prime-to-p grid f(Frob)=0 (classical), so sum d_j Frob^j=0 there; undo the shift since Frobenius is an automorphism on geometric prime-to-p torsion points. Injectivity of reduction on that torsion grid implies exact cancellation back upstairs for the stipulated branch action. The first terms in the corrections gamma_j^(-1)y−y cancel by the same identity, while the −y terms cancel by sum d_j=0. Remaining vertical markers have total shift zero and act with vanishing RMS by Lemma 6.12, for the bounded finite list and permitted packed shifts. This argument requires the relevant corrections actually lie in that prime-to-p grid, all branch permutations are the prescribed lifts and reduction equivariant, not simply that complex pi has the right characteristic polynomial. The manuscript's gate identities and marker lemma are prior dependencies.

## 4. Interpolation rank estimate and removal of the second coordinate
Let A(H) be the product of conjugated interpolation operators after moving rightmost gates together. Each factor E(d_j H) satisfies the additive group law and has matrix entries polynomial in H of degree <=nD−1 (interpolation on nD consecutive nodes). Conjugating by fixed gauges does not raise degree. With k commuting factors, A(H+H')=A(H)A(H') and deg A<=k(nD−1). At extra spectator length B'=B0 nD, B0 arbitrarily large fixed dyadic, put A(i) on node i. Times uniformly infinitesimal for fixed B0 because anD/B~lambda→0; combine Section 2 with gate/marker cancellation to see packed A(i) moves base by vanishing RMS. This uses the packed-small-time estimate, not convergence for each scalar i individually.

Independent rank lemma: on a list of b' consecutive nodes identify input columns with values of vector polynomials in the integer binomial basis of degrees 0,...,b'−1. Let C be interpolated shift reading at i+H, let M_A be blockwise multiplication by A(i). If deg A<=d, then for any vector polynomial v of degree <b'−d, degree(A v)<b', so C M_A v is the exact evaluation of A(i+H)v(i+H). Since A(i+H)=A(H)A(i), this is A(H) M_A C v. Thus the error vanishes on all but at most min(d,b') degree blocks. If vector dimension r, the rank <=r min(d,b'); under legal equal lane lengths relative rank <=min(1,d/b'). The binomial evaluation basis on consecutive integer nodes is unimodular; use shifted coordinates at first node, integer binomial polynomials also evaluate integrally at negative integers. The identity descends integrally because actual matrices have integral entries and the field identities coincide there; no division in the reduced ring is required. In the local category the rank inequality follows by factoring through the omitted direct summands, not by assuming arbitrary field rank measures length. Hence <=k/B0. Same comparison after multiplying by actual inverse matrices, and rank of inverse difference follows from S^(-1)−T^(-1)=S^(-1)(T−S)T^(-1).

Here C=E(−H) in the manuscript convention and C,C^(-1) preserve the base by f-moderate spectator invariance. A(H) differs from C M_A C^(-1) M_A^(-1) by rank fraction <=k/B0. The latter moves base by at most 2d2(M_A base,base), hence vanishing RMS for fixed B0. Using [34] truncated leakage rule gives capped d1 at cap 1 <=2k/B0+o(1). Restore rightmost gates by their cancellation and use triangle/isometry. Upgrade capped d1 to d2 without assuming bounded scores: for R>=1,
x²<=4R² min(x,1)+4(x−R)_+² for x>=0.
Thus d2²<=4R² d_(1,1)+4S_R, and UI of the full finite product from Section 2, independent of spectator extensions that do not change its law, permits B0→∞ at fixed R, then R→∞. This proves zero distance on every real multiple of an integral relation under the stated hypotheses (choose H on the integer mesh to converge to prescribed common time, mesh a/B→0). The rational kernel spanning and translation invariance then give factorization through (phase,total time). No arbitrary exchange of limits.

For (0,T), take time T at index −N; phase T pi^(−N), s_(−N)=p^N rho. Correct the phase by (−T pi^(−N),0) using indices 0,1,2 with explicit times above, of sum absolute values <=C_p |T| p^(−N/2). Triangle and the fixed-axis Lipschitz estimates yield d((0,T),0)<=C'_p |T| p^(−N/2), uniformly in h,b. First fix standard N and allow the necessary extra axes (compatibility across finite extensions is required); take inner limits, then N→∞. This gives zero distance. Consequently distance depends only on complex phase. The phase Lipschitz bound follows by writing phase in the basis (1,pi), times u,v on axes 0,1; their induced total time no longer matters. These are conditional statements about the pseudometric; actual convergence and legal common rectangles remain earlier obligations.

## 5. Start of returning-thickness argument
For a fixed pair and arc/depth h, let F_h(b)>=0 be the normalized hinge on digit thickness b. Exact vertical grading and hinge contraction imply b F_h(b) is superadditive (un-normalized length factor hL cancels). For 0<b'<b, floor(b/b') copies fit, so F_h(b')<=b F_h(b)/(b' floor(b/b')). This gives limsup_(b'↓0) F_h(b')<=F_h(b) for every fixed b; liminf >= inf_(b>0) F_h(b) by definition. Thus limit equals inf, no monotonicity assumption. For b'<=b/2, prefactor <=1/(1−b'/b)<=1+2b'/b. This bound is explicit but depends on comparison b; it is not a rate of convergence to the infimum without choosing near minimizers. Next audit must check the return to low frequencies, whole-suffix/slice comparison and the actual equality of hinges; do not infer equality merely from factorization or this superadditivity.

## 6. Exact reproducibility tests
The following standard-library harness uses rational arithmetic and tiny finite algebra models. It checks Laurent cubic shifts across all integer Hasse-compatible traces in the tested prime ranges (not asserting every trace realized by a curve), explicit augmented inverse basis, directed hinge and equal-weight overflow chains on binary flags (including nonsimultaneously split triples), interpolation relative-rank bounds on polynomial translation A(i) acting on degree<=d polynomials over F101. No real cryptographic targets, no floating error, no Lean run.
```python
from itertools import product
from fractions import Fraction as Q
from math import comb
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(x,k):return tuple(a*k for a in x)
def powers(p,a):
    v={0:(Q(1),Q(0))}
    for j in range(1,11):
        u,w=v[j-1];v[j]=(-p*w,u+a*w)
    for j in range(-1,-11,-1):
        u,w=v[j+1];v[j]=(w+Q(a,p)*u,-u/p)
    return v
fro=0;basis=0
for p in (2,3,5,7,11):
    for a in range(-7,8):
        if a*a>=4*p:continue
        v=powers(p,a);coeff=(-p,p+a,-a-1,1)
        for j in range(-10,8):
            s=(Q(0),Q(0))
            for i,c in enumerate(coeff):s=add(s,scale(v[j+i],c))
            assert s==(0,0) and sum(coeff)==0
            fro+=1
        for u,w,T in product(range(-2,3),repeat=3):
            z2=Q(T-u-w,p+1-a);z0=u+p*z2;z1=w-a*z2
            s=add(add(scale(v[0],z0),scale(v[1],z1)),scale(v[2],z2))
            assert s==(u,w) and z0+z1+z2==T
            basis+=1
# Binary flags in a two-dimensional space, exact pair-law hinges.
S=[{0},{0,1},{0,2},{0,3},set(range(4))]
def dim(A):return len(A).bit_length()-1
def law(A,B):
    d,e,m=dim(A),dim(B),dim(A&B)
    return [(1,Q(d-m,2)),(-1,Q(e-m,2)),(0,Q(2-d-e+2*m,2))]
def hinge(A,B,r):return sum(w*max(0,x-r) for x,w in law(A,B))
def over(A,B,r):return sum(w*max(0,abs(x)-r)**2 for x,w in law(A,B))
hinges=0
for A,B,C,r,s in product(S,S,S,[Q(i,4) for i in range(5)],[Q(i,4) for i in range(5)]):
    assert hinge(A,C,r+s)<=hinge(A,B,r)+hinge(B,C,s)
    assert over(A,C,r+s)<=2*(over(A,B,r)+over(B,C,s))
    hinges+=1
# Interpolation commutator bound over F101, for polynomial group action
# on degree <=d polynomials via translation, A(i): f(x)->f(x+i).
P=101
def bnm(x,k):
    r=1
    for j in range(k):r=r*(x-j)//(j+1)
    return r
def matA(i,d):
    return [[(comb(k,j)*i**(k-j))%P if j<=k else 0 for k in range(d+1)] for j in range(d+1)]
def mv(A,v):return [sum(a*b for a,b in zip(row,v))%P for row in A]
def interp(v,x):
    n=len(v);out=[0]*len(v[0])
    for i in range(n):
        c=1
        for j in range(n):
            if i!=j:c=c*(x-j)*pow(i-j,-1,P)%P
        out=[(a+c*b)%P for a,b in zip(out,v[i])]
    return out
def rank(cols):
    piv={}
    for v in cols:
        v=list(v)
        for k,x in enumerate(v):
            if not x:continue
            if k not in piv:
                piv[k]=[y*pow(x,-1,P)%P for y in v];break
            v=[(a-x*b)%P for a,b in zip(v,piv[k])]
    return len(piv)
ic=0;low=0
for n,d,H in product(range(4,10),range(1,4),range(-4,5)):
    cols=[]
    for k,j in product(range(n),range(d+1)):
        inp=[[bnm(i,k)%P if l==j else 0 for l in range(d+1)] for i in range(n)]
        prodA=[mv(matA(i,d),v) for i,v in enumerate(inp)]
        err=[]
        for i in range(n):
            lhs=interp(prodA,i+H)
            rhs=mv(matA(i+H,d),interp(inp,i+H))
            err.extend((a-b)%P for a,b in zip(lhs,rhs))
        if k<n-d:
            assert not any(err);low+=1
        cols.append(err)
    assert rank(cols)<=d*(d+1)
    ic+=1
print(fro,basis,hinges,ic,low)

```
Observed exit 0: 810 Laurent relations, 5625 basis reconstructions, 3125 hinge/overflow triples, 162 interpolation matrix cases including 2079 low-degree columns. Primary count 9722; column count is subsidiary. Not a test of the generalized category.

## Disposition
Independent augmented Laurent kernel, explicit inverse basis, overflow chain and interpolation rank lemmas; conditional reconstruction of rectangle estimates, two-coordinate phase factorization, null second coordinate and thickness infimum. No decisive global gap established. Legal category, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Next pp.409–412: circle recurrence preserving shear, returning low-frequency thickness choices, whole-suffix intersection defect identity, comparison with Lemma 6.33, then equality of hinges and joint laws.
