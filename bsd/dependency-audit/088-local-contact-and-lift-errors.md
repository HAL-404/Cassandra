# 088 — Optimal linear-profile local contact and quantitative lift error

Date 2026-12-26 (America/Chicago), continuing 087. Status: independent elementary profile optimization and conditional quantitative reconstruction of the candidate's number-field lift; BSD not independently verified. No historical baseline changes.

## Provenance

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log 2026-12-26 (4d03aaaa63591163dc9ab775ba7d928571483bfd), audit 087 (538ced9672d6c0ca8c0df5fbdef0ab5037f3e559). Uploaded BSD manuscript SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Extracted manuscript text again; it uses ultrafilter reasoning (e.g. standard-prefix feasibility via Łoś in early Part I) and good-reduction arguments. Those are not by themselves proof of the auxiliary lift or the identification of its hypotheses with manuscript objects.

Candidate pinned at [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/DigitPoint/ParabolicDegree.lean, 1bef72fd8412b3ef633d58d91629e6caba88a1a1, 53–85, 98–154, 169–211, 213–276 (complete local condition, finite stage and transfer).
- src/New/Lift/DigitPoint/DigitFiltration.lean, 0d5a6773cb237ba3df5373936551a6faa8835de9, 179–207, 239–263, 328–334, 394–462, 473–482, 549–561 (range, norm loss, representations, absorption).
- src/New/Lift/FiltrationCone/GenericReduction.lean, 0a9b8a7aa37621e7dd8df24d6f742f06db0d702d, 43–81, 113–121, 146–205 (iterated stages, distinct residues, good reduction convergence).
- src/New/Lift/Adelic/GoodReduction.lean, 22faf1343579b1c865fd65d295ec1d34ea9fa86e, 40–57, 72–120 (image comparison and finite-jump fibre discrepancy).
- src/New/ModP/Saturation/HNFamily.lean, 1865545bc12c119a3d7bbe7de9bce61073be94ce, 94–109 (absorption through HN).
- src/New/ModP/DigitProfile/Basic.lean, de49a0f528ae3d9fa03ac4c19473018b2abc62a1, 55–61 (antitone sequence of bounded measurable weights); Window.lean 6fcdf5edd205cefbe6d7beafc891ccba02bc612a, 100–114, 121–136, 265 (support); OsculatingCurve.lean, 378b1366e39632d3d6cd2a9eafffdce7f5b2276f, 150–187 (forcing decomposition), 625–667 (conditional finite-prime HN bound).

Historical dependency check: J. S. Milne, *Algebraic Number Theory*, v2.10 (31 Aug 1998), Theorem 8.31 and Corollary 8.32 ([dated author-hosted PDF](https://www.jmilne.org/math/CourseNotes/ANT210.pdf), p. 128). Chebotarev for finite Galois number-field extensions gives density |C|/|G| of unramified Frobenius conjugacy class C. Apply to identity class in the normal closure of F/Q: infinitely many rational primes split completely there, hence yield unramified prime ideals of F of residue degree one. This verifies cofinal prime availability without ERH or effective density; neither Chebotarev nor cofinality proves the candidate's HN good reduction. For ultrafilter limits, checked [McMaster lecture notes, Continuous Model Theory, lecture 1, ultraproducts and metric structures](https://math.mcmaster.ca/~bradd/Research/Lec1-ultraproducts.pdf), p. 4: bounded real-family ultralimit exists uniquely and is both infimum of eventual upper and supremum of eventual lower bounds. Live PDF version not date-pinned, so contextual reference only; the relevant finite-sum and order laws also follow directly from the definition. No new claim about the pre-cutoff baseline.

## 1. Exact optimum for a two-order forcing decomposition (independent)

At a fixed μ>0 consider A=(a_0,a_1) with a_0(j)≥a_1(j) for every digit j (interlacing implies this); C=(c_0,c_1) are nonnegative antitone finite-support digit rows. All are bounded measurable functions of μ on a common finite window bounded away from 0. Pairing is the sum of integrals with dμ/μ. In candidate notation, C=C'+D∘rev, D rising with order, C' has gap ≤μ. Write E=D∘rev, so e_0≥e_1≥0, c'_i=c_i−e_i≥0. Require e_i and c'_i antitone in digit j. Define g_j=(c_0(j)−c_1(j)−μ)_+.

For every feasible decomposition, e_0−e_1≥g by the gap constraint and nonnegative order difference. Algebraically,
    <A,C'>+<A,D> = <A,C> − ∑_j ∫ (a_0(j)−a_1(j))(e_0(j)−e_1(j)) dμ/μ.
Thus the right side with g in place of the last factor is an upper bound for the forcing value. A pointwise decomposition e_0=g,e_1=0 is not generally a digit profile: c_0=(3,3), c_1=(3,0), μ=1 yields g=(0,2), not antitone. The source's illustrative decomposition with c_1=0 does not settle this general case.

Construct a feasible optimum **simultaneously in all digits**. Extend g by zero beyond n; let
    e_0(j) = ∑_(k≥j) (g_k−g_(k+1))_+,
    e_1(j) = ∑_(k≥j) (g_(k+1)−g_k)_+.
Each row is nonnegative, antitone, zero outside n, and their difference telescopes exactly to g_j≥0. The map x↦x_+ is nondecreasing 1-Lipschitz. Since c_i(k)≥c_i(k+1), it follows that
    (g_k−g_(k+1))_+≤c_0(k)−c_0(k+1),
    (g_(k+1)−g_k)_+≤c_1(k)−c_1(k+1).
For instance if x=c_0(k)−c_1(k)−μ and y=x−(c_0(k)−c_0(k+1))+(c_1(k)−c_1(k+1)), then positive-part decrease is bounded by the first decrement; the reverse is bounded by the second. Therefore subtracting e_i from c_i leaves nonnegative antitone rows (each successive gap is nonnegative and tail zero). Also c'_0−c'_1=c_0−c_1−g≤μ; the reverse E gives rising D. These formulas are finite sums of bounded measurable functions, and each e_i≤c_i preserves the support. The same construction works per polynomial in a finite tuple. Hence the maximum in ForcesLocalParabolicDegree is attained in the profile class for degree r=1:
    B_max = <A,C> − ∑_j ∫ (a_0−a_1)(c_0−c_1−μ)_+ dμ/μ.
Equivalence: forcing condition holds exactly for b≤B_max, for this A and C. This is an algebraic optimization, independent of HN geometry; converting its value into a geometric local contact still uses the candidate's theorem. If c_1=0, e_1=0 and e_0=(c_0−μ)_+, recovering the simpler case. For the example above optimum e_0=(2,2), e_1=(2,0), hence C'=((1,1),(1,0)).

General degree r at a SINGLE digit and parameter: let g_l=(c_l−c_(l+1)−μ)_+, E_l nonincreasing with l and nonnegative. Feasibility of this pointwise decomposition is equivalent to c_l≥Σ_(q=l..r−1)g_q for all l: necessity follows by summing E_q−E_(q+1)≥g_q, sufficiency by choosing E_r=0 and each difference g_q. With a_l nonincreasing, the objective penalty is Σ_(q<r) W_q(E_q−E_(q+1)), W_q=Σ_(l≤q)(a_l−a_(r−l))≥0 (initial partial sum dominates reversed final partial sum). The pointwise optimum is thus achieved by the minimal differences. For r=2, c=(0,3,0), μ=1, no feasible decomposition (E_1≥2, E_0≥E_1, E_0≤0); arbitrary nonnegative C is not sufficient. This is not a candidate counterexample, since it explicitly assumes a forcing decomposition. For r>1 no assertion that the pointwise optima admit jointly antitone digits; the two-row cumulative-variation proof above does not directly extend.

## 2. Sharper local-condition value (conditional)

ParabolicDegree 111–113 defines local condition at weight y via compact C, an absorbing point ξ for the Taylor coefficients V at that node and forcing at value at least b+N d(reduce y,ξ)+ε ||C||, where N=||a||_profile. Let τ=limitDigitFiltration(a,V), T=||τ||≤N, d=d(reduce y,τ), I=<τ,reduce y>, Y=||y||. Under the cited absorption/self-witness and cone embedding laws (DigitFiltration 478 and 510), with r≥0 and r a small-gap, take C=r a and ξ=r τ. The forcing value is at least rN² (76–79). Direct substitution in the definition proves the stronger allowable value for weight r y:
    b_strong=r(N²−N d−ε N).
No Young relaxation required. The source's 132–154 uses instead b_weak=r(I−Y²/2−εN). Using cone distance d²=T²+Y²−2I,
    b_strong−b_weak = (r/2)[(N−d)² + (N²−T²)] ≥0.
Exact improvement, including zero r or N. The positive scale r exists whenever a has common bound M and support μ>lo>0: choose min(1,lo/M) for M>0, else 1. This only asserts feasibility of this witness; it may not be optimal over all C,ξ. Moving the weight y' a distance e changes the permissible value by at most N e using the isometric reduction and triangle inequality (117–122); increasing ε reduces the value by ||C|| times the increment for the same witness.

## 3. Finite stage and global error accounting (conditional)

At stage q=(k,P) with h=k!, pick reduced distinct node embeddings, a and all C_i supported in j<k and μ∈(1/h,p/h]. The HN-fibre construction for uniform polynomials gives g with pairing ≥Σ b'_i−B (B=orbitDegreeBound a), norm ≤R=Σ||C_i||. Because reduction commutes with Taylor charts (audit 087), comap each local absorption to the original polynomial coordinates. HNFamily 94–109 gives absorption after HN by identifying the HN value of independent sums with the sum of their HN fibres (requires the independent centered-family and symmetry law). Apply the balanced bijective Taylor chart at u; the map-comap pairing inequality retains ≥Σ b'_i−B, norm does not increase. This reconstructs 169–211; conditional on those interfaces and the previously audited osculating inequality.

For global 225–276 choose witnesses C_i,ξ_i for the finite set of conditions. Define Δ=Σ dist(reduce y_i,ξ_i), R=Σ||C_i||, N=||a||, τ=limitDigitFiltration(a,V_u), T=||τ||≤N, exact defect η=√(N²−T²)≤ε from HasFullNorm. Set b'_i=b_i+N dist(reduce y_i,ξ_i)+ε||C_i||. Then Σb'_i=Σb_i+NΔ+εR.

Quantifier reconstruction: AbsorbsTranslation 473–475 is eventual over finite site sets I, with witnesses as families for *all stages* once I is chosen. Intersect finitely many eventual sets plus the set determining V_u and choose ONE I. Because the index set is finite and the filter proper, no uniform choice across infinitely many i is assumed. The single finite probe suffices for all local sites. Reduced marked points inject away from finitely many primes (nonzero differences have finitely many prime divisors; ∞ stays distinct). For compact support choose common depth K and positive lo and finite hi for all profiles; k≥K and k! lo≥1, p≥k! hi ensure all are in range. The stage ultrafilter orders quantifiers as lim_k lim_P: for every fixed k the primes may be taken as large as any function of k. No diagonal exchange or uniform prime bound independent of k is required. Chebotarev above confirms the underlying filter is proper.

Good reduction comparison: matching the integral approximants at each fixed k yields stage discrepancy ≤1 before division by h=k!, hence ≤1/k!. The candidate's exact estimate is more precisely d²≤4ρ Σ_j e_(P,j) for finitely many j and integer jump bound ρ (GoodReduction 82–120). Its image-comparison input 40–57 uses density of definable subspaces, a 2-Lipschitz error in the input, and a height/index bound O(1/log N P) for each fixed definable input; this is where number-field/model construction remains to be audited. For fixed k, ρ, heights and section spaces may depend on k; taking P inner and k outer is sufficient if the stated image bounds hold. No effective rate uniform over k is claimed. The integral approximation and HN Lipschitz comparison in GenericReduction 180–205 then give a limit ζ with d(ζ,H)≤Δ for H=reduce(HN_y(u)). This uses off-node over F, finite integer-jump approximation and reduction-isometry as candidate dependencies.

DigitFiltration 405–462 derives convergence of the stage norm-defect square root to η. Retain that exact limit instead of replacing it by ε:
    Σb'_i−B ≤ <τ,ζ>+η R.
For finite sums the inner-product and norm limits follow from the metric ultralimit identities and continuity of real products/square root; comparison inequalities pass to limits for bounded representing families. Here R is a fixed finite constant independent of k,P, not an uncontrolled stage-dependent bound. Use cone Cauchy/Reshetnyak pairing inequality with distance to H:
    <τ,ζ> ≤ <τ,H>+TΔ.
Substitute and rearrange:
    <τ,H> ≥ Σb_i−B + (N−T)Δ + (ε−η)R.
Both extra terms are nonnegative. Dropping them recovers exactly the candidate statement. Thus, for fixed witnesses, certificates with excess norm tolerances yield quantitative slack. If ε=η and T=N the slack terms vanish (indeed η=0). If any dependency fails, this derivation does not supply it; it proves the logical error accounting only. No use of conjectural BSD/ERH premise.

The ordinary candidate proof is consistent at the algebraic level: no uncovered εR or NΔ loss after cancellation, and no inference from norm full to uniform distribution. HasFullNorm is a squared-norm condition, not a distribution statement. Remaining critical obligations: verify the model-specific height/image estimates and section comparison underlying the 1/k! rate, the balanced-map and absorption inequality interfaces, and later identification of the actual manuscript variable system. No finite calculation can substitute for these.

## 4. Reproducible exact tests

Python 3.12.16, no dependencies, integer/rational arithmetic. Antitone rows entries 0..3, 1..3 digits, μ=1 or 2 at a single parameter. Enumerate all feasible bounded integer decompositions, check the constructed gap is least and witnesses are admissible; count non-antitone raw g. Also check the exact strong-minus-weak identity in real-line cone examples with integer N,T,y (unit toy only; not a model of the full candidate). Output:
    profile pairs, feasible decompositions, nonmonotone gaps, exact local-error checks: [1032, 8382, 96, 231]
These are exhaustive within the specified finite ranges; no roundoff.

```python
from itertools import combinations_with_replacement,product
from fractions import Fraction as F
def anti(x):return all(a>=b>=0 for a,b in zip(x,x[1:]+(0,)))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def witness(c0,c1,mu):
    g=tuple(max(0,a-b-mu) for a,b in zip(c0,c1))
    dif=sub(g,g[1:]+(0,))
    e0=tuple(sum(max(0,x) for x in dif[j:]) for j in range(len(g)))
    e1=tuple(sum(max(0,-x) for x in dif[j:]) for j in range(len(g)))
    return g,e0,e1
counts=[0,0,0,0]
for n in range(1,4):
    rows=[tuple(reversed(a)) for a in combinations_with_replacement(range(4),n)]
    for c0,c1,mu in product(rows,rows,(1,2)):
        g,e0,e1=witness(c0,c1,mu)
        assert anti(e0) and anti(e1)
        assert anti(sub(c0,e0)) and anti(sub(c1,e1))
        assert sub(e0,e1)==g
        assert max(sub(sub(c0,e0),sub(c1,e1)))<=mu
        counts[0]+=1
        for d0,d1 in product(rows,repeat=2):
            if not anti(sub(c0,d0)) or not anti(sub(c1,d1)):continue
            gap=sub(d0,d1)
            if min(gap)<0 or max(sub(sub(c0,d0),sub(c1,d1)))>mu:continue
            assert all(a>=b for a,b in zip(gap,g))
            counts[1]+=1
        # A pointwise feasible positive part need not itself be antitone.
        if not anti(g): counts[2]+=1
for N,T,y in product(range(6),range(6),range(-5,6)):
    if T>N:continue
    d=abs(y-T); I=T*y
    strong=N*N-N*d
    weak=I-F(y*y,2)
    assert strong-weak==F((N-d)**2+N*N-T*T,2)>=0
    counts[3]+=1
assert witness((3,3),(3,0),1)==((0,2),(2,2),(2,0))
print("profile pairs, feasible decompositions, nonmonotone gaps, exact local-error checks:",counts)
```

## Status / next

Independent r=1 optimum and digit-compatible decomposition proved; exact finite checks support it. General pointwise r≥1 criterion proved, but simultaneous digit feasibility unresolved beyond r=1. Conditional sharper local/global estimates and quantifier structure checked. No Lean/lake available, so no kernel verification. Next: audit GoodReduction 40–120 and its New/Model/Adelic/Reduction and New/Lift/Adelic/FiltrationHeight dependencies, specifically the height/index error and comparison of section images before continuing downstream Lift.Pencil. No decisive global gap yet; non-tree seed, ERH and BSD independently unestablished.
