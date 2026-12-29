# Audit 153 — scalar leakage, matrix invariance, and return

Date: 2026-12-28 (Central). Continues audit 152. Pre-Dec.19 historical baseline unchanged.

## Sources

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §3.6.2.7–8 pp.84–86, Definitions 3.60–3.62 pp.75–76,85; register hypotheses pp.71–73 and entry bounds p.76. Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, main.tex blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned text](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L39458). Freshly located lines 39458–39578 scalar substitution, 39601–39639 matrix bound and explicit characteristic-zero/no-hidden-axis variant; 39090–39107 one-diagonal-layer lemma statement and 39123 onward its tensor proof. The one-diagonal-layer factorization is a substantive imported theorem here, not independently re-proved by the leakage estimate below. Grading and cone comparison checked in audits 150–152.
- Historical comparator: Stacks Project, Fields, Lemma 9.19.1 (tag [030N](https://stacks.math.columbia.edu/tag/030N)), finite separable extensions have primitive elements, proof by avoiding the kernels of pairwise differences of the embeddings. Classical result, not an internal legal matrix realization or post-cutoff dependency. The bounded-grid refinement below is independent elementary algebra.

## 1. Primitive-element selection and height

Let H=[K:Q], integral basis b_1,...,b_H, with B=max(1,max |σ(b_i)|). For each pair of distinct embeddings σ,τ a coefficient vector c satisfies Σc_i(σ−τ)(b_i)=0 only on a proper linear hyperplane: otherwise the embeddings would agree on the basis and hence on K. On grid {0,...,M−1}^H a nontrivial linear equation excludes at most M^(H−1) choices (fix all coordinates except one with nonzero coefficient). Add exclusion of the zero element, either a singleton or by any one proper coordinate hyperplane containing zero. Choose M=H(H−1)/2+2. Union bound leaves at least M^H−(M−1)M^(H−1)=M^(H−1) choices. For H=1 this also works. Chosen α=Σc_i b_i is nonzero integral, and its H distinct conjugates imply [Q(α):Q]=H, hence primitive.

Coefficient bits O(1+log H), |σ(α)|≤HMB, and log max(1,|σ(α)|)≤log H+log M+log B. Power-basis change matrix S in the integral basis is integral. To bound its entries, let E be the complex embedding matrix of that basis. Its determinant has modulus sqrt(|disc K|)≥1. Column for α^k is E^−1(σ(α)^k)_σ. Cofactor bound yields each entry ≤H! B^(H−1)(HMB)^k, for 0≤k<H, hence bit size O(H(log H+log B)), allowing absolute constants and log M=O(1+log H). Because α primitive, det S is nonzero integer. Inverse S via adjugate and det S has numerator/denominator bit size O(H²(1+log H+log B)); multiplying S^−1 by rational basis coordinates of an entry and clearing denominators adds at most H times their bit lengths plus minor-size terms. Thus logarithms of these lengths are P-moderate provided log H, log^+ log B and the logarithms of original bit lengths are P-moderate (the manuscript's stated logarithmic costs). No denominator lower bound on complex embedding differences is needed. Powers α^(2^j) for needed j have embedding size bound (HMB)^(2^j), then the same integral-basis cofactor estimate. Logarithmic bit cost O(j+log H+log^+log B) fits budget for P-moderate j (and for stability's s-moderate generator indices within Small). Actual field action and legal basis expansion remain imported.

## 2. Leakage calculus

For a map f:V→W and cuts U⊂V, C⊂W set λ_f(U,C)=length im(U→W/C), in common length units. For f,g with same domain/codomain, λ_(f+g)≤λ_f+λ_g because image is contained in sum of the two images. For composition g f with intermediate cut B, restrict U to inverse image of B: the lost quotient has length λ_f(U,B), and the remaining image has leakage at most λ_g(B,C). Hence λ_(gf)≤λ_f+λ_g. This uses exactness, length monotonicity and additivity. With f invertible and same cut U, λ_(f^−1)(U)=λ_f(U) by applying f to U∩f^−1U, and cut distance to fU is 2λ_f(U). If f not invertible, the factor-two expression can fail (f=0, U nonzero). Sparse signed partial permutations preserve repetitions exactly; sums of two such maps preserve them by subadditivity.

In ordinary finite-dimensional Q-vector spaces integer maps and their rational inverses preserve every rational cut. In the manuscript's internal setting, small integer scalars require the legal signed-bit evaluation: doubling is 1+1, each step is addition/composition, and weighted telescoping along the moderate bit list gives zero leakage at Deep. Nonzero small integers invertible by the constructed field action; equality of lengths proves the inverse preserves cuts. This is precisely why the characteristic-zero version at [34] 39633–39639 matters. Do not silently extend this to an arbitrary internal bit length or ring of positive characteristic.

## 3. Explicit polynomial-substitution estimate

Conditional on legal block matrices, composition and moderate small-integer operations, prove [34] 39490–39578 quantitatively. Let q≥1 be the number of variables (dummy variable if needed); p(z)=a+bz an affine-in-one-variable polynomial obtained by specializing the others; all scalar values commute. Let C be the carrier cut. Multiply polynomials Y of degree <q by q!p(z), retaining q+1 coefficients. In Taylor coordinates centered at x, the output row j is q![p(x)Y_j+bY_(j−1)], with out-of-range Y_j=0. Let I_j be image of C^j under leading square j×j block modulo C^j. Projection I_j→I_(j−1) is onto; last-column inputs give in its kernel at least λ_(q!p(x))=λ_(p(x)), since q! and its inverse preserve C. Therefore total leakage in one-carrier units is at least q λ_(p(x)), by legal telescoping of length increments (not external induction along a nonstandard list).

Upper bound: evaluate Y at nodes i=0,...,q, multiply diagonally by p(i), interpolate in the Taylor basis. Scaled Lagrange polynomial
q! L_i(z)= (−1)^(q−i) binom(q,i) ∏_(j≠i)(z−j)
has integer coefficients and degree q. Taylor evaluation entries (i−x)^k and coefficients of q!L_i(x+w) are polynomials in x of degree ≤q, integer coefficient bits O(q log(q+1)) (coarse bound by expansion). Each such entry has leakage at most q λ_x by Horner composition/addition with small integers; measure all stages in the one-carrier unit, changing by ratios q,q+1. A matrix of these entries has leakage bounded by their sum using coordinate injections/projections whose cuts match. There are q(q+1)+(q+1)^2=(q+1)(2q+1) entries across the outer matrices. Thus
q λ_(p(x)) ≤ Σ_(i=0)^q λ_(p(i)) + q(q+1)(2q+1) λ_x.
This supplies an explicit polynomial constant, rather than unspecified poly(q). The evaluation/interpolation identity follows from equality of polynomials of degree ≤q on q+1 distinct rational nodes; after clearing q! it is an integer polynomial identity and respects the stated legal matrix laws.

For multiaffine F in q variables with coefficients 0,±1, replace the variables successively by uniform grid values 0,...,q. Let m_j be mean leakage after j replacements, m_0=λ_(F(x)), and δ=max_i λ_(x_i). Dividing the inequality by q gives m_j≤r m_(j+1)+E, r=1+1/q, E=(q+1)(2q+1)δ. At the grid all values have absolute size ≤2^q max(1,q)^q, bit length O(q log(q+1)), hence zero leakage by small-integer argument. Multiply each inequality by r^j, sum, and cancel:
λ_(F(x)) ≤ q(r^q−1)(q+1)(2q+1)δ ≤ (e−1)q(q+1)(2q+1)δ.
For larger small integer coefficients include their log bit cost in the grid bound. The legal grid count is (q+1)^q, logarithm q log(q+1)=O(q²), a P-moderate logarithm, not an allowed external coproduct of that many same-volume objects. This is an expectation over internal representatives. Intermediate polynomial values and outer matrix entries must be in the actual budget; available power-basis height estimates and the q-log bounds give the size implication under the source's hypotheses. A naive sum across all monomials gives up to 2^q terms, not necessarily P-moderate; this explains the substitution argument's necessity.

Every scalar entry in K after clearing a common integer denominator is Σ_(k<H) a_k α^k with signed integer a_k. Each signed binary term ±2^h α^k is a product of generators 2^(2^j), α^(2^j) for the nonzero bits of h,k. Distinct pairs (h,k) determine distinct subsets of these two disjoint variable lists (even if their evaluated field values coincide), so the formal coefficients are 0,±1. If coefficient bit length ≤L, number of variables q≤2+ceil(log2 max(1,L))+ceil(log2 max(1,H)); P-moderate under the logarithmic height estimates. Denominator likewise uses first list. With C_q=(e−1)q(q+1)(2q+1) for a common q enlarged by dummy variables, λ_(numerator/denominator)≤2 C_q max_γ λ_γ(U) using inverse equality and composition. For zero numerator leakage zero directly. The nonzero denominator is essential.

## 4. Matrix amplification and integration

The one-diagonal-layer lemma [34] 39090–39107 assumes t=ceil log m sufficiently large and log κ≥C t², factors κ copies of an m×m matrix into poly(t) signed sparse layers (each sum of at most two signed partial permutations) and one diagonal layer with integer linear forms in entries having poly(t) coefficient bits; dimensions ≤mκ poly(t). Pad small m by identities or zero blocks as appropriate, respecting the original cut and normalization. Use κ=ceil exp(Ct²) with t=max(const,ceil log r); its log remains P-moderate if log r is. Repetition preserves normalized leakage of original matrix by packing. All sparse layers have zero leakage on repeated cuts; only diagonal contributes; its normalized leakage in its own unit is the mean of scalar leakages. In the original mκ unit factor increase ≤poly(t). Hence λ_A(U^(r)) ≤ poly(t)·2C_q max_γ λ_γ(U) ≤ C Σ_γ λ_γ(U), C P-moderate, *conditional on the batch factorization, legal matrices and comparison of intermediate volume units*. Adjacent units must be comparable as required by the source (not just an upper bound on maximum dimension); [34] 39608–39629 explicitly asserts comparable intermediate dimensions after padding. Direct multiplication gives the simpler bound λ_A(U^r)≤r max_ij λ_(a_ij)(U) via entrywise sum in one-slot units, adequate for P-moderate r but not log r. The batched theorem is not replaceable by ordinary Gaussian elimination with a number of steps polynomial in r.

Apply pointwise to common rounded upper cuts at each label, including label-dependent matrices as a jointly legal family. For invertible A, integral over threshold of twice leakage is D1; the bound by a *sum* over generators rather than max of averaged displacements lets us exchange integration and sum. Normalized per-label bound with uniform C implies
D1(A X^(r),X^(r)) ≤ C Σ_γ D1(γX,X).
There are 2(s+1) or s+1 generators up to the manuscript's indexing convention; uniformly s-negligible displacements times s-moderate count and C remain negligible. This uniformity needs a legal family and internal max (or a uniform estimate), not only separate standard-index tests. On bounded scores D²≤b D1, so both metrics vanish at s. If all scalars preserve a cut exactly in an ordinary vector space, direct field-generation and entrywise argument already prove invariance of any finite repetition; this alternative is weaker in quantitative nonstandard setting.

## 5. Return operation: conditional metric, radius and legal symmetry

Use Definition 3.61 and pp.85–86. For two inputs X_0,X_1 and same fixed word (same matrix, shifts, offsets, graph coefficient c≥0, interpolation weight t∈[0,1]), initial packing of shifted copies is an isometry, as each copy averaged over permuted labels has the same squared distance. Cone addition of fixed Z is 2 times midpoint, so joint convexity of distance gives D(A+Z,B+Z)≤D(A,B), not associativity or monotonicity of arbitrary negative cone combinations. Applying +offset, +c graph, +opposite offset separately therefore preserves the first input distance bound; interpolation gives ≤(1−t)D(X_0,X'_0)+tD(X_1,X'_1). Grading and repacking contract mean squared distance by [34] 38979–38989 (and hence RMS), and undoing the shifts is isometric. Midpoint with a simultaneous bit flip contracts by joint convexity, since the bit flip is isometric. Telescope over log2 r bits.

For scores in [−R_0,R_0], bound the graph flag between constant −1 and +1. Cone combination monotone for each operand from the cut formula; since before graph addition the input and offsets pack separately, adding a constant ±c on every component allows offsets and exact opposite offsets to cancel within each component. Constants commute with cone addition by translation equivariance. Thus output before interpolation lies within [−R_0−c,R_0+c]; after interpolation radius ≤(1−t)(R_0+c)+t R_1. This does not require general cone associativity: cancellation is only asserted on the constant-graph comparison branches. Rounding offsets once and using exact negatives is necessary for this sharp radius (otherwise add mismatch to bound).

For each bit, execute identical midpoint for unordered pair of positions on a packed array. Once a bit is dropped, later bit flips preserve repetition on the dropped coordinates; midpoint commutes with packing. Define execution via pair-and-drop with common representative per pair, not by claiming independently rounded equal flags have identical underlying representatives. After k bits, repeated value over dropped bits is maintained by explicit packing, and eventual one flag per label gives isometric repetition. For each pair of trajectories, if each stage rounded within δ in RMS metric, triangle inequality increases bound at most 2δ per stage; over k stages add 2kδ (plus initial/intermediate errors with their own counts). For exact map this is zero; on common grids at Deep choose δ≪1/(s^N(1+k)) for all standard N, so s-moderate k gives negligible error. No associativity needed; fixed bit order can affect value outside the ordinary Euclidean case, and uniqueness here means single returned flag for the prescribed execution up to metric zero, not a canonical barycenter independent of ordering.

Scalar generator commutes with position matrices over the field even when matrix depends on label, because generator common on the carrier; therefore preserves graph flag, constant offsets, and commutes with packing, grading (projection/kernel commute with blockwise invertible automorphism), shifts and midpoint. Apply the same distance estimate to scalar-transformed inputs to bound output displacement. If both inputs stable, returned state stable. Legal realizability of the jointly packed instructions, graph action, common score grids and the earlier Unroll depth/list bounds remains required. These arguments finish the conditional estimates of Theorem 3.50; not an independent proof of its axiomatic model.

## 6. Exact finite controls

Standard-library Python; ordinary rational arithmetic on Q(sqrt(2)), rational line U=Q*1. The leakage of multiplication by a field element is 0 if its sqrt(2) coefficient vanishes, else 1; Taylor multiplication blocks modulo U give rational rank. Test lower triangular rank and polynomial-substitution inequality for affine p and q up to four, then scaled Lagrange polynomial identity, primitive elements in biquadratic field (conjugates exactly represented by basis coefficients), and two-bit midpoint contraction in ordinary scalar geometry. These are small finite checks only; no nonstandard category, tensor-factorization proof or actual elliptic-curve target.

```python
from fractions import Fraction as F
from itertools import product
from math import factorial
# rational field K=Q(sqrt(2)), elements tuples
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(n,x):return (n*x[0],n*x[1])
def rank(A):
    A=[list(map(F,row)) for row in A]; r=0
    for j in range(len(A[0])):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r];z=A[r][j];A[r]=[x/z for x in A[r]]
        for i in range(r+1,len(A)):
            z=A[i][j];A[i]=[x-z*y for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
# leakage on rational line U=Q*1 is coefficient of sqrt(2), rank over Q
E=list(product(range(-1,2),repeat=2))
counts=[0,0,0,0]
for q in range(1,5):
    for a,b,x in product(E,repeat=3):
        px=add(a,mul(b,x));L=int(px[1]!=0)
        M=[[px[1] if i==j else b[1] if i==j+1 else 0 for j in range(q)] for i in range(q+1)]
        R=rank(M)
        assert R>=q*L
        grid=sum(add(a,scale(i,b))[1]!=0 for i in range(q+1))
        assert R<=grid+q*(q+1)*(2*q+1)*int(x[1]!=0)
        counts[0]+=1
# exact scaled Lagrange identity, polynomial coefficients 0,...,q
for q in range(1,7):
    for j in range(q+1):
        for z in range(-3,9):
            v=0
            for i in range(q+1):
                den=1;num=1
                for k in range(q+1):
                    if i!=k:den*=i-k;num*=z-k
                v+=F(factorial(q),den)*num*i**j
            assert v==factorial(q)*z**j
            counts[1]+=1
# primitive elements in Q(sqrt(2),sqrt(3)); conjugates represented exactly in basis
# exclude zero and six equality conditions, side=8
for a,b,c,d in product(range(8),repeat=4):
    sig={(a,e*b,f*c,e*f*d) for e,f in product((-1,1),repeat=2)}
    if len(sig)==4:counts[2]+=1
assert counts[2]>=8**4-7*8**3
# bitwise midpoint reduction, ordinary scalar model, no rounding
def reduce_bits(x):
    x=list(map(F,x))
    while len(x)>1:x=[(x[i]+x[i+1])/2 for i in range(0,len(x),2)]
    return x[0]
for a,b in product(product(range(-1,2),repeat=4),repeat=2):
    x,y=reduce_bits(a),reduce_bits(b)
    assert x==F(sum(a),4)
    assert (x-y)**2<=sum(F((u-v)**2,4) for u,v in zip(a,b))
    counts[3]+=1
print(counts,sum(counts))
```

Observed (exit 0): [2916, 324, 3920, 6561] 13721. Counters respectively Taylor leakage cases, interpolation identities, primitive grid successes (of 4096, 176 exclusions), and midpoint comparisons. Zero numerical rounding error; no Lean run.

## Disposition and next task

Reconstructed quantitative leakage substitution with explicit polynomial coefficient, primitive-grid and height bounds, conditional batch-to-matrix argument and Lipschitz/error/radius estimates for prescribed return. No decisive contradiction found. Actual legal action/Unroll, imported batch tensor factorization, admissibility and earlier geometry remain independently unestablished. Next §3.7.1 pp.87 onward: Definition 3.64 matching on a register, natural letter assignments, trimmed-graph comparison of length and degree, common interval minimax and uniformity. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No spending, public publication, other repository changes or real cryptographic tests.
