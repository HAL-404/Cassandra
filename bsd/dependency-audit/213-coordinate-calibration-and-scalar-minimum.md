# Audit 213 — coordinate calibration, Gram normalization and scalar minimum

2026-12-31. Continue audit 212 (583364756d000ae68b743918f53b0d84efacebf0), charter and current research log read first. Candidate uploaded OpenAI *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Scope §7.6.2 pp.481–482, through Def.7.47; scalar estimates also relevant to p.488. Historical baseline through Dec 18 unchanged. Here r=r_alg>0; λ is penalty coefficient, τ its reciprocal; C SPD, v>0, h fixed row parameter. None of the candidate arithmetic inputs below is promoted to an established theorem.

## 1. Coordinate-energy calibration on ordinary parameter manifold

For nonzero l put a_l=v l^T C l. For another pair (v',C'), x=log(v/v'), y=log((l^T C l)/(l^T C' l)), so a'_l=a_l exp(−x−y). In the metric of Thm.4.16(3) and Cor.7.32, distance squared at fixed h is x² + (1/2)Σ_i log² β_i, β_i eigenvalues of C^(−1/2) C' C^(−1/2). The quotient (l^T C' l)/(l^T C l) is the Rayleigh quotient on C^(1/2)l; it lies between smallest and largest β_i. Since log is increasing, |y|≤max_i |log β_i|. The distance is therefore ≥x²+y²/2. For t=x+y,
    x²+y²/2 = t²/3 + (3/2)(x−t/3)².
The unique scalar minimizer for fixed t is x=t/3, y=2t/3. Choose Π=(C^(1/2)l)(C^(1/2)l)^T/(l^T C l), an orthogonal rank-one projector. Then
    v'=v exp(−t/3),
    C'=C^(1/2)[I+(exp(−2t/3)−1)Π] C^(1/2).
This is SPD, changes l^T C l by exactly exp(−2t/3), and relative eigenvalues are exp(−2t/3) once and 1 otherwise. Equality of distance t²/3 follows. Equivalently the update is C'=C+(q−1)C l l^T C/(l^T C l) with q=exp(−2t/3)>0. This proves the parameter-only minimum of a_l' + distance²/(2τ) equals min_t [a_l exp(−t)+t²/(6τ)]. No flag category used here.

Candidate Thm.4.16(4), pp.126–127, (4.4) asserts this lower bound (up to infinitesimals, uniform for standard compact positive τ ranges) for every admissible strict flag, not just parameter flags. It starts with J_l=d1/(4η); Def.7.25 p.451 infimizes over capped strict representatives of a limiting flag, for either sign. If the passage to f preserves length, the cap/list conditions, and center distance, then every representative satisfies the lower bound, so infimization preserves it. For the reverse use parameter flags in the explicit update above and the stated upper energy bound, which gives equality of envelopes for each fixed standard τ>0. This transfer is conditional on the existence of the simultaneous return family, admissible recoveries at both caps and the scale comparison in §7.6.2: 4.4 requires scores m-moderate and genuinely main slots (Def.4.5, p.120); the low slot called anchor in §7.6 may not be identified with the original construction anchor without checking the main-range conditions. §7.6.1 asserts these slots lie below the vertical return's own anchor; this is a dependency, not proven here. No simultaneous τ→0 nonstandard limit is taken.

Direct pointwise recovery: the scalar envelope is ≥a_l−3τ a_l²/2, using e^(−t)≥1−t and completing square; it is ≤a_l by t=0. At the center J_l≥its envelope and the stated upper energy bound J_l≤a_l; taking standard τ↓0 gives J_l=a_l. This bypasses the manuscript's minimizing-sequence/lower-semicontinuity step for pointwise calibration, without needing an actual minimizer. If the lower bound were only for parameter flags, there is no such full-domain conclusion; e.g. in ordinary R with marked family {0}, nonnegative convex cost q(0)=q0>0 and q(x)=max(0,q0−Kx) with K>0, a sufficiently small positive x strictly lowers q+distance²/(2τ). This example isolates the necessity of (4.4) for outside competitors; it is not a counterexample to the candidate construction. The candidate also needs both signs, finite height, k-field invariant cuts (Def.7.26), and upper tests for sums/differences; mere scalar parameter optimization does not prove these.

## 2. Canonical-height Gram normalization and its error

The usual canonical height on E(Q) modulo torsion gives a positive definite pairing by Northcott finiteness and Mordell–Weil, rather than mere nonvanishing on non-torsion rational points. For the fixed Mordell–Weil basis write G for its positive definite real Gram matrix; choose columns s_i with s_i^T G s_j=δ_ij. For Q=M sqrt(h*)>0 round Q s_i to integer columns m_i. Let e_i=m_i−Q s_i; Euclidean norm ≤sqrt(r)/2 and G-norm ≤D=sqrt(r ||G||op)/2. For division point y_i with M y_i equal to the rational point with coordinate m_i, quadraticity gives
    <y_i,y_j>/h* = (s_i+e_i/Q)^T G (s_j+e_j/Q).
Hence entrywise relative Gram error ≤2D/Q+D²/Q²=:ε_G. The matrix operator norm error ≤r ε_G. This proves the required relative approximation if Q→∞, independent of the candidate stage scheme. The candidate (3.5), p.36, supplies log Q∼J²/2, and §4.1.1 p.118 explicitly claims relative rescaled Gram agreement. An absolute o(n^(−a)) error in (3.5) by itself would not suffice if h* can shrink faster than every n-power; the rounding argument produces the necessary relative bound. Actual atlas legality and level/rounding constraints remain assumed.

Distinguish grid order M_grid and multiplier c_grid from score cap M and scalar column c. By z_i=(M_grid/c_grid)y_i, η_v=d_v(κ c_grid/M_grid)², h*=nR/(d_h κ²), B_s²=d_h/(R d_v), one obtains
    (η_v/n)<k z_i,k z_j> = (k/B_s)² (δ_ij + E_ij), |E_ij|≤ε_G.
If |k/B_s|≤K with standard K, z=st(k/B_s) and ε_G infinitesimal, the Euclidean point matrix P of Def.7.27 has P^T P=z² I. Pre-standard-part error in trace(P C P^T) vs (k/B_s)² Tr C is bounded by K² r ε_G Tr C, since C PSD and |Tr(C E)|≤||E||op Tr C. The equivalence of the product of (4.1) multipliers with Def.7.28 requires common scalar clearing, legal labels k y_i, and isometric matrix action; a canonical-height identity alone does not prove those. With these and Cor.7.32 (p.452) the height increment is v z² Tr C; the boundedness in v of the unshifted height needed for disappearance of its linear shift term is supplied conditionally by §7.6.1 placement, 2r h Tr C (or h Tr C for scalar C). No conclusion about nonconstant spectator insertions yet.

## 3. Definition 7.47: exact solution, quantitative bounds

With center (v,cI), j=r c v z²≥0. Any candidate v'=v e^ξ, relative marker eigenvalues e^{ζ_i}; penalty λ/2 times ξ²+(1/2)Σ ζ_i². Trace height is (j/r)e^ξ Σ e^{ζ_i}. Jensen for exp and variance Σ ζ_i²≥r ζ² (ζ=mean ζ_i) reduce the objective exactly to
    L_λ(j)=min_{ξ,ζ} [j e^(ξ+ζ) + (λ/2)(ξ²+(r/2)ζ²)].
Equality is attained by scalar C'=c e^ζ I; r≥1 essential. This proves the reduction including j=0. The full flag-domain equality on the low slot and the thin-slot limit h↓0 follow only if Cor.7.32 envelope assertions apply: nonnegative unshifted height bounded by a_0*2r h Tr C+o(1) on low slot at fixed parameters, and by 2r h Tr C+o(1) on thin slot. At fixed h,v,C first take the prescribed scale limits, then h↓0 on the thin slot. Parameter-only comparison cannot provide the lower bound for the unrestricted envelope.

Further independent result: write α=1+2/r, s=ξ+ζ. Then
    ξ²+(r/2)ζ² = s²/α + (1+r/2)(ξ−s/α)².
Thus L_λ(j)=min_s [j e^s+λ s²/(2α)]. Strict convexity and coercivity imply a unique minimizer. Set t=−s; stationary equation t e^t=α j/λ, unique t≥0 by monotonicity (t=0 iff j=0). Equivalently t=W_0(αj/λ). The exact optimum and parameters are
    L_λ(j)=(λ/α)(t+t²/2), ξ*=−t/α, ζ*=−2t/(rα).
The derivative in j is exp(−t)∈(0,1], by implicit differentiation or envelope equality (right derivative at 0); L is increasing, concave and 1-Lipschitz on [0,∞). The bracket 0≤t≤αj/λ also gives control of log parameter displacement. For j≥0:
    max(0, j−α j²/(2λ)) ≤ L_λ(j) ≤ min(j, j−α j²/(2λ)+α² j³/(2λ²)).
Lower: e^s≥1+s and optimize the quadratic. Upper: s=0 and s=−αj/λ, using e^(−u)≤1−u+u²/2 for u≥0 by integrating e^(−u)≤1 twice. The quadratic lower bound is the one used p.488; cubic one-sided error is an additional quantitative refinement. No asymptotic expansion is used as a premise. These estimates apply pointwise and integrate over any finite table; equality between the table's unrestricted envelope and averaged L in §7.6.6 remains unproved.

## 4. Sources and separation

Historical comparator: J.H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed. (2009), VIII §9, Remark 9.4 and Lemma 9.5 p.251, https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf — verified positive-definiteness argument and finite-level-set condition. N. Boumal and P.-A. Absil, *Discrete regression methods on the cone of positive-definite matrices* (2011), §4 eq.(5), https://www.nicolasboumal.net/downloads/Boumal_Absil_Discrete_regression_methods_on_the_cone_of_positive_definite_matrices.pdf — ordinary affine-invariant exponential and logarithm; half weighting in candidate is distinct. NIST DLMF §4.13 eq.(4.13.1), https://dlmf.nist.gov/4.13 — principal nonnegative Lambert W branch; current page accessed Dec 31, original DLMF is historical but this current page was not pinned to pre-cutoff revision. Explicit elementary stationary proof above independent of that source. Search did not establish any new candidate arithmetic premise. [34] §16.3 and [36] Lemma 3.20 remain unresolved in this increment as noted 212.

## 5. Reproducible exact finite checks

Ordinary rational SPD 2×2 matrices and rational directions; test formula by similarity to a rank-one idempotent without numerical square roots. Exact rational completion of square; certify scalar roots with Taylor enclosure for e^t on [0,4], geometric remainder bound, bisection (derivative of t e^t at least 1). For tested αj/λ≤24, t≤min(αj/λ,4). All 7,440 rank-one updates, 360 quadratic splits and 96 certified scalar minima passed (7,896 cases); maximum t-bracket width 1/67108864, all interval arithmetic exact. L interval follows by monotone polynomial λ/α(t+t²/2), width ≤5 λ/α times t width for t≤4. No cryptographic targets, no floating-point or Lean run. This verifies only finite supporting examples, not the full candidate.

```python
from fractions import Fraction as F
from itertools import product

def tr(A): return sum(A[i][i] for i in range(len(A)))
def mm(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def outer(x,y): return [[a*b for b in y] for a in x]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]

# Rational SPD C; update C' = C+(q-1) C l l^T C/(l^T C l).
# Instead of square roots check the similar rank-one projector A=l l^T C/(l^T C l).
nproj=0
for a,b,d in product(range(1,5),range(-2,3),range(1,5)):
    if a*d<=b*b: continue
    C=[[F(a),F(b)],[F(b),F(d)]]
    for l in product(range(-2,3),repeat=2):
        if l==(0,0): continue
        u=mv(C,l); s=dot(l,u)
        A=[[x/s for x in row] for row in outer(l,u)]
        assert mm(A,A)==A and tr(A)==1
        for q in (F(1,4),F(1,2),F(1),F(2),F(4)):
            T=[[x+(q-1)*y for x,y in zip(row1,row2)] for row1,row2 in zip(eye(2),A)]
            D=mm(C,T)
            assert D[0][1]==D[1][0] and D[0][0]>0
            assert D[0][0]*D[1][1]-D[0][1]**2==q*(a*d-b*b)>0
            assert dot(l,mv(D,l))==q*s and tr(T)==1+q
            nproj+=1

nsplit=0
for r,x,y in product(range(1,9),map(F,range(-4,5)),(F(-2),F(-1,3),F(0),F(1,2),F(2))):
    alpha=1+F(2,r); s=x+y
    assert x*x+F(r,2)*y*y==s*s/alpha+(1+F(r,2))*(x-s/alpha)**2
    nsplit+=1

# Exact enclosure e^t for 0<=t<=4, 24 Taylor terms after constant.
# Remainder bounded by geometric series of term ratios <=4/26.
def exp_bounds(t):
    assert 0<=t<=4
    term=F(1); p=term
    for k in range(1,25):
        term*=t/k; p+=term
    tail=term*t/25/(1-F(4,26))
    return p,p+tail
nroot=0; maxwidth=F(0)
for r,lam,j in product((1,2,3,8), (F(1,2),F(1),F(2),F(4)), (F(0),F(1,16),F(1,4),F(1),F(2),F(4))):
    alpha=1+F(2,r); x=alpha*j/lam
    lo=F(0); hi=min(x,F(4))
    # x<=24; 4 exp(4)>24 follows from three Taylor terms.
    assert hi*exp_bounds(hi)[0]>=x
    for _ in range(28):
        t=(lo+hi)/2; a,b=exp_bounds(t)
        if t*b<x: lo=t
        elif t*a>x: hi=t
        else: # f'(t)>=1 for t>=0, hence uncertainty <= b*t-a*t.
            lo=max(lo,t-(t*b-x)); hi=min(hi,t+(x-t*a))
            break
    assert hi-lo<=F(4,2**28)
    maxwidth=max(maxwidth,hi-lo)
    low=lam/alpha*(lo+lo*lo/2); high=lam/alpha*(hi+hi*hi/2)
    assert low>=j-alpha*j*j/(2*lam)
    assert high<=j
    assert high<=j-alpha*j*j/(2*lam)+alpha*alpha*j**3/(2*lam*lam)
    nroot+=1
print("rank-one updates",nproj,"quadratic splits",nsplit,"certified scalar roots",nroot,"total",nproj+nsplit+nroot,"max bracket",maxwidth)
```

## 6. Disposition

Ordinary rank-one coordinate minimization, explicit relative Gram rounding estimate and exact scalar convex optimum established. Conditional reconstruction of §7.6.2 through Def.7.47. Next §7.6.3 pp.482–483 bounded exchange, exact clamping cut formulas and truncated-distance contraction; then §7.6.4 thin-slot arbitrary competitor comparison. No decisive global contradiction. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished.
