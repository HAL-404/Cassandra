# 131 — Common coordinate recovery of local wire distances

2026-12-27 Central. Continued checkpoint 130, main dff7d809db9659882d5d152930a305cf12a38bfe. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log 812fb4d47463d8f2ea56f8ab5ed4ce4133e08a9f and audit 130 blob 18194457367318681c221aed14cdb1a3d93f3e1f; compared 009, 010, 030, 075 and 107. Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; pp.11–12 cite [66,67] for restriction families [36,34]. No historical baseline edits.

## 1. Pin and dependency separation

[36], *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, Dec 19 2026 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Theorem 3.10 (10568–10594) requires all finite Euclidean dimensions, not the plane alone; 13145–13162 closes its modular comparison conditionally. Theorem 3.11 (13164–13214) is stronger: a single tensor functional and compatible laws on products of stars, including tensors whose sites lie in no one apartment. The tripod example has three unit-radius ray points and the product of three binary pair wires has value 6; folding all three pages onto the same ray instead collapses every pair. The geometric metric gluing of trees is not a proof of tensor gluing.

13215–13365 reduces the height condition to/from the adelic loss inequality using arbitrary tensor powers; 010 already audited the conditional envelope and converse. 13554–13655 is the separate recovery of metric from potentially contracted local wire distances after the height condition. Here we give a finite common-slice lemma with a stronger aggregated constant; this does not prove the premise about CAT(0) extensions in 13365–13552, nor the construction of the global H on all star powers. The manuscript cites [HC], (5.3) and §6 at 13556; bibliographic identification was not independently established in this increment. It is not needed for the following elementary proof. Historical independent antecedent: K.-T. Sturm, *Probability Measures on Metric Spaces of Nonpositive Curvature* (2003), [author-hosted PDF](https://www.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Karl-Theodor_Sturm/papers/paper41.pdf), Definition 2.1 equation (2.1), pp.4–5, and Proposition 3.4 on trees. Verified the midpoint inequality; historical evidence separate from later candidate claims.

## 2. Conditional common-slice lemma, with joint weighted error bound

Let X be a finite product of stars, D a nonempty finite alphabet in X, q=|D|, L=diam D, m>=1, and d the prescribed root-sum-square product metric on X^m. Assume one global H on X^m satisfying the source's height condition, homogeneous and convex along simultaneous geodesics. For each of finitely many scales lambda>0 let the source's conditional envelope procedure supply common local laws of functionals, indexed by the finite places v of a number field K. Assume each supported local wire pseudometric rho has a CAT(0) extension after identifying zero distances (or directly satisfies the four-point squared-diagonal inequality), is bounded above by d, and the expected adelic bound holds for each integral tensor with nonnegative local deficits. For a binary wire the archimedean Frobenius norm is sqrt(2) at every embedding, so its base-2 height is 1/2. Consequently for any fixed a,b in X^m and finite F of finite places,
    sum_(v in F) n_v E[d(a,b)-rho_(v,lambda)(a,b)] <= lambda/2,
where n_v=[K_v:Q_p]/[K:Q]. All laws must be on whole functionals, not individually chosen for different pairs. No independence between places assumed.

Let U,V be independent uniform words from D^m. U^I replaces coordinates of U in I by the corresponding letters of V; empty I leaves U unchanged. For fixed rho put E_I=E_{U,V} rho(U,U^I)^2. For disjoint I,J consider the square U,U^I,U^(I union J),U^J. In a CAT(0) extension, take the midpoint of one diagonal, apply the squared midpoint inequality with the remaining two vertices, and use (a+b)^2<=2(a^2+b^2) on the other diagonal. This proves that the sum of squared diagonals is at most the sum of four squared sides. The two diagonals have the same expected square E_(I union J), by the independence and exchangeability of U_i,V_i. Each pair of opposite sides has expected squares E_I and E_J respectively, hence E_(I union J)<=E_I+E_J. In contrast E_{U,V} d(U,U^I)^2 is exactly additive in disjoint I,J. Write Delta_I=E_{U,V}[d(U,U^I)^2-rho(U,U^I)^2], then
    0 <= sum_i Delta_{ {i} } <= Delta_{[m]}.
This holds for each sample separately and survives expectation over its law. By 0<=rho<=d<=L sqrt(m), each full-pair squared deficit is bounded by 2L sqrt(m)(d-rho). With adelic weights, finite F and a fixed lambda, sum_v n_v E_law Delta_[m] <= L lambda sqrt(m). Crucially this obtains the bound on the *sum* of weighted local losses directly rather than summing per-place bounds lambda/(2n_v). No number-of-places factor is needed.

Take a finite list Lambda of scales and finite F_lambda per scale and arbitrary positive scale weights t_lambda. Let C=(i,f) be a slice chosen by uniform i and independent uniform frozen letters f on the other m-1 coordinates. Put e_C(x)=word with x in coordinate i and f elsewhere. Define
    B(C)=q^(-2) sum_(x,y in D) sum_lambda t_lambda sum_(v in F_lambda) n_v E_law [d_X(x,y)^2-rho_(v,lambda)(e_C(x),e_C(y))^2].
The average over C is at most (L/sqrt(m)) sum_lambda t_lambda lambda. Some deterministic slice C has B(C) no larger than that. Diagonal pair deficits are zero and ordered off-diagonal pairs occur twice. Thus, for that same C,
    max_(x,y in D) sum_lambda t_lambda sum_v n_v E_law [d_X(x,y)^2-rho_(v,lambda)(e_C(x),e_C(y))^2]
        <= (q^2 L/(2 sqrt(m))) sum_lambda t_lambda lambda.
If q=1 or L=0, all pair deficits are zero. For any selected individual scale/place, the bound divided by t_lambda n_v bounds its expected squared deficit, and by Cauchy–Schwarz the expected distance deficit is at most the square root of that individual bound (since (d-rho)^2<=d^2-rho^2). In particular, for aggregate squared tolerance epsilon>0 it suffices that m>=ceil[(q^2 L sum t_lambda lambda/(2 epsilon))^2], or m>=1 when that threshold is zero. This sharpens the source's q^2 per-place sum estimate, with a factor of 1/2 from symmetry and simultaneous weighted budget. It is a finite-size existence statement, not an efficient algorithm for H or P, and the finite index sets must be fixed before increasing m.

## 3. The selected global system and limits

The chosen slice is a map on all X, not just D. Restriction of the given H and all local laws along this *same* slice preserves tensor identities, scalar normalization, domination and the product inequality on every integral tensor, because these held on the full X^m for the same H before restricting. For the global H only, its value on a fixed nonzero placed tensor along simultaneous motion of all frozen coordinates from f toward zero and beyond is convex on a whole real line: choose an opposite ray for each nonzero frozen star coordinate, use constant motion for zero coordinates. Distances between tensor sites remain unchanged along the line. Transport from any one site gives a finite upper bound, and convexity on R plus a global upper bound implies constancy (a nonzero secant slope would force unbounded growth in one direction). The restricted H therefore agrees with freezing at zero and is homogeneous by original homogeneity. This reasoning does not claim the local samples are homogeneous.

For a fixed finite field/placement family, the tensor values lie in bounded real intervals on nonzero tensors by transport and scalar normalization (entry extraction gives a lower bound, and transport of all legs from one site gives an upper bound); widths likewise bounded by spanning tree lengths. Hence on finite tests ordinary identities, direct-sum rule (soft-max continuous at width zero), domination and exact metric constraints are closed. Use the existing conditional compactness/law procedure of 107,127, taking each finite list with arbitrarily small tolerance, with same H for all local laws. Under that compactness, expectation of each squared deficit goes to zero; nonnegative continuous deficits then vanish everywhere on the support, not merely on a tensor-dependent full-measure set. Finite-place inequalities pass separately and nonnegativity gives the infinite sum. The extension across fields with local degrees and to finite-support products uses the compatible restriction compactness already audited in 127, now on the appropriate higher dimensional spaces. The Gaussian width for an entire apartment in all dimensions still invokes the source's general geometric normalization; 128 proved the planar variant only. No claim that existence on every finite product follows from the planar theorem; the very assumption of a compatible H on arbitrary finite powers is stronger than existence of unrelated apartment systems.

## 4. Necessity of the four-point premise: exact metric counterexample

For every m>=2, take D={0,1}, X=R, d(x,y)=sqrt(h(x,y)) on the binary cube, h=Hamming distance. Define rho(x,y)=f(h), f(0)=0, f(1)=3/4, f(k)=sqrt(k) for k>=2. This is a metric: f is increasing and subadditive on the nonnegative integers. For a,b>=2 subadditivity is the ordinary square-root inequality. For a=b=1, sqrt(2)<=3/2. For a=1,b>=2, sqrt(b+1)-sqrt(b)=1/(sqrt(b+1)+sqrt(b))<3/4. Cases with a or b zero are equalities. Apply to the Hamming triangle inequality. We have 0<=d-rho<=1/4 for *every* pair in *every* dimension, so an additive global bound of the wire-deficit type alone does not imply any repair by freezing. Every nontrivial one-coordinate fiber loses distance 1/4, squared distance 7/16. On each two-coordinate square the sum of squared diagonals is 4 and the sum of squared sides is 9/4, violating the necessary CAT(0) inequality. This is not a local tensor-functional example, and refutes only the weakened metric-only inference without four-point control.

Exact reproducible test (Python standard library, no rounding), including two deterministic Euclidean coordinate projection laws with relative weights 1/3 and 2/3. Their squared loss is additive; these are toy metric models, not proof of tensor existence.
```python
from fractions import Fraction as F
from itertools import product, combinations
def c(h): return F(9,16) if h==1 else F(h)
def le_root_sum(a,b,d):
    q=a-b-d
    return q<=0 or q*q<=4*b*d
tri=0; sq=0
for m in range(2,7):
    for x,y,z in product(range(1<<m),repeat=3):
        assert le_root_sum(c((x^z).bit_count()),c((x^y).bit_count()),c((y^z).bit_count()))
        tri+=1
    for i,j in combinations(range(m),2):
        for x in range(1<<m):
            assert 2*c(2)>4*c(1)
            sq+=1
case=0; subsets=0; pairs=0
for m in range(1,6):
    D=(0,1,2); q=len(D); N=(1<<m)-1
    for a,b in product(range(1<<m),repeat=2):
        w=[F(bool(a>>i&1),3)+2*F(bool(b>>i&1),3) for i in range(m)]
        delta=lambda I: F(4,3)*sum((w[i] for i in range(m) if I>>i&1),F(0))
        for I in range(1<<m):
            J=N^I
            assert delta(I)+delta(J)==delta(N)
            subsets+=1
        i=min(range(m),key=lambda i:w[i])
        M=sum((sum((w[i]*(x-y)**2 for x,y in product(D,repeat=2)),F(0))/q**2 for i in range(m)),F(0))
        assert M==delta(N)
        for x,y in combinations(D,2):
            assert w[i]*(x-y)**2<=F(q*q,2)*M/m
            pairs+=1
        case+=1
print('triangle checks',tri,'bad squares',sq,'law pairs',case,'subset checks',subsets,'slice pairs',pairs)
```
Executed output: triangle checks 299584, bad squares 1404 (oriented repetitions), law pairs 1364, subset checks 37448, slice pairs 4092. All assertions passed. No Lean or kernel verification, no security targets.

## 5. Next obligation and status

The local-metric recovery step 13554–13655 is now quantitatively reconstructed conditional on the global homogeneous height-compatible H on every finite power, envelope selection, integral restriction CAT(0) extension and compactness. This addresses one concrete strengthening over planar AH/SA. The additional branching step remains: [36] 13657–13999 cube control capacity, and subsequent 13999 onward permutations of bundles, sparsity, exact product and direct-sum laws and preservation of the height condition under folding. Next audit the cube resource lower bound and displacement/width estimate, compare earlier 010/011/075 to avoid repeating Euclidean component proofs; check the exact place-weighted height budget under induction. The main [36] Theorem 3.5, BSD Proposition 3.43 and the conditional proximal Proposition 4.108 (not the unrelated ERH equation (4.108)) still require these common arithmetic families plus the strictified flag/dilution and restriction assumptions in 030. AR modular seed, all-dimensional modular comparison, SA/AH, ERH, BSD remain independently unestablished; no decisive global gap or counterexample to BSD found. No professor decision required.
