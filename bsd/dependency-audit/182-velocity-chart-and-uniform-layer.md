# Audit 182 — intrinsic velocity chart, compatible probes and uniform-layer splice

Run: 2026-12-29 (Central); continuation of audit 181. Scope: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp. 395–398, Defs. 6.42–6.48, Cor. 6.44, Example 6.49, equation (6.11), ending at the join/meet assertion on p. 398. PDF SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Status: **conditional reconstruction**, not an independent BSD proof. Assume the limiting length-modular flag space, complete retained square-UI component, hinge laws, order/trace separation, maximal-flat L2 representation and affine/concave pairing properties audited in 180–181. The actual generalized-category construction is not established by this note. All finite cut identities below use modularity and additive finite length, not distributivity.

## Historical baseline (pre-2026-12-19; no edits to baseline files)

- H. Cramér and H. Wold, “Some Theorems on Distribution Functions,” J. London Math. Soc. s1-11(4), 290–294 (October 1936), DOI https://doi.org/10.1112/jlms/s1-11.4.290 . Publisher bibliographic record checked; full original text not inspected.
- UC Berkeley STAT 205B, Chewi lecture notes, Lecture 8, §§8.1–8.2, printed p. 31, https://www.stat.berkeley.edu/users/aldous/205B/chewi_notes.pdf#page=32 . Publicly retrieved theorem 8.2 and proof via multivariate characteristic functions. Its stated convergence result includes either tightness or an existing common candidate; here only uniqueness of existing laws is used. Two Borel probabilities on finite-dimensional real space with identical linear marginals have the same characteristic function at every dual argument, hence are equal by characteristic-function uniqueness. No tightness or moment assumption is needed for uniqueness itself.
- Historical lattice/density and Hilbert representation used below are standard measure theory; the relevant density and positivity arguments are supplied rather than assumed as conclusions of the new manuscript.

Newer candidate evidence, kept distinct: [34] pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, lines 12409–12595 (pair Lipschitz, hinge, overflow) and 11840–12015 (common-grid CAT inequalities), as inspected in 180–181. This is a dependency of the new argument, not historical validation.

## 1. Cor. 6.44: uniqueness of both the joint law and chart

Given the conditional maximal-flat representation and origin, pick a real basis e_1,...,e_d of T. Its images f_j are square-integrable functions on a common probability space. Linearity of the flat parametrization in that representation implies the image of x is sum_j x_j f_j. The random functional omega -> (f_j(omega)) is measurable and has finite second moment in these coordinates (sum of finitely many second moments). Its pushforward nu has the prescribed evaluation laws. The preceding characteristic-function argument proves independence of the chosen representation. Pullback by this map preserves joins, meets, shifts, expectation and L2 distance, so composition with the maximal-flat chart gives existence.

For uniqueness, call L the finite min/max expressions in all affine evaluations. L is a real vector lattice: addition of two expressions follows by distributing translation through the outer min/max of each expression recursively; multiplication by a negative scalar swaps min/max. Constants and evaluations are included. For a closed bounded box B in coordinates, the coordinate functions max(0,min(1,1+n(x_j-a_j),1+n(b_j-x_j))) equal one on [a_j,b_j] and vanish beyond its 1/n enlargement. Their pointwise minimum is an expression in L with values in [0,1] converging pointwise to 1_B, even on atoms at boundaries. Squared L2 error <= nu(B^(1/n) minus B), tending to zero by continuity from above. Closed bounded rational boxes, with empty set and whole space added, generate the Borel sigma algebra and form a pi-system (allow degenerate boxes). The closed linear span of their indicators contains indicators of a lambda-system: complements by subtraction of 1, disjoint countable unions by L2 convergence of partial sums. Pi-lambda gives every Borel indicator; completion and simple approximation give all L2. Thus L is dense. Charts agree there from their generator values and lattice/shift axioms; the hinge formula makes each chart d2-isometric, hence they agree on its closure. This reasoning requires finite-dimensional real T and the full coordinate evaluations; one-dimensional marginals on just basis vectors would not suffice (e.g. independent Rademachers vs equal Rademachers).

## 2. Defs. 6.45–6.46: compatible pairing

For finite cuts F,G and probe P use length l, normalized by ambient length. The sorting deficit
s_P(F,G)=l(P intersect (F+G))-l((P intersect F)+(P intersect G))
is nonnegative by inclusion. Modularity makes it exactly the pairing increase under sorting at this threshold. Integration and standard part give beta(F join G)+beta(F meet G)-beta(F)-beta(G). The latter is finite by the assumed d1-Lipschitz pairing and trace convention. Increment bound: for nonnegative label h, 0 <= beta(f+h)-beta(f) <= E h, by monotonicity of cuts, and the intersection rank difference <= ambient cut difference. General difference bound follows via join or d1 distance.

Write b(f)=beta(P,C(f))-beta(P,C(0)) on the full L2 vector space. It is concave, supermodular and 1-Lipschitz in L1. Suppose b(tv) is affine in t over all real t. For any z, b(z+tv)-b(tv) is bounded in absolute value by E|z|. Concavity of b along lines implies the residual after removing the affine slope is concave and bounded on the entire real line; it is constant (any nonzero secant slope forces an unbounded tail). Consequently b(z+tv)=b(z)+t b(v). Direction set is linear by applying this translation relation successively, and L2-closed by continuity. If v is a direction, sorting opposite labels tv and -tv, t>=0, gives t|v| and -t|v|. Supermodularity gives sum at least 2b(0); concavity gives at most 2b(0). The concave restriction on [-t,t] therefore equals its endpoint chord everywhere (an above-chord interior point would force an above-chord midpoint by interpolation with the opposite endpoint). All t yields affinity on R. The direction set is thus a vector sublattice. Constants are affine by shift slope l(P), evaluations by compatibility. Section 1 density gives affinity in every direction and b real-linear. This argument cannot be applied directly to a merely convex, non-vector chart without full parallel lines.

Hilbert Riesz yields b(f)=integral f g dnu for g in L2. Test f=1_A: 0<=integral_A g<=nu(A). Taking A={g<0} or {g>1} gives 0<=g<=1 a.e. Test f=1 to obtain alpha=integral g=lim l(P). Quotient measure is (1-g)nu by additivity of cut length. At alpha=0 or 1, the zero-length grade is omitted, not normalized.

For 0<alpha<=1, restriction's unnormalized two-sided squared overflow is bounded by the ambient one: integrate both directed hinge contractions (finite representatives first), using E[(|D|-b)_+^2]=2 integral_b^infinity (E(D-c)_+ + E(-D-c)_+) dc. Divide by the positive limiting grade fraction; same for quotient if 1-alpha>0. UI is inherited, not inferred from weak convergence. Restriction preserves meets exactly and has monotone join inequality. Its missing join has equal trace because b is linear and pointwise max+min=f+h; finite length discrepancy is precisely that trace difference. The ordered limit points thus agree. Quotient argument interchanges join and meet. Hinge identity then gives differences' laws with normalized g nu or (1-g)nu. Equality of labels a.e. on the grade implies d2=0 there; bounded labels are dense under either grade law and extend by isometry in the retained complete space. Explicitly, initial labels in L2(nu) embed into the grade domain with norm <=alpha^(-1/2) times ambient norm for restriction, and analogous quotient bound. No uniform estimate as alpha->0 is asserted.

Necessity of slack/compatibility: in the plane over F_2 take three distinct lines P,F,G. Each intersection P cap F, P cap G is zero but P cap (F+G)=P. Deficit is one dimension (one half ambient length). Therefore restriction does not generally preserve joins; one cannot replace compatibility by arbitrary subobjects.

## 3. Defs. 6.47–6.48 and (6.11): finite partition splice

Let P_0=V >= P_1 >= ... >= P_m=0, and F_0 <= ... <= F_{m-1} at a fixed threshold. Define H=sum_i(P_i intersect F_i). It is between F_0 and F_{m-1}, since P_0=V. Let B=sum_{j>=i}(P_j intersect F_j), A=sum_{j<i}(P_j intersect F_j). B<=P_i, A<=F_i. By modularity H intersect P_i=(A intersect P_i)+B=B, because B contains P_i intersect F_i. Modulo P_{i+1}, all j>i terms disappear. Thus grade i of H is exactly the image of P_i intersect F_i in P_i/P_{i+1}, and
l(H)=sum_i [l(P_i intersect F_i)-l(P_{i+1} intersect F_i)].
Upon integration relative to the zero-label splice, the uniform-layer pairing identity gives sum_i(a_{i+1}-a_i) E f_i, as desired. Refinement with repeated section adds a contained summand, changing no cut.

Quantitative representative stability: d_cut(U,W)=l(U+W)-l(U intersect W)=l(U)+l(W)-2l(U intersect W). Intersection with fixed P is nonexpanding: the loss from each side to intersection is bounded by its ambient loss, using quotient injections. Finite sums satisfy d_cut(sum_i U_i,sum_i W_i)<=sum_i d_cut(U_i,W_i): both sums contain sum_i(U_i intersect W_i), and length increment under adjoining a fixed summand is at most the unadjoined increment, by modularity. Integrating yields the manuscript's d1 bound. Ordered representatives can be chosen by cumulative joins; this preserves the original limit classes since the chart preserves joins and the classes were ordered. The sandwich and assumed overflow test give retained UI for the resulting splice; bounds depend only on the two endpoint sections for a fixed partition.

For two ordered sections f_i,g_i, write A_i=(P_i intersect F_i)+(P_i intersect G_i), B_i=P_i intersect (F_i+G_i). Then A_i<=B_i, so sum A_i<=sum B_i and its rank deficit is <=sum_i(l(B_i)-l(A_i)) by successive replacement and modularity. After integration/standard part each sorting slack vanishes by uniform pairing linearity on the base chart; thus join is preserved with zero limiting d1 defect. For meet, monotonicity gives splice(min)<=meet of splices; trace modular identity plus already-proved join and trace gives equal traces, hence equality in the retained ordered space. Shifts commute on cuts. This yields the finite-partition chart, with d2 identity via hinges, conditional on the retained-space assumptions, not simply on finite d1 convergence.

## 4. Exact finite controls (no cryptographic use)

Executed Python 3, integer arithmetic only; 16 subspaces of F_2^3, 172 increasing triples, 516 grade checks and 29,584 ordered chain-pair checks, all passed. Checks grade identity, length telescoping, join/meet inclusions, summed sorting-deficit bound and representative stability. Also explicit nonzero slack in the F_2 plane. Reproducer (no dependencies):

```python
from itertools import combinations, product
V=frozenset(range(8)); Z=frozenset([0])
S=[frozenset(c) for n in (1,2,4,8)
   for c in combinations(range(8),n)
   if 0 in c and all(a^b in c for a in c for b in c)]
def j(A,B): return frozenset(a^b for a in A for b in B)
def r(A): return len(A).bit_length()-1
def d(A,B): return r(j(A,B))-r(A&B)
P=[V,frozenset(range(4)),frozenset(range(2)),Z]
chains=[c for c in product(S,repeat=3) if c[0]<=c[1]<=c[2]]
def splice(c):
    out=Z
    for p,f in zip(P,c): out=j(out,p&f)
    return out
def slack(p,f,g): return r(p&j(f,g))-r(j(p&f,p&g))
for c in chains:
    h=splice(c)
    for i in range(3):
        assert j(h&P[i],P[i+1])==j(c[i]&P[i],P[i+1])
    assert r(h)==sum(r(c[i]&P[i])-r(c[i]&P[i+1]) for i in range(3))
for c,e in product(chains,repeat=2):
    a,b=splice(c),splice(e)
    J=splice(tuple(j(f,g) for f,g in zip(c,e)))
    M=splice(tuple(f&g for f,g in zip(c,e)))
    assert j(a,b)<=J and M<=a&b
    assert r(J)-r(j(a,b))<=sum(slack(p,f,g) for p,f,g in zip(P,c,e))
    assert d(a,b)<=sum(d(f,g) for f,g in zip(c,e))
print(len(S),len(chains),3*len(chains),len(chains)**2)
p=frozenset([0,1]); f=frozenset([0,2]); g=frozenset([0,3])
assert slack(p,f,g)==1
```

Expected stdout: 16 172 516 29584. No numerical error or random sampling. Finite tests do not prove UI, infinite completion, or any arithmetic rank assertion.

## 5. Next obligation

Continue p.398: layer-chart closure via interval averaging, suffix-step addition and generator uniqueness, then Lemma 6.50 projection of a layer, including the concave nonnegative integrated projection deficit (check subtraction at base and quotient fraction), two layers and sector refinement p.399. Check actual compatibility/uniform layer hypotheses separately in §6.4.2 onwards. No decisive global gap found here; historical baseline unchanged. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD still independently unestablished.
