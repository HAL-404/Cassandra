# Audit 216 — width additivity, grid rounding and optimizer rigidity

2026-12-31 (America/Chicago). Continuation from audit 215, §7.6.5, printed pp.484–486 (PDF pages agree). Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465` rechecked. Status: ordinary algebra proved; categorical lift conditional, not independent BSD verification. Historical baseline (before 2026-12-19) remains unchanged.

## 1. Stationarity (p.484)

Write r=r_alg≥0, λ>0, j=r exp((r+2)/λ). From audit 213–215's conditional envelope reduction, minimize
F(ξ,ζ)=j exp(ξ+ζ)+(λ/2)(ξ²+(r/2)ζ²).
At (ξ,ζ)=(-r/λ,-2/λ), exponential term=r; derivatives r+λξ and r+λrζ/2 vanish. Hessian is positive semidefinite, positive definite if r>0 (if r=0, ζ is free). Thus the value is r+(r²+2r)/(2λ). This is the stated r+λρ²(X_v,Y_v)/2 provided the row/column metric gives ρ²=(r²+2r)/λ² and the cap admits Y_v. The placement upper bound and thin-slot lower bound are inherited conditional premises, not independently established by stationarity. v>0 fixed.

## 2. Grid decomposition and error (p.485)

For a scalar score a in [l,l+d] round to l+d with probability (a-l)/d, otherwise to l, using the same uniform threshold for all a. The resulting map is monotone throughout the grid, E[R(a)]=a, E[(R(a)-a)²]=(a-l)(l+d-a)≤d²/4. For center score c unchanged, E[(R(a)-c)²]-(a-c)² is exactly this variance; no independence between scores is required. Thus for normalized joint score mass 1 and mesh δ, expected half-λ penalty increment ≤λδ²/8. A deterministic bound for scores and centers in [-20M,20M] is (λ/2)(80Mδ+δ²); scale conversion and total mass factors must be checked. With a common threshold, every rounded flag stays nested; linearity of the degree-height integral on each cell gives unbiased flag height if the finite sum is legal and degrees are finite. For an internally finite legal threshold partition the expectation is a finite convex combination, so some threshold does no worse than its average. No reliance on independence, asymptotics or a stochastic search.

Write grid s0<...<sn, Δ_j=s_j-s_(j-1), q_j=(s_j+s_(j-1))/2. For a grid flag let U_j be its cut at s_j. Pointwise a=s0+ΣΔ_j 1_(a≥s_j) and a²=s0²+Σ2q_j Δ_j 1_(a≥s_j). Expand the squared distance in a common apartment; the cross term is linear in these indicators. The negative objective is the bottom constant plus ΣΔ_j S_qj(U_j), where S_q(U)=deg(U)/b+λ〈1_U,X〉/b−λq |U|/b. Bottom constant is width-independent only if the normalized whole degree and center moments are width-independent. For intersection pairing with a fixed cut X_t, length(U∩X_t)+length(V∩X_t)≤length((U∨V)∩X_t)+length((U∧V)∩X_t): join of the intersections lies in the intersection of the join, and their meets coincide. Positive coefficients preserve supermodularity; the bottom linear term is modular. This assumes degree supermodularity and modular length.

## 3. Width transfer for linear scores

Assume a legal abelian lattice of cuts with additive length, and exact radix decompositions b=Σb_i with center splitting. For an arbitrary U, successive grading has additive total length, sum of graded degrees at least deg U by separation, and sum of graded intersections at least the original intersection length by applying rank-nullity to U∩X_t. Consequently b S_b(U)≤Σ b_i S_bi(gr_i U) for any added linear term. A direct sum of legal maximizers realizes the reverse inequality (requires actual degree and center pairing additivity on direct sums). Hence A(b):=b max S_b is additive on available exact partitions. A(b)≥0 by comparison with the zero cut.

For ordinary positive real widths with all finite partitions allowed, m b1<n b2 implies m A(b1)≤n A(b2) by partitioning n b2 into m copies and a remainder. Rational density gives A(b1)/b1≤A(b2)/b2; reversing proves equality. Over ordered scale residue fields this step instead requires allowed moderate integer multiplicities and their ratios order-dense at the retained scale and closure under these exact remainder partitions. Ordinary standard rational density is insufficient in a non-Archimedean field (between a positive infinitesimal and twice it there is no positive standard rational). Conditional repair: internal round-up on a sufficiently fine moderate grid for the given strictly positive residue gap, with moderate denominators, yields the required separator if those grids/integers and partitions really are legal. This is an obligation, not an assumption smuggled in via real density.

## 4. Quadratic perturbation and unique tangent cuts

Put ε=1/f>0, x=|U|/b∈[0,1], Q=S+εx². For each a∈[0,1] let T_a=S+ε(2ax−a²); Q=max_a T_a since Q−T_a=ε(x−a)². A mesh with covering radius δ_t gives uniform error ≤εδ_t²; exact equality in the residue requires this error vanish there and legal simultaneous selection. Assuming the common affine maxima across widths and identical legal tangents, max Q=M is independent of width (interchange suprema). Take α the fraction of an attained Q-maximizer at width 1; max T_α=M there, hence everywhere by §3. For every cut,
M−T_α(U)≥ε(x−α)².
If U,V maximize T_α, their join and meet maximize by supermodularity. All have x=α. Modularity then forces |U∨V|−|U|=|U∨V|−|V|=0, so strictification (length detects zero) makes U=V. This does NOT prove Q has a unique maximizer: even the two-element lattice has two Q-maxima if S(0)=0,S(1)=−ε. Distinct fractions require different tangent choices.

Quantitative extension relevant to the next station: if T_α(U),T_α(V)≥M−η then T_α(U∨V)≥M−2η by supermodularity and the upper bound on T_α(U∧V). Therefore x(U∨V)−x(U)≤(1+√2)√(η/ε), and the sum of both directed differences is at most 2(1+√2)√(η/ε). If U is exactly optimal, this improves the gap from U to its join with V to √(η/ε). To conclude a finer-scale negligible length, the multiplication by f and width b and square-root must keep the resulting bound negligible on that scale.

For grid cut index j the tangent linear score is B(U)−p_j x−εα_j² with p_j=λq_j−2εα_j. The terms independent of U are irrelevant. If λ min(q_(j+1)−q_j)>2ε, then p_j strictly increases. For p<q, if U optimizes B−px and V optimizes B−qx, supermodularity and modularity give
(B−px)(U∨V)+(B−qx)(U∧V)−(B−px)(U)−(B−qx)(V)
≥(q−p)(x(V)−x(U∧V))≥0.
Optimality bounds the left by zero; strict positivity of q−p forces nesting V⊆U in strictification. This derives the finite lattice monotonicity directly. Each tangent optimizer is a Q-optimizer and its unperturbed S-value is within ε of max S. Total grid negative-objective loss ≤ε ΣΔ_j=40M/f, not merely 1/f (requires M/f infinitesimal at the relevant scale). Equality of exact maxima and uniqueness in the actual category remain contingent on representative legality, power gaps and simultaneous selection.

## 5. Scalar compatibility and outstanding dependency

When jointly optimized cuts of two sections at the same α split, their direct sum maximizes T_α by the affine additivity argument. If scalar a is integral and shear (x,y)↦(x,y+ax) is an actual bundle isomorphism preserving degree, length and center in strictification, uniqueness makes it preserve the optimal direct sum. Applied to the first summand, this gives aU⊆V in strictification. This is formal categorical reasoning given the hypotheses; not evidence the manuscript's vertical width rule actually realizes those hypotheses.

Read §3.7.3 pp.90–91 and Theorem 3.26 (simultaneous selection): the theorem promises a (1+ε)-multiplicative approximate minimizer in an expanded countably saturated model, subject to feasibility through S, jointly internal queries, task count N with log N≤(log S)^a (0<a<1), cost range [1,M], and the subpower bounds on log M and ε^(-1). It is not an ordinary compactness theorem guaranteeing exact maxima without checking conversion of multiplicative errors and legality at G. §3.7.3 explicitly invokes [34] §§7.3.1, 7.3.3, 7.3.5, 7.5 (families, exact moderate biproducts, quotient lift, weak curves). Public search located the dated [34] release and README, but §7.3/7.5 full proof not independently verified here; no new theorem assumption discharged on that basis. Link: https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026 . This belongs to newer claims, not baseline.

Historical sources (pre-cutoff, contextual only; proofs above self-contained): D. M. Topkis, “Minimizing a Submodular Function on a Lattice,” *Operations Research* 26(2), 305–321 (1978), DOI https://doi.org/10.1287/opre.26.2.305 (publisher bibliographic record/abstract verifies monotone lattice-optimization topic; no reliance on uninspected full theorem). M. Croci, M. Fasi, N. J. Higham, T. Mary, M. Mikaitis, “Stochastic rounding: implementation, error analysis and applications,” *Royal Society Open Science* 9, 211631 (2022), DOI https://doi.org/10.1098/rsos.211631 ; PubMed https://pubmed.ncbi.nlm.nih.gov/35291325/ confirms two-adjacent-value randomization law; PMC full-text access was blocked by browser check. Our exact variance and monotonic coupling proved independently. Accessed 2026-12-31.

## 6. Exact ordinary finite evidence

Run with Python 3 standard library. Subspace lattice of F2^3 only, no cryptographic target or elliptic-curve security experiment. Exact rationals, no floating error, no Lean verification. Checks modularity (256), supermodularity (6912), tangent-gap instances (14256), nested pairs (14256), rounding mean/variance cases (1210), total 36890. The tangent uniqueness is additionally asserted per selected α. These are exhaustive over the displayed finite parameters, not over the manuscript category.

```python
from fractions import Fraction as F
from itertools import product
# Subspaces over F_2^3, represented by frozensets of vectors.
L=[frozenset(i for i in range(8) if mask>>i&1)
   for mask in range(256) if mask&1]
L=[u for u in L if all(a^b in u for a in u for b in u)]
assert len(L)==16
x={u:F(len(u).bit_length()-1,3) for u in L}
join=lambda u,v:frozenset(a^b for a in u for b in v)
meet=lambda u,v:u&v
counts=[0]*5
for u,v in product(L,repeat=2):
    assert x[u]+x[v]==x[join(u,v)]+x[meet(u,v)]
    counts[0]+=1
A=frozenset([0,1,2,3]); B=frozenset([0,1,4,5]); C=frozenset([0,2,4,6])
eps=F(1,20)
for w in product(range(3),repeat=3):
    base={u:sum(t*x[u&a] for t,a in zip(w,[A,B,C])) for u in L}
    for u,v in product(L,repeat=2):
        assert base[u]+base[v]<=base[join(u,v)]+base[meet(u,v)]
        counts[1]+=1
    layers=[]
    for p in (F(i,4) for i in range(-4,29)):
        Q={u:base[u]-p*x[u]+eps*x[u]**2 for u in L}
        M=max(Q.values())
        for alpha in {x[u] for u in L if Q[u]==M}:
            T={u:base[u]-p*x[u]+eps*(2*alpha*x[u]-alpha**2) for u in L}
            assert max(T.values())==M
            best=[u for u in L if T[u]==M]
            assert len(best)==1 and x[best[0]]==alpha
            for u in L:
                assert M-T[u]>=eps*(x[u]-alpha)**2
                counts[2]+=1
            layers.append((p,best[0]))
    for (p,u),(q,v) in product(layers,repeat=2):
        if q-p>2*eps:
            assert v<=u
            counts[3]+=1
for i,j,c in product(range(11),range(1,11),range(-5,6)):
    d=F(j,10); a=d*F(i,10); z=F(c,3); t=a/d
    assert (1-t)*0+t*d==a
    variance=(1-t)*z*z+t*(d-z)**2-(a-z)**2
    assert variance==a*(d-a) and 0<=variance<=d*d/4
    counts[4]+=1
print(counts, sum(counts))
```

Actual stdout: `[256, 6912, 14256, 14256, 1210] 36890`.

## Verdict and next obligation

Conditional reconstruction of p.484–486 through scalar compatibility; no global proof or decisive contradiction. The historical baseline, generalized-category realization, all-dimensional modular seed, AR/AH/SA and ERH remain as in audit 215. Next: pp.486–487 depth of optimal cut at a higher station: test leakage bound using §4, node projection upper bound, prefix lower bound/summation by parts, and error transfer across the two scales before identifying corrected and original degrees. No security inference.
