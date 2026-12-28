# Audit 151 — proximal iteration, error budget and legal existence

Date: 2026-12-28 (Central). Continues audit 150. Pre-Dec.19 historical baseline unchanged; post-cutoff model claims remain under audit.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.81–83, §3.6.2.5 (constructing proximal minimizer), Definition 3.59 pp.74–75. Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Next §3.6.2.6 starts at p.83.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, public openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L38961). Lines 38922–38989 grading, cumulative meets and cost contraction; 39030–39079 lift/packing on smaller scale (local equations alone may not give uniqueness), 11901–12016 flag concavity/metric, 38519–38540 Unroll. Prior audits 149–150 have checked algebra of these dependencies conditionally.
- Historical comparators: K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Mathematics 338 (2003), 357–390, Prop.4.3 electronic manuscript p.14, [PDF](https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf#page=14): existence and uniqueness of barycenter in global NPC space, for finite-second-moment law minimizes mean squared distance. Miroslav Bačák, *Computing Medians and Means in Hadamard Spaces*, SIAM J. Optim. 24 (2014), 1542–1566, [DOI 10.1137/140953393](https://epubs.siam.org/doi/10.1137/140953393), [arXiv:1210.2145](https://arxiv.org/abs/1210.2145), §3 component-resolvent method. These classical theorems concern actual Hadamard spaces; they do not realize legal flags in a nonstandard category. The manuscript's step is a deterministic interpolation of all sampled candidates, not an application of Bačák's random-resolvent convergence theorem.

## 1. Independent update inequalities

Assume a geodesically convex score box B in a flag metric with comparison and superadditive pairing from audit 150, diameter R, score magnitude bounded. Objective J(X)=L(X)+(1/2)E_Z D(X,Z)^2, with input law in B and L nonnegative linear combination of terms l_i(X)=−⟨H_i,U_i(X)⟩ (word costs and additional fixed pairing rewards); U_i is the prescribed affine isometric amplification, coefficients w_i≥0 with sum W. If W>0 define sample f by: probability 1/2 select squared distance to Z according to input law; probability 1/2 choose index with probability w_i/W and use f=−⟨2W H_i,U_i(X)⟩. For W=0 use zero term on that branch. Exactly E f(X)=J(X). This is an averaging device, no actual random choice or sampling estimate.

For 0<η≤1/2 and f(X)=D(X,Z)^2 use X'=[X,Z]_(2η). CAT(0) gives
D(X',Y)^2≤D(X,Y)^2+2η(f(Y)−f(X))+4η²D(X,Z)^2−2η D(X,Y)^2.
Dropping the negative term bounds remainder by 4R²η². No minimizer is assumed.

For f(X)=−⟨H,U(X)⟩ with H already scaled by 2W, put A=U(X), B'=U(Y), Q=A+ηH (binary cone addition). In the common apartment of A,H, ‖Q‖²=‖A‖²+2η⟨H,A⟩+η²‖H‖². Pairing superadditivity gives ⟨Q,B'⟩≥⟨A,B'⟩+η⟨H,B'⟩. Therefore
D(Q,B')²≤D(X,Y)²+2η(f(Y)−f(X))+η²‖H‖².
Scores of H may be signed; coefficient η is nonnegative, which is the required direction for cone addition. This derivation does not treat the entire flag space as a vector space.

For packed U(Y), grading along the tree of amplifier blocks preserves weighted marginals and increases pair upper tails, hence decreases mean squared cost to the corresponding packed comparator, by [34] 38979–38989 and audit 150's mixed-difference proof. Undo common offsets and label shifts on each resulting block; these are isometries of each corresponding pair. Reassembly by labels or uniform choice of word position yields candidates with E D(X',Y)^2 bounded by the last display (as long as grading/packing constructions are exact or uniformly controlled). Clipping candidates to B cannot increase distance to any Y in B, by scalar clipping from audit 150. A common C=max(4R²,sup‖2W H_i‖²) bounds both remainders. Uniform score bounds and W ensure C is s-moderate; also allow zero pairing branch. For rounded amplifications incorporate an additive squared-distance error ε0 in this bound; the exact inequalities first hold without rounding.

## 2. Quantitative deterministic averaging and telescoping lemma

For any finite family of candidates C_i with probabilities p_i on a binary tree, each merge interpolates its children with conditional probabilities. Convexity of squared distance implies the root's squared distance to Y is at most Σp_i D(C_i,Y)^2 (not necessarily squared distance from a canonical barycenter). Zero-mass nodes arbitrary: they have zero contribution at any positive-mass ancestor. If all nodes in B are rounded by distance at most δ to representatives also in B, each merge changes squared distance by ≤2Rδ, using |a²−b²|≤2R|a−b|. Level weights sum ≤1, so total error ≤2R δ D_tree, no multiplication by number of leaves. For an objective K-Lipschitz on B, convexity gives analogous root objective error ≤Kδ D_tree. Neither assertion requires associativity of interpolation.

Suppose N≥1, for each step i and every comparator Y in B the actual common update obeys
D(X_(i+1),Y)² ≤ D(X_i,Y)² + 2η(J(Y)−J(X_i)) + Cη² + ε,
with uniform per-step squared-distance error ε (may use maxima of actual representative errors). Summing over steps, dropping the nonnegative last squared distance, yields
(1/N)Σ_(i=0)^(N−1) J(X_i) − J(Y) ≤ R²/(2ηN) + Cη/2 + ε/(2η).
Combining those N iterates by weighted interpolation and rounding gives a *single* candidate Xbar, independent of comparator, with
J(Xbar)−J(Y) ≤ R²/(2ηN) + Cη/2 + ε/(2η) + Kδ D_out.
Here D_out is averaging-tree depth, and K can be taken as R+Σw_i‖H_i‖ for pairing-only loss plus squared-distance term, since four-point gives pairing Lipschitz constant ‖H‖ and U_i is isometric; for ordinary word terms use K≤R+W. Exact constants may be enlarged for mixed terms. If each of the N inequalities has different errors, ε can be replaced by their arithmetic mean; no need for independence of errors. Source p.82 is this inequality with relevant negligible errors suppressed. A fixed per-step error must be small compared with η: if ε stays constant and η→0, ε/(2η) does not vanish. Similarly, use the average of *pre-update* states indexed 0,...,N−1; the telescoping bound does not on its own bound the last iterate's objective.

## 3. Scale and precision audit

Let d be infinite, G=exp((log d)^2), s positive infinite Tiny meaning log s=o(log d). Choose T=ceil exp(sqrt(log s log d)) (an explicit admissible choice): log T=o(log d), and log T/log s→∞. Consequently T is Tiny but exceeds every standard power of s. Take N=T, η=T^(-1/2), so for any fixed s-moderate C,R, both R²/(2sqrt T) and C/(2sqrt T) are s-negligible. If tree depth D_tree≤d^(.00002+o(1)) and δ≤1/G, the per-step tree error 2R D_tree/G is T-negligible: for every fixed k, log(T^k R D_tree/G) ≤ o(log d)+(.00002+o(1))log d−(log d)^2→−∞. The same holds for final averaging error K D_out/G. With uniformly T-negligible intermediate candidate errors ε0, ε/(2η) is still negligible at T (multiplication by sqrt T retains negligibility). All error terms therefore vanish through s. The actual objective error is controlled uniformly in the iterations for each fixed competitor; since the trajectory is independent of Y, checking any given Y supplies the requisite universally quantified residue inequality without simultaneous selection of all competitors.

Important: one cannot telescope a tree at scale T when its depth is Small but not T-moderate. The source p.82 telescopes at Deep, with uniformly legal representatives, then uses the bound to pass to T. For the T iterations, T-moderate count is valid at T; residual errors from individual steps remain negligible even under this sum and division. Reading the final candidate at s with the same score and distance representatives avoids replacing a genuine optimization inequality by an uncontrolled pointwise limit. This proves the optimization estimate conditional on the legal execution and representation hypotheses, not a proof of their existence.

A convex score box [a,b] of positive diameter Dbox admits max(1,ceil(G Dbox)) equal intervals, spacing ≤1/G; Dbox=0 is singleton. Scores within the box can be rounded monotonically. With s-moderate endpoints and intermediate amplifier offsets, all these grids are Deep-moderate counts and uniform rounding errors remain negligible at T. A word's offsets can be rounded on a common grid before the grading comparison; replacing scores/offsets by errors δ adds a bounded multiple of δ to distances (audit 150) before squaring on the uniformly bounded amplified score box. This still needs the supplied uniform bounds on scores and alphabets; cannot assume arbitrary unbounded offsets or merely finitely many external tests.

## 4. Realization by PP and the nonstandard nesting problem

BSD p.82–83 proposes a single internal DAG whose node outputs encode all cuts of all scores. Source [34] 38519–38540 guarantees legal solutions only with admissibility, comparable units, bounded index/depth and legal homogeneous additive relation families; it expressly gives no external induction along nonstandard paths.

The local flag repair is sound: for raw descending-list candidates U_1,...,U_m, replace each by running meet of preceding cuts (set first cut whole and final cut zero; running meets on the intervening cuts). The resulting chain is nested; if raw was already a flag with endpoints, this replacement is identity. Balanced meets are actual greatest lower bounds by [34] 38967–38975: deficit δ(X,U)=ℓ(X)−ℓ(X∩U) is at least each child deficit and at most their sum. The upper inequality follows by injection of X/(X∩U∩V) into X/(X∩U)⊕X/(X∩V). For any common lower bound X of the leaves the upper estimate summed over the tree gives zero deficit at root; each root is below each leaf by lower bound along the corresponding path. Use uniform legal errors, moderate count of score arguments, and moderate depth to telescope, not ordinary induction over nonstandard length. Dual proof for joins uses quotient/image and sums. By imposing the repair after *each* flag instruction, any solution of the augmented local relations has flags on its immediate inputs, so original instruction outputs are nested already and repair acts as identity. This reasoning is local at every node, not induction from the initial state. A mere recursive assertion on raw cuts without repair would not justify nonstandard flag nesting.

For cone sums the score list is internally determined by pair scores and each cut is a join of intersections; finite joins/intersections are PP constructions via additive relation and projection. Grading uses projection and kernel (paired output), packing uses binary splits/merges, and score changes select existing cuts (including constants). These give admissible gate recipes *if* register representations and joint legality hold. Log score grid counts O(log G) and each instruction has depth polynomial in log G (balanced join/meet); Small trees for packing/averaging can have depth d^.00002+o(1). Multiply by T Tiny and Tiny depth of enclosing calculation and fixed polynomial factors in log G: still d^.00002+o(1) hence within Wide d^.00003+o(1). Product/dependent-sum indices remain within prescribed log count provided uniform input bounds, as asserted p.83; direct DAG references avoid exponential copying of preceding subgraphs. The proof is conditional on actual legal families of registers/arrows, admissible units, and Unroll. An externally defined limit of individually legal cuts need not be jointly legal, so these requirements are substantive and not verified by the optimization inequality.

## 5. Alternative classical derivation and limitation

In an actual complete CAT(0) space with closed convex score box, continuous bounded-below J satisfying 1-strong geodesic convexity, existence follows without explicit iterations: choose minimizing sequence x_n with J(x_n)≤inf J+ε_n. Midpoint comparison gives D(x_n,x_m)^2≤4(ε_n+ε_m), since J(midpoint)≥inf J. Hence sequence Cauchy, closed complete box supplies limit, lower semicontinuity attains infimum. This proves classical existence under explicit hypotheses, consistent with Sturm Prop.4.3 for L=0. It is not a replacement for the new manuscript's internal construction, because the legal state space at a residue need not be topologically complete or closed under selecting such limits. Example (0,1] with usual metric and J(x)=x²/2 is strongly convex with inf=0 not attained. Even if an external completion exists, its new points do not automatically have legal representatives. The manuscript provides an internal approximate-minimum route precisely to avoid this dependency.

## 6. Exact finite tests

Python standard library, rational arithmetic, ordinary real-line finite-step averaging and small subspace meets. No actual nonstandard category simulated. In the scalar model L(x)=−h x and Z equally likely z1,z2, sample candidates weights 1/4,1/4,1/2; the pairing branch is scaled by 2h. Rounded average uses grid 1/256. Exact minimizer obtained by clipping mean input +h to [−2,2]. All tested inequalities include the stated explicit rounding error.

```python
from fractions import Fraction as F
from itertools import product
from math import isqrt
clip=lambda x:max(F(-2),min(F(2),x))
counts=[0,0,0,0]
# real-line CAT(0) special case: exact one-update inequalities
grid=[F(i,2) for i in range(-4,5)]
for x,y,z,h,t in product(grid,grid,grid,range(-3,4),(2,3,4,8)):
    eta=F(1,t)
    p=(1-2*eta)*x+2*eta*z
    assert (p-y)**2<=(x-y)**2+2*eta*((y-z)**2-(x-z)**2)+4*eta**2*(x-z)**2
    q=clip(x+eta*h)
    assert (q-y)**2<=(x-y)**2+2*eta*h*(x-y)+eta**2*h*h
    counts[0]+=2
# full deterministic averaged trajectory, with rational rounding at each update
def roundgrid(x,G):return clip(F(round(x*G),G))
for z1,z2,h,T in product((-2,-1,0,1,2),repeat=4):
    if T<=0:continue
    # replace T by perfect square, eta<=1/2
    T=(T+2)**2;eta=F(1,isqrt(T));G=256
    J=lambda x:((x-z1)**2+(x-z2)**2)/4-h*x
    minim=clip(F(z1+z2,2)+h)
    x=F(0);hist=[];R=4;C=max(4*R*R,4*h*h)
    for _ in range(T):
        hist.append(x)
        p=(1-2*eta)*x+2*eta*z1
        q=(1-2*eta)*x+2*eta*z2
        r=clip(x+2*eta*h)
        xn=roundgrid(p/4+q/4+r/2,G)
        for y in grid+[minim]:
            assert (xn-y)**2<=(x-y)**2+2*eta*(J(y)-J(x))+C*eta**2+F(2*R,G)
            counts[1]+=1
        x=xn
    avg=sum(hist)/T
    gap=J(avg)-J(minim)
    assert 0<=gap<=F(R*R,2*eta*T)+C*eta/2+F(R,G*eta)
    counts[2]+=1
# cumulative meet repair of arbitrary raw outputs in finite vector space
V=frozenset(range(4));zero=frozenset([0])
S=[frozenset(x for x in V if b>>x&1) for b in range(1,16,2)]
S=[u for u in S if all(x^y in u for x in u for y in u)]
for raw in product(S,repeat=3):
    fixed=[V]
    for u in raw:fixed.append(fixed[-1]&u)
    fixed.append(zero)
    assert all(b<=a for a,b in zip(fixed,fixed[1:]))
    if all(b<=a for a,b in zip(raw,raw[1:])):assert tuple(fixed[1:-1])==raw
    counts[3]+=1
print(counts,sum(counts))
```

Observed (exit 0): [40824, 31250, 250, 125] 72449. Counts: one-step inequalities, rounded trajectory comparisons with competitors, final objective bound, nesting repair. Zero numerical rounding error (intentional exact mesh rounding included); no Lean run.

## Disposition / next task

Proved quantitative averaged-update, error telescope and candidate objective bound, independent classical completeness alternative, explicit nesting repair and scale arithmetic. Reconstructed BSD §3.6.2.5 conditional legal proximal existence: no new algebraic contradiction found, but actual Deep joint admissibility/Unroll/representation remains imported and finite tests cannot close it. Next §3.6.2.6 pp.83–84 two-distance contraction, monotonicity and mean preservation, packing/mutuality, absorbing boundary existence/uniqueness. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD independently unestablished. No changes to other repositories, publication, spending or cryptographic targets.
