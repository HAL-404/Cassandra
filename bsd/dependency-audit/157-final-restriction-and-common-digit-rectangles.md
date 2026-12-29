# Audit 157 — final restriction and common digit rectangles

Date: 2026-12-28 (Central). Continuation of audit 156; historical through Dec.18 baseline unchanged.

## Sources

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, Theorem 3.80 and proof §§3.7.4–5 pp.102–106; checked Definition 3.30 pp.51–52, 3.35 p.54, 3.46 p.70, Theorem 3.65 p.88, 3.75 pp.96–97, 101–102; precision n dyadic p.35. SHA-256 recomputed 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, [pinned public source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L36869), main.tex blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Read 36869–36949 family/weak-curve hypotheses; 37001–37150 sections, slots, shell, tags and nodes; 37231–37324 lattice and twist rules; 37413–37487 graph specialization and binomial rectangle; 37523–37612 index/slope argument; 37695–37785 valuation length and station kernel. The displayed rules are hypotheses (and conditional numerical consequences), not independent construction of the model.
- Historical dependency/comparators: Bhatt–Morrow–Scholze, *Integral p-adic Hodge theory*, Publ. Math. IHÉS 128 (2018), 219–397, §3 Lemma 3.10 and Remark 3.11, [author PDF](https://people.mpim-bonn.mpg.de/scholze/integralpadicHodge.pdf), [published metadata](https://www.numdam.org/item/PMIHES_2018__128__219_0/). Principal non-zero-divisor kernel of theta under perfectoid hypotheses, distinguished generators; for the perfectoid integer ring of C_p this supplies the ordinary Witt ring setting. It does not supply all legal family lifts, internal module length integration, or path optimizers. Classical additive length comparison: [Stacks Lemma 10.52.3, tag 00IV](https://stacks.math.columbia.edu/tag/00IV) for ordinary modules. The proof below uses the assumed real-valued faithful length instead, not composition length for a nondiscrete valuation ring. These comparators precede the new candidate claims.

## 1. Exact restriction vs degree comparison

Assume all hypotheses of Theorems 3.65 and 3.75, including simultaneous legal scores and representations precisely on the retained families. The path functor into the ambient strictly length-faithful global category at g is exact and faithful. A Base relation on a retained tuple yields a constant path token. Positive primitive operations (intersections, images, sums, quotients via preimage) are computed in the same ambient category; equality of subobjects and exactness are reflected. For a subquotient U/D with D⊂U the relation induced by W is ((W∩U)+D)/D; for a graph between subquotients include the full output denominator in the preimage. An ambient graph is thus a unique output-category arrow if the relation is legal. No conclusion of fullness of the faithful functor is needed or justified.

For an increasing list W_1⊂...⊂W_T, compare the one-step delayed list 0,W_1,...,W_(T−1). Each difference is nonnegative, total mean length difference ℓ(W_T)/T. At a bar of width l the old order and length-scaling reduction bound the corresponding distance by lℓ(W_T)/T. Even if T is not moderate at g, sum at H first. With G=g, the required negligible errors follow exactly as audit 155, and for F-moderate local lists descend further to F. For constant Base predicates this agrees with the original reduction, by Theorem 3.75(2), not by assuming that reduction is exact on every arbitrary subobject. Common bounded lattice windows then give the same index corrections by the source rule. A larger unretained window must be replaced by its legal suffix subquotient before the comparison. So poles of Base graphs cannot increase at F, whole degrees of retained labels cannot increase (old lower slope ≥−g), and section degrees and their originally zero-degree cuts stay zero (both premiums vanish). These are the exact conditional inputs to interpolation.

## 2. Uniform outward rounding lemma

Let x=log a, y=log b, λ=y−x, and e=1/B0. Round x down to X, y up to Y, t up to T0. Then X≤x<y≤Y, T0≥t, and
0≤δλ=Y−X−λ<2e, 0≤δt=T0−t<e.
For mass μ=tλ and μ'=T0(Y−X),
0≤μ'−μ=tδλ+λδt+δtδλ < (2t+λ)e+2e².
Let ν=t exp(−x)(1−exp(−λ)). Since a'=exp X≤a, b'=exp Y≥b and t'≥t, ν'≥ν. With ε=x−X∈[0,e), 0≤1−exp(−λ)≤1 and the map λ↦1−exp(−λ) 1-Lipschitz on nonnegative arguments,
0≤ν'−ν≤a⁻¹[(T0−t) exp(e)+t(exp(e)−1)+t exp(e)δλ].
For e≤1/2, exp(e)<2 and exp(e)−1≤2e; so ν'−ν≤a⁻¹(2+6t)e. No adverse reciprocal λ or t enters either bound. F-moderate a⁻¹,t and power dominance of B0 over g give negligible mass/comass changes at g, hence at F. For retained parameters |log endpoints|≪log B0 and T0≤B0 (by F-moderation and the mesh scale hierarchy); positive λ yields positive rounded width, cap .54+2/B0≤.56. Since n and B0 are dyadic and n≥B0 in the manuscript scales, nT0 is integral. If instead n is arbitrary, rounding to this mesh alone need not yield a slot with integral order.

Original evaluation/restriction is a surjection from the enclosing slot (at its canonical retained label) to the given slot. The equal lengths at g imply ker=0 in the faithful ambient category by additivity; this identifies the underlying objects, *not* their bundle degrees. The correct construction keeps the enclosing label's optimized degree. Containment and order are monotone under rounding; for a diagram take the conjugate of the original maps through these isomorphisms. Hence branch and basis identities, rank and radial decomposition descend from the original Base arrows. Critical evaluation on a legal list of bands with branch projections is an isomorphism at g because the original joint evaluation on the *given* bands is; it is not necessary or generally true that rounded bands satisfy disjointness. For instance disjoint intervals (1/8,1/4) and (3/8,1/2) round out to the same cell (0,1) at unit mesh. Checking disjointness on the enclosing slots would incorrectly reject this pair. Length errors in a list must be summed only over g-moderate count, or uniformly weighted with g-moderate total weight. The exact recipient graph is required, not arbitrary isomorphism by equal lengths.

Section prefix identities are injective and integral. For a width change negligible at g they are iso by faithful length at g, and both degrees zero imply both poles zero (audit 156). Therefore a small increase to cover matrix cost can be undone without changing sections by quotient comparison. Equality of matrix laws and uniqueness follow by evaluation in a slot of sufficiently large length where evaluation is monic, subject to the original admissible width/slot coverage in the one-sided hypotheses. This argument requires legal simultaneous evaluation and compatible Base diagrams; length equality without a comparison map would not prove these identities.

## 3. Local node bound and common digit rectangle (new sharper elementary lemma)

On shell 1<r<p let ℓ=log p, s=p^j r, g_j=ℓ p^(−j)=ℓr/s. Since band cap .56<log 2, a single band cannot contain two shifts at the same r. Only the support of the original band is used; moduli agree there except for the rounded exponent. In [34] 37130–37136 the node length on a long bar is the integral of tt' min(g_j,g_k) dr/r² (g_k=∞ for digit). Bound by tt' ℓ∫ s⁻¹ dlog r. On the station active pieces, the change to s is a disjoint partition of the original band up to endpoints; thus the bound is at most tt' ℓλ/a. This avoids any assumption that p is F-moderate: log p≤log d is moderate; t,t',1/a,λ also moderate. Single-station bar length is lμ; the normalized digit bar length is l t log p by shell integration. For rounded station and original at common depth l the comparison is the natural quotient (remove extra support and decrease exponent). Its kernel length at F is l(μ'−μ) after the prescribed step correction, negligible. This proves the diagram iso under the asserted local length identities, not those identities anew. For rational bars with endpoints differing negligibly, comparison via faithful length identifies them; rational bar transitions must be legal. Local base change/tensoring over O_K and barred module maps are the given diagrams.

A stronger common rectangle bound is purely algebraic. Let R be any commutative ring, x=p−Θ_g, y=Θ_g with coherent multiplicative powers Θ. Fix m=nt∈positive integers, H=n l ρ>0. Write k=ceil(H/g) for g>0. Then y^k∈(Θ_H), hence
p^(m+k−1)=(x+y)^(m+k−1) ∈ (x^m,Θ_H).
Each term has x-exponent at least m or y-exponent at least k. This strengthens the source sufficient condition h−m≥H/g to h≥m−1+ceil(H/g), saving one digit relative to the ceiling of its stated bound. It is optimal from these two ideal memberships alone: in Q[X,Y]/(X^m,Y^k), (X+Y)^(m+k−2)=binom(m+k−2,m−1) X^(m−1)Y^(k−1)≠0. Actual Witt quotients may have a smaller exponent; no sharpness claim for them.

For two or any allowed family of station pieces with different g,m,H, choose integer h=max(m−1+ceil(H/g)) over the legal internal list (and at least the digit exponents already needed). Then the digit rectangle with p^h at each given bar maps to every station on that bar. Since
h/n ≤ max(t+l(ρ/r)s/ℓ) 
for the station terms, s≤b and ρ/r≤1+1/n, a uniform bound t_max+l_max(1+1/n)b_max/log 2 suffices. Strictly positive h and any larger admissible digit thickness can be chosen internally, with rounded h/n still moderate at F. On multiple bar pieces take common upper h, comparing smaller rectangles via the natural projections; compatible diagrams are essential. No claim that the station map comes from the much shorter width-matching rectangle on an arbitrarily long bar.

To compare matching digit exponents choose positive nearest internal integer to nw/ℓ. For two counts matching the same w at F the difference in normalized width is F-negligible. Original matching is at S, hence also F. The local rectangle length difference at width l is l|d−d'|ℓ/n, negligible with moderate l. Its quotient is an iso; this compares the digit maps through the shared large rectangle, including the prefix and inverse graph. For the zero width case a positive count 1 gives local difference lℓ/n negligible; no identification of positive internal exponents solely from F-width equality. This recovers the stated specialization assuming the original digit diagrams.

## 4. Lattice pole comparisons and affine slope

Source [34] 37231–37324, 37523–37612 explicitly makes optional/power lattices width-independent and gives twist bundle isomorphisms with specialization and the local index loss zν. Ramified prime list here is finite or F-moderate as required by original data; ratio support is moderate and one power shift uses one prime. Weights sum to one for each p, so the total support weight is at most the size of this union (not the possibly enormous number of horizontal places). Depth bounds involving tR_p/a and t log p/a are moderate with the given hypotheses. All necessary common windows and lifts therefore remain subject to audit 156.

For two labels of the same slot with widths w≤w+ε, old forward identity integral. The reverse pole equals deg_old(w+ε)−deg_old(w)=εν, since graph swap preserves graph degree and options have width-independent corrections. If ε F-negligible then by old pole comparison both new poles zero. Hence the return is legal, integral and specializes to the original inverse; this works for slots even when ε is not g-negligible because underlying object independent of width. Do not generalize to sections where that object depends on width at g.

Exact signed power increment z=h log 2/n: original twist gives a bundle iso between width w and width w+z with the power lattice; each direction has old pole zero and remains integral by Theorem 3.75(4). Both whole degrees equal under the modified lattice. Restoring the canonical lattice gives index loss zν, with sign consistent with positive increment (new canonical degree increases), because the integrated indices of Base reductions in the common windows are identical. Thus new canonical degree changes exactly by zν. For arbitrary signed moderate increment take nearest integer h to nz/log 2, error ≤log 2/(2n), so width identity and bounded ν give the same affine rule at F. This proof uses twist isomorphism plus index comparison, not an unsupported assertion that envelope premiums at distinct widths agree. Exact old graph comparison is required for the power-lattice-modified pair.

## 5. Alternative uniform continuity estimate for the degree cap

The source uses bounded derivative after x=√λ. One can give a directly quantitative modulus valid even when λ is extremely small: let f(λ)=(1−e^(−λ))log(2/λ) for 0<λ≤.58 and f(0)=0. Then f≥0, f≤λ log(2/λ)≤2/e_const<1, where e_const is Euler's number. By differentiation,
f'(λ)=e^(−λ)log(2/λ)−(1−e^(−λ))/λ,
|f'(λ)|≤log(2/λ)+1.
For 0≤λ≤λ+δ≤.58, integrate the decreasing majorant from λ to λ+δ and dominate by its integral from 0 to δ:
|f(λ+δ)−f(λ)|≤δ(log(2/δ)+2) for δ>0, with zero at δ=0. This tends to zero uniformly, stronger than an O(√δ) bound. In particular δ log(2/δ)≤2√δ for δ≤1 (use √δ log(1/√δ)≤1/e_const), so no need to assume log(1/δ) moderate even when δ is very small. The conditional mathematical proof works for ordinary reals and transfers to the stated internal setting.

The degree upper bound is C t² a⁻¹ f(λ). At mesh increase δt≤e and logarithmic start displacement ε≤e≤1/2 its difference in absolute value is at most
C a⁻¹[(4te+2e²+2t²e) + t² δλ(log(2/δλ)+2)].
Indeed |T0² exp(ε)−t²|≤2(2te+e²)+2t²e and f≤1; split the product using T0² exp(ε) multiplying f(λ+δλ) and t² multiplying the f difference. All factors except e and the modulus are F-moderate, hence the difference negligible at F. The old degree upper bound for the enclosing canonical label, and the whole degree nonincrease, give the target bound. The lower bound −μν follows from integral critical evaluation, an underlying-object iso from section of degree zero, and affine slope. This preserves the same standard uniform C, not a C depending on λ.

## 6. Probes, matching and limits of the reconstruction

For each probe threshold h(j) integer in [0,nt], retain the actual array; the zero threshold remains zero, positive thresholds may be enclosed as subslot thicknesses. Natural commuting restriction squares with quotient isos at g identify the kernels. The same binomial/permutation maps and Base probe predicates then define the images in the enclosing label. It is essential not to replace h(j) by independently rounded values in the ramp test: this could change differences h(j')−h(j). The original ramp inequality is preserved because the right-hand allowance nt/(1+R_K) only increases with t. Threshold thickness rounding here is solely for the restriction isos. Constant path reduction of original probe and lattice indices identifies local gains at F; standard O(α μt/a) error unchanged since μ,t,1/a and lane factor α are moderate and the changes negligible. This is a conditional transfer of a uniform dyadic estimate for all eligible data, not a fresh proof of the old dyadic estimate.

Original section leaf cuts of degree zero retain zero; a critical evaluation on a leaf has pole zero and by equality of g-lengths maps onto corresponding slot leaf, which therefore has nonnegative degree. Transporting leaf cuts through enclosing restrictions retains the radial splitting and Base leaf identities at the faithful scale; the certificate tests and nonduplicating computations rely on the legal family data in Theorem 3.65 and exact transport. No new optimizers are chosen independently at finer scales. Condition Q and the stated HN/clipping optimizers import the reward hypotheses of Theorem 3.75; these are not conclusions from rounding alone.

## 7. Exact finite controls

Python 3 standard library only. Rational mesh rounding, sharp universal nilpotence in a truncated polynomial ring over Q, pointwise shell bounds (normalize log p=1, which cancels from both sides), and simultaneous digit count bound. These are ordinary finite algebra/inequality controls, not calculations in A_inf or model realizations.

```python
from fractions import Fraction as Q
from math import ceil, comb
from itertools import product
counts=[0,0,0,0]
# rational mesh rounding: all positive intervals and orders in sample.
for B in (2,4,8,16):
    e=Q(1,B)
    for i,j,k in product(range(-8,9),range(-8,9),range(1,9)):
        if j<=i: continue
        x,y,t=Q(i,32),Q(j,32),Q(k,32)
        X=(x//e)*e; Y=ceil(y/e)*e; T=ceil(t/e)*e
        assert X<=x<y<=Y and t<=T
        assert 0<=Y-X-(y-x)<2*e and 0<=T-t<e
        assert T*(Y-X)-t*(y-x)<2*t*e+e*(y-x)+2*e*e
        # n divisible by B and by 32, orders integral
        assert (32*T).denominator==1
        counts[0]+=1
# ring Q[X,Y]/(X^m,Y^k), (X+Y)^h. Exact basis expansion.
for m,k in product(range(1,13),repeat=2):
    for h in range(m+k+1):
        coeffs={(i,h-i):comb(h,i) for i in range(h+1) if i<m and h-i<k}
        assert (not coeffs)==(h>=m+k-1)
        counts[1]+=1
# node-length comparison pointwise on shell, rational normalized log p=1.
for p,j,r,t,u in product((2,3,5,7),range(-3,4),(Q(3,2),Q(7,4)),range(1,5),range(1,5)):
    s=Q(p)**j*r
    g=Q(p)**(-j)
    for shift in range(-3,4):
        g2=Q(p)**(-shift)
        assert t*u*min(g,g2)/r**2<=Q(t*u)/(s*r)
        counts[2]+=1
# rational choice of common digit count for two station tags on a common bar;
# m_i=nt_i, H_i=n l rho, g_i positive; all tested exactly.
for m1,m2,g1,g2,H in product(range(1,6),range(1,6),(Q(1,3),Q(2,3),Q(1),Q(3)),(Q(1,3),Q(2,3),Q(1),Q(3)),(Q(1,2),Q(1),Q(7,3),Q(5))):
    h=max(m1-1+ceil(H/g1),m2-1+ceil(H/g2))
    for m,g in ((m1,g1),(m2,g2)):
        assert all(i>=m or (h-i)*g>=H for i in range(h+1))
    counts[3]+=1
print(counts,sum(counts))
```

Observed exit 0: [4352, 2016, 6272, 1600] 14240; zero numerical rounding error; no Lean run. No finite arithmetic tests imply the existence of the joint legal families.

## Disposition / next

Reconstructed the implications of Theorem 3.80 under stated conditions, including explicit rounding errors, stronger binomial annihilation bound, short-band degree cap continuity and twist slope proof. Verified cited local hypotheses and a historical Witt-ring dependency; nothing here establishes the actual legal score realization. Next §3.7.6 p.106 onward, Theorem 3.82 (p.107), coding and selection for the actual mixture, token levels and fixed hot queries. Actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap. No changes to historical baseline, other repositories, public publication or spending.
