# Audit 166 — branch specialization and lift proximal calculus
Date: 2026-12-29 (Central); continuation of 165, not a new BSD proof. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, printed pp.317–318 (5.12–5.14), 321–325 (§5.3.1–3), 326–328 (§5.3.4). New-claim audit; pre-2026-12-19 historical baseline untouched. All model-dependent statements below are implications, not independent establishment of the model.

## A. Branch modulus and wire inequality (5.12)
From 161 and 165, the bridge is annihilated by p^ceil(n(w+t/p)). Here p >= lambda^-8, t=2Ak lambda^.98, k asymptotic to lambda^(-.005), w asymptotic to lambda^2, and A moderate at the later scale. Thus (t/p)/w = O(A lambda^6.975), infinitesimal, and e=ceil(2nw) suffices. At an unramified rational prime, p O_K is the product of distinct prime ideals; powers give pairwise comaximal factors. CRT therefore allows simultaneous lifts of all local entries modulo p^e. With a fixed integral basis, reduce each integer coefficient into [0,p^e); archimedean log size bounded by e log p + log(sum of basis norms), before normalization by n. Include log of matrix dimension when taking row norms and verify moderation separately. A matrix whose determinant is a unit mod p and whose denominator is prime to p has inverse mod p^e by the adjugate identity. Lift the residue inverse independently (not a claim of a cheap global rational inverse). In the candidate grid the high branch label is sigma composed on the right with arithmetic Frob_p; this is a grid specialization rule, NOT a consequence of CRT. Assuming the stipulated grid and graph transfer, forward and inverse graph inclusions give equality of transported images. No unconditional construction of grid, branch law or action.

For finite-length modules, define Delta(X,Y)=length(X)+length(Y)-2 length(X intersect Y). For a direct decomposition A+B, grade X by X intersect A and projection to B. Exact kernel/image length gives the sum of graded discrepancies <= Delta(X,Y), because the grade of X intersect Y embeds into the grade intersections. For any finite collection of independent wires, sum the bounds; each consuming gate must be counted by occurrence (copying a wire is not free). Meet/join and quotient comparison use 165's discrepancy bounds. One radial rebate per prime, not one per gate; sections at the critical low width agree in the conditional comparison. This supports the wire calculation pp.322–324, but the degree separation, mass estimates and F-moderate PP uniformity remain premises. The manuscript's error terms include r/r', relative mass error, (w log(2/r)+c)/mu' and (t log(2/r')+c)/(N mu). For low presentations c<=lambda^1.4 and mu' on anchor order lambda^.98 (moderate constants), c/mu'=O(lambda^.42) (or weaker O(lambda^.38) with collars); w log(2/r)/mu'=O(lambda^1.02 log(2/r)); with N>=lambda^-8 and r/r'=lambda^.06 the displayed ratios vanish at the intended lower scales subject to the mass and moderation bounds. Do NOT infer arbitrary promotion of errors across registers. pp.324–325 additionally require low score grids and projected PP systems on both slots: no arbitrary pool point has been shown to have a low lift. Full quantitative legal specialization remains conditional.

## B. Affordable grid and minimizer (5.14(1), pp.326–327)
Work at residue P, C(Z)=(u/lambda)h(Z), using actual subbundle flags. Assume signed degree rules with uniform per-cut lower bound -epsilon (epsilon s-negligible), negligible whole-slot scaled height, positive homogeneity, segment convexity and shift invariance as supplied by 4.98/[34] §7.5. Clamping removes only nonnegative layers at P (not necessarily exactly on representatives). On grid spacing 1/s, if total width W is P-moderate and C is P-moderate, each scaled height h_i <= s(C+W epsilon), so all cuts are s-moderate. Comparison for projected pair systems then gives equality of distances. For general finite ordered lists choose a least-height cut among intervals overlapping each grid gap in positive width. These choices are nested: every interval overlapping an earlier gap is ordered before those exclusively overlapping a later gap, with at most one interval spanning both. Each new layer cost <= weighted old costs on that gap, including signed heights. Each score moves by at most a grid step in a common apartment. Thus the rounded flag has no higher cost and identical reduction at P, provided the claimed reduction contraction holds. There is no assumption all short individual layers have bounded height.

Existence is still conditional: encode nested lists as cumulative joins of tokens, use the class-Q selector with positive degree coefficients (non-subbundle reward minus infinity); mixed differences of joint tails express squared distance, and for a signed coefficient a use a L=(1+a+) L+(1+a-) (-L) with strictly positive multipliers. Constant competitor bounds c C(Z)+d²/2 for c>0 invertible at P, hence affordability by nonnegativity. This requires legality of the selector/reduction/payment and uniform representative choices; no theorem about ordinary CAT(0) spaces alone supplies these objects.

## C. Abstract proximal lemma — independently derived implication
Assume a geodesic CAT(0) cone pool, segment-preserving reduction Z->q on affordable lifts, nonnegative homogeneous convex C, scaling and constant shifts allowed, and attainment of D(x)=min_Z(C(Z)+d(x,q)^2/2). In any ordered residue where the following inequalities and arbitrarily small positive steps are valid, write p=Pi(x).
1. Test a lift segment at fraction t. Strong convexity of squared distance gives D(x) <= (1-t)D(x)+t(C(Z)+d(x,q)^2/2)-t(1-t)d(p,q)^2/2. Divide by t, take t down to 0: objective >= D(x)+d(p,q)^2/2. This proves unique reduction, not unique actual lift. An approximate minimizing competitor with excess eps has reduction distance <=sqrt(2eps).
2. Test scaled minimizer at factor t. The polynomial t C + (||x||²-2t<x,p>+t²||p||²)/2 is minimized at 1. Evaluating both 1±h yields C=<x,p>-||p||². Hence 2D=||x||²-||p||²>=d(x,p)^2. For sqrt(2D), use a fixed minimizer at y, Euclidean two-coordinate triangle inequality on (sqrt(2C), d(y,q)) and (0,d(x,y)); exchange x,y. Joint convexity of squared distance and cost gives convexity of D.
3. Four-point Cauchy–Schwarz in CAT(0): d(x,q)^2+d(y,p)^2-d(x,p)^2-d(y,q)^2 <=2ab where a=d(x,y), b=d(p,q), q=Pi(y). Add the two variance inequalities, testing opposite minimizers, to give b²<=ab; thus contract d2. For midpoint m of x,y and n of p,q, two CAT(0) inequalities give d(m,n)^2 <= quarter of all four cross distances squared -(a²+b²)/4. Four-point bound makes this <= average of corresponding distances squared -(a-b)^2/4. Convex lift cost and half-distance penalty save (a-b)^2/8; variance at m adds d(Pi(m),n)^2/2. Exact constants, no approximation or standard-part shortcut needed. This proves the metric parts of 5.14(1)–(3) assuming the hypotheses, not that the candidate's pool is CAT(0).
4. For order contraction assume also modular trace, pairings by signed tail integration, meet/join submodular cost, and admissible sorting. The increment injection (A intersect V)/(A intersect U) -> (B intersect V)/(B intersect U) for A⊆B and U⊆V is well-defined and injective: kernel consists of elements in A intersect U. Positive score gaps integrate this monotonicity; fixed-input pairing is supermodular by length modularity. Sorting witnesses by meet/join therefore increases the ordered pairing sum while squared norms sum unchanged and cost sum decreases. Uniqueness implies order preservation. Constant shifts give equivariance and varying shift in objective gives trace preservation. Since Pi(x join y) dominates Pi(x) join Pi(y), positive-part expectation (trace join minus trace second) decreases; shift y to obtain every hinge. Equal means plus positive linear combinations of hinges give convex piecewise-linear contraction, including d1. For a convex Lipschitz test on a bounded interval, mesh h gives interpolation error <=2Lh; if convexity only modulo P, an adjacent slope violation <=2eps/h under a uniform midpoint collar eps. Replace each slope by its running maximum: with M intervals, each increase <=2M eps/h, so additional uniform error <=2W M eps/h. Choose mesh inverse moderate at P and use a negligible collar at that register; this gives the asserted internal approximation conditionally on the uniformity. This is not a proof of arbitrary trace/ordering operations in the arithmetic model.

## D. Dated source check (historical comparator only)
- I.D. Berg and I.G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces* (2008), publisher-indexed author institutional record https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ . Abstract explicitly characterizes CAT(0) for geodesically connected metric spaces by quadrilateral cosine <=1; expanding the cosine gives the four-point inequality above (zero-length cases by cancellation). Ordinary real metric spaces, not an automatic non-Archimedean transfer. Candidate uses its own algebraic four-point inequality at the residue; retain as hypothesis unless established.
- M. Bacak, *Convex Analysis and Optimization in Hadamard Spaces* (2014), DOI 10.1515/9783110361629, https://www.degruyterbrill.com/document/doi/10.1515/9783110361629/html . Bibliographic comparator; no claim of reading full monograph or of applying its complete-space existence theorem to actual legal lifts. Variance proof above is self-contained under explicit attainment.
- Candidate's [34] §7.5 and §§3.6.1, 4.2, 4.8 are dependencies; see pinned source checks in 165. No new claim that [34] has been independently verified.

## E. Exact reproducibility controls
Python 3, standard library only; finite ring algebra and a 2-coordinate Euclidean convex model (not cryptography, not a BSD example, not evidence of the arithmetic pool). All assertions use integers/Fraction; rounding error zero.
```python
from fractions import Fraction as Q
from itertools import product
from math import gcd
for m in (4,9):
    n=0
    for a,b,c,d in product(range(m),repeat=4):
        D=(a*d-b*c)%m
        if gcd(D,m)!=1: continue
        e=pow(D,-1,m)
        A=(a,b,c,d); B=tuple(e*x%m for x in (d,-b,-c,a))
        def mul(A,B):
            a,b,c,d=A; e,f,g,h=B
            return ((a*e+b*g)%m,(a*f+b*h)%m,
                    (c*e+d*g)%m,(c*f+d*h)%m)
        assert mul(A,B)==mul(B,A)==(1,0,0,1)
        n+=1
    print(m,n)
def norm(x): return sum(a*a for a in x)
def dist(x,y): return norm(tuple(a-b for a,b in zip(x,y)))
def cost(x): return abs(x[0]-x[1])
def prox(x):
    m=sum(x)/2; d=x[0]-x[1]
    t=max(abs(d)-2,0)*(1 if d>=0 else -1)
    return (m+t/2,m-t/2)
def D(x):
    p=prox(x); return cost(p)+dist(x,p)/2
xs=list(product(map(Q,range(-4,5)),repeat=2))
v=h=0
for x,y in product(xs,repeat=2):
    p,q=prox(x),prox(y)
    assert 2*D(x)==norm(x)-norm(p)
    assert cost(y)+dist(x,y)/2>=D(x)+dist(p,y)/2
    assert dist(p,q)<=dist(x,y)
    assert sum(p)==sum(x)
    for k in range(-9,10):
        assert sum(max(a-b-k,0) for a,b in zip(p,q))<=sum(max(a-b-k,0) for a,b in zip(x,y))
        h+=1
    v+=1
print("prox pairs",v,"hinges",h)
```
Here prox formula follows by minimizing over mean (unchanged) and difference d: cost |d| plus (d-d_input)^2/4, whose minimizer is soft threshold by 2. Executed output:
```
4 96
9 3888
prox pairs 6561 hinges 124659
```
No failures; 3,984 invertible matrices, 6,561 ordered input pairs (four assertions each), 124,659 hinge checks. No Lean run. These controls do not establish claim-specific assumptions or examples on actual arithmetic models.

## F. Status and next obligation
Bounded increment: independent abstract lemmas (CRT invertibility, grading discrepancy, grid least-height, variance, norm identity, metric and conditional order contraction) and exact controls; local candidate implications reconstructed in 5.12 and 5.14(1)–(3). Still to audit: finish 5.12 quantitative scale/PP legality, 5.14(4)–(6) cheap automorphism cost, sector Jensen via the second envelope, return accuracy; then 5.16 and 5.18. Still open: actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH, BSD. No decisive global gap or independent BSD solution. No cryptographic experiments, external publication, spend or other repository changes.
