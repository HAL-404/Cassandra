# 030 — Proximal label comparison and dependency map
Date: 2026-12-22 (America/Chicago). Continuation of 029. Pure mathematics; no cryptographic experiments.

## 1. Corrected target and sources
Read the charter, December 22 log (029) and audit 029 before continuing. Rechecked the uploaded BSD manuscript SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. The earlier shorthand "packet law (4.108)" is imprecise: the actual target is **Proposition 4.108, Comparison with additional labels, printed p. 270**. It is a proximal objective comparison, not itself a tensor certificate theorem.

Actual citation route in the uploaded candidate:
- Introduction p. 11 cites [66, Theorem 5.8] and [67, Theorem 1.3] for the restriction families in [36,34]; [35, Theorem 1.1] enters through [36]. [66] is [AR], [67] is the simultaneous adelic comparison preprint. No direct invocation of [AR] Section B is stated in the proof of 4.108.
- Proposition 3.43, pp. 63–64, invokes [36, Theorem 3.5] for a common geometric tensor functional and fixed local averages, [36, Theorem 3.24] for basis cost, and [34, Theorem 9.27, Sections 8–9 and 14–15] for uniformity, finite arithmetic estimates and construction. Theorem 3.82 p. 107 explicitly uses the same functionals and Final model.
- Assumption 4.98 p. 253 includes strictified flag calculus and ring operations, legality and pair laws for Low presentations, bounded rounding, reduction of graph flags and separately lifted local units with displacement bounds. Theorem 4.101 p. 254 uses this assumption; Proposition 5.12 p. 317 asserts it, with the joint verification beginning in §5.3 p. 320. Proposition 4.108 is conditional on this assumption. Section 4.9.3 pp. 269–270 also uses Theorem 4.25 and dilution preservation of energies. The assertion about the minimum after specialization is not supplied by the finite metric argument alone.
- Retrieved [36] *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, December 19 candidate, [pinned TeX source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob `12fe1d7513ec9d97d2b1977f44b4a49fa674d521`. Lines 9633–9677 (theorem title Arithmetic tensor product formula, TeX label B:gp) specify K, embeddings, weights [K_v:Q_v]/[K:Q], normalized p-adic absolute value, a single H and families P_(v,t) with one fixed positive normalized average independent of tensor. The weighted deficit inequality is bounded by (1/t) times the weighted archimedean log Euclidean norm, for finite S containing every nonintegral place. Lines 9697–9707 explicitly refer to [SA] Theorem 1.3 in the plane and require a simultaneous extension to arbitrarily high dimensional apartments and tripod rays. Lines 10568–10594 state the Euclidean product formula, including Radon laws at each prime, exact local-degree distribution, pointwise integral comparison and expected sum bound; these are candidate assertions, not measurements or established premises. The localized packet estimate at 10314–10338 is a separate theorem from BSD Proposition 4.108.
- Historical baseline check: K.-T. Sturm, *Probability Measures on Metric Spaces of Nonpositive Curvature* (2003), Prop. 4.4, eq. (4.2), manuscript p. 15, [author-hosted PDF](https://www.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Karl-Theodor_Sturm/papers/paper41.pdf#page=15). Verified the variance bound and its proof using geodesic squared-distance convexity and t tending to zero. This is an established antecedent for the following abstract argument; it does not prove the newer tensor or transfer assumptions. Keep the dated pre-December-19 baseline unchanged; December 11/14 candidate manuscripts are not promoted to established results by their dates.

## 2. Independently proved finite lemma (conditional model of 4.108)
Let (M,d) be a complete CAT(0) space, G a nonempty finite group, and D on M^G the root mean square of coordinate distances. Let C(x)=(x)_w be the diagonal copy. Coordinatewise geodesics make M^G CAT(0) by summing the CAT(0) squared-distance inequality with weights 1/|G|. Let J on M and L on M^G be finite geodesically convex losses bounded below and lower semicontinuous. For fixed u in M use
    f(x)=J(x)+d(x,u)^2/2,
    F(z)=L(z)+D(z,C(u))^2/2.
Assume F(C(x))=f(x) for every x and F(T_a z)=F(z) for every a in G, with (T_a z)_w=z_(wa). These are substantive hypotheses, not automatic for arbitrary enlarged tests.

Both objectives satisfy the strong convexity inequality
    F(gamma(t)) <= (1-t)F(z)+t F(y)-t(1-t)D(z,y)^2/2
(and the analogous inequality for f). To see existence, put m=inf F (finite because loss bounded below); for minimizing sequence z_i, the midpoint inequality gives D(z_i,z_j)^2 <= 4(F(z_i)+F(z_j)-2m). Therefore it is Cauchy, converges by completeness, and lower semicontinuity attains m. Likewise for f. For a minimizer Z, apply the same inequality to a geodesic from Z to Y and use F(Z)<=F(gamma(t)); divide by t>0 and send t to zero to get F(Y)>=F(Z)+D(Y,Z)^2/2. In particular the minimizer is unique. This proof is separate from any claim about external strictification, which need not have the assumed completeness.

Translation invariance implies that each T_a Z is also a minimizer, so T_a Z=Z. The G-action is transitive on the coordinate set, hence Z=C(x*) for one x*. Since F(C(x))=f(x), x* minimizes f. C is an isometry by the metric normalization. Consequently for every Y in the enlarged space,
    F(Y) >= min f + D(Y,C(x*))^2/2.
Thus the exact finite metric portion of 4.108 is proved under the stated model assumptions, without any tensor geometrical input.

## 3. Error bookkeeping for the nonexact argument
If the strong convexity gap is exact but F(T_a z)-F(z) <= delta uniformly (delta>=0), the gap at Z gives D(T_a Z,Z)^2<=2 delta. Averaging over a and w, the bijection (w,a)->(w,wa) yields
    (1/|G|^2) sum_(w,v) d(Z_w,Z_v)^2 <= 2 delta.
Some v has D(Z,C(Z_v))<=sqrt(2 delta). If F is L0-Lipschitz on the relevant pair, and |F(C(x))-f(x)|<=eta for all relevant x (including a minimizer of f and this slice), then
    min f - eta - L0 sqrt(2 delta) <= min F <= min f + eta.
Uniformity and the scope of the Lipschitz bound matter; exact convexity alone does not bound L0. This quantifies the slice averaging step of pp. 269–270.

More generally if the pool gap at its minimizer Z is F_pool(Y)>=mu_ext+D(Y,Z)^2/2, and mu_ext>=mu_reg-alpha and D(Z,Xbar)<=beta, the reverse triangle inequality and difference of squares give
    F_pool(Y) >= mu_reg+D(Y,Xbar)^2/2
                 -alpha-beta (D(Y,Z)+D(Y,Xbar))/2.
If both distances are <=R, the final error is <=alpha+beta R. This identifies the actual required value and size conditions at the last step: alpha negligible at g and beta times the sum of distances negligible at g. It does not justify the claim that those estimates hold on the BSD pool. To transfer the lemma to the manuscript model, one must account for errors in the objective gap itself, legal slices, simultaneous Lipschitz constants (including proximal terms on bounded boxes), preservation of pair laws and the dilution estimate through g. A merely pointwise small defect cannot replace a uniform bound after choice of slices.

## 4. Exact arithmetic model and counterexample
Executed Python standard library, exact Fraction arithmetic; 2,197 rational triples verified the gap identity, all three translations, and pair-average identity. First attempted counterexample used int division, producing a float comparison failure; corrected by constructing all inputs as Fraction and reran successfully. No approximate numerical tolerance used.

```python
from fractions import Fraction as Q
from itertools import product
G = range(3)
x = Q(3,2)
def small(y): return (y-1)**2/2+(y-2)**2/2
def ext(z): return sum(map(small,z))/3
def d2(z,w): return sum((a-b)**2 for a,b in zip(z,w))/3
grid = [Q(i,2) for i in range(-4,9)]
n = 0
for z in product(grid, repeat=3):
    assert ext(z)-small(x) == d2(z,(x,)*3)
    for a in G:
        assert ext(z) == ext(tuple(z[(i+a)%3] for i in G))
    assert sum(d2(z,tuple(z[(i+a)%3] for i in G)) for a in G)/3 == sum((u-v)**2 for u in z for v in z)/9
    n += 1
assert n == 2197
b = tuple(map(Q,(-1,0,1)))
def nonsymmetric(z): return sum(((a-v)**2+a*a)/2 for a,v in zip(z,b))/3
assert nonsymmetric(tuple(v/2 for v in b)) == Q(1,6)
assert nonsymmetric((Q(0),)*3) == Q(1,3)
```
The last objective has copied proximal input zero, but unequal label losses. Completing squares gives unique enlarged minimizer b/2 and minimum 1/6, while restricting to the diagonal yields the unique minimum 1/3 at zero. Thus even exact diagonal identity (define the small objective as the restriction), convexity, and an isometric copy do not imply equal enlarged minimum without symmetry. This is a counterexample to omitting a hypothesis, not to the published conditional proposition.

## 5. Status and next obligation
Finite exact comparison and quantitative final error implication independently proved. No direct citation bridge from [AR] Section B to the variational inequality was established; the route found runs through [36]/[34], restriction, transfer and dilution. Theorem 4.101 and Proposition 5.12, the uniform estimates in §5.3 and Theorem 4.25, and the existence and general comparison of functionals in [36] remain unverified. In particular neither [AR] local certificate sufficiency nor this abstract lemma establishes the uniform existence of applicable certificates. Next inspect BSD §5.3.1 onward for the exact proof of Assumption 4.98(2) (pair law and rounding) and its use of [34] restriction/size conditions, then [36] general Euclidean-to-tripod comparison. No decisive global gap found; BSD not independently verified. No professor decision required.
