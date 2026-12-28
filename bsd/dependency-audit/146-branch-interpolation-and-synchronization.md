# Checkpoint 146 — Synchronization, branch interpolation and proportional ranks

Date: 2026-12-28 (Central). Continued from audit 145. Starting main 070ea3cf9a374893199201c2c9c3b2c8d1ea897a; read charter, current research log, latest audit before analysis.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-read Definition 3.44, Lemma 3.45, pp.68–69, and the actual field-size parameters in Lemma 3.11 and §3.3.1.3–4 pp.32–35 (raw PDF extraction necessary for the square-root exponent on p.35). Also Prop.3.43 pp.62–63 and next subsection p.70.
- New-claim [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec. 19, 2026, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Inspected 11494–11534 (triangular rank), 38565–38604 (mask lengths), 38991–39079 (packing and exact quotient), 39407–39578 (Dense and scalar interpolation), 39679–40122 (Theorem 17.17, synchronization). The source theorem assumes fixed standard D; BSD Lemma 3.45 adds the internal-field branch interpolation.
- Historical background: NIST DLMF [§3.3(i), Lagrange interpolation](https://dlmf.nist.gov/3.3.i), citing P. J. Davis, *Interpolation and Approximation* (1975), pp.56,67–68. Classical formula for distinct nodes, not a proof of categorical invariance. Stacks [Tag 0109, Definition 12.5.1](https://stacks.math.columbia.edu/tag/0109) (abelian category, coimage=image) and [Tag 05SP, Lemma 12.19.12](https://stacks.math.columbia.edu/tag/05SP) (exact graded pieces with induced/quotient filtrations). Historical baseline files untouched.

## 1. Precise scale sub-check: Tiny is not the same as Strict-moderate

Let G=e17, e_j=exp((log d)^j). The BSD p.69 assertion that q=max(1,ceil(log_2 D)) is moderate is necessary: the proof uses q copies, q+1 interpolation nodes, q! as a small scalar, and q repetitions of an inequality. A bare bound log D=d^{o(1)} (Tiny) does NOT imply q is G-moderate. Abstract counterexample q=ceil(e18), D=2^q: log D is Tiny, while q exceeds every standard power of e17. Even the size n of the precision is Tiny, not necessarily sufficient for an arbitrary Tiny field degree. Thus the argument cannot be justified for arbitrary fields using only the adjective Tiny.

For the actual selected field there is a stronger bound on BSD p.35. Let ell=(log W)^1000000, d rounded from exp(exp(ell sqrt(log ell)/100)), n nearest dyadic to exp((log d)^100), J=ceil(exp(ell log ell)), log M*=asymptotic J². Lemma 3.11 and the master level choice give log D <= a fixed polynomial in log M*, i.e. q=O(J^C) for some standard C. Read the raw PDF: sqrt(log ell) is in log log d, not log ell alone.

Then log q=O(ell log ell) (or bounded if q=1), whereas for any fixed a>0,

  log e_a=(log d)^a = exp((a/100) ell sqrt(log ell)+o(1)).

The ratio ell log ell / log e_a tends to zero; hence q, q log(q+1), and every fixed power of q are moderate at e_a, indeed subpower there. In particular q is G-moderate, and q log(q+1)/n is High-negligible under n>=e99. Moreover log((q+1)^q)=q log(q+1) is Tiny, hence the full substitution grid is an allowed index list (log size Mid) even when the number of grid points exceeds every power of G. This resolves the numerical requirement for the actual manuscript field, conditional on Lemma 3.11 and the prescribed master parameters; not for all abstract Tiny fields. No summation of D arrows in the category is used. The source estimate c_K/n from audits 144–145 is also negligible at High under these sizes.

## 2. Independent limited lemma: robust affine interpolation leakage bound

Work in an abelian category with finite additive faithful length, legal biproducts of q and q+1 copies, and source/target objects U,V with cuts C⊂U, E⊂V. Define L(f)=length(im(C→U→V→V/E)). For f,g with common source and target, L(f+g)<=L(f)+L(g) by the sum map from their two images. For composable f,g, with consistent intermediate cut, restrict C to kernel of its map under f to the intermediate quotient; the lost length is L(f), and on the restricted cut g has leakage at most L(g). Thus L(gf)<=L(f)+L(g). If pre- or post-composition preserves its relevant cut, this gives the usual one-sided monotonicity (zero extra leakage). Legal moderate direct sums add leakage exactly, in a common length unit.

Let x_U,x_V be idempotent bit projectors preserving the respective cuts. Let P(z)=A+zB, with A,B:U→V intertwining x_U,x_V (branchwise maps do this). Interpret P(x)=A+B x_U=A+x_V B. Assume multiplication by the nonzero integer q! is an automorphism on the target object and its cut, as given by the small-scalar rule; source and target have the same central scalar action. We claim

  q L(P(x)) <= Σ_(l=0)^q L(P(l)).

Proof: use coefficient vectors Y_j, 0<=j<q, of a polynomial in powers of z−x_U. The multiplication operator M:Y↦q!P(z)Y(z) has q+1 outputs in powers of z−x_V. Intertwining ensures each coefficient equals

  M_j=q![P(x)Y_j+B Y_(j−1)], with Y_−1=Y_q=0.

Its first q rows are lower triangular with diagonal q!P(x). Project each leading-block image of the cuts modulo the target cuts onto the preceding block: it is onto since the new column has zero entries above the diagonal. The kernel contains the image of that column's diagonal block by setting preceding inputs zero. Exact additivity of length proves at least L(q!P(x)) increase each step; telescoping gives L(M)>=q L(P(x)), as q! induces an automorphism of V/E. This is the explicit version of [34] 11494–11517 and 39519–39541. It does not require off-diagonal entries to preserve cuts.

For the upper bound, evaluate at l=0,...,q, multiply each value by P(l), then interpolate. The input evaluation matrix has entries (l−x_U)^j. The scaled Lagrange polynomial is

  Q_l(z)=(-1)^(q−l) binomial(q,l) ∏_(i≠l, 0<=i<=q)(z−i).

Because ∏_(i≠l)(l−i)=(-1)^(q−l)l!(q−l)!, Q_l(l)=q! and Q_l(i)=0 at other grid points. The interpolation identity q!F=Σ_l Q_l(z)F(l) for polynomial degree<=q holds over Z (check over Q and compare integral coefficients), hence under any compatible central action, including this operator-valued Taylor basis. In output Taylor coordinates z=x_V+t, coefficient polynomials are integral polynomials in x_V. For an idempotent x, F(x)=F(0)(1−x)+F(1)x by x^j=x for j≥1. Both summands preserve cuts by bit-projector and scalar rules; this is a BINARY sum, not q or D terms. The Taylor coefficient and evaluation sizes are bounded at x=0,1: |(l−x)^j|<=(q+1)^q, and sum of absolute coefficients of Q_l(x+t) <=2^q (q+2)^q by the product formula. Including row counts the log row norm is O(q log(q+1)). Thus the outer maps have zero leakage, and the middle block diagonal leakage equals the sum of L(P(l)). Combine with the lower bound.

The hypotheses are substantive. In characteristic 2, q=2, P(z)=z times a fixed rank-one leaking map, x=identity, yields 2 L(P(1))=2 while Σ_(l=0)^2 L(P(l))=1. Here q! vanishes and grid nodes collide. The actual category uses the nonzero-small-integer invertibility law, not reduction in characteristic 2 as an ordinary vector space. For slots this can also be read from ambient injectivity of nonzero scalar action together with preservation of a finite-length cut (equal lengths imply surjectivity). Do not invoke the desired branch rank formula on cuts to prove that premise. Without exact cut preservation by x and the scalar rules there are extra leakage terms; the zero-error factorization above does not apply verbatim.

The factor is sharp in this general finite bound: in characteristic zero take P(z)=(z−a)F with fixed nonzero leaking F, a a grid point distinct from the bit x; then exactly q grid values leak and the inequality is equality. Merely comparing P(0),P(1) at every step can cost a factor 2^q, not moderate when q is much larger than log G.

## 3. Multi-affine branch assignment: averages rather than long categorical sums

Let D branches have distinct q-bit addresses (pad unused addresses by zero). For vertical matrices M_b indexed by the addresses define the internal polynomial

  P(z_1,...,z_q)=Σ_b M_b ∏_(i:b_i=1) z_i ∏_(i:b_i=0)(1−z_i).

The sum is in the internal coefficient ring, not a biproduct over the branches. Fixed integer grid values z_i∈{0,...,q} give a single vertical matrix, and substituting actual bit projectors gives precisely the requested branch matrix. Each factor at any mixed assignment (integer grid points or branch bits) has absolute size <=q+1, so over all embeddings the log row norm is at most original maximum log row norm +log D+q log(q+1). The integral basis change contributes c_K, handled in §1. Partial assignments remain moderate cost and branchwise intertwiners. All participating operators act on common band/order slots, as required; arbitrary different profiles need a separate record decomposition.

Denote by L_j the average over the (q+1)^j grid prefixes of the leakage of the partially evaluated polynomial, retaining the remaining variables as bit projectors. Apply §2 to the next bit at each fixed prefix, and take the weighted average of the scalar lengths. Then L_j <= ((q+1)/q)L_(j+1). L_q=0 by vertical invariance in the strict category. Lengths of legal arrays have internal representatives; with uniform absolute defect ≤δ at each averaged inequality, write r=1+1/q:

  L_0 <= r^q |L_q| + δ Σ_(i=0)^(q−1) r^i
       <= e |L_q| + e q δ.

This gives a precise additive-error budget; q is moderate by §1 and δ G-negligible by the internal maximum argument for the jointly legal family. Even if the grid is too large to form a categorical sum, its normalized average is defined on internal scalar representatives: an error in each entry is bounded by the maximum error, not by the number of entries times the error. One must still verify the internal representative family of mixed branch maps (uses actual legal PP action on the selected stack and branch assignments). A standard pointwise statement about a fixed index would not be enough. Under these hypotheses the original branch matrix has zero leakage at G, and therefore preserves the cut in the strict category. This reproduces the new interpolation step of BSD p.69 without a D-term arrow sum.

## 4. Synchronization prerequisites and profile length transfer

[34] Theorem 17.17 (39818–39901) requires a passing cut of G-moderate tape length: height and leakage for every *internal* generator negligible at G=e17. Generator list at High includes hidden ND address bit projections/flips, powers-of-two scalar radix components, and all entries of operators on a mesh of padded stations (39722–39785). The elementary estimates: H=ceil(e18), endpoint pair count O((H log H)^2), thickness/order choices <=O(H²), padded slot width O(H) for λ<=.58, so at worst multiply by O(H²) entries per padded operator and by 1+q branch bits. Total still a fixed power of e18 under §1. The list is High-moderate, not necessarily G-moderate, so tests and padding cannot first be carried out at G. Internal maximum provides uniform G-negligibility on the list. Strictification makes the height well-defined because Lipschitz e16 is G-moderate, and distances between lifts are G-null. The actual tape/mask realization, exactness and tape invariance theorem Dense are still prerequisites. Dense 39407–39423 additionally assumes the original log cut contains squares of the smaller cut; Mid (.00030) contains Wide squares (.00006). Its proof uses packing, matrix factorization and modular scalar lifting; this checkpoint verifies the interpolation and scale portions, not a new independent proof of the entire matrix factorization lemma 39090.

Source 39953–40031: height of the integer radix repetition bounded by sum of digit heights (matrix image cannot increase height via shear/separation) and hence zero at G for moderate width. Intersecting the cut with a section prefix of zero height keeps zero height by nonnegativity and submodularity of h. Prefix compatibility by radix means choices do not depend on integer enlargement. Multiplication by 2^(wb−i) takes the high part after bit i into the next width-w block, so exact radix projection and subtraction preserve both components; this uses the section matrix width law. Thus lengths of prefix cuts additive and monotone in width; at rational moderate numerator/denominator widths the length is width times tape cut length, and by squeezing with moderate rational precision the same holds at all moderate widths. This is conditional on radix isomorphisms and legal moderate sums, not a property of arbitrary cuts of a module.

For grid slot evaluation, the tested radix powers and projector operators act on the critical cut; extend from digits by the legal moderate list of partial powers, then use commuting section-evaluation diagrams. If slot length vanishes, strictness suffices; positive slot length and moderate tape length imply 1/μ moderate. Off-grid inward endpoint rounding loses at most 2/H in log length; rounded-down thickness loses at most 1/H+1/n in thickness. Hence loss in μ=tλ is at most 2t/H+λ(1/H+1/n), negligible at G for moderate t. If the rounded slot is empty the original mass is already negligible; otherwise the ambient restriction is an isomorphism by equality of lengths, and evaluation commutes with it. This preserves the critical cut. No extension to arbitrary profile bands without the source's uniform record bounds.

The BSD p.69 extra branch argument now has the following elementary consequence. Take a list of disjoint common stations, with chosen subsets of branches and complementary subsets. Their critical interpolation injections on cuts have source lengths summing to the total lengths of all slot cuts (each selected mass c_i μ_i and its complement). The two target cuts are a direct decomposition of the whole slot cut because the arbitrary branch idempotent and its complement preserve the cut by §3. Thus the nonnegative two length deficits sum to zero; both injections surjective by strict length. This proves the proportionality of selected branch lengths without a D-term decomposition. For overlapping stations selected branches must be disjoint along each overlap (then ambient interpolation is still injective); once individual selected lengths known, sum lengths gives surjectivity. General profiles retain a moderate number of records.

Within a selected group of M lanes the mask length a(j) depends only on number j of selected lanes by permutation invariance. For disjoint masks a(i+j)=a(i)+a(j). Normalize d(j)=a(j)−j a(M)/M. Complementarity and disjoint additivity give d(i+j mod M)=d(i)+d(j), including j=0,M. Taking an internal representative of this scalar family and maximizing its absolute value, doubling the maximizing index modulo M yields max≥2 max, so max=0 in residue. More quantitatively, if additivity on i+j<=M has absolute error at most ε and d(0)=d(M)=0, the modular relation has error at most 2ε (use i=(M−j)+(i+j−M)); hence max<=2ε. This maximum argument is valid even when M not moderate but log M permitted; it requires legal internal length arrays, not iteration over all M. For variable lane counts bounded by an internal integer, use their binary digits to select constant groups of lanes on branch subsets; the digit count log(max count) must be moderate as in the lane-size hypotheses, and the groups must be disjoint. Then add over the moderate digit list, giving the rank of the whole station.

For a general matrix of given rank on common records, choose pivot column and row sets using the ambient field rank formula. Pivot-column summand maps isomorphically onto the image which projects isomorphically to the pivot-row summand, by the ambient rank/lane formulas. On cuts, the corresponding image lands in the pivot row cut; the equal selected lengths force surjectivity. This yields the rank on passing cuts. It also ensures im(f|B)∩A=im(f|A) for nested preserved cuts A⊂B of an endomorphism, using the pivot lift within A. Therefore rank on interval B/A equals rank(f|B)−rank(f|A), by exactness. Preservation of nested cuts alone is NOT sufficient: on a two-dimensional space with A=span(e1), let f(e2)=e1, f(e1)=0; both cuts preserved but rank on B/A is zero while rank difference is one. This makes the pivot-lifting premise indispensable.

Repetition and spectator-index claims 39903–39951, 40001–40013, 40112–40122 follow formally from the High exact binary splitting, normalized weighted means and Dense on repeated identical cuts. Different cuts on copies can be packed with averaged lengths/leakages but exchange/mixing is not asserted invariant, as the source explicitly distinguishes. The full transfer remains conditional on those action and packing rules, not derived solely from the interpolation identity.

## 5. Exact finite controls

Python 3 standard library; integer polynomial identities and finite vector-space ranks for nonsecurity mathematical toy examples. Finite fields of characteristic 7 used below have q! invertible for q<=5 (integer polynomial tests have no characteristic restriction). Reproducible seed for larger matrix pairs. Toy branch example uses scalar leakage entries of 2D maps from a fixed line to quotient, one per branch. Counts are grouped cases, not proof of arithmetic realization.

```python
from itertools import product
from math import factorial, prod
from random import Random
from fractions import Fraction

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def rank(A,p):
    A=[list(row) for row in A]
    if not A: return 0
    k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        iv=pow(A[k][j]%p,-1,p)
        A[k]=[(x*iv)%p for x in A[k]]
        for i in range(k+1,len(A)):
            s=A[i][j]%p
            A[i]=[(x-s*y)%p for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A): break
    return k

c=[0]*5
# q! interpolation from values to Taylor coefficients about x=0 or 1.
for q in range(1,9):
    for x in (0,1):
        I=[]
        for l in range(q+1):
            poly=[1]
            den=1
            for j in range(q+1):
                if j!=l:
                    poly=mul(poly,[x-j,1]); den*=l-j
            assert factorial(q)%den==0
            I.append([a*(factorial(q)//den) for a in poly])
        for m in range(q+1):
            out=[sum(I[l][i]*(l-x)**m for l in range(q+1)) for i in range(q+1)]
            assert out==[factorial(q)*(i==m) for i in range(q+1)]
            c[0]+=1
        # factorization applied to each Taylor basis vector for affine p(z)=a+b*z
        for a,b in product(range(-2,3),repeat=2):
            for j in range(q):
                out=[sum(I[l][i]*(a+b*l)*(l-x)**j for l in range(q+1)) for i in range(q+1)]
                truth=[factorial(q)*((a+b*x)*(i==j)+b*(i==j+1)) for i in range(q+1)]
                assert out==truth
                c[1]+=1
# leakage matrix: source cut and target quotient each dimension 2
rng=Random(146)
for q in range(1,6):
    p=7
    pairs=list(product(range(2),repeat=8)) if q<=2 else [tuple(rng.randrange(p) for _ in range(8)) for _ in range(256)]
    for ab in pairs:
        A=[ab[:2],ab[2:4]]; B=[ab[4:6],ab[6:8]]
        for x in (0,1):
            C=[[A[i][j]+x*B[i][j] for j in range(2)] for i in range(2)]
            T=[[factorial(q)*(C[i%2][j%2] if i//2==j//2 else B[i%2][j%2] if i//2==j//2+1 else 0) for j in range(2*q)] for i in range(2*(q+1))]
            r=rank(T,p)
            grid=sum(rank([[A[i][j]+l*B[i][j] for j in range(2)] for i in range(2)],p) for l in range(q+1))
            assert q*rank(C,p)<=r<=grid
            c[2]+=1
# Multiaffine branch interpolation with branch-dependent scalar leakage blocks.
for q in range(1,5):
    p=7; bits=list(product((0,1),repeat=q)); D=len(bits)-1
    for _ in range(8):
        coeff=[rng.randrange(p) for _ in range(D)]+[0]
        def P(z):
            return sum(a*prod([(z[i] if b[i] else 1-z[i]) for i in range(q)]) for a,b in zip(coeff,bits))%p
        means=[]
        for j in range(q+1):
            tot=sum(P(grid+addr[j:])!=0 for grid in product(range(q+1),repeat=j) for addr in bits[:D])
            means.append(Fraction(tot,(q+1)**j))
        for j in range(q):
            assert q*means[j]<=(q+1)*means[j+1]
            c[3]+=1
# Sharp q/(q+1) factor; counterexample if small integers not invertible (char 2).
for q in range(1,9):
    for x in (0,1):
        a=1-x
        assert sum(l!=a for l in range(q+1))==q and x!=a
        c[4]+=1
assert 2*((1%2)!=0)>sum((l%2)!=0 for l in range(3))
print(c)
```

Output (exit 0): [88, 1800, 2560, 80, 16]. Total 4,544 exact cases, zero rounding error, plus explicit characteristic-2 failure control. No Lean run.

## Status / next obligation

Independently proved affine block leakage estimate, factorial interpolation identity, bounded cumulative error and maximum-discrepancy proportionality under explicit category/legality assumptions. Verified the actual division-field size implication q moderate (which does not follow from Tiny alone), and reconstructed conditional synchronization and pivot-rank transfer. No contradiction to the actual manuscript identified, no new unconditional BSD theorem. Still imported: Dense overall matrix factorization, saturation/height/PP realization, branch action legality, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD. Next: BSD §3.5.3 p.70 Definition 3.46 and [34] Prop.18.3 §§18.1–18.2, weighted mean degree increments, common mesh normalizations, amplified stack/interval optimality and robustness. Then §3.6 matrix graph trim. No real cryptographic targets, other repository edits, publishing or spending changes.
