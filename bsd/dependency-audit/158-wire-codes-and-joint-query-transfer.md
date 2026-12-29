# Audit 158 — wire codes and joint query transfer

Date: 2026-12-29 (Central). Continue audit 157; pre-Dec.19 baseline unchanged.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §3.7.6 pp.106–112 Theorem 3.82 and Definition 3.83; Theorem 3.26 p.46, (3.9); Definition 3.42 and Proposition 3.43 p.63, Theorems 3.65, 3.75, 3.80. SHA-256 recomputed 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is the verification of the *coding hypotheses conditional on upstream model/selection hypotheses*, not the construction of a new arithmetic tensor functional.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L23368), main.tex blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Checked 23368–23514 tests, wire grammar and normalization; 23610–23689 Theorem on registers and PP formulas; 23776–23855 projected observation, reduction and query domains; 24454–24575 joint test realization; 13190–13206 strictification; 35357–35429 stages; 35438–35498 saturation and presentation requirements; 35644–35728 degree descent and rebate.
- [36], *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, Dec.19 2026, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L9633), main.tex blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Source concordance: BSD Theorem 3.82 refers to [36, Thm 3.5]; the matching statement is explicitly labelled ares:3.2 at lines 9633–9677 in the pinned source, whereas ares:3.5 at 10107 is a definition of entropy/readiness. Current public main has the same blob and statement at 9633. Use content/title rather than the differing numbering; no claim about the cause of discrepancy or a different PDF edition. The statement fixes an ordinary number field, embeddings inducing places, normalized weights, a single geometric functional H, and local functional families for every v,t with fixed positive linear average (E1=1). It has monotonicity, multiplicativity in log values, convexity, block/log-sum-exp and arithmetic inequality for nonzero tensors and finite place lists containing all nonintegral places. This matches the dependency's required *fixed average independent of candidate tensor*. The theorem's proof at 9699ff imports all-dimensional tensor laws and later construction, not verified by this concordance. In particular pointwise choices of local maximizers are not a substitute for fixed averages or for their uniform bounded-type transfer.
- Classical categorical comparator: [Stacks Project, Lemma 12.10.6, tag 02MS](https://stacks.math.columbia.edu/tag/02MS), exact Serre quotient and fraction localization. The classical result is not a theorem about internal legal family choices. Keep distinct from Dec.19 claims and use the exact argument below rather than treating ordinary categorical existence as legal existence.

## 1. Scale and quantifier check

Write e_j=exp((log d)^j), d infinite. The source chooses F, G=e_.2, T=ceil(e_.55), H=e_.6, R=e_.8, S=e_.9; the F used in Theorem 3.82 is in the range of Theorem 3.65 (elliptic application log F~(log d)^.09). For fixed j<k positive, log(e_k/e_j^m)=(log d)^k−m(log d)^j→∞ for every standard m, so gaps are genuine, unaffected by ceiling T. Here S is the comparison slack inverse / log cost cap, not the feasibility length S of (3.9); distinguish S_feas=floor(exp(d^.0007)), N_tasks=floor(exp(d^.00057)). For the latter theorem log N_tasks ≤ (log S_feas)^.9 by .00057<.00063 eventually, and e_.9 is subpower at log S_feas because (log d)^.9=o(log d). The code stages allow index logarithms Mid=d^(.0003+o(1)) and later Small=d^(.00002+o(1)), both smaller than log N_tasks. Finite sums and boundedly nested moderate index products do not exhaust the locality bound. Arithmetic hypotheses log n, log D, root discriminant, basis costs P-moderate, and uniform retained bounds come from Proposition 3.43 / Theorem 3.65, not from these numerical inequalities alone.

The four code properties on pp.107–108 have separate quantifiers:
1. internally finite nonempty token sets on each object occurrence and level, legal jointly, pullback/binary patching;
2. internal choices yield legal Full cuts and every legal Base cut family has tokens at prescribed levels;
3. Base relation image of cuts from independent chosen presentations is coded at level j+1 for input levels ≤j;
4. jointly internal **prescription of queries**, not an internal table of all their answers.

The fourth distinction is critical: candidate domains may be enormous. Only individual evaluation lists (and tested finite families within size limits) are guaranteed simultaneous representatives by locality. Selection over the entire candidate fiber uses Theorem 3.26 in the expanded language; one cannot invoke transfer of a minimum of an externally-valued function. This is consistent with the explicit source [34] 23853–23855. No proof of the underlying feasibility or countable saturation is inferred here.

## 2. PP flattening and exact quotient-token lift (new explicit lemma)

In an abelian category with the stated legal sums, for each membership condition in a variable tuple use a distinct copy of that tuple (including repeated occurrences). From the additive equations and all fixed Base predicates, take the Base relation A⊂(⊕ E_i)⊕Y given by projecting compatible variable assignments. The joint candidate cuts U_i enter solely via intersection with (⊕ U_i)⊕Y. Exactness implies the PP output is
pr_Y[A∩((⊕ U_i)⊕Y)].
One proof: form the solution object of the fixed tests by a kernel, map it to the sum of test copies and Y, take its image A, and take the pullback of the candidate subobject along that map. Regular epis are stable under pullback, so the map from restricted solutions onto the restricted A is epi. The output images coincide. This proof uses no ordinary element witness in a general abelian category. If repetitions were identified as independent variables rather than by equalities in A, the result could be too large. If there are no candidate tests use the fixed Base output predicate (or a dummy zero); property 2 supplies a code.

More explicitly for subquotients: let U_i⊂E_i, D_i⊂U_i be Base intervals, W_i⊂E_i arbitrary Full wire cuts, and set X_i=((W_i∩U_i)+D_i)/D_i. Output interval V/E⊂E_out/E (V⊂E_out, E⊂V). For relation A on the input quotient tuple and output quotient, let Atilde be its full preimage inside (⊕ U_i)⊕V, containing (⊕ D_i)⊕E. Define
L=pr_out[Atilde ∩ ((⊕ W_i)⊕E_out)].
Claim: L is precisely the full preimage in V of A(⊕ X_i) ⊂ V/E. Proof: let P be the displayed intersection. Replacing W_i by W_i∩U_i leaves P unchanged. Quotienting the inputs maps W_i∩U_i onto X_i by the second isomorphism theorem. The restriction of Atilde to the preimage of ⊕X_i contains the original P plus the input denominators; indeed it is P+(⊕D_i)⊕0, as follows by lifting the sums epi-locally and subtracting the denominator component. Output projection kills that added subobject, hence the same L is obtained. Moreover P contains 0⊕E because every W_i contains zero, so L contains E. By exactness and the quotient correspondence L/E is the desired image. This proves both inclusions and the full-preimage assertion, even with noninjective relation projections. In a module category this is ordinary simultaneous subtraction of witness denominators. No assumption that W_i⊂U_i or W_i contains D_i is needed. Dropping the full output denominator from Atilde would invalidate the claim.

We also obtain a concrete single-transport implementation. Form independent inputs z=(x_1,...,x_m) in the product of W_i and a witness (u_1,...,u_m,y) in Atilde; append zeros in a register with types of the inputs. Transport by the unipotent block shear which writes u_i−x_i into the added coordinates, leaving original coordinates unchanged. Its inverse subtracts the same difference. Split kernel onto the complementary coordinates and project y. The equality tests are imposed simultaneously. This uses product, invertible transport, one kernel split and one image split; plus fixed preparation of Base relation/zero primitives. Depth overhead ≤5 in [34] 23681–23689, and syntactically four outer operations if the relation and zeros are already leaves. The proof needs moderate active concatenations over compatible wire types; no black-box arbitrary division or matrix inversion is used. All operations on the syntax trees (including choice of order/renamings) can be fixed internally. This supplies property 3 at one additional **token level**, not one additional operation or one additional tree depth.

## 3. Budget and internal finite sets

At level j≤cT the depth, log tree size and positive log volume bound is B_j=(j+1)d^.0004. Since log T=O((log d)^.55), T=d^o(1) and c standard, B_j=d^(.0004+o(1)) uniformly, strictly between Base Mid and Full d^(.0005+o(1)). The positive log volume at an active primitive is bounded by log^+ V + O(log High) (V comparable in logarithmic Mid), hence within this range. For a bounded internal menu/types, minimum positive volume exists internally; hence a log volume bound bounds the number of wires of a shape, and bounded depth/tree size plus finite label rings and choices of matrices gives a genuinely internally finite token domain. The zero token provides nonemptiness on each active shape. This does not assert a manageable enumerated cardinality or a locality bound on the whole domain.

If m inputs and one relation token have sizes ≤exp(B_j), then new size ≤(m+1)exp(B_j)+C0 for a fixed absolute syntax-node overhead C0, so log size ≤B_j+log(m+1+C0). For m High-moderate, this increment is O(log High)=O((log d)^50)=o(d^.0004); depth increment ≤5 also negligible compared to one level budget. The new active volumes are bounded by the sum of uniformly High-moderate ratios times V; log^+ bound Mid. This verifies level j+1 strictly contains the required output tree. This computation uses the source's convention of **tree size** rather than a separate bit-charge for entries of the transport matrix. With a different grammar charging the matrix entries, the bound must be rechecked. Full-bound query-only calculations at the last token level may add boundedly many such steps without needing level cT+1 in the allowed system.

A fixed Base subobject is represented by its full preimage in the ambient register, using a Base tree permitted even at level zero. All lifted token sets for each presentation are internally prescribed by the grammar. Pullbacks and binary patches preserve joint arrays. Independent allowed input and output presentations require the canonical Base comparisons as additional fixed relation tokens; either fold these comparisons into A or reserve extra levels in the source's transport argument. Source requires that a shortened allowed code system extend to a complete system on the longer range. One should not infer extensions for arbitrary systems merely from the existence of short tokens. For r boundedly many recodings, starting with (c+1)T levels suffices because r≪T; therefore taking restrictions at cT is legitimate under that convention. Unboundedly many distinct interval operations would need an additional uniform budget proof.

## 4. Query formulas, normalization and error bounds

For a code W on a Base interval U/D, the length is len((W∩U)+D)−len(D). This can be computed by a PP tree in Full at the last level. Degree on an initial register tuple is minus height after recoding to the concatenated register. On interval labels use the exact preimage of the cut and subtract the fixed degree of its denominator; the interval construction requires finite denominator degree at the working stage. Perform the combination of raw queries at a common larger scale before reading extended residues; subtracting two residue values −∞ is not a valid rule.

For a local membership in a reduced cut, the graph of inclusion of the code variable into its full primitive on that bar is a fixed syntactic identity label, with the witness domain depending on the token. Stack these witnesses and those for a projected observation of a fixed test B. Let A(x,y)=0 be the resultant additive observation, x ambient variables fixed independently of the candidate, y witness variables. With Q(A) the colength of the observation kernel, by exactness on the projection of ker A onto x,
len(pr_x ker A)=len(x)+Q(A(0,y))−Q(A(x,y)).
The fiber kernel of the projection is ker A(0,y) inside the y-object. This proves the positive sign of the second term, including noninjective or zero observations. It works with different bars provided they are legal and sums exact. Compare [34] 23787ff; no assumption that reduction itself commutes with the global existential formula. Instead construct the global token first and use its actual local inclusion.

The [34] normalization divides raw entropy and height by V and the observation answer by nV after multiplying positions by n. Its finite Q1 discrepancy between Q_c(n)/(nV) and Q_c(1)/V is bounded by 1/(MV), where M is the finite design cap and V^{-1}=M^{o(1)}. This tends to zero at High under the stated hierarchy. The observation formula is affine in a fixed finite list of normalized answers and constants. With each represented answer error ≤ε, error in the formula with len(x) exact is ≤2ε; if ambient length has error δ add δ. More generally an affine query with coefficients a_i and simultaneous error η has error ≤η Σ|a_i| plus constant error. For signed weighted finite scores and legal finite lists the same inequality holds with total variation W, avoiding any need for a reciprocal lower bound on signed weights. Must have finite represented scores and joint representatives before summation; arbitrary extended signed sums are undefined.

For positive sums of extended degrees at scale A, suppose count≤A^b, each positive part≤A^c, weights≤A^d and reciprocal weights≤A^d. The total positive part is at most A^(b+c+d). A negative term whose magnitude exceeds every power of A, multiplied by weight≥A^{-d}, still dominates that bound, so sum reads −∞. Reciprocal-weight assumption is essential: let magnitude Z exceed every power of A, weight 1/Z, degree −Z; weighted score −1 is finite. This is a counterexample to dropping that assumption, not to source rule. When no terms read −∞, uniform moderation is obtained from a common internal representative and internal maximum on each permitted family, not from a claim about all candidate answers. For finite coefficients and bounded scores positive and negative signs are allowed only for length or fixed local payment and for finite-valued scores per the reward convention; no inversion of an extended degree.

In the initial code stage height absolute value ≤e_16 len(cut) by Lipschitz comparison with zero; all normalized lengths and local payments are High-moderate on allowed families. Thus raw normalized query answers on these families are bounded by a standard power of High, with logarithm O((log d)^50)≪R=e_.8. For an allowed aggregate of finite signed weights/positive weights and moderate count, log upper bound increases by at most log count + log(max weights) (or log total variation); these logarithms are still R-moderate. The assertion on the *entire* prescribed candidate domain requires that the old active ambient tuple and comparison bounds hold uniformly across that domain; the source supplies these on legal retained tuples. The internal prescriptions of continuous affine queries do not require an internal answer table larger than locality.

## 5. Transfers through strictification, intervals, lattice modification and products

Classical Serre quotient check: for additive nonnegative length at a scale, objects of null length form a Serre subcategory (by short exact additivity). A quotient inclusion represented as f s^{-1} where s has null kernel/cokernel lifts to im(f) as subobject of the original target. Exactness gives F(im f)=im(F f)=im(F f (F s)^{-1}), so the original image gives the desired cut. This proves individual lifting. In the manuscript [34] 13190–13206 the family-category quotient and joint representatives supply legal lifts. Pointwise lifting in the classical theorem alone would not give property 2 or 3 for internally finite nonstandard families. Lifting fixed Base relations is required before using initial code functions; Full subobjects need not lift into Base.

At Strict=e_17, height Lipschitz constant e_16 is moderate and distance of two lifts of same cut negligible at e_17. Thus their difference in degree is negligible: |h(X)−h(Y)|≤e_16 Δ(X,Y). It remains negligible at Middle=e_13, smaller scale. For reduction error on bars of duration L, sum over total weight W≤d (the weights above every rational prime sum to one), the estimate is WL Δ(X,Y); L Middle-moderate, so also negligible at Strict then Middle. Need shorten the bars at High to desired duration before descent, as [34] 35680ff; coarsening long bars first is not permitted automatically.

Rebate coefficient: old separation h(I)+h(K)≤h(X), each nonnegative in initial register labels. Source inequality
Σ n_v deficit_v ≤ h(X)−(1−1/e_15)(h(I)+h(K)).
For finite degree at Middle, h(X) is Middle-moderate, so discount error ≤h(X)/e_15 is Middle-negligible. For degree −∞ the final extended separation is automatic. This justifies the missing full rebate at Middle conditional on initial tested inequality, rather than assuming exact rebate at High. Subsequent fixed bundle closure with finite interval endpoints and bounded modification windows is the same in Base and Full according to [34] 35455–35498, 35715–35728.

Intervals: reverse graph of the quotient U→U/D and inclusion into old register form a single Base relation for exact preimage and allow level +1 by §2. For local payment take the full preimage of the fixed local test in the appropriate reduced numerator, which contains reduced denominator. Subtract its fixed length. This uses the specified interval reduction formula; a general arbitrary reduction need not preserve quotients.

Lattice changes give signed local payment integrals. For an arbitrary additive relation A⊂X⊕Y, a fixed test B⊂Y, let A_B=A∩(X⊕B), D_B=pr_X A_B, K={x:(x,0)∈A}, V={y:(0,y)∈A}. Since 0∈B, K unchanged and vertical part is V∩B. For U⊂X, length of A_B∩(U⊕B) by input projection is len(U∩D_B)+len(V∩B); by output projection it is len(A(U)∩B)+len(U∩K). Therefore
len(A(U)∩B)=len(U∩D_B)−len(U∩K)+len(V∩B).
This explicitly reconstructs the source formula p.111 beyond plain image length, requiring only two fixed tests on the variable cut and one constant, valid with nontrivial kernel and vertical part. Payment error bound ≤2ε plus constant error for two simultaneous queried lengths; integrated error ≤W(2ε+δ). It avoids optimizing over variable local tests. Source joint legal lifting of common windows remains required.

Weighted product: form internal list of component tokens; projections and sums exact componentwise, and Base image coding is componentwise then internal assembly. With positive moderate weights and uniformly moderate reciprocals, the extended sum comparison of §4 applies. The underlying family positivity excludes a component with nonzero length disappearing at the same scale just by a nonmoderate tiny weight; strictification still handled separately. Preserve joint query prescription on product rather than choosing different component answer functions. Theorem 3.65 supplies same-predicate component families and uniform bounds; no fresh independently chosen mixture allowed. These transfers, plus fixed interval closure and final coarsening, give the four properties at H and thereby Theorem 3.75 token hypotheses. This completes the conditional verification of Theorem 3.82 pp.107–112. It does not independently realize the initial categories or fixed tensor functionals.

## 6. Exact finite controls

Ordinary F2 subspaces, not keys or security targets. Test full-preimage lemma on all input/output intervals in F2² and compatible relations in F2⁴, finite linear observations with 2-dimensional input/witness/output, fixed test formula and weighted perturbation. The first test includes nontrivial denominators and arbitrary W not contained in the numerator. These are algebraic controls, not model construction.

```python
from itertools import product
from fractions import Fraction as Q
def spaces(n):
    return [frozenset(i for i in range(1<<n) if mask>>i&1)
            for mask in range(1,1<<(1<<n),2)
            if all(not(mask>>i&1 and mask>>j&1) or mask>>(i^j)&1
                   for i in range(1<<n) for j in range(1<<n))]
def pack(A,B): return frozenset(a|(b<<2) for a in A for b in B)
def plus(A,B): return frozenset(a^b for a in A for b in B)
def dim(A): return len(A).bit_length()-1
def coset(x,D): return min(x^d for d in D)
S=spaces(2); R=spaces(4)
intervals=[(U,D) for U,D in product(S,repeat=2) if D<=U]
counts=[0,0,0,0]
# Full preimage of relation on two subquotients: input & output denominators.
for (U,D),(V,E) in product(intervals,repeat=2):
    lo,hi=pack(D,E),pack(U,V)
    for A in R:
        if not lo<=A<=hi: continue
        qA={(coset(a&3,D),coset(a>>2,E)) for a in A}
        for W in S:
            X=plus(W&U,D)
            qX={coset(x,D) for x in X}
            qY={y for x,y in qA if x in qX}
            want={y for y in V if coset(y,E) in qY}
            got={a>>2 for a in A if a&3 in W}
            assert got==want and E<=got
            # explicit product/witness equalities + output projection
            shear_outputs={(a>>2) for a,w in product(A,W) if (a&3)^w==0}
            assert shear_outputs==got
            counts[0]+=1
# Rank formula for a projected observation A(x,y)=0, x and y each 2d; output 2d.
for cols in product(range(4),repeat=4):
    def f(a):
        res=0
        for i,c in enumerate(cols):
            if a>>i&1: res^=c
        return res
    for X,Y in product(S,repeat=2):
        D=pack(X,Y)
        K={z for z in D if f(z)==0}
        proj={z&3 for z in K}
        assert dim(proj)==dim(X)+dim({f(y<<2) for y in Y})-dim({f(z) for z in D})
        counts[1]+=1
# Pullback payment through fixed relation and fixed test.
for A in R:
    K={z&3 for z in A if z>>2==0}
    V={z>>2 for z in A if z&3==0}
    for U,B in product(S,repeat=2):
        DB={z&3 for z in A if z>>2 in B}
        image={z>>2 for z in A if z&3 in U}
        assert dim(image&B)==dim(U&DB)-dim(U&K)+dim(V&B)
        counts[2]+=1
# weighted additive error bound; exact signed finite scores.
for w in product(range(-2,3),repeat=3):
    for err in product(range(-2,3),repeat=3):
        ee=[Q(e,20) for e in err]
        assert abs(sum(a*b for a,b in zip(w,ee))) <= sum(abs(a) for a in w)*max(map(abs,ee))
        counts[3]+=1
print(counts,sum(counts))
```

Observed exit 0: [3170, 6400, 1675, 15625] 26870. Zero numerical rounding error; no Lean run.

## Disposition / next

Proved exact quotient-token image lemma, explicit single-transport recoding and growth bound, fixed-test pullback payment, weighted error and extended-positive-sum conditions; reconstructed the four code properties and their preservation conditionally. Rechecked [36] citation concordance and actual fixed-average assumptions. The actual legal seed and simultaneous realization are still imported by Theorem 3.82, including [34] 10.14 and the feasibility of Theorem 3.26. No decisive global gap and no BSD verification. Next §3.8 pp.112–115 Theorem 3.85, (3.13) register comparison and (3.14) local deficit, Example 3.86 onward joint value congruences and node estimates; check all bar-duration factors explicitly (Example 3.86 display may presuppose unit bars). All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No public release, spending or other repo changes.
