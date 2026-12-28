# 137 — Frequency density, linear basis ranks and mask envelope

2026-12-28 Central. Continued 136 at main d901cb0eeddf368e8bb04a2f80f1b80bd665b8c9. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (5e5268087b5a080086b08bf69197026bc81a09a3), audit 136 (537af3b3a68be5024e7e36fd1a3d8cbb4d94406a) first. Uploaded BSD PDF SHA256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-read pp.64–66, especially joint pressure/mesh comparison. Historical baseline unchanged.

## 1. Sources and assumptions

[36] December 19 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Sections: 14900–14991 sector comparison/tap rules; 14992–15038 universal increment by polynomial translation; 15039–15109 frequency measure and one-row hinge; 15110–15159 strict linear model; 15160–15244 extrusion and one-row representation; 15250–15303 greedy insertion; §6.3.5 15304–15439 mask comparison and two-list envelope. These underlie intercept estimates audited 136. The candidate's earlier spectral tensor laws, integral restriction and polynomial sector comparison, finiteness/convexity, extrusion and the universal increment inequality are assumptions of the conditional reconstruction below, not established from classical matroid theory. In particular, exact finite combinatorics do not imply the pressure construction independently exists.

Historical sources separately verified:
- J. Edmonds, *Matroids and the greedy algorithm*, Mathematical Programming 1 (1971), 127–136, [pp.129–130, (17)–(22)](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Edmonds1971.pdf#page=4): maximum weight basis and threshold basis characterization, for matroids. Here linear forms and graph edges define actual matroids; finite proof given below.
- G. R. Grimmett, [Probability and Measure, Hand-out 4, p.1](https://www.statslab.cam.ac.uk/~grg1000/teaching/uniq.pdf#page=1), 2004: Fourier uniqueness for finite Borel measures (normalized probability version by total mass).
- Harvard Math 212a, [Riesz handout, Theorem 1.1](https://people.math.harvard.edu/archive/212_fall_02/handouts/riesz.pdf#page=2), 2001–02: positive linear functional on continuous compactly supported functions of a locally compact Hausdorff space is represented by a regular Borel measure. The punctured closed hemisphere below has this topology. Hahn–Banach historical source as audit 135.

## 2. Frequency measure: independent derivation and explicit convergence

In dimension D>=1, G is standard Gaussian, E independent Exp(1), U=sqrt(2E)G; define nu_t=(2/t) sum_(n>=1) Law(tU/n) for t>0, Lambda=2 integral_(s>0) Law(U/s) ds, interpreted off the origin. For a unit vector e, conditional characteristic function of <e,U> is exp(-E u^2); integrate exponential density to get 1/(1+u^2). Direct integration gives the same transform for exp(-|r|)/2. Fourier uniqueness implies this density. Each summand's projected density multiplied by 2/t is n exp(-n|r|/t)/t^2. Summing the differentiated geometric series gives
  d nu_t^e/dr = 1/(2t sinh(|r|/(2t)))^2 <= 1/r^2, r!=0.
By Tonelli, projected Lambda density is integral_0^infty s exp(-s|r|) ds=1/r^2. Isotropic radial form follows from independence of direction and radius of U: at fixed U with length R0>0 substitute R=R0/s, obtaining Lambda=2 E|U| times uniform spherical probability times dR/R^2. In particular Lambda is locally finite away from zero, but has infinite mass near zero. Bound for both measures on {|q|>R}: <=2 E|U|/R, by counting n<t|U|/R or integrating s<|U|/R. Exponential tails at fixed t for nu_t follow from E exp(c|U|)<infty for 0<c<1, since |U|<=E+|G|^2/2; sum the resulting geometric tail. Each law of U is absolutely continuous, as is nu_t off zero.

For bounded a.e.-continuous g vanishing on |q|<r0, J(s)=E g(U/s) is continuous for s>0 by absolute continuity and dominated convergence. It is bounded near zero and has exponentially bounded tail as s->infty; thus Riemann sums (2/t)sum J(n/t) converge to 2 integral J. For a direct quantitative alternative useful for audit 136, assume g is continuous piecewise affine, takes values in [0,B], and uses at most M distinct affine expressions. For fixed U, h(s)=g(U/s) is piecewise monotone with at most 1+M(M-1)/2 intervals, because distinct affine expressions along the ray meet at most once (identical ones merged). It vanishes for sufficiently large s, and is eventually constant as s->0 because bounded. Hence total variation <=B(1+M(M-1)/2). On every interval ((n-1)/t,n/t] the difference between endpoint Riemann term and integral is bounded by its length times the variation there. Sum and take expectation (absolute integrability follows from support in s<=|U|/r0 and E|U| finite). This proves the explicit bound
  |int g d nu_t - int g d Lambda| <= (2B/t)(1+M(M-1)/2).
No dimension factor appears, but the piece count M and fixed B enter; no uniform rate over growing M unless controlled. Even bounded non-PWL g can use the original Riemann convergence. In contrast, passing an individual unbounded hinge to Lambda is invalid: int_a^infty (r-a)/r^2 dr=+infty. The bounded tent/intercept increments in 136 are legitimate; raw unbounded profile integrals require finite t or baseline subtraction.

For one hinge (x,-a), a>0, project onto x/|x| for x!=0. For every n, integrate (|x|r-a)_+ on the positive side against n exp(-nr/t)/t^2; the result is |x| exp(-na/(t|x|))/n. Summing gives |x| log(1/(1-exp(-a/(t|x|)))); zero for x=0. This agrees with the direct sum wire degree enumeration (136's geometric Markov proof). These exact computations do not involve the adelic positive mean, since nu_t is a genuine countably additive measure.

## 3. Hinge uniqueness and conditional profile representation

For fixed t, nu_t has finite global second moment: E|U|^2=2D, so int |q|^2 d nu_t=4Dt sum_(n>=1)n^(-2). Consider another positive Borel measure on punctured momentum space with the same hinge integrals for all x,a>0. For unit x, negative right derivative with respect to a recovers the strict projected tail on (a,infty); justify derivative by bounded difference quotient on a finite-tail event (tail mass bounded using hinge at a/2). Use -x for negative tails. Thus all one-dimensional projections agree off zero, and their coordinate second moments sum to the same finite norm-squared moment. For u in R^D, integrate exp(i<u,q>)-1-i<u,q>; absolute value bounded by |<u,q>|^2/2, and the compensated function vanishes on projection zero. Projected equality therefore determines this integral even if the unrestricted projection has infinite mass at zero. Differentiating twice in u is valid: first derivative bounded locally by |q_j||u||q|, second by |q_j q_k|. Negative Laplacian recovers the Fourier transform of the finite measure |q|^2 d nu_t. Historical Fourier uniqueness yields equality of the weighted measures and then of original measures off zero. This repairs the possible ambiguity of using uncompensated Fourier transforms on infinite-mass measures.

Conditional on the pressure laws and extrusion identity of [36] 15160–15244, reconstruct Hahn–Banach step. Homogenize nonnegative strict convex profile h (max including zero), obtaining a continuous function on closed upper unit hemisphere away from the north pole. It vanishes near the deleted pole, so is in C_c. A compactly supported g is majorized by some finite sum Z of homogenized strict hinges: their positive loci cover the hemisphere off north pole; compactness gives a finite subcover and positive minimum of sum on support, then scale. Define P(g)=inf_(h-Z>=g)(R(h)-R(Z)); nonempty via majorant and finite below since a hinge sum Z' majorizing -g gives h+Z'>=Z and extrusion/monotonicity implies R(h)-R(Z)>=-R(Z'). Additive closure of hinge sums and convex profiles and sublinearity of R give sublinearity of P. It equals R on any profile h0: h>=h0+Z implies R(h)>=R(h0)+R(Z), and h=h0,Z=0 attains bound. Likewise P(-Z0)=-R(Z0). Choose a supporting real linear functional at a fixed target profile by Hahn–Banach, dominated by P. It is positive because P(-g)<=0 for g>=0, and agrees with every hinge using both signs. Riesz gives a positive locally finite measure. For x fixed, hinge integrals tend to zero as a->infty by exact formula in §2; on equator their restrictions are independent of a, and the coordinate directions +/-e_i cover equator by strictly positive sets. Hence no equator mass. Weight by last coordinate z and centrally project to q=y/z. The resulting positive measure has exactly the finite-t hinge integrals and by preceding uniqueness is nu_t. Since target h was arbitrary, R(h)=int h d nu_t under extrusion/tap axioms. No independent proof of those axioms is inferred by this functional-analytic argument.

## 4. Greedy insertion and robust convexification (finite lemma)

At fixed momentum we have finite real weights on linear forms spanning a row space. For each threshold h, rank r(h) is the dimension of span of forms with weight>=h. Greedily adding independent forms in descending order yields a basis having r(h) members above every threshold (a maximal independent set in each prefix spans that prefix). Therefore its sorted weights dominate those of any other basis, proving optimality also for negative weights. Choose a common lower bound L for all weights. Maximum basis weight equals L times rank plus integral_L^infty r(h) dh. For insertion of nonzero form A with weight a, let g be max over old spanning sublists of minimum weight. Rank increases by one exactly for g<h<=a. Hence increase in maximum basis weight is (a-g)_+. Since old rows span, g finite; no change of total rank.

The source cancels concave kinks of min by extruding pairs. A proof avoiding generic-position/tie issues: for any m real numbers u_i, write sorted u_(1)<=...<=u_(m). Then
  min_i u_i + 1/2 sum_(i<j)|u_i-u_j|
    = sum_k c_k u_(k), c_k=(2k-m-1)/2 + [k=1].
For m>=2 coefficients are nondecreasing (first two equal), so rearrangement identifies this as max over permutations of a linear combination, hence convex. For m=1 trivial. Replacing each absolute term /2 by (u_i-u_j)_+ or reversed orientation adds an affine function, preserving convexity. Thus for arbitrary affine weights, min over any subset plus the sum Z of all old-pair oriented hinges is convex: use within-subset argument plus all other convex hinges. Taking max over spanning subsets makes g+Z convex. This justifies the cancellation even if several weights cross simultaneously. Distinct intercepts (via tiny perturbations) ensure all old weights ordered near q=0; g+Z is affine there and strictly exceeds new tap profile A+Z there, by strictness. Each supporting affine term of the convexified minimum lies below each member's profile u_i+Z, and linear combination at that pair is available by the conditional tap rules. Then conditional extrusion and universal model increment bound reduce insertion to one-row profile formula in §3. Appending taps of every coordinate occurring in each form produces a product of one-row models where old forms are redundant; if all insertion inequalities hold from rows-only to this endpoint, telescoping equality of endpoints forces equality at every step. This is a finite algebraic conditional reconstruction of the basis formula, not a new spectral theorem. For local equality with trivial valuation at residue field, require the same bases before/after reduction as source; graph incidence tree coordinates are unimodular, so this is satisfied in the graph application.

## 5. Path/cycle mask rank identity and envelope bound

For any graph with distinct terminals s,t and edge weights, identify rank with number of vertices minus number of connected components including isolated vertices, over every field by the spanning-forest incidence basis argument. The original read consists of internally disjoint paths between s,t, possibly with parallel edges for affine tap pairs; threshold connectivity iff threshold h<=g=max_path min_clause max_parallel weight. New mask adds path of k+1 clauses and k new vertices, whose bottleneck is f=min_clause max_parallel weight. Compare this graph with original plus disjoint cycle obtained by identifying the endpoints of the same new path. At each threshold ignore parallel copies without changing rank. If path incomplete, its components are trees, endpoints not connected by new edges, and path and cycle increments agree (identification of disconnected endpoints creates no cycle). If complete, cycle rank k, path increment k+1 if old endpoints separate, k if already connected. For k=0 the cycle is a loop and same rank result holds. Thus rank difference is exactly indicator(g<h<=f), including ties with threshold >= convention. Integrating across h gives maximum basis weight excess (f-g)_+; total rank of enlarged graph equals old rank plus cycle rank at low enough threshold, so signed weights cause no extra lower-bound term.

Strictness in model is substantive: choose old maximum-intercept tree with distinct edge intercepts. Exchange any non-tree edge with a lighter tree edge on its connecting path would improve tree, so all edges on that path have strictly higher intercept than non-tree edge. Since g(0)>f(0), some old terminal path has every clause a representative edge above f(0); cutting any tree edge on the terminal path isolates terminals, and replacing a low edge with an edge from that high path would contradict optimality. The mask's new row edges (the unique maxima in clauses j>0) have intercepts >f(0)=f_0(0) by mask assumptions, extend old tree, and remaining taps are strict. Incidence change from edge basis to tree coordinates has entries 0,+/-1 and determinant of any spanning tree subbasis is +/-1; basis sets independent of characteristic. For each fixed finite t, removing tiny intercept perturbations is justified by common gap near zero and linear tail bound, integrable against nu_t away from zero by exponential tails. We do not transfer that raw unbounded integral to Lambda.

Given conditional linear basis formula and polynomial universal comparison, this rank identity proves the upper mask increment in [0,int(f-g)_+ d nu_t]; lower bound follows from balanced-degree restriction to isolated mask (assumed sector rule; no negative local correction). For two finite lists, adjoin first to second, updating pointwise available read envelope g_j=max(g_initial,f_1,...,f_j). Then sum of incremental upper integrands telescopes exactly by (f_j-g_(j-1))_+=g_j-g_(j-1). Dropping second using nonnegative increment yields desired one-sided comparison; swapping lists yields other side. This proves that finite-list bound has no multiplicity penalty for repeated masks. For bounded intercept changes of fixed sensor in 136, the preceding convergence applies; no interchange of means/suprema or infinite sums. This fills the elementary density, convexification and graph-rank part of 136's envelope premise, leaving the tensor-level sector operations and universal increment assumptions to be audited.

## 6. Exact finite tests

Python standard library, no floating point, no security targets. Original paths lengths two and three, new path length three, all eight edge weights in {-1,0,1}. Checked thresholds -1,0,1,2 and exact greedy basis weight residual; convex midpoint checks cover ties and degeneracy with affine endpoints on integer grid.

```python
from itertools import product
from fractions import Fraction as F
def rank(n,edges):
 p=list(range(n))
 def root(i):
  while p[i]!=i:i=p[i]
  return i
 k=0
 for u,v in edges:
  u,v=root(u),root(v)
  if u!=v:p[u]=v;k+=1
 return k
old=[(0,2),(2,1),(0,3),(3,4),(4,1)]
new=[(0,5),(5,6),(6,1)]
cycle=[(0,1),(1,2),(2,0)]
def weight(n,es,ws):
 prev=0;total=0;chosen=[]
 for e,w in sorted(zip(es,ws),key=lambda z:-z[1]):
  chosen.append(e);r=rank(n,chosen);total+=(r-prev)*w;prev=r
 return total
checks=cases=0
for ws in product(range(-1,2),repeat=8):
 g=max(min(ws[:2]),min(ws[2:5]));f=min(ws[5:])
 for h in range(-1,3):
  eo=[e for e,w in zip(old,ws[:5]) if w>=h]
  en=[e for e,w in zip(new,ws[5:]) if w>=h]
  ec=[e for e,w in zip(cycle,ws[5:]) if w>=h]
  assert rank(7,eo+en)-rank(5,eo)-rank(3,ec)==int(g<h<=f)
  checks+=1
 assert weight(7,old+new,ws)-weight(5,old,ws[:5])-weight(3,cycle,ws[5:])==max(f-g,0)
 cases+=1
def cv(u):
 return min(u)+sum(max(u[i]-u[j],0) for i in range(len(u)) for j in range(i+1,len(u)))
n=0
for m in range(2,5):
 grid=list(product(range(-1,2),repeat=m))
 for a,b in product(grid,repeat=2):
  assert 2*cv(tuple(F(x+y,2) for x,y in zip(a,b)))<=cv(a)+cv(b)
  n+=1
print('threshold ranks',checks,'max basis differences',cases,'convex midpoint checks',n)
```
Output: threshold ranks 26244 max basis differences 6561 convex midpoint checks 7371; exit 0. Mathematical proofs above do not depend on tests. Zero numerical rounding error. No Lean/kernel check.

## 7. Disposition

Frequency density, convergence and forest-rank geometry independently proved; one-row functional representation and mask envelope conditionally reconstructed, with tie-robust proof and finite-t error. No decisive global gap found. Next bounded task: [36] 14900–15038 polynomial sector/tap/universal increment and 15160–15190 extrusion (precise uniformity in degrees and locally integral restrictions); then [34] 15069 onward flatness of truncated spectral Witt algebra and preservation of joint kernels, and BSD 3.43 pp.64–66 uniform mesh error/faithful lengths. All-dimensional modular seed, CAT(0) spectral extension, AR/AH/SA, ERH and BSD independently unestablished; no claim of theorem validation. No public publication, spending, or other repository edits.
