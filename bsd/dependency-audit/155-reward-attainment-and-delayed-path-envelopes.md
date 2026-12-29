# Audit 155 — reward attainment and delayed-path degree envelopes

Date: 2026-12-28 (Central). Continues audit 154. Pre-Dec.19 historical baseline unchanged.

## Sources

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §3.7.3.1–3 pp.90–100, Definitions 3.66–3.79, partial proof of Theorem 3.75; Theorem 3.26 pp.46–49 and (3.9). Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Next separation and poles pp.101–102.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, public openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L11686). Freshly checked 11686–11739 strictification and legal lifting; 13260–13295 bundles and poles; 13483–13545 coarsening and degree clipping. These are newer dependencies, not historical premises.
- Classical comparators: Stacks Project, Lemma 12.10.6, [02MS](https://stacks.math.columbia.edu/tag/02MS), Gabriel–Serre quotient is abelian and quotient functor exact with kernel the Serre subcategory. McShane–Whitney Lipschitz extension formula (1934), modern exposition in [Lipschitz functions and embeddings, Remark 4.1.4, p.104](https://homepages.uc.edu/~shanmun/book.pdf#page=114). The classical formula is a supremum of cones; here the input pays need not be Lipschitz, and actual legal attainment is not a consequence of the extension theorem.

## 1. Affine selection yields a maximum in the residue

Scales local to §3.7.3: F≪G≪T≪H≪R≪S, each next exceeds every standard power of previous. Let A≤H be a reward scale; use T integral. Do not confuse later comparison S with feasibility length S0 in Theorem 3.26. In application (3.9), S0=floor exp(d^.0007), N=floor exp(d^.00057), comparison S=e_.9, ε=1/S, cost cap M=exp S. Then log N≤(log S0)^.9 since exponent .00057<.00063; indeed log S=(log d)^.9=o(log log S0), so log M=S and ε^−1=S are subpower at log S0. Allowed logarithmic size Small (d^.00002+o(1)) and fixed products remain below log N. This verifies the numeric hypotheses, not feasibility or the simultaneous selection theorem itself.

Assume the same answer predicate satisfies Theorem 3.26: for every allowed internal list of queries a common point evaluates them; for any internal family of at most allowed N tasks, with internally finite nonempty candidate sets and costs in [1,exp S], one internal array selects each cost within factor 1+1/S of any competitor. Candidate domains may exceed locality; do not take an internal numerical maximum of all external answers.

For one basic reward q(ω) let all answers lie between −exp B and exp B, B R-moderate, and their extended A-residues be bounded above by a moderate C. Choose M0 A-moderate with M0≥q uniformly before residue (internal representative of C plus 1 suffices since positive discrepancies are negligible; negative nonmoderate answers pose no problem). Set cost c(ω)=1+M0−q(ω), an affine query. Locality for the query and each affine combination identifies its answer. By gap R≪S, 1≤c≤1+M0+exp B≤exp S. Take selected ω*, competitor ω. Multiplicative bound gives the exact internal inequality
q(ω*)≥ q(ω)−(1+M0−q(ω))/S.
If q(ω) is A-moderate, the error is A-negligible since S exceeds every power of A. In particular q(ω*) cannot read as −∞ if there is a finite competitor (and cannot read as +∞ by the upper bound); its residue is ≥ that competitor. If all payoffs −∞, every option maximizes. Hence selection produces a genuine maximum *in the residue field*, not necessarily an exact maximum of internal representatives. More generally, for multiplicative slack η, loss ≤η(1+M0−q), so suffices that η times each finite competitor's cost be negligible; a fixed standard slack does not prove exact attainment. Counterexample with costs 1 and 1+η, both qualify at slack η and corresponding residues differ if η standard positive.

Joint choice over an allowed base follows from one simultaneous selection request, using candidate sets with internally specified fibers. Larger candidate domain count is harmless by theorem scope, but a large **task count** is not. Chosen values form a legal scalar array over allowed base by common-point locality. For externally given reward defined as maximum of basic queries over auxiliary witnesses, optimize over (option,witness) together; every fiber nonempty and internally finite. This proves both further maxima and the choice of maximizers, assuming source's predicate. It is not a construction or consistency proof of that predicate.

## 2. Closure rules and exact weak constraints

Basic maximum construction uses uniform bound exp(B) and uniform scale-moderate upper bound. Internal pullback and binary patching give internal maps on domains/queries (enlarge B and C by maxima). An internal representative with pointwise extended A-value and moderate upper bound is represented by a constant query after truncating below −R; since R dominates A, all changed values read as −∞. Internal maximum on an allowed array of finite residues yields uniform moderateness by selecting its index in the internal formula. For general external answer arrays, use locality on allowed lists to obtain the internal representatives before taking such maxima.

Moderate sums of rewards: maximize the sum over independent auxiliary witness choices for each summand. A single sum is an affine query evaluated at the common point on the original allowed list and its sum query. Joint reward on (option,index,witness) is essential: unrelated external queries cannot automatically be combined into one internal family of equations. For a fixed option all component maxima can be selected simultaneously. If each maximum finite, jointly represented finite values are uniformly moderate (max absolute rep), and competing positive excesses are uniformly negligible (choose internal max of positive part using same common-point reps). Summation over moderate count preserves negligibility. If one summand's maximum is −∞, every witness there reads −∞ and the other summands' uniform upper bound prevents cancellation to a finite aggregate. Positive multiplication by an internal represented residue α>0 commutes with max even for −∞. Uniform upper and reciprocal bounds of α follow by internal max/min on its whole finite domain, provided positivity and finiteness hold at **every internal index**. This does not follow from positivity only at each standard index of an externally listed family.

For averaging finite-valued rewards over internally weighted allowed sample sets, choose witnesses for all samples jointly. Their answers are uniformly moderate for the fixed option; write p_j≥0, Σp_j=1. Competitor excess positive parts are uniformly negligible; weighted sum cannot exceed chosen average by more than their maximum, even if the sample count itself is not moderate. The basic average query has absolute bound exp B, and is internal since probability distribution and query data are internal. Negative unbounded nonmaximal witness values do not create larger averages. Zero-probability terms may be assigned zero constant query; do not multiply a formal −∞ by zero. This explains why Rule 3 permits averaging finite-valued rewards over a longer allowed list but restricts unweighted sum count.

For smaller scale A'≪A, if each reward can be read there (no positive nonmoderate values), a global maximizing witness supplies a uniform upper bound at A'. Every basic witness is ≤ its reward in A; at A' it can only be finite or −∞. Reading is order-preserving and maxima remain maxima because selected witness attains value and binds all competitors. This proves Rule 4 with its stated domain hypothesis; allowing a +∞ value would violate the upper-bound requirement.

Rule 5: for finite target r at scale A and reward F(x)=max_w q(x,w), impose, for every standard integer k≥1, first-order condition ∃w in its internal fiber with q(x,w)≥r_rep−A^(−k). The answer-graph predicate makes this first-order, not an assertion that its values form an internal array globally. If F(x)≥r in the residue, a maximizing witness satisfies all these (difference negligible when equal). Conversely, if F(x)<r or equals −∞, some standard k has every witness below this threshold: choose k with A^(−k) smaller than half a positive moderate representative gap. Using the internal inequality together with residue comparison and actual attaining maximum suffices. For countably many weak bounds there are countably many such formulas. Finite satisfiability follows from the finite weak-bound hypothesis, and countable saturation in the *expanded* language yields a single option. Saturation of the reduct alone does not suffice. Strict bounds cannot in general be encoded by these weak approximations: ordinary x≥1−1/k for all k forces x≥1, incompatible with x<1. This is a scope warning, not a failure of Rule 5. No assumption of arbitrary uncountable saturation.

## 3. Tokenization and local-payment length formula

For A⊂E⊕Y a relation in an abelian category, let D=pr_E A, K={e:(e,0)∈A}, V={y:(0,y)∈A}, and W=pr_Y(A∩(U⊕Y)) for input U⊂E. Consider T=A∩(U⊕Y). Projection to E has image U∩D and kernel 0⊕V; projection to Y has image W and kernel (U∩K)⊕0. Equality of image U∩D follows by pullback of an epimorphism, not element-based surjectivity in general category. Thus exact sequences give
ℓ(W)=ℓ(U∩D)−ℓ(U∩K)+ℓ(V).
All objects and units fixed/comparable; when E is direct sum of the input reductions, the two variable terms are local payments with fixed hot cuts D,K, hence either sign allowed. Repetitions in input positions are legal by the relation rule rather than invoking arbitrary choice of new hot predicates.

To form −tℓ(U) using only positive coefficients on signed-length rewards, expand (1+max(−t,0))ℓ(U)+(1+max(t,0))(−ℓ(U)); works for any finite internally represented t including 0. Degree sign remains positive only. The clipping payoff uses joint token map for joins/intersections with a fixed X and signed length. Bundle interval Y/Z must have finite endpoint degrees at retained scale: [34] 13260–13275 explicitly requires finite degrees, thereby excluding undefined subtraction −∞−(−∞). For a subobject of quotient interval use full preimage and subtract finite fixed degree of Z; local-payment analogue uses lift of fixed hot test and subtract length of reduced Z. Under modifications, signed local payments can be averaged with added zero term weight one; normalize by positive total including this dummy term then multiply back. If support variable, patch payoff by zero outside support rather than use undefined negative degrees. Modified reduction output via preimage of test minus kernel length is the same exact-sequence calculation in hot category. These are conditional closure checks; actual admissible tokenizations, uniform joint PP maps, fixed tests and weak curve bundle operations remain hypotheses. 

Coarsening/strictification: for additive nonnegative length the null objects form a Serre subcategory by exactness, and the classical Gabriel–Serre quotient is exact. Lifting a subobject of the quotient represented by fraction f s^−1 is achieved by im f in the original target; denominator s becomes iso, exact quotient preserves image. For legal families apply same argument in the family category and rely on exact functor and family axioms; singleton lifting does not establish joint lifting automatically. [34] 11719–11739 explicitly addresses this by family quotient and adjunctions of sums/repetition, not ordinary global fullness. Length faithfulness after quotient follows from kernel definition. We only need lifting fixed hot tests, not arbitrary optimized hot predicates.

## 4. Delay as a quantitative closure operation

Let X_i increasing, i=1,...,T, X_0=0, all within root E, with length ℓ. Mean distance ∆ from one-step-delayed path X' is (1/T)Σℓ(X_i/X_(i−1))=ℓ(X_T)/T, from exact telescoping on legal representatives. Generalize to k-step delay padding initial k zeros (1≤k≤T):
mean ∆(X,X^(−k))=(1/T)Σ_(i=T−k+1)^T ℓ(X_i)≤kℓ(E)/T.
If ℓ(E) G-moderate and k G-moderate, this is G-negligible by T≫G. Thus in the exact strict quotient by zero length, same ambient subobject. This does **not** imply equality of mean degrees: with T steps, formal score sequence 0 until last step −T has mean −1 and one-step delay mean 0, though length difference can be 1/T. Uniform upper bound alone allows it. This example is an elementary length/degree table, not an asserted realized weak curve counterexample.

If finite mean old degrees at G and all terms finite at H, and d(X_i)≤M uniformly (M≥0 G-moderate), the k-step delay changes mean by −(1/T)Σ_(i=T−k+1)^T d(X_i)≥−kM/T, with d(0)=0. So unlike exact equality, one-sided preservation holds at G. If undelayed mean −∞ at G, lower-bound direction automatic. This is sufficient to compare degree envelopes. For finite average and extended terms at H, no −∞ term can occur in the defining sum; this uses moderate T at H and uniform upper bound to prevent cancellation.

Token path X_i=join_(j≤i) U_j, token U_j at level j−1. For any G-moderate PP recipe, exact result W_i increasing because inputs nested and membership constraints positive (witnesses remain valid). To represent W_(j−1) as generator at level j−1 for j>1, flatten preceding joins and recipe into one PP system on input generators at levels ≤j−2; number of occurrences/variables O(T times recipe complexity), H-moderate by T≪H and G≪T. Use hypothesis of Definition 3.74(3) for this whole recipe, obtaining token at next level. First generator zero, nested results W_(j−1) then cumulative join equals W_(i−1). This delayed representative agrees with original W ambiently by length telescope. This is not induction through an external nonstandard list; the recoding map exists internally on tokens by the assumed uniform maps, and monotonicity and telescoping verified on legal finite paths. No need to form T-fold sum at G, where T is nonmoderate; witnesses formed at H, then only G-moderate sums descend.

By applying identity recipe in two allowed presentations, resulting ambient token-relation sets are identical. Base predicates have level-zero token, so place it first with all later generators zero to obtain constant path. PP closure then supplies graphs of sum, composition, kernel, image and quotient arrows in presented interval objects D⊂N⊂E. Equality tests use ambient faithful exact inclusion; a subobject in presented category projects its inclusion graph, so admitted full preimage; conversely any admitted full preimage gives subobject by quotient. This is categorical reconstruction assuming all actual legal root sums/presentations. For tokenized quotient N/D, arbitrary root token U maps to image of U∩N; its full preimage is (U∩N)+D by modularity. Using fixed graph/relation and projecting lifted witnesses gives internal gate on input tokens via recoding. Signed length scores follow by representing cumulative joins at level T and averaging, all operations legal at H and read at G. Fixed hot score similarly via lifted test; reduction well-defined on ambient cuts since on bar duration u the supplied Lipschitz bound is u∆, hence equal cuts in quotient have equal reductions for G-moderate u. Actual tower compatibility and joint legality are imported, not proved by this local algebra.

## 5. Metric envelope, endpoint bounds and presentation independence

Let a(Y)=mean old extended degree at H read at G for a path token Y. Uniform upper bound M≥0 at G and zero token a(0)=0. Define b_G(X)=max_Y(a(Y)−G∆(X,Y)), where ∆ is length of join minus meet on strict ambient rooted interval. Triangle inequality follows from modular lattice length (audit 150). Joint score reward: at each time cumulative join represented by level-T token, degree positive sign; sum across T H-moderate times, multiply by 1/T and read at G. Penalty is signed length formed via internal PP maps. Rule 2 gives legal witness for maximum. Zero path contributes −Gℓ(X) and M upper bounds maximum, so b_G finite at G. This argument does not yet establish finite value at F for arbitrary subobject; −∞ permitted there.

For any X,Z the triangle inequality shows |b_G(X)−b_G(Z)|≤G∆(X,Z), by comparing same witnesses. In general metric setting if the paths cover all X and witness raw values need not be Lipschitz, this is the least G-Lipschitz majorant of all raw values (if multiple witnesses for X, it dominates each). Proof: any G-Lipschitz h dominating a(Y) for every Y satisfies h(X)≥h(Y)−G∆(X,Y)≥a(Y)−G∆(X,Y), hence ≥ b_G(X). b_G itself dominates each using its own witness. For G'≥G, b_G'≤b_G with the same pool of witnesses; no exchange with limit/attainment asserted. The normalized degree b_G(X)−b_G(0) has degree zero at zero and retains Lipschitz bound; b_G(0)≥0 yields same upper bound M. A constant Base X supplies lower bound old deg X−b_G(0). For root whole and zero, old finite constant scores show premiums b_G(E)−d_old(E), b_G(0) nonnegative. If each quotient has lower slope at least −G, then at each time d(Y_i)≤d(E)+Gℓ(E/Y_i) by induced quotient degree definition; penalty cancels gain, hence b_G(E)=d(E). If all subdegrees ≤Gℓ(U), then b_G(0)=0. These are distinct hypotheses, not automatic for arbitrary cuts.

For any ε≥0 and ε-approximate witness Y (or exact if ε=0), a(Y)−G∆(X,Y)≥b_G(X)−ε. Then
G∆(X,Y)≤M−b_G(X)+ε.
In particular if b_G(X) bounded below at F, M F-moderate and ε F-moderate, distance is F-negligible by G≫F. Sharp on two-point metric with distance h and raw values a(0)=0,a(1)=Gh, so b_G(0)=0 and second witness attains equality (allow h small enough to meet M). At zero, b_G(0)≥0, so all exact maximizers are F-near zero under M F-moderate. For arbitrary X with deg_new X finite at F, b_G(X)=deg_new X+b_G(0) also F-moderate if b_G(0) F-moderate. This is a useful prerequisite for the rebate comparison on next pages.

Presentation independence: recode a maximizing witness from presentation 1 to 2 by delayed identity recipe. At G its penalty relative to X is unchanged (same ambient subobject), and raw mean degree is at least former mean by one-sided delay bound (M/T negligible). Thus b_2≥b_1; reverse recoding yields equality. Same argument applies to identity of legal sum coordinates provided all compared data and witnesses legal. Cannot infer this equality just from equality of representative lengths/degrees before optimizing. The preceding proof establishes envelope properties under the source reward and PP hypotheses. Separation with hot rebate, pole inequalities and descent to F are next, not inferred solely from Lipschitz property.

## 6. Exact finite controls

Standard Python only. Exhaustive additive subspaces A of F2^2⊕F2^2 and U of first summand test relation output rank formula; finite subset metric tests majorization, Lipschitz and witness-distance bound for varied raw scores; nested paths compare delayed length and one-sided mean degree; rational cost slack tests. No actual nonstandard category, internal predicate or cryptographic target.

```python
from fractions import Fraction as F
from itertools import product
counts=[0,0,0,0]
# relation on F2^2 x F2^2, exhaustive additive subspaces
def spaces(n):
    return [frozenset(i for i in range(1<<n) if mask>>i&1)
            for mask in range(1,1<<(1<<n),2)
            if all(not(mask>>i&1 and mask>>j&1) or mask>>(i^j)&1
                   for i in range(1<<n) for j in range(1<<n))]
def dim(s):return len(s).bit_length()-1
for A in spaces(4):
    D={a&3 for a in A};K={a&3 for a in A if a>>2==0};V={a>>2 for a in A if a&3==0}
    for U in spaces(2):
        W={a>>2 for a in A if a&3 in U}
        assert dim(W)==dim(U&D)-dim(U&K)+dim(V)
        counts[0]+=1
# finite metric envelope on subsets of 2 elements, using symmetric difference
def dist(a,b):return (a^b).bit_count()
for raw in product(range(-2,3),repeat=3):
    f=(0,)+raw
    for G in (1,2,3):
        b=[max(f[y]-G*dist(x,y) for y in range(4)) for x in range(4)]
        for x in range(4):
            assert b[x]>=f[x]
            for z in range(4):
                assert abs(b[x]-b[z])<=G*dist(x,z)
            for y in range(4):
                if b[x]==f[y]-G*dist(x,y):
                    assert G*dist(x,y)<=max(f)-b[x]
        counts[1]+=1
# increasing paths in subsets of 2 elements, shifted by one step
for path in product(range(4),repeat=5):
    if any(a&b!=a for a,b in zip(path,path[1:])):continue
    shifted=(0,)+path[:-1];T=len(path)
    assert sum(dist(x,y) for x,y in zip(path,shifted))==path[-1].bit_count()
    for f1,f2,f3 in product((-8,-1,0,2),repeat=3):
        f=(0,f1,f2,f3)
        before=F(sum(f[x] for x in path),T)
        after=F(sum(f[x] for x in shifted),T)
        assert after>=before-F(max(0,f[path[-1]]),T)
        counts[2]+=1
# approximate selection of affine cost, shifted payoff
for S,M0,q,qp in product((2,4,8,16),range(0,5),range(-5,6),range(-5,6)):
    if max(q,qp)>M0:continue
    c=1+M0-q;cp=1+M0-qp
    if c<=(1+F(1,S))*cp:
        assert q>=qp-F(cp,S)
        counts[3]+=1
print(counts,sum(counts))
```

Observed (exit 0): [335, 375, 2304, 812] 3826. Counters: relation cases, envelopes, paths with scores, cost comparisons. Zero numerical rounding error; no Lean run.

## Disposition / next task

Verified conditional reward exact attainment and compositional rules, local-payment output formula, k-step delay bound and one-sided degree loss, PP recoding mechanism, metric envelope majorization/Lipschitz/premium and witness localization estimates. Underlying simultaneous-selection feasibility and actual tokenized legal categories/weak curves remain imported; finite tests are not proof of those premises. Next §3.7.3.3 pp.101–102: separation and rebate, degree additivity, pole nonincrease, coarsening to F, then §3.7.4 final restriction theorem. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global gap. No spending, public publication or other repositories changed.
