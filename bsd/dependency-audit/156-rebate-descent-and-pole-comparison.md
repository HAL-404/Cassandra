# Audit 156 — rebate descent and pole comparison

Date: 2026-12-28 (Central). Continues audit 155. Pre-Dec.19 historical baseline unchanged.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, proof of Theorem 3.75 §3.7.3.3 pp.101–102; Definitions 3.67–3.68 p.91, 3.79 p.100; Theorem 3.80 pp.102–106 next. Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, public openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, main.tex blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L13209). Freshly checked weak curve axioms and supermodularity 13209–13255, bundle degree and graph/pole inequalities 13259–13343; reduction and rebate 13649–13699, lattice index/modification windows 13835–13923. Underlying legal construction remains conditional.
- Historical comparator: Jacob Lurie, *Lecture 20: The Harder–Narasimhan Filtration*, Nov.19 2018, Remark 4 and Prop.5 p.1 [PDF](https://people.math.harvard.edu/~lurie/205notes/Lecture20-HarderNarasimhan.pdf): semistable vector bundle of slope λ has subbundle slope ≤λ and quotient bundle slope ≥λ by additivity. This is the classical analog of the two endpoint slope bounds, not a theorem about the manuscript's extended weak degrees or selection of internal paths.

## 1. Grading contraction and finite versus extended averages

Recall local scales F≪G≪T≪H with power gaps, T integral. Work at G with the increasing-path category constructed conditionally in audit 155. For a cut X⊂A⊕B write K(X)=X∩A and Q(X)=π_B X. In a category with additive nonnegative length, exactness yields ℓ(X)=ℓ(K(X))+ℓ(Q(X)). For X,Y,
K(X∩Y)=K(X)∩K(Y), while Q(X∩Y)⊂Q(X)∩Q(Y).
By modularity ∆(X,Y)=ℓ(X)+ℓ(Y)−2ℓ(X∩Y). Thus
∆(K(X),K(Y))+∆(Q(X),Q(Y))≤∆(X,Y).
Equality may fail when projection enlarges the intersection. This proves grading contraction without any degree assumption, including for componentwise time paths before passage to G. A projection alone contracts ∆ by the same result. For direct sums, ∆ is exactly additive on separately packed cuts.

Let b(X)=max_Y(a(Y)−G∆(X,Y)) with a the mean of old degrees at H read at G, and let Y be a maximizing legal path. By audit 155, b(X) finite at G and bounded above by old uniform subdegree bound M; the penalty is finite G-moderate because root tuple length is G-moderate. Consequently a(Y) finite at G, hence none of its T terms is −∞ at H. If an extended average had a −∞ term at H (T moderate there), all other terms have a uniform finite upper bound and division by positive 1/T preserves −∞; cancellation cannot occur. 

For each time t, old separation with rebate R_t≥0 gives
d(Y_t)+R_t≤d(K(Y_t))+d(Q(Y_t)).
Here d denotes old degree. The right summands are finite (otherwise old finite left contradicts extended inequality). Take averages at H, first on legal internal representatives with uniformly bounded bar lengths and total test weight at G. Sum and time-average the rebate by distributivity of internal sums; the average of the projection lengths equals length of projection of the ambient path, by exactness of the quotient functor. Coarsen these averaged values to G. Each graded mean has a G-moderate upper bound; the lower bound on their sum from finite a(Y)+mean R (nonnegative rebate) implies each also G-moderate below. In particular no use of cancellation between a positive and negative nonmoderate value. This order of averages and coarsening matters: T is nonmoderate at G but moderate at H.

Delay the two graded paths so their representatives are valid tokens. One-sided degree loss ≤(M_K+M_Q)/T, negligible at G, by audit 155, where bounds M_K,M_Q≥0 are G-moderate on respective root tuples. The delay changes no ambient cut at G. Comparison with the two maxima and grading distance contraction yields
b(X)+R(Y) ≤ b(K(X))+b(Q(X)).
More quantitatively, for ε-approximate witness Y finite at G, the same proof gives b(X)+R(Y)≤b(K(X))+b(Q(X))+ε+(M_K+M_Q)/T, in a common representative inequality if all other identities exact. The source uses exact residue attainment so ε=0 and delay loss vanishes. This proves the displayed inequality only with the rebate on Y, not on X. It would be incorrect to declare full separation with rebate at G merely from envelope Lipschitz continuity.

## 2. Additivity, normalization and invariance

Apply the preceding inequality with X=X_A⊕X_B and test set empty, obtaining ≤ sum of b values. Conversely pack maximizing paths for X_A and X_B, which has old degree equal to sum at each time and distance exactly additive; encode by delayed direct sum PP recipe. Delay loss ≤M_total/T vanishes at G. Thus b(X_A⊕X_B)=b(X_A)+b(X_B). In particular b(0_{A⊕B})=b(0_A)+b(0_B). Subtracting these fixed normalization terms from the mixed separation inequality gives
d_new(X)+R(Y) ≤ d_new(K(X))+d_new(Q(X)).
Without additivity of b(0) this subtraction would introduce an uncontrolled constant.

The same transport with delay in both directions works for permutations and shears of repeated copies of the same labels, since old degree invariant by weak-curve axiom, and isomorphisms preserve ∆. This is not invariance under arbitrary shears between unrelated bundles. Every such map must be a legal Base graph/recipe or other admissible prescribed operation for recoding. Nonnegativity b(0) from zero witness gives new degree upper bound ≤M. On allowed families maxima are joint rewards by audit 155, so values are legal; the metric comparison proves G-Lipschitz degree on the G-category. No unconditional existence of token paths is asserted.

## 3. Improved projection-deficit Lipschitz bound (new elementary lemma)

At any place on a fixed bar of duration u≥0 assume reduction R_v is order-preserving and length-scaling: ℓ(R_v U)=uℓ(U), as in [34] 13649–13655. Input/global and output/hot coordinate projections are fixed. Define
d_v(X)=uℓ(π X)−ℓ(π R_v X)≥0.
Source BSD p.102 bounds |d_v(X)−d_v(Y)| by 2u∆(X,Y), using triangle inequality separately on the two terms. Under its stated order hypothesis one can sharpen the coefficient from 2 to 1.

If U⊂V, both A=u[ℓ(πV)−ℓ(πU)] and B=ℓ(πR_v V)−ℓ(πR_v U) are nonnegative. Each is ≤uℓ(V/U): projection induces a surjection V/U→πV/πU, and for B use projection on the nested reductions then their length-scaling. Thus |A−B|≤uℓ(V/U), and |d_v(V)−d_v(U)|≤u∆(V,U). For arbitrary X,Y put Z=X∩Y, apply the two nested estimates through Z, and note ∆(X,Z)+∆(Y,Z)=∆(X,Y). Hence
|d_v(X)−d_v(Y)| ≤ u∆(X,Y).
No equality of reduced intersections is assumed. This holds even if the reductions do not preserve meets, as long as they are monotone and length-scaling. Sharpness on finite rank model: split F2^2 as A⊕B (one-dimensional each), reduce X to pr_A X ⊕ (X∩B) in that fixed decomposition; this is order-preserving and length-preserving, π_B R X=X∩B⊂π_B X. For X diagonal line and Y=0, deficit difference and ∆ both 1. For u copies the ratio is u. This verifies the improvement for the specified local length model, not global weak-curve existence.

For weighted test of places of moderate total weight W and uniform duration ≤L, the integrated rebate difference is at most W L∆(X,Y), assuming joint representative integrability. More precise bound uses Σ n_v u_v in place of W L. The source coefficient 2 remains sufficient. If new degree of X finite at F, b(X)=d_new(X)+b(0) F-moderate with b(0)≤M (M F-moderate for retained F-tuples). Winner localization gives
0≤∆(X,Y)≤(M−b(X))/G.
Thus rebate replacement error ≤W L(M−b(X))/G, F-negligible since all numerator factors F-moderate and G dominates every standard power of F. With ε-approximate winner add ε to numerator and ε+delay errors to separation. For arbitrary nonmoderate W or L the bound need not vanish. The new degree at F of a cut may be −∞; then separation left −∞ plus finite rebate, automatically ≤ right in extended order. Otherwise the above argument gives exactly the desired separation at F. Positive nonmoderate degrees are excluded by upper bound, and if left finite then right must also be finite by inequality. Keep cold length faithful at G, not strictify cold at F simply because winner distance is F-negligible.

Toy warning about omission of scale gap: for the rank model above on a fixed split use score a(X)=−d_v(X), component scores zero, so old separation for this split is exact with rebate. Take penalty G=1/2 and diagonal X; b(X)=−1/2 (choose 0 or a different line with zero deficit at distance 1 where available), b(0)=0, but b(X)+d_v(X)=1/2>0, while component envelopes zero. This is a concrete counterexample to the same-scale replacement of Y by X based on this one separation inequality alone, not a realization of all weak-curve axioms or a counterexample to the manuscript's F-descent theorem. In the sharp rank model with any number of bars, the error comparison explicitly explains why F≪G is used.

## 4. Graph/shear degree loss and pole nonincrease

Read [34] 13248–13317 carefully: old weak degree is supermodular (derive via identity shear on two copies + separation). Given arrow f:A→B with finite old pole p=d(A)−d(Γ_f), coordinate projection onto A and separation give p≥0. For S⊂A, intersect Γ_f with S⊕B; their sum A⊕B, intersection Γ_(f|S). Supermodularity and projection separation imply
d(S)−p ≤ d(Γ_(f|S)) ≤ d(S).
If d(S)=-∞, lower inequality automatic; if finite then graph degree finite. No assumption of arbitrary exact-sequence degree additivity.

Independent reconstruction of shear bound with a third copy: for U⊂A⊕B, append C=B and let H_graph={(a,b,c):c=f(a)}⊂A⊕B⊕C. This graph has degree d(Γ_f)+d(B) by permutation and direct sum. It projects isomorphically onto A⊕B; U⊕C plus H_graph is whole, intersection is graph of f∘pr_A on U. Supermodularity on the three-label tuple gives intersection degree ≥d(U)−p. Apply the permitted identity shear (a,b,c)↦(a,b+c,c) of the two B copies, preserving degree, then forget c. Projection onto (a,b+c) is monic on this graph (kernel zero), image S_f U where S_f(a,b)=(a,b+f(a)). Separation shows d(S_f U)≥d(U)−p. Finite old p and legality of three-label sums and graph recipes are required. This proves the needed arbitrary-f shear loss from the axioms without assuming that S_f itself preserves degree. It also gives degree equality for integral f and inverse shear (−f has same pole by sign symmetry).

Apply S_f to a maximizing witness Y for X=A⊕0 in the G envelope. Since S_f X=Γ_f and ∆ invariant, a(S_fY)≥a(Y)−p. Encode by delay, losing at most M_total/T, negligible. At G,
b(Γ_f)≥b(A⊕0)−p.
Subtract b(0_{A⊕B}), use additivity and d_new(0_B)=0, then p_new(f)=d_new(A)−d_new(Γ_f)≤p_old(f). Also p_new≥0 from already-verified separation with empty test at G, even before rebate descent. If p_old is nonmoderate at G the comparison is vacuous in extended order; at F it is automatic for +∞. If old pole F-moderate then new finite there. For an invertible f, exchanging graph coordinates shows p(f^−1)−p(f)=d(B)−d(A) whenever finite; thus integral isomorphism between equal-degree bundles integral in both directions. This is used on negligible width changes in next theorem.

Lattice modification changes pole by I_A−I_Γ, where I_X=Σ n_v i_X(v), index change of induced lattice from [34] 13862–13881. If support total weight W and window radius C moderate at F, |I_X|≤W C ℓ(X) from bounds between suffixes, and |change in pole|≤2W Cℓ(A) since graph has same length as source. The exact finite bound may be enlarged if asymmetric windows; use max absolute depth. Given the manuscript's constant path reduction of Base source and graph, indices coincide through F (same window, projection/intersection, lengths and weighted sum), so both poles shift by same amount. Bounded correction cannot turn an originally +∞ old pole into finite; this says nothing about whether the new unmodified pole was finite when old infinite. The preservation comparison relies on legal common window lifts and exact reductions, not only length faithfulness.

## 5. Premium transport and final endpoint consequences

Let P:E→E' be an allowed PP transport on subobjects, preserving length on every input cut and losing degree by at most Cℓ(U), C≥0 F-moderate. Apply to zero-envelope maximizing path Y, with a(Y)≤M, and b_E(0)=a(Y)−Gℓ(Y)≥0. Then ℓ(Y)≤M/G, and mean old degree loss ≤CM/G (F-negligible). After delay with error ≤M'/T the penalty at zero unchanged at G. Thus b_{E'}(0)≥b_E(0)−CM/G−M'/T; at F it cannot decrease. If reverse transport has analogous bound, premiums equal at F. Requires output path increasing under PP transport and all original degrees on selected path finite at H; length preservation is essential (otherwise penalty changes).

Constant paths of whole and zero give old finite F-moderate lower bounds for b(E),b(0), old subdegree bounds give upper bounds. Hence new whole degree finite at F, with change [b(E)−d_old(E)]−b(0) (both premiums ≥0). As in audit 155, lower quotient slope ≥−G kills whole premium, upper subobject slope ≤G kills zero premium. For semistable degree-zero section, all subdegrees ≤0 and quotients from finite subbundles have nonnegative degree by definition of induced degree, giving both bounds; if a path has any −∞ term it cannot win against constant section. Thus whole degree unchanged and new subdegrees ≤0, and any original Base section cut of degree zero remains zero by constant-witness lower bound. Comparing with classical slope inequalities does not produce existence of legal maximizers. On quotient bundles finite endpoints still required; the old section slope controls all candidate cuts, not merely Base cuts.

Final Q: on retained F objects/subtuples all subobjects have moderate length, same tokenizations remain; signed length and fixed hot payment scores descend by exactness/lifting of fixed hot tests (Serre quotient at F), and positive degree reward reads at F because bounded above and may be −∞. Keep global category strict at G where envelopes live, with length also read at F when needed. This completes the conditional proof obligations of Theorem 3.75 on pp.101–102. Existence of the root token presentations and underlying legal models is still an explicit hypothesis; §3.7.6 later attempts to verify those for the BSD mixture.

## 6. Exact finite controls

Python standard library. Exhaustive subspace pairs in F2^2⊕F2^2 for grading and improved rebate bound. Finite filtered degree d(X)=dim(X∩(L⊕L)), L first coordinate line, ordinary envelope over all subspaces, split inequalities and direct-sum additivity, all linear f between the two-dimensional summands for shear/pole bounds. Toy rebate example uses a separate rank reduction model (no claim it meets all weak-curve axioms). All calculations exact; ordinary finite test only.

```python
from fractions import Fraction as F
from itertools import product
def spaces(n):
    return [frozenset(i for i in range(1<<n) if mask>>i&1)
            for mask in range(1,1<<(1<<n),2)
            if all(not(mask>>i&1 and mask>>j&1) or mask>>(i^j)&1
                   for i in range(1<<n) for j in range(1<<n))]
def dim(s): return len(s).bit_length()-1
def delta(x,y):return dim(x)+dim(y)-2*dim(x&y)
def left(x):return frozenset(v&3 for v in x if v>>2==0)
def right(x):return frozenset(v>>2 for v in x)
def pack(a,b):return frozenset(x|(y<<2) for x in a for y in b)
def grade(x):return left(x),right(x)
# toy reduction grades in opposite order, retaining A projection and B kernel
def rb(x):return frozenset(v>>2 for v in x if v&3==0)
def deficit(x):return dim(right(x))-dim(rb(x))
S=spaces(4); C=spaces(2);counts=[0,0,0,0,0]
for x,y in product(S,repeat=2):
    a,b=grade(x);c,d=grade(y)
    assert delta(a,c)+delta(b,d)<=delta(x,y)
    assert abs(deficit(x)-deficit(y))<=delta(x,y)
    if x<=y:assert 0<=deficit(y)+dim(rb(y))-deficit(x)-dim(rb(x))<=dim(y)-dim(x)
    counts[0]+=1
# filtered degree on direct sum; d(U)=rank of intersection with packed flag
L=frozenset((0,1));P=pack(L,L)
d=lambda x:dim(x&P)
e=lambda x:dim(x&L)
for x in S:
    assert d(x)<=e(left(x))+e(right(x))
for G in (F(1,2),F(1),F(2)):
    B={x:max(d(y)-G*delta(x,y) for y in S) for x in S}
    b={x:max(e(y)-G*delta(x,y) for y in C) for x in C}
    for x in S:
        assert B[x]<=b[left(x)]+b[right(x)]
        counts[1]+=1
    for a,c in product(C,repeat=2):
        assert B[pack(a,c)]==b[a]+b[c]
        counts[2]+=1
    for f1,f2 in product(range(4),repeat=2):
        def f(a):return (f1 if a&1 else 0)^(f2 if a&2 else 0)
        graph=frozenset(a|(f(a)<<2) for a in range(4))
        pole=1-d(graph)
        assert b[frozenset(range(4))]-b[frozenset([0])]-(B[graph]-B[frozenset([0])])<=pole
        counts[3]+=1
        for x in S:
            shear=frozenset(a^(f(a&3)<<2) for a in x)
            assert d(shear)>=d(x)-pole
            counts[4]+=1
# sharp rebate Lipschitz example, and why same-scale rebate replacement fails
diag=frozenset((0,5));zero=frozenset((0,))
assert deficit(diag)==delta(diag,zero)==1
G=F(1,2)
b_diag=max(-deficit(y)-G*delta(diag,y) for y in S)
assert b_diag==-G and b_diag+deficit(diag)>0
print(counts,sum(counts))
```

Observed exit 0: [4489, 201, 75, 48, 3216] 8029. Counters: subspace-pair grading/rebate, envelope separation, direct sums, pole inequalities, shear inequalities; zero numerical rounding error, no Lean run. Sharpness and same-scale warning asserted separately.

## Disposition / next task

Proved elementary grading contraction and strengthened deficit Lipschitz constant u (sharp), explicit error estimate for rebate replacement, reconstructed separation/additivity, old shear-loss proof and conditional pole nonincrease, premium transport and endpoint degree effects. The category, joint token realizability and simultaneous selection remain imported, so no decisive global gap or BSD proof. Next §3.7.4–5 pp.102–106 Theorem 3.80: final restriction, outward band rounding, simultaneous evaluation and local tower length/isomorphism, common digit rectangle, pole width comparisons, slope continuity and probes/matching; then §3.7.6 coding hypotheses. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No spending, publication or other repository changes.
