# BSD dependency audit 211 — first variation, tangent moments and envelope calibration

Date 2026-12-31 (America/Chicago). Continuation of audit 210. Uploaded candidate *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed), §7.5.13 pp.476–479, Def.7.46, (7.10), Cor.7.32 p.452. Historical baseline through 2026-12-18 unchanged. This checks ordinary metric implications conditionally on the candidate's prior regular flag, geometric calibration and (7.7) hypotheses; not a new BSD proof.

## 1. Bracket under fixed ultralimit

Let M be the finite-dimensional smooth SPD product manifold of audit 210, with isometric family embeddings Y_n into CAT(0) spaces X_n. Fix a free ultrafilter and a competitor sequence Z_n with d_n(Y_n(y0),Z_n) uniformly bounded. For each y∈M, distances are bounded by triangle inequality; define f(y)=lim_U d_n²(Y_n(y),Z_n)/2. On bounded model balls, use |d²(x,z)−d²(y,z)|≤d(x,y)(d(x,z)+d(y,z)) to give a uniform Lipschitz constant. Hence f is locally Lipschitz in smooth charts. CAT(0) inequality passes for each fixed geodesic and fixed endpoints to strong geodesic convexity of f (the embeddings are isometric and geodesic-preserving by uniqueness).

For b∈T_yM define B_y(b,Z)=−lim_{t↓0}[f(exp_y(tb))−f(y)]/t. Existence/finite value follow from monotone secants for a convex function and local Lipschitz bound. Positive homogeneity follows by reparametrizing t. Negative of right derivative is supremum of negative chord slopes over t>0 along each ray (restricted to a short common time interval also works). Each fixed-t chord slope is continuous in (y,b) by smooth exp and local Lipschitz f, so B is lower semicontinuous. For b1,b2 and s∈[0,1], smooth geodesic coordinates imply the interpolated point between exp_y(tb1),exp_y(tb2) differs from exp_y(t((1−s)b1+sb2)) by O(t²); this follows from the smooth geodesic endpoint map in a normal neighborhood and its first derivative at the diagonal. Geodesic convexity and Lipschitz f, divided by t, show the right derivative is convex in b, so B is concave. Thus B is superadditive and B(Σ p_i b_i)≥Σ p_i B(b_i) for finite nonnegative weights (homogeneity removes the unit-sum restriction). It is not generally linear.

Historical dependency verified: Rademacher theorem for finite-dimensional locally Lipschitz functions, Harvard Math 212b handout Jan 28 2005 pp.1,6, https://abel.math.harvard.edu/archive/212b_spring_05/handouts/Rademacher.pdf ; University of Tennessee notes 2017 p.1 https://web.math.utk.edu/~afreire/teaching/m448s17/Rademacher.pdf . Applied in finite-dimensional smooth coordinate charts, not in the ambient flag spaces. Differentiability points of f have full measure and are dense; there B is the negative differential, linear in b. If scalar c is independent of y and an inequality c≥Φ(y)+B_y(∇Φ(y),Z) holds on that dense set, it extends to all y by lower semicontinuity of the RHS (Φ smooth). Crucially Z is fixed across these y. No interchange of ultralimit and derivative is asserted; derivatives are taken only of the limiting f.

Strong convexity also yields d²(Z,Y_t)≥d²(Z,Y)−2t B_y(b,Z)+t²|b|² in limiting distances. This is obtained by applying the convexity inequality between times 0 and t and taking the initial right derivative. It is the finite-dimensional-geodesic consequence of CAT(0) cited in Sturm (2003) Prop.4.4 and the CAT(0) inequality (audit 209); no curvature theorem for the generalized candidate category is supplied.

## 2. Support inequality equivalent to required envelope lower bound

Let Φ=Φ_P≥0 smooth convex on M. For center c∈M and τ>0, properness of model balls and nonnegative Φ give a minimizer y of Φ(y)+d_M(y,c)²/(2τ). First variation in the smooth model gives c=exp_y(τb), b=∇Φ(y), and d_M(y,c)=τ|b|. If c_Z=lim_U h_{P,n}(Z_n) satisfies c_Z≥Φ(y)+B_y(b,Z), the above strong convexity cancels B and gives
    c_Z+d²(Z,c)/(2τ) ≥ Φ(y)+τ|b|²/2+d²(Z,y)/(2τ).
Thus (7.10), for every fixed competitor sequence, gives the model minimum as lower bound. Upper bound follows by using Y_n(y), whose heights converge pointwise (audit 210). For approximate minimizing competitors, nonnegative heights and this upper test bound give uniform d(Z_n,Y_n(c)); take approximations with errors tending to zero (candidate regular competitor sufficiency is needed, not supplied by an ordinary CAT(0) theorem). For convergence along the full ordinary sequence, if the lower bound failed a subsequence lies below it by a fixed margin; choose free ultrafilter containing this subsequence and approximate minimizers on it to contradict the bound. Constant sequence gives exact calibration. If lim height is infinite support inequality immediate; restrict to finite case.

Coordinate case independently conditional on exact coordinate energy calibration: for ψ=J_l model formula, choose c_t=exp_y(t∇ψ(y)). Smooth first variation plus convexity identifies y as model minimizer at time t, hence by calibration also ambient minimizer. Strong convexity of J_l+d²(.,c_t)/(2t) implies gap≥d²(Z,y)/(2t), by using a point fraction s along the minimizer–competitor geodesic and s↓0. Consequently
    J_l(Z)≥ψ(y)+t|∇ψ|²/2−[d²(Z,c_t)−d²(Z,y)]/(2t).
Pass to fixed ultralimit first, then t↓0, obtaining the required coordinate support. Exact separate coordinate calibration in each member of the sequence is a stated hypothesis of Cor.7.32. Pointwise equality alone does not imply this.

## 3. Ordinary tangent calculation and explicit moment solution

Use log-v and whitened-log matrix tangents (a,S) with inner product a a'+tr(SS')/2, as in audit 210. At y=(v,C) let rows of sqrt(v) P C^(1/2) be u_i^T in orthonormal Euclidean point-span coordinates, and q=sqrt(v) C^(1/2) l. For insertion z l^T, each row becomes u_i+z_i q. Therefore gradient of Φ_{P+zl^T} at y equals G_z=a+Lz+|z|² b, where
    a=Σ_i (|u_i|²,2u_i u_i^T), b=(|q|²,2q q^T),
    L e_i=(2u_i^T q,2(u_i q^T+q u_i^T)).
One row gives |L e_i|²=4|u_i|²|q|²+8(u_i^Tq)²=4⟨(|u_i|²,2u_i u_i^T),b⟩. Sum yields ||L||_HS²=4⟨a,b⟩ exactly. This uses the half-Frobenius tangent scalar product; unscaled Frobenius would fail.

Choose a formal test atom z0 and its formal opposite, both w=0, and a separate zero atom and pairs ±e_j of formal labels with images a real basis of the nonzero point span (dimension m). Treat even repeated labels as distinct atoms. Each has probability p=1/(2m+3), giving symmetric formal parameter marginal; S=E|z|²>0. Explicit solution (alternative to full-row-rank argument): let e_j^* be Euclidean dual basis. Choose pair sums s_1=a/(p|e_1|²), s_j=0 for j>1 and pair differences d_j=−L(e_j^*)/(2p). Assign w_{±e_j}=(s_j±d_j)/2 and zero atom w_0=b/p−Σ s_j. Then Ew=b, E|z|²w=a, −2E wz^T=L. No orthogonality of chosen images assumed. In zero span no nonzero increments are needed. Tangents are ordinary real vectors; only the labels must be formal dyadic atoms.

Using Ez=0, calculate E⟨G_z,w⟩=2⟨a,b⟩−||L||_HS²/2=0 and E' |z−z'|² w'=|z|²b+a+Lz=G_z. Also E'|z−z'|²=|z|²+S. This verifies p.477 and supplies an explicit constructive choice. For fixed finite law all velocities finite even if large; no uniformity over all possible choices is asserted.

## 4. Conditional supporting inequality induction, quantitative replacement

Assume (7.10) for P and all competitor sequences at every point; P=0 follows from nonnegativity and zero gradient. Assume regularity of the geodesically interpolated atoms (candidate convexity/invariant recovery) and applicability of (7.7) to them. At fixed y where f for Z is differentiable use the above law. For all non-test atoms let F_i(t)=Y(exp_y(t w_i)); displace the one designated test atom along Y→Z with fraction α=tε (0≤α≤1), ε>0 fixed. The paired test opposite remains unchanged. Work with fixed t,ε in each sequence before taking its ultralimit. Let X be the proximal optimizer chosen by (7.7) for the law of F. Testing at Y gives E d²(F,X)≤2t J_l(Y)+E d²(F,Y) since J≥0, with E d²(F,Y)=O(t²(1+ε²)); hence d(X,Y) bounded uniformly for ε≤1, t small, and sequence indices (each fixed model J(Y) finite). All other distance terms thus bounded. The lower support for h_P(X),J_l(X) is applicable for each such sequence X(t,ε); no differentiability for X is needed.

Write D=d(X,Y), d0=d(Z,Y). For ordinary model atom i,
    d²(X,F_i)≥d²(Y,F_i)+D²−2t B_y(w_i,X).
For displaced test atom, reverse triangle gives
    d²(X,F_0)≥d²(Y,F_0)+D²−2t ε d0 D.
Subtract RHS of (7.7) evaluated at Y from its RHS at X. Pair term independent of X. Supporting inequalities and these estimates give lower bound
    B_y(a,X)+S B_y(b,X)−E[(|z|²+S) B_y(w,X)]+(S/t)D²−c ε D,
    c=π0(|z0|²+S)d0.
The bracket sum is ≥0 by concavity and positive homogeneity and the exact moment equations. Completing the square yields ≥−c² t ε²/(4S). Hence replacing optimizer by Y costs at most this explicit amount, independent of t and ε except the displayed factor. This also handles d0=0. Uniform boundedness and legal existence of the optimizer still rely on the candidate's preceding proof of (7.7).

## 5. Extracting derivative, order of limits and closing induction

First keep test atom fixed (w0=0). Pointwise formula from audit 210 gives ultralimit LHS=E Φ_{P+zl^T}(exp_y(t w)), value at t=0=Φ_P(y)+S ψ(y) by symmetry. Its derivative is E⟨G_z,w⟩=0. For RHS at Y, d(Y,F_i(t))²=t²|w_i|² exactly, and smooth local model distances satisfy d²(F_i(t),F_j(t))=t²|w_i−w_j|²+o(t²) (finite list). Thus derivative at zero equals
    (1/2)E[(|z|²+S)|w|²]−(1/4)E[|z−z'|²|w−w'|²]
    =(1/2)E⟨w,G_z⟩=0,
where expansion and the second moment identity cancel both norm squares. Consequently fixed-test LHS and RHS at Y differ by o(t). This uses the smooth model for all unchanged atoms.

Moving the test atom fraction α=tε towards Z increases ultralimit LHS by at most π0 α(c_Z−Φ_{P+z0l^T}(y)) by ambient geodesic convexity of shifted height. On RHS at Y, the distance penalty to the test atom increases nonnegatively. For any unchanged atom F' use CAT(0):
    d²(F0,F')−d²(Y,F')≤α[d²(Z,F')−d²(Y,F')−d0²]+α² d0².
At differentiability point y for f with competitor Z,
    d²(Z,F')−d0²=−2t B_y(w',Z)+o(t);
d²(Y,F')=t²|w'|². Thus the preceding upper bound is −2αt B_y(w',Z)+o(αt)+α²d0². Pair term in (7.7) has coefficient −1/(4t) and counts both ordered pairs, giving RHS increase at least
    π0 α E' |z0−z'|² B_y(w',Z)−(π0/2) t ε² d0² E'|z0−z'|²−o(t)
    =π0 α B_y(G_{z0},Z)−O(t ε²)−o(t).
At the differentiability point B is linear; no such equality is asserted at other points. In the expectation the self-pair of the moved atom has zero weight, so can be included. Error o(t) here is at fixed ε; finite law and differentiability suffice. Combining with replacement loss from §4 and baseline difference gives
    c_Z−Φ_{P+z0l^T}(y)≥B_y(G_{z0},Z)−C ε−o(1)
after division by π0 t ε>0. First let t↓0 at fixed ε>0, then ε↓0. The constant C can be chosen from the preceding explicit coefficients divided by π0 and is finite, independent of ε for fixed law, y and Z; no uniform derivative convergence as ε varies required. Extend to all y by §1 lower semicontinuity for the fixed Z. This proves the enlarged conditional support, hence finite induction through all columns, including arbitrary formal labels and their Euclidean images. By §2 the envelope claim of Cor.7.32 follows conditional on the prior candidate hypotheses. This is not a proof that those hypotheses hold for the claimed BSD category; no circular use of shifted-height calibration was needed in this local reconstruction.

## 6. Exact tests

Two ordinary transformed rows, two columns; u_1,u_2,q in {-1,0,1}², q≠0. Checked 648 gradient norm identities with exact half-Frobenius metric. Four test labels, nonorthogonal basis (1,1),(0,2), explicit dual basis; 2,592 moment-law and derivative cancellation cases including repeated formal labels, zero test image. Checked 243 completing-square inequalities for rational parameters. Total 3,483 parameter cases; no floating error, no Lean run, no cryptographic targets. Reproduce with Python 3:

```python
from fractions import Fraction as F
from itertools import product
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(k,a):return tuple(k*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return dot(a,a)
def su(vs,n):return tuple(sum(v[j] for v in vs) for j in range(n))
# Tangent tuple (log-v component, S11, S12, S22)
def ip(a,b):return a[0]*b[0]+(a[1]*b[1]+2*a[2]*b[2]+a[3]*b[3])/2
def grad(u):x,y=u;return (norm(u),2*x*x,2*x*y,2*y*y)
def der(u,q):
    x,y=u;s,t=q
    return (2*dot(u,q),4*x*s,2*(x*t+y*s),4*y*t)
zero=(F(0),)*4
grid=list(product(map(F,(-1,0,1)),repeat=2))
mom=0;gradtest=0
for u1,u2,q in product(grid,repeat=3):
    if not norm(q):continue
    a=add(grad(u1),grad(u2));b=grad(q);L=[der(u1,q),der(u2,q)]
    assert sum(ip(v,v) for v in L)==4*ip(a,b)
    gradtest+=1
    def Lz(z):return add(scale(z[0],L[0]),scale(z[1],L[1]))
    def G(z):return add(add(a,Lz(z)),scale(norm(z),b))
    # Nonorthogonal basis vectors e1=(1,1), e2=(0,2); duals d1=(1,0), d2=(-1/2,1/2).
    E=[(F(1),F(1)),(F(0),F(2))]
    dual=[(F(1),F(0)),(F(-1,2),F(1,2))]
    assert all(dot(E[i],dual[j])==int(i==j) for i,j in product(range(2),repeat=2))
    p=F(1,7);Sums=[scale(1/(p*norm(E[0])),a),zero]
    D=[scale(-1/(2*p),Lz(d)) for d in dual]
    for test in [(F(0),F(0)),(F(1),F(1)),(F(2),F(-1)),(F(-1,2),F(3,2))]:
        Z=[test,scale(-1,test),(F(0),F(0))]
        W=[zero,zero,add(scale(1/p,b),scale(-1,su(Sums,4)))]
        for e,s,d in zip(E,Sums,D):
            Z.extend((e,scale(-1,e)))
            W.extend((scale(F(1,2),add(s,d)),scale(F(1,2),add(s,scale(-1,d)))))
        S=p*sum(norm(z) for z in Z)
        assert S>0 and scale(p,su(Z,2))==(0,0)
        assert scale(p,su(W,4))==b
        assert scale(p,su([scale(norm(z),w) for z,w in zip(Z,W)],4))==a
        for i in range(2):assert scale(-2*p,su([scale(z[i],w) for z,w in zip(Z,W)],4))==L[i]
        assert sum(p*ip(G(z),w) for z,w in zip(Z,W))==0
        for z in Z:
            assert scale(p,su([scale(norm(add(z,scale(-1,zp))),wp) for zp,wp in zip(Z,W)],4))==G(z)
        left=sum(p*(norm(z)+S)*ip(w,w)/2 for z,w in zip(Z,W))
        right=sum(p*p*norm(add(z,scale(-1,zp)))*ip(add(w,scale(-1,wp)),add(w,scale(-1,wp)))/4 for (z,w),(zp,wp) in product(zip(Z,W),repeat=2))
        assert left==right
        mom+=1
# Completing square for optimizer replacement.
n=0
for S,t,e,c,d in product(map(F,(1,2,3)),(F(1,8),F(1,2),F(1)),(F(0),F(1,4),F(1)),map(F,(0,1,3)),(F(0),F(1,3),F(2))):
    assert S/t*d*d-c*e*d>=-c*c*t*e*e/(4*S)
    n+=1
print("gradient identities",gradtest,"moment and derivative cases",mom,"replacement inequalities",n,"total",gradtest+mom+n)
```

## 7. Disposition

Ordinary first variation bracket properties, explicit tangent moment solution, gradient factors and quantitative replacement bound established. Conditional reconstruction of Cor.7.32 pp.476–479 completes the formal §7.5 argument, including exact order of ultralimit then two small-parameter limits. Still dependent on generalized CAT(0) realization, legality, prior recovery and (7.7), coordinate calibrations and regular competitor sufficiency. No decisive global contradiction. Next §7.6 pp.479 onward, stability of minimum height on sections (7.6.1 simultaneous return, slot restriction agreement, (7.11) error and Proposition 7.9); consult Theorems 4.16,6.8 and 7.12 dependencies. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished.
