# Audit 198 — calibration: quadratic polarization, supporting inequality and scalar envelope

2026-12-30 (Central). Continued audit 197 at Prop.7.9, pp.430–431, not a restart. Candidate manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, uploaded PDF SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (rechecked). Page numbers are printed. Newer candidate claims kept separate from historical literature; no edits to baseline. Read §7.3.1, Defs.7.26–7.28, Thm.7.29, Def.7.31, Cor.7.32 and its proof pp.475–479, §7.6.1–2 and Def.7.47 p.482, §7.6.4–5 and conclusion p.488. Scope: independently prove finite analytic/algebraic implications; arithmetic hypotheses and section transfer remain conditional.

## 1. Exact obligations and hypotheses

Prop.7.9(1) claims the minimizing Y_v=Y(1,v,I_r) for center X_v=Y(exp(r/λ),v,exp(2/λ)I_r), objective H+λρ²/2, cap 20A on positive widths with width and reciprocal moderate at g_0 and global, also globally after a common bounded insertion. Claimed value r+λρ²(X_v,Y_v)/2. Here r=r_alg, λ,v>0 standard (in this audit r≥1; zero-rank scalar formula not used). Part (2): anchor starting a0=1/Q0, log length a0^(1/20), thickness sqrt(a0), rounded; h,c>0, marker insertion u=k/B_s=O(ε) uniformly. Claimed relaxed height p=rcv st avg u² with cap 2A recovery, and lower bound p−O(ε²)ρ (infinitesimal error) for cap 20A.

Thm.7.29 p.452 is a NEWER candidate dependency, not a historical height theorem: complete CAT(0) components, attained relaxed finite costs, nonnegative lsc convex costs, scalar-invariant regular flags (Def.7.26), equal sign energies J_l, regularity and energy-preserving additive isometric insertions, degree≤2 polynomial in Euclidean point images with rank-one quadratic part |z|² J_l, and barycenter inequality (7.7). Its finite law must be symmetric in the free dyadic module **before** quotient by null directions; S=E|z|² and τ>0 standard, unique regular minimizer of J_l+Ed²/(2τ). Ordinary canonical heights alone do not prove these assertions on relaxed flags. Cor.7.32 additionally requires exact coordinate *envelope* calibration (Def.7.31, not just equality of values) and upper bounds for sums/differences of coordinate directions. Parameter metric is (log(v'/v))²+½||log(C^(-1/2) C' C^(-1/2))||_F² for SPD C. Audit below assumes these data wherever used.

## 2. Polarization and vanishing linear coefficient — proved conditional algebra

For fixed nonzero Euclidean parameter z, divide the quadratic part Q(zl^T) by |z|². It is quadratic in l. Values at e_i identify diagonal vC_ii; upper bounds on e_i+e_j and e_i−e_j respectively impose mixed matrix entry ≤vC_ij and ≥vC_ij. Therefore J_l=vl^TCl for all l (zero parameter span: trivial insertion). For fixed P, t^(-2) h_{tP}→Q(P) as integers t→∞; nonnegativity and geodesic convexity follow from isometry of each insertion and convexity of height. Thus Q is PSD and convex in the order on quadratic forms.

Express P as sum z_i l_i^T with l_i C-orthonormal. For two indices vary C along the geodesic rescaling the first basis diagonal by exp(t), leaving the second fixed. On these two rank-one directions Q has diagonal values v|z_i|² exp(t), v|z_j|². For any convex combination of two t's the Jensen difference of forms is PSD with its second diagonal zero. A PSD form B with B(y,y)=0 has B(x,y)=0 (use B(x+sy,x+sy)≥0 for all real s). Thus the cross term is affine in t. Positivity gives its magnitude ≤v|z_i||z_j| exp(t/2), tending to zero as t→−∞; an affine function with zero limit there vanishes identically. Summing, Q(P)=v Tr(PCP^T). No orthogonality of z_i assumed.

At fixed C, if unshifted height h is bounded above for all v>0, convexity along log v makes h constant. Apply convexity to h+sL(P)+s²Q(P) for s of each sign tending to zero: Jensen difference of L must vanish, so L is affine in log v. Nonnegativity of the polynomial implies |L|²≤4hQ (including Q=0). As v↓0 this bound goes to zero, hence L=0. Without boundedness for all v this vanishing argument does not apply. If h tends pointwise to zero along a sequence with Q fixed, |h_P−Q|≤h+2sqrt(hQ) pointwise (even without L=0). Pointwise convergence by itself does not establish ambient envelope convergence.

## 3. The support and moment mechanism — bounded reconstruction

Historical baseline dependency checked directly: Miroslav Bačák, *The proximal point algorithm in metric spaces*, arXiv:1206.7074v1, submitted 29 June 2012, §1.2 eq.(2) (CAT(0) squared-distance comparison), §1.3 (resolvent under complete CAT(0), convex lsc proper finite-somewhere cost), https://arxiv.org/pdf/1206.7074. This establishes the usual metric input, not existence of the manuscript's arithmetic space or (7.7). From the CAT(0) comparison, along a constant speed |b| geodesic from Y to X=exp_Y(τb), take the endpoint-time chord inequality, divide by the fraction and let it decrease to zero. With manuscript Def.7.46 bracket [b,Z]=−(d/dt)_+ d²(exp_Y(tb),Z)/2, obtain
d²(Z,X)≥d²(Z,Y)−2τ[b,Z]+τ²|b|².
Triangle inequality gives |[b,Z]|≤|b|d(Y,Z). If arithmetic support (7.10) h_P(Z)≥Φ_P(Y)+[∇Φ_P(Y),Z] holds, set b=∇Φ_P(Y). For center X the penalty d²(Z,X)/(2τ) cancels the bracket and yields objective ≥Φ_P(Y)+τ|b|²/2+d²(Z,Y)/(2τ). Equality at Y when h_P(Y)=Φ_P(Y). Thus actual ambient support, not merely model convexity, gives envelope and quantitative gap. Counterexample absent support: on R², f(x,y)=exp(x+y), family y=0, center (0,0). Restricted minimum attained; at its minimizer increasing negative y infinitesimally strictly decreases full objective since derivative in y is positive. Equality of model values and convexity are insufficient.

Checked algebra for proof of (7.10), pp.477–478. After whitening, tangent inner product (a,H)·(b,K)=ab+Tr(HK)/2. A row u contributes gradient g(u)=(|u|²,2uu^T), derivative Dg(u)[q]=(2u·q,2(uq^T+qu^T)). Expanding the squares gives ||Dg(u)[q]||²=4|u|²|q|²+8(u·q)²=4⟨g(u),g(q)⟩. Summing over rows proves 4⟨a,b⟩=||L||_HS² for G_z=a+Lz+|z|²b. This is the gradient of the enlarged column formula.

Explicit finite moment solution (alternative to rank argument): take desired test atom, its formal opposite, formal zero and both signs of a basis of Euclidean images; give each atom mass 1/N, keep repetitions distinct and give test/opposite velocity zero. If images are orthonormal coordinates e_i, select paired sums s_1=Na, s_i=0 (i>1), differences d_i=−NL e_i/2; velocities w_i±=(s_i±d_i)/2, w_0=N(b−a). Nonorthonormal actual independent dyadic image basis: solve sum_i |z_i|² s_i=Na (choose s_1=Na/|z_1|²), sum_i d_i z_i^T=−NL/2 by invertible basis matrix, and w_0=Nb−sum s_i. This requires no dyadic orthonormal basis or realizability of arbitrary Euclidean images; velocities are real tangents, formal labels remain legal. Then Ew=b, E|z|²w=a, −2Ew z^T=L. Consequently E⟨G_z,w⟩=2⟨a,b⟩−||L||²_HS/2=0, and E'|z−z'|²w'=G_z. Both identities exact. In replacing the optimizing flag by Y, if error term is bounded by D ε d(X,Y), then (S/τ)d²−Dεd≥−D²τε²/(4S) for S>0. Dividing by π_0 τε leaves at most D²ε/(4Sπ_0); order τ↓0 first at fixed ε, then ε↓0. This checks the algebra and scale of the manuscript's (7.10) induction. Remaining analytic/arithmetic inputs include regular recovery of displaced flags, uniform bound D and limiting metric differentiability/lsc, (7.7) itself, and coordinate calibration; not claimed independently proved here.

## 4. Scalar-column minimization and marker error — proved analytic lemmas

Def.7.47 (p.482) uses L_λ(j)=min_{ξ,ζ}[j exp(ξ+ζ)+(λ/2)(ξ²+(r/2)ζ²)], j≥0, r≥1, λ>0. With s=ξ+ζ, exact decomposition
ξ²+(r/2)ζ² = r s²/(r+2)+(r+2)(ζ−2s/(r+2))²/2.
Set t=−s. Min is unique at ξ=−rt/(r+2), ζ=−2t/(r+2); t≥0 solves t exp(t)=(r+2)j/(λr) (t=0 for j=0) since the scalar objective j exp(−t)+λr t²/[2(r+2)] is strictly convex and coercive. This gives exact implicit value and location, no numerical error. For unequal log marker changes the mean decreases both sum exp and sum squares by Jensen/Cauchy, assuming isotropic marker start and column form.

For thin-slot diagonal center h*=exp(r/λ), c*=exp(2/λ), j=r c*h*: t=(r+2)/λ gives ξ=−r/λ, ζ=−2/λ, height r, penalty (r²+2r)/(2λ). This matches p.484; obtaining that envelope in the full thin slot remains conditional on §7.6.4 and coordinate-energy/placement inputs. For arbitrary j, evaluation at origin and exp(s)≥1+s, followed by completing both squares, give
j− j²(1+2/r)/(2λ) ≤ L_λ(j) ≤ j.
Given the spectator table envelope identity asserted on pp.487–488 and |u|≤Cε, put j=rcv u², p=st avg j, K=(1+2/r)(rcv C²)²/2. Then
p−K ε⁴/λ ≤ st avg L_λ(j) ≤ p.
Subtract penalty λd²/2 for a competitor at finite standard distance d. If d>0 and K>0 choose λ=sqrt(2K)ε²/d (interpreted by the manuscript's scale/standard-part order, or for real ε,d in ordinary analysis); exact loss ≤sqrt(2K)ε²d. If d=0, λ→∞ yields zero loss; if Kε⁴=0 let λ↓0 for d>0. This choice requires envelope inequality for all relevant positive λ in the same limit, not merely a single fixed λ or nonuniform errors. For infinitesimal ε the estimate must be obtained with legitimate standard λ under the specified limit order; one cannot directly substitute a nonstandard λ into a standard-λ assertion. More robust alternative given support (7.10) for the constant table: at scalar P^TP=z²I, tangent gradient norm is j sqrt(1+2/r), so bracket ≥−j sqrt(1+2/r)d; after spectator averaging with uniform j≤rcv C²ε² and Cauchy–Schwarz obtains same coefficient if sector decomposition and metric averaging hold. This route avoids selecting λ depending on infinitesimal parameters but still requires arithmetic support for the table or justified sector disintegration.

Normalization check for log length l>0: (1−exp(−l))/l=integral_0^1 exp(−lt)dt lies in [1−l/2,1]; when l infinitesimal, divide a finite lower bound by factor with only infinitesimal change. Do not multiply an unbounded competitor cost by an uncontrolled error. Height recovery as λ→∞ uses nonnegative cost, bounded envelope and near minimizers approaching center, then lsc; cap 2A recovery and conversion to sections are additional hypotheses.

## 5. Reproducible finite exact checks

Python 3. Fraction arithmetic, no floating rounding, no cryptographic target. 1,944 moment/gradient cases (including zero and repeated test atom), 968 norm decompositions, 19,360 tangent lower bounds; total 22,272 parameter cases. These are algebraic checks, not verification of the infinite-dimensional or arithmetic claims.

```python
from fractions import Fraction as F
from itertools import product
from math import prod
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sc(a,x):return tuple(a*b for b in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sm(xs,n):return tuple(sum(x[i] for x in xs) for i in range(n))
def outer(x,y):return tuple(a*b for a in x for b in y)
def grad(u):return (dot(u,u),)+sc(2,outer(u,u))
def deriv(u,q):return (2*dot(u,q),)+sc(2,add(outer(u,q),outer(q,u)))
def ip(a,b):return a[0]*b[0]+dot(a[1:],b[1:])/F(2)
# Two rows, two marker coordinates and a two-dimensional Euclidean parameter.
m=0
for vals in product(range(-1,2),repeat=6):
    u1,u2,q=vals[:2],vals[2:4],vals[4:]
    if q==(0,0):continue
    a=add(grad(u1),grad(u2)); b=grad(q)
    L=[deriv(u,q) for u in (u1,u2)]
    assert 4*ip(a,b)==sum(ip(l,l) for l in L)
    for test in ((0,0),(1,2),(-1,1)):
        z=[test,sc(-1,test),(0,0),(1,0),(-1,0),(0,1),(0,-1)]
        N=len(z); zero=(0,)*5
        w=[zero,zero,sc(N,add(b,sc(-1,a)))]
        for i in range(2):
            su=sc(N,a) if i==0 else zero
            di=sc(-F(N,2),L[i])
            w.extend([sc(F(1,2),add(su,di)),sc(F(1,2),add(su,sc(-1,di)))])
        assert sm(w,5)==sc(N,b)
        assert sm([sc(dot(x,x),y) for x,y in zip(z,w)],5)==sc(N,a)
        assert all(sm([sc(x[i],y) for x,y in zip(z,w)],5)==sc(-F(N,2),L[i]) for i in range(2))
        G=[add(add(a,sm([sc(x[i],L[i]) for i in range(2)],5)),sc(dot(x,x),b)) for x in z]
        assert sum(ip(g,y) for g,y in zip(G,w))==0
        for x,g in zip(z,G):
            assert sm([sc(dot(add(x,sc(-1,y)),add(x,sc(-1,y))),v) for y,v in zip(z,w)],5)==sc(N,g)
        m+=1
s=0; p=0
for r,xi,ze in product(range(1,9),range(-5,6),range(-5,6)):
    t=xi+ze
    assert xi*xi+F(r,2)*ze*ze==F(r,r+2)*t*t+F(r+2,2)*(ze-F(2,r+2)*t)**2
    for j,lam in product(range(5),range(1,5)):
        v=j*t+F(lam,2)*(xi*xi+F(r,2)*ze*ze)
        assert v>=-F(j*j,2*lam)*(1+F(2,r))
        p+=1
    s+=1
print("moment/gradient cases",m,"norm decompositions",s,"tangent lower bounds",p)
```

## 6. Disposition

Conditional reconstruction of Cor.7.32's quadratic formula, support-to-envelope implication, moment algebra, scalar minima and marker loss with explicit constants. Newly isolated limit-order requirement: all-λ envelope bounds must be valid at the scale used to optimize, or obtain a direct supporting bound; not a demonstrated contradiction. Next: §7.6.3 bounded exchange and truncated-tail contraction (pp.482–483), §7.6.4 boundary comparison, §7.6.5 width independence and deep score recovery, spectator duality pp.487–488; check exact standard-part/ε order and cap transfer. Separately audit Thm.7.29 arithmetic interpolation pp.453–475. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global contradiction or claim of solution.
