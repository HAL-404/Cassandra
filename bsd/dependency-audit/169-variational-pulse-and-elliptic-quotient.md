# Audit 169 — variational pulse, matrix fibers and elliptic quotient
2026-12-29 Central; continuation of audit 168. Read RESEARCH_CHARTER.md, current research log and audit 168. Uploaded manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Theorem 5.18 p.319, §5.3.6 pp.332–336. Historical baseline through 2026-12-18 untouched. This is an implication audit, not establishing its spectral hypotheses.

## A. Cheap powers and transfer (p.332)
Assume candidate 3.3.1, 4.14(G),(R), 5.12–5.16 and unit/cost rules. Fourier projector onto a character is an average of permutation matrices with unit-modulus coefficients, row l1 norm <=1 by triangle; sums of such projectors times bounded multipliers give row norm at most number of characters times maximal coefficient. Clearing denominators adds their logarithmic cost, and standard powers multiply log norm by k. The claimed dyadic denominator, integral local units and m-moderate log numerator/denominator cost remain dependencies, not consequences of this estimate. Under them, 5.14(4) gives equivariance and contraction J(Pi x)<=J(x). For an isometry T, d1(x,T^k x)<=k d1(x,Tx), by telescoping triangle; division by 4k eta removes k. Comparison of normalized PP lengths with the graphs of numerator and denominator, inverted as a relation when denominator is an automorphism, plus 5.16 gives equality of H at P across allowed slots. Do not normalize after coarsening if denominator may vanish. The difference in J between x,y is <=2 d1(x,y)/(4k eta), so the return comparison needs o(eta) in d1 as assumed, not merely d2=o(1). H comparison from d2=o(1) uses sqrt(2tau H) Lipschitz and bounded H on one point.

## B. Pulse survival — explicit finite error (p.333)
Let P=Pi, d=u-to-w distance (d2), e=P u-to-P w distance, w attaining H(u) with time tau>0. Assume 5.14/5.16 variance, CAT(0) four-point inequality and J(Pz)<=J(z). Define L(z)=(d2(u,z)^2-d2(w,z)^2)/2. Variance for H gives tau H(u)<=tau J(z)+L(z). In the D objective at w test minimizing lift at u; variance gives L(Pu)<=D(u)-D(w)-e²/2. Four-point Cauchy–Schwarz gives L(z)-L(Pu)<=d d2(Pu,z). Set z=Pw: tau H(u)=tau J(w)+d²/2 and J(Pw)<=J(w), hence B=D(u)-D(w)>=(d-e)²/2>=0. This proves D(w)<=D(u), not an independent assumption. Putting q=d2(Pu,z), apply dq<=d²/2+q²/2:
tau H(u)<=tau J(z)+q²/2+B+(d²-e²)/2.
Minimizing on z, and using H(Pu)<=H(u) from contraction and commutation, yields
0<=H(u)-H(Pu)<= [B+(d²-e²)/2]/tau <=[B+d sqrt(2B)]/tau
since e<=d. Uniform in competitor z.

If w' is pulse competitor with (1+D(u)) times its H excess <=eps, D(w')>=D(u)-delta, variance gives r=d2(w,w')<=sqrt(2tau eps/(1+D(u))). Square-root Lipschitz gives |D(w')-D(w)|<=sqrt(2D(w)) r+r²/2<=2 sqrt(tau eps)+tau eps (use D(w)<=D(u)). Thus B<=delta+2sqrt(tau eps)+tau eps. This avoids treating unbounded D(u) as O(1). With standard bounded d,tau,tau^-1 and negligible eps,delta, loss vanishes. Necessity of weighted collar for this inference: on R, C(z)=m |z|, D its unit Moreau envelope, u=2m, J(z)=|z|/m, tau=1. Minimizer w=2m-1/m, taking w'=u gives excess 1/(2m²)→0 but D(u)-D(w)=1. So merely unweighted near-optimality does not force the cost decrease negligible (not a counterexample to full projection theorem). Perturbed center and time: distance contraction and sqrt(2tau H) Lipschitz restore center at o(1); if tau'=(1+rho)tau, for nonnegative terms objective changes by multiplicative factors between min(1,1/(1+rho)) and max(1,1/(1+rho)), so bounded envelope changes o(1). No exchange of unbounded limits.

## C. Matrix-fiber constancy (pp.333–334)
Let F(C)=standard part H(Px(C)) and a(C)=v C[l+xi]; nonnegative F<=a(C) by combined basic bound and power triangle. Assumption (1) is full standard-part isometric embedding for ALL SPD C, not only finite family. For congruence-fixed diagonal forms with log entries affine in t, generalized eigenvalues between two points are exponentials of linear log differences, so the stated metric gives constant speed. For any standard 0<=t<=1, CAT(0) inequality bounds distance² of Px(C_t) from target geodesic interpolation by (1-t)d²(Px(C_t),Px(C0))+t d²(Px(C_t),Px(C1))-t(1-t)d²(Px(C0),Px(C1)), whose standard part is 0. Hence standard F is convex on these lines by H convexity and continuity through bounded sqrt(2tau H); no differentiability assumed.

Choose basis first vector l+xi. Same first column (a,b) means C=[[a,b^T],[b,B]], a>0; triangular congruence with first basis vector fixed eliminates b for both (subtract b_i/a times first vector from complementary vector). The remaining Schur complements B-bb^T/a SPD. Whiten one and orthogonally diagonalize the second, preserving first vector; interpolate logarithms of both remaining diagonal blocks along complete real line with first entry fixed. Bound F<=va on whole line forces convex real function constant: differing values imply a positive or negative secant slope and violate boundedness in one direction. Thus F constant on each first-column fiber.
For different b,b' but equal a, choose B=B'=R I, R>max(||b||²,||b'||²)/a. Congruence diag(1,R^(-1/2)I) sends both to diag(a,I) with off-diagonal tending to 0. Generalized eigenvalues tend to 1 (whiten one matrix; relative perturbation O(R^-1/2) with inverse norm uniformly bounded), hence distance tends to 0. Since congruence preserves generalized eigenvalues, original distances tend to 0. sqrt(2tau F) Lipschitz gives equality of constants. This proof needs global upper bound for each C and ability to vary R arbitrarily standard after taking standard parts; a bounded local geodesic segment alone cannot imply constancy.
Classical comparator: Hameduddin et al., *Geometric decomposition of the conformation tensor* (2018), J. Fluid Mech., p.423, https://engineering.jhu.edu/zaki/wp-content/uploads/2018/12/Hameduddin_JFM_2018.pdf (affine-invariant SPD distance); used only as comparator, the congruence/log-line argument above derives from the metric explicitly stated in assumption (1). Not a claim that spectral embedding is classical.

## D. Auxiliary removal and elliptic function degree (pp.334–336)
At original H minimizer Z with center Y, commuting automorphisms have no larger leakage than at Y by 5.16; using both signs of both markers gives original O(eta) and auxiliary O(eta |xi|²) uniformly in small standard xi under hypothesis. Zero leakage of Weierstrass coefficients and fixed scalar coordinates ±2b,±3b requires candidate f-moderate cost/denominator estimates and (G); not implied by commuting alone. Define leakage j_V(F)=length((V+FV)/V) for a cut V. It is subadditive for sums and products: restrict to vectors mapped into V by one factor; rank of remaining image outside V grows by at most the incoming deficit plus next factor's deficit. For invertible F, j_V(F^-1)=j_V(F) by transporting V+F^-1V to FV+V. These statements hold on length-preserving scalar action and legal category. Thus any fixed rational expression in bounded number of individual operators with invertible denominators has leakage bounded by a fixed multiple of sum of input leakages. In ordinary short Weierstrass y²=x³+a4 x+a6, B=±b, R=p+B, S=p_xi-2B, A=x(R)-x(2b). Chord equation
(y(R)-y(-2B))²=(x(R)-x(-2B))²(x(R-2B)+x(R)+x(-2B))
gives y(R) by solving the cross term after substituting cubic and dividing by 2y(-2B). Two opposite signs give both required x coordinates. With grid class B of sufficiently large order, y(-2B) nonzero, auxiliary p_xi+B not ±3B, S not 2-torsion, and chord denominators nonzero. Hence y(R) leakage O(eta), x(S),y(S) O(eta|xi|²), assuming scalar coefficients cost zero and expression identities transfer to commuting spectral ring. The latter transfer uses faithful action of localized cleared ring under candidate square, especially every everywhere-nonzero spectral factor is invertible; not automatic from formal rational identity on individual values.

### Genus-one denominator lemma (classical, independent)
Over characteristic zero on nonsingular short Weierstrass E with origin O, S affine with y(S)≠0 and k positive. Riemann–Roch genus 1 gives dim L((2k+1)O)=2k+1; basis 1,x,...,x^k and y,xy,...,x^(k-1)y since their O pole orders are 0,2,...,2k and 3,5,...,2k+1, distinct. The subspace L((2k+1)O-2k(-S)) has degree 1, dimension 1, so map to 2k jets at -S has rank 2k. Local parameter x-x(-S) valid since partial derivative 2y(-S) nonzero. Coefficients rational in x(S),y(S), fixed curve constants via recurrence for y jets, denominators powers of 2y(-S). Signed maximal minors of 2k by (2k+1) jet matrix give nonzero kernel vector at every such S; no single chosen minor required everywhere. For its resulting denominator Q, as section of (2k+1)O the effective zero divisor is 2k(-S)+(2k S) because degree one remaining and sum of points zero. This holds with multiplicities, including possible coincidences. Candidate grid classes R=B, S=-2B imply R never equals either -S or 2kS (would give B=0 or (4k+1)B=0 in quotient); also R≠O. Therefore Q(R) invertible on full spectral family conditional on square action.

Numerator P=Q*(x(R+S)-c)^k, c=x(2b), cancels the pole at -S of order at most 2k, has poles at O bounded by (2k+1)O, since x(R+S) regular at O for S≠O. Hence same basis and degree ≤k (and y coefficient degree ≤k-1). Rational coefficients in S follow by chord formula reducing y² by cubic then dividing scalar polynomial denominator (x-x(S))^(2k) monically. The independence of 1,y over K(x) (nonsingular short cubic, not square) ensures both divisions exact. Replace x by A+c; coefficient leakage O_k(eta |xi|²) by finite expressions and nonvanishing scalar denominators. This is stronger than using a chord denominator of degree 2k directly.

Source checked: J.H. Silverman, *The Arithmetic of Elliptic Curves*, GTM 106, 2nd ed. 2009, Cor. III.3.5 (public author-hosted copy https://people.math.rochester.edu/faculty/doug/otherpapers/silverman.pdf, web text lines 3903–3934) gives principal divisor iff degree and group sum zero; elliptic nonsingular assumption essential. Noam Elkies, Harvard Math 223, Sept.16 2024 notes, https://people.math.harvard.edu/~elkies/M223.24/index.html, lines 71–77, genus-one Riemann–Roch and degree-one divisor uniqueness. Historical facts, not newer BSD claims.

### Single-count leakage (p.335–336)
For a cut V set W_j=V+AV+...+A^j V. A induces surjection W_{j-1}/W_{j-2}→W_j/W_{j-1}; hence each increment ≤j_V(A) and |W_k|-|V|≤k j_V(A). To bound quotient P/Q, require y(R)v∈V, and for every coefficient of P,Q require both cv and c y(R)v∈V. Kernels intersect; loss r≤j_V(y)+2sum j_V(c) because y maps restricted domain into V, so subsequent quotient-map ranks at most individual leakage. All operators commute; the restricted numerator and denominator images lie in same W_k, so union of images adds at most 2r in length when restrictions removed (each image quotient bounded by removed domain length). Inverting Q gives j_V(P/Q)=|QV+PV|-|V|≤k j_V(A)+2r, using denominator unit and preservation of length. Summing into integrated leakage, divide by 2k eta (half d1 normalization). This yields J_comb,k(Z)≤J_orig,1(Z)+O(1/k)+O_k(|xi|²) with first constant uniform in xi,k for fixed original y leakage. Counting numerator/denominator powers separately would double leading term and fail to give claimed bound. No cryptographic interpretation.

Combine with C and pulse: h_tau(v C0[l+xi])≤H_original(Y)+O(1/k)+O_k(|xi|²)+o(1). For a>=0,tau>0, h_tau(a)=min_t(a exp(-t)+t²/(6tau)); minimizer lies t>=0 (negative t gives larger than t=0), continuous coercive function attains minimum, and h_tau is 1-Lipschitz in a by testing opposite minimizers since exp(-t)≤1. Take standard part for each fixed k,xi; then arbitrarily small xi at fixed k; finally k→∞. No simultaneous uncontrolled uniformity in k. Competitor transfer to g requires actual lifted nested cuts and g-moderate reciprocal length (candidate's [34] §7.3 and main slot assumptions); not claim about all arbitrary objects beyond this legal domain.

## E. Exact controls
SymPy 1.14.0, curve y²=x³-x+1 (discriminant -368 nonzero), S=(0,1), c=x(2S). Compute signed jet minors and exact polynomial numerator via reduction and division; check Q vanishes at 2kS and identities at seven small rational multiples for k=1..6. Pure arithmetic geometry test, not a real cryptographic curve/target. No assumption of global rank or BSD.
```python
import sympy as s
x,y=s.symbols("x y")
f=x**3-x+1
S=(s.Rational(0),s.Rational(1))
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    a,b=P;c,d=Q
    if a==c and b==-d:return None
    m=(3*a*a-1)/(2*b) if P==Q else (d-b)/(c-a)
    u=m*m-a-c
    return u,m*(a-u)-b
def mult(n,P):
    R=None
    for _ in range(n): R=add(R,P)
    return R
def reduce(P):return s.rem(s.expand(P),y*y-f,y).expand()
c=mult(2,S)[0]
checks=0
for k in range(1,7):
    basis=[x**i for i in range(k+1)]+[x**i*y for i in range(k)]
    ys=s.series(-s.sqrt(f),x,0,2*k).removeO()
    jets=s.Matrix([[s.expand(b.subs(y,ys)).coeff(x,i) for b in basis] for i in range(2*k)])
    cof=s.Matrix([(-1)**j*jets[:,[i for i in range(2*k+1) if i!=j]].det() for j in range(2*k+1)])
    assert jets.rank()==2*k and cof!=s.zeros(2*k+1,1) and jets*cof==s.zeros(2*k,1)
    den=sum(a*b for a,b in zip(cof,basis))
    T=mult(2*k,S)
    assert den.subs({x:T[0],y:T[1]})==0
    raw=reduce(den*reduce((-x+2-2*y-c*x*x)**k))
    q0,r0=s.div(raw.coeff(y,0),x**(2*k),x)
    q1,r1=s.div(raw.coeff(y,1),x**(2*k),x)
    assert r0==r1==0 and s.degree(q0,x)<=k and s.degree(q1,x)<=k-1
    num=q0+q1*y
    for j in [1,3,5,7,9,11,13]:
        if j==2*k:continue
        R=mult(j,S); V=add(R,S); sub={x:R[0],y:R[1]}
        assert den.subs(sub)!=0
        assert num.subs(sub)==den.subs(sub)*(V[0]-c)**k
        checks+=1
    print(k,"jet rank",jets.rank(),"numerator degrees",s.degree(q0,x),s.degree(q1,x))
print("rational identity checks",checks)
```
Executed output:
```
1 jet rank 2 numerator degrees 1 0
2 jet rank 4 numerator degrees 2 1
3 jet rank 6 numerator degrees 3 2
4 jet rank 8 numerator degrees 4 3
5 jet rank 10 numerator degrees 5 4
6 jet rank 12 numerator degrees 6 5
rational identity checks 42
```
Independent exact scalar proximal controls (Fraction only), C=c|x|, J=b|x|. Test pulse variance/four-point bound and necessity of weighted collar for proof step:
```python
from fractions import Fraction as Q
def P(x,c):return max(x-c,Q(0)) if x>=0 else min(x+c,Q(0))
def D(x,c):return c*abs(P(x,c))+(x-P(x,c))**2/2
from itertools import product
xs=[Q(i,2) for i in range(-10,11)]
n=0
for u,c,b,t in product(xs,[Q(0),Q(1,2),Q(2)],[Q(0),Q(1,2),Q(2)],[Q(1,2),Q(1),Q(2)]):
    w=P(u,t*b); pu=P(u,c); pw=P(w,c)
    d=abs(u-w);e=abs(pu-pw);B=D(u,c)-D(w,c)
    H=lambda x:b*abs(P(x,t*b))+(x-P(x,t*b))**2/(2*t)
    assert B>=(d-e)**2/2
    assert H(pu)<=H(u)
    assert t*(H(u)-H(pu))<=B+(d*d-e*e)/2
    for z in xs:
        L=((u-z)**2-(w-z)**2)/2
        assert L<=B-e*e/2+d*abs(pu-z)
        assert t*H(u)<=t*b*abs(z)+L
        n+=1
for m in [2,4,8,16]:
    m=Q(m);u=2*m;c=m;b=1/m;t=Q(1);w=P(u,b)
    excess=b*abs(u)-(b*abs(w)+(u-w)**2/2)
    assert excess==1/(2*m*m) and D(u,c)-D(w,c)==1
print("pulse inequalities",n,"unweighted-collar examples",4)
```
Executed output:
```
pulse inequalities 11907 unweighted-collar examples 4
```
Zero numerical rounding error; no failure; no Lean run. These validate mathematical steps under ordinary exact models, not arithmetic model realization.

## F. Status
Conditional reconstruction of 5.18 completed, including finite pulse collar, matrix-fiber argument, classical divisor/jet lemma, single-count quotient leakage and iterated limits. Actual legal model, spectral CAT(0), all-dimensional modular seed, AR/AH/SA, ERH and BSD unestablished; 5.18(1)–(3) in particular still require actual construction, which the manuscript postpones to §5.4.2. No decisive global refutation. Next §5.4.1 pp.336 onward: height bound from pencil of sections and conditional Theorem 4.16, then §5.4.2 constructing family and pulse. No added spending, public write, other repository modification or cryptographic testing.
