# BSD dependency audit 210 — midpoint polynomial, null descent, and matrix mixed terms

Date 2026-12-31 (America/Chicago). Continuation of audit 209. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Candidate Defs.7.24–7.28 and Thm.7.29 pp.451–452; proof p.475 and Cor.7.32 pointwise part pp.475–476. Historical baseline through 2026-12-18 unchanged; ordinary finite-dimensional results below do not establish the candidate's generalized category.

## 1. Conditional two-point limit, before polynomial algebra

Assume (7.7) as conditionally reconstructed in audit 209, the pencil upper estimate (7.8), finite regular F, lower semicontinuity of h_P and J_l in its finite-distance metric component, additive isometric insertion preserving regularity and J_l. Use equal masses at formal z and −z, both flags F. Let X_τ minimize J_l(X)+d²(F,X)/(2τ), where τ>0. Since J_l≥0, comparing with F gives d²(F,X_τ)≤2τ J_l(F). In (7.7) the independent-copy pairwise distance term vanishes, S=|z|² and positive penalty equals S d²(F,X_τ)/τ. Dropping it yields
    [h_{P+zl^T}(F)+h_{P−zl^T}(F)]/2 ≥ h_P(X_τ)+S J_l(X_τ).
Taking liminf as τ↓0 is legitimate by X_τ→F, nonnegative costs and lower semicontinuity. No rate of convergence of the heights follows from the distance bound alone. This proves the lower second difference ≥2S J_l(F); the opposite inequality (7.8) applied to the shifted regular flag gives equality, if the action compatibilities hold. This is an exact implication, not verification of its analytic/arithmetic premises.

## 2. Independent algebraic lemma: separate midpoint identity and global nonnegativity

Let D=Z[1/2], A=D^m a free dyadic module, p:A→E a linear map on formal generators into a finite-dimensional real Euclidean space, extended linearly to R^m. For fixed F suppose a finite function f:A^r→[0,∞) satisfies for every column i, all P and z∈A,
    f(P+ze_i^T)+f(P−ze_i^T)−2f(P)=2c_i |p(z)|²,
where c_i are fixed finite real numbers (candidate c_i=J_{e_i}(F)). Put g(P)=f(P)−Σ_i c_i |p(P_i)|². The Euclidean parallelogram identity makes each separate second difference of g zero. For fixed other columns, letting a,b∈A and taking P_i=(a+b)/2, z=(a−b)/2 yields ordinary midpoint equality. Subtracting the value at zero, let the resulting function in that column be k. Then k(2x)=2k(x), so k(a+b)=2k((a+b)/2)=k(a)+k(b). By integer scaling and repeated division by 2, k(λx)=λk(x) for λ∈D. No continuity or arbitrary real scalar linearity is assumed here.

For each column, expansion at 0 and the m formal basis vectors expresses g as an affine function of that column with coefficients functions of the other columns. Repeating the process constructs a polynomial in rm formal real coordinates, affine separately in each entire column, with at most one degree-one variable from any column in a monomial. For example, coefficients on a subset I of columns are alternating sums of the evaluations at the selected basis vectors in those columns and zero in all others, by repeated finite differences. This polynomial agrees with g on the dense dyadic grid. Adding back the known diagonal quadratics yields a real polynomial Fpoly agreeing with f on the grid; it is nonnegative everywhere by density and continuity of a polynomial, not by any assumed continuity of f.

Suppose degree d>2. Choose a nonzero monomial in the degree-d homogeneous part, retain its d coordinates, and set every other formal coordinate to zero. Because the part is separately affine by column, the surviving top homogeneous term is exactly the selected monomial. Give those d coordinates signs making its coefficient times their product negative. On the positive integer rays in that direction the degree-d term dominates every lower term, forcing Fpoly<0 eventually (indeed these rays already lie in the dyadic grid). Contradiction. Thus degree ≤2. This proof would fail without global nonnegativity: a cubic product of three separate column coordinates has all separate midpoint equalities but not the degree bound.

Null descent must also address real null directions not themselves dyadic. If p(z)=0 for z∈R^m, along a real line varying only column i by tz the diagonal quadratic is unchanged (all cross terms with p(z) zero); the residual g is affine in t. Since Fpoly is nonnegative on all real formal coordinates, that affine function is constant. Moving one column at a time shows Fpoly constant on all fibers of p^r. It therefore descends to a polynomial of degree ≤2 on the Euclidean image span, by choosing any real linear right inverse of p onto its image. No assertion that the integer or dyadic subgroup has full lattice rank is required. In particular this also handles a zero Euclidean span. If coefficients c_i originally depend on F, fix F throughout.

Apply this lemma with the finite free modules of candidate Def.7.27 and the preceding conditional second differences. For every integral l, applying the second difference at P=0 with direction zl^T to the now-proved polynomial gives Q(zl^T)=|z|² J_l(F), where Q is its quadratic homogeneous part. This conclusion is conditional on (7.7)/(7.8)/regularity. The algebraic lemma itself is independent. Historical comparison: P.K. Sahoo and P. Kannappan, *Introduction to Functional Equations* (CRC 2011), §7.3 Thm.7.1 (Jensen midpoint equation reduces to additive function plus constant); dyadic argument above supplied directly rather than requiring a regularity theorem on arbitrary additive functions.

## 3. Conditional pointwise quadratic coefficient for Cor.7.32

Assume the candidate's family Y(v,C) (v>0, real symmetric positive definite C r×r) is isometric in the common metric component with squared distance log(v'/v)²+(1/2)||log(C^(-1/2) C' C^(-1/2))||_F²; its parameter geodesics hence coincide with those of the ambient uniquely geodesic space. Classical source checked separately: Pennec, Fillard, Ayache, *A Riemannian Framework for Tensor Computing*, IJCV 66(1) (2006), 41–66, DOI 10.1007/s11263-005-3222-z, author bibliography https://www-sop.inria.fr/asclepios/biblio/Year/2006.complete.html and article https://www-sop.inria.fr/asclepios/Publications/Xavier.Pennec/Pennec.IJCV05.pdf ; Boumal–Absil, *Discrete regression methods on the cone of positive-definite matrices* (2011), §4 Eq.(5), https://www.nicolasboumal.net/downloads/Boumal_Absil_Discrete_regression_methods_on_the_cone_of_positive_definite_matrices.pdf. Ordinary metric is Frobenius after whitening; candidate includes additional factor 1/2 for the matrix part, which must be retained. At base (v,C), log-v/whitened-log tangent coordinates (a,S), S symmetric, yield geodesic (v exp(ta), C^(1/2) exp(tS) C^(1/2)), tangent norm a²+(1/2)tr S². Distance gradient with respect to base of half squared distance to a fixed target is minus its log tangent: for matrix part whiten and diagonalize target; diagonal derivatives follow from scalar logs, off-diagonal ones vanish by sign conjugation. This uses smooth ordinary metric, not an ambient differentiable structure.

Fix nonzero Euclidean z. Q(zl^T)/|z|² is a quadratic form in real l, agreeing with J_l on integral l. Coordinate calibration includes equality J_{e_i}=vC_ii. Let M denote symmetric matrix of this form. Bounds J_{e_i±e_j}≤v(e_i±e_j)^T C(e_i±e_j) give M_ij≤vC_ij from plus, M_ij≥vC_ij from minus, hence equality. By ordinary polynomial density this establishes Q(zl^T)=v|z|² l^T C l for all real z,l, including zero z, assuming the candidate equality in §2. For fixed P, quadratic coefficient Q_{v,C}(P)=lim_{n→∞} n⁻² h_{nP}(Y(v,C)) for positive integers n, initially for dyadic formal P. Nonnegative geodesically convex heights (isometric insertions) make Q nonnegative geodesically convex in family parameters pointwise. Extend to real P by polynomial continuity. Consequently the difference of quadratic forms between weighted endpoint average and the midpoint is PSD, and similarly at any convex combination parameter.

Independent mixed-form rigidity lemma: suppose a family of PSD quadratic forms Q_C on E⊗R^r is convex in this quadratic-form order along affine-invariant matrix geodesics, and Q_C(zl^T)=v |z|² l^T C l with fixed v>0. At any C_0 choose C_0-orthonormal basis l_i (so e_i=C_0^(1/2)l_i is Euclidean orthonormal), write P=Σ_i x_i, x_i=z_i l_i^T. For i≠j vary C_t=C_0^(1/2)exp(t e_i e_i^T)C_0^(1/2). Then Q_t(x_i)=v|z_i|²e^t and Q_t(x_j)=v|z_j|². At any segment t=(1−s)t_1+s t_2, the form D=(1−s)Q_{t_1}+sQ_{t_2}−Q_t is PSD, D(x_j)=0. Polarizing a PSD form, |D(x_i,x_j)|²≤D(x_i)D(x_j)=0, so mixed pairing of Q_t is affine in t (all real s, not merely midpoint). Positivity also bounds its absolute value by v|z_i||z_j|e^(t/2), tending to zero as t→−∞. An affine real function with this limit must vanish identically. Thus mixed pairings at t=0 vanish. Since any P has such a decomposition, Q_{v,C}(P)=vΣ|z_i|²=v Tr(P C P^T), exactly. The argument requires the full geodesic line C_t, t∈R, and PSD convexity for all real test matrices.

Counterexample to inferring this from rank-one equality and nonnegativity alone: with P=(x,y) a real 2×2 matrix in columns, set Q_s(P)=s||x||²+||y||²+sqrt(s) det(x,y) for C=diag(s,1), v=1. It is nonnegative by |det|≤||x||||y|| and AM–GM, agrees on every rank-one matrix but has nonzero mixed coefficient. On the geodesic s=1 to s=16, midpoint s=4, take x=(1,0), y=(0,−10). The endpoint mean minus midpoint value is −1/2, so geodesic convexity fails. This isolates the manuscript's additional hypothesis; not a counterexample to Cor.7.32 with all hypotheses.

## 4. Linear term and pointwise limit, not envelope calibration

Write h_{tP}(Y(v,C))=h(Y(v,C))+t L_{v,C}(P)+t² Q_{v,C}(P). If unshifted h is bounded above for all v>0 at fixed C, convexity along the full log-v line implies constant h (a nonconstant convex function on R is unbounded above on one end). For log-v geodesic and fixed P, the height convexity defect for tP is therefore t times the linear-coefficient defect plus t² times quadratic-coefficient defect. Taking t→0 through positive and negative dyadics shows the linear coefficient has zero defect, so L is affine in log v. Since height is nonnegative for every real t by polynomial extension, discriminant gives |L|²≤4hQ (Q=0 forces L=0). The Q formula tends to zero as v↓0; bounded h then forces affine L to tend to zero at log v→−∞, hence L≡0. If instead a sequence of such families has unshifted h_n→0 pointwise, Q is the same formula at each (v,C), and
    |h_{P,n}(Y_n)−v Tr(P C P^T)| ≤ h_n(Y_n)+2 sqrt(h_n(Y_n) v Tr(P C P^T)).
This is an explicit pointwise error bound without a uniform convergence claim, and does not imply infimum convergence over all flags. For a zero span only P=0 occurs; no division by |z|².

For reference to the next task, in tangent coordinates the smooth model Φ_P=v Tr(P C P^T) has gradient (Tr M,2M), M=v C^(1/2) P^T P C^(1/2), since differential equals a Tr M+tr(SM) and tangent metric has the 1/2. Along any geodesic the formula is a nonnegative sum of exponentials (diagonalize S); convex. Ordinary properness of model balls follows from log v and all relative log eigenvalues bounded, giving compact closed sets inside the positive definite cone. These facts support but do not prove the first-variation/envelope step.

## 5. Exact bounded checks

Two-column polynomial on free dyadic rank three per column, image (a,b,c)↦(a+b,b+c); nontrivial kernel direction (1,−1,1). Reconstructed coefficients from zero and formal basis evaluations, checked every pair on grid {−1,−1/2,0,1/2,1}³: 15,625 reconstructions, 31,250 null changes, 15,625 second difference checks. Tested the determinant counterexample above at 1,875 nonnegative-form cases, 387 rank-one cases, and 50 explicit rational negative witnesses for nonzero off-diagonal with a zero diagonal in a symmetric form. Total 64,812 parameter checks; exact rational, no floating error, no Lean run. Illustrative ordinary finite algebra, not a model of generalized arithmetic flags.

```python
from itertools import product, combinations
from fractions import Fraction as F
# Free dyadic generators x=(a,b,c) map to Euclidean coordinates (a+b,b+c).
def image(x):a,b,c=x;return a+b,b+c
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def phi(x,y):
    X,Y=image(x),image(y)
    # Q = 2|X|²+3|Y|²+2<X,Y>, plus affine term chosen as a square
    return 2*dot(X,X)+3*dot(Y,Y)+2*dot(X,Y)+2*X[0]+1
def residual(x,y):return phi(x,y)-2*dot(image(x),image(x))-3*dot(image(y),image(y))
zero=(0,0,0)
E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
base=residual(zero,zero)
a=[residual(e,zero)-base for e in E]
b=[residual(zero,e)-base for e in E]
M=[[residual(e,f)-residual(e,zero)-residual(zero,f)+base for f in E] for e in E]
n=0;nulls=0;mid=0
grid=list(product((F(-1),F(-1,2),F(0),F(1,2),F(1)),repeat=3))
K=(1,-1,1);assert image(K)==(0,0)
for x,y in product(grid,repeat=2):
    assert phi(x,y)>=0
    assert residual(x,y)==base+dot(a,x)+dot(b,y)+sum(x[i]*M[i][j]*y[j] for i in range(3) for j in range(3))
    n+=1
    for t in (F(-1,2),F(2)):
        X=tuple(x[i]+t*K[i] for i in range(3))
        assert phi(X,y)==phi(x,y);nulls+=1
    # one column second difference, arbitrary dyadic direction y
    plus=tuple(x[i]+y[i] for i in range(3));minus=tuple(x[i]-y[i] for i in range(3))
    assert phi(plus,y)+phi(minus,y)-2*phi(x,y)==4*dot(image(y),image(y))
    mid+=1
# Rank-one agreement + nonnegativity alone do not force mixed form.
# Q_s(P)=s||x||²+||y||²+sqrt(s)det(x,y). s perfect square.
def Q(k,x,y):
    det=x[0]*y[1]-x[1]*y[0]
    return k*k*dot(x,x)+dot(y,y)+k*det
vec=list(product(range(-2,3),repeat=2))
ps=0;r1=0
for k in (1,2,4):
    for x,y in product(vec,repeat=2):
        assert Q(k,x,y)>=0;ps+=1
        if x[0]*y[1]==x[1]*y[0]:
            assert Q(k,x,y)==k*k*dot(x,x)+dot(y,y);r1+=1
x=(1,0);y=(0,-10)
gap=F(Q(1,x,y)+Q(4,x,y),2)-Q(2,x,y)
assert gap==F(-1,2)
# Test PSD zero diagonal forces vanishing off-diagonal from rational witnesses.
psd=0
for a,b in product(range(5),range(-5,6)):
    if b:
        # D(x,y)=a x²+2bxy with D(0,1)=0; explicit negative
        x=F(-b,a+1);y=1
        assert a*x*x+2*b*x*y<0
        psd+=1
print("polynomial reconstructions",n,"null tests",nulls,"midpoint tests",mid)
print("nonnegative mixed form cases",ps,"rank-one agreement",r1,"PSD witnesses",psd,"convexity gap",gap)
print("total",n+nulls+mid+ps+r1+psd)
```

## 6. Disposition and next task

Independent midpoint-polynomial/null descent and PSD mixed-form rigidity established under stated ordinary hypotheses. Conditional completion of final algebraic part of Theorem 7.29 and pointwise part of Cor.7.32; no generalized regularity or family calibration established. Next §7.5.13 pp.476–479: first variation bracket under ultralimit, support inequality (7.10), coordinate Moreau calibration implication, tangent moment equations and gradient identity, replacement loss O(τε²), two sequential limits and convergence of envelopes. No decisive global contradiction; generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished.
