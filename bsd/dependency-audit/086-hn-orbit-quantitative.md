# 086 — HN orbit defects, graded transport and osculating degree

Date: 2026-12-25 (America/Chicago). Continuation of audit 085, not a restart. Status: **conditional reconstruction plus independent elementary lemmas**, not independent verification of BSD. No change to dated pre-2026-12-19 baseline.

## Provenance and dependencies

Read charter, audit 085 (blob a6e81beb4e13569b2fa4c0d621edf9048a27f0fc), and current research log (a61fc55a391bce86fe28fd6184945817b9824796). Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Its Example 3.72 uses maximization of degree minus slope times length in a legal family; bibliography [11] cites Cornut. The upload does not by itself establish attainment or the candidate spectral/HN interface. No conflation of manuscript and auxiliary candidate.

Newer candidate read at public lsernau/abc-lean commit [6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), under src/New/ModP/:
- SpectralMeasure/Orbit/Subspaces.lean, blob 92f9cc5725485375e51219751e33a9e5593f51e6, lines 134–229, 241–455: signed flat family, existence, graded transport, valuation and translation.
- SpectralMeasure/Orbit/Splitting.lean, f0ed314d462f59dc7142764db152a4d312ab9ffc, lines 97–152, 159–255, 285–376: endpoint inequality, contraction, fixed condition, contact, pullback and composition.
- ParabolicBundle/HNFiltration/FullContact.lean, db949ff697e194b0368a953a3c2c6f9861375046, 134–151, 157–205; ParabolicBundle/HNFiltration/Basic.lean, 5d928805f3ec2ac5f0e7046cea734053bb286289, 189–247, 572–584; ParabolicBundle/LocalParabolicDegree.lean, 292768f4933f4fb97e49102fb287ad392f321a61, 77–96, 107–145; ParabolicBundle/ParabolicDegree.lean, 662b098b4bc9b655c7d454a5fbf9a1581fbb2269, 66–72; src/Lib/CatZero/Gradient.lean, db6d327b3ed94970cb5e47b697ecc348aeb4a2ed, 80–96; Plane/Superadditivity.lean, 64b63f9c99978f5d748c4e9b274885a9c00cc7b9 (norm superadditivity statement).
- SpectralMeasure/OsculatingCurve.lean, 378b1366e39632d3d6cd2a9eafffdce7f5b2276f, 71–214, 499–667: profile product, interlace, degree weight, local contact and final inequality.

Historical references kept separately: C. Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2) (2018), 3–49, DOI [10.5802/cml.49](https://cml.centre-mersenne.org/item/CML_2018__10_2_3_0/), [arXiv:1703.08047](https://arxiv.org/abs/1703.08047). Publisher abstract confirms finite-length modular lattice buildings and a **sufficient** tensor-compatibility criterion, not the candidate infinite completed cone assertion. Berg and Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geom. Dedicata 133 (2008), 195–218, [DOI 10.1007/s10711-008-9243-3](https://doi.org/10.1007/s10711-008-9243-3), [university metadata and abstract](https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/): CAT(0) quadrilateral cosine bound for geodesically connected spaces, not automatic for the candidate pairing without its construction. Both published before cutoff; abstract-level check, not verification of every lemma. Stacks Project [Tag 09E4](https://stacks.math.columbia.edu/tag/09E4) defines ramification via the exponent on a uniformizer for an injective local DVR map. Living reference accessed this run, not a date-pinned baseline; elementary proof below needs no citation.

## 1. Quantify the orbit defect (conditional on candidate HN axioms)

Write η for the HN of (n.down,y,n.up) at (0,1,∞), d for its finite degree, r=||η||, R=||y||, y1=η(1), and C0,C1,C∞ for its respective local terms. Assumptions: endpoint-only HN is zero for opposite splittings; variational gradient inequality P(ξ)≤<η,ξ> on admissible finite-degree cone and P(η)≥r²; constant norm of HN fibres; local terms bounded by the fibre pairing and norm products; cone distance identity. These are candidate interfaces, not axioms imported from the classical papers. Endpoint-only inequality gives C0+C∞≤d. Put Δ=d−C0−C∞≥0. Evaluating the gradient inequality at η implies P(η)=r², then exactly
    Δ=C1−r²,  0≤Δ≤r(R−r),  r≤R.
Indeed C1≤rR, and r=0 poses no division. Consequently
    dist(y,y1)²=R²+r²−2<y,y1>≤R²−r²−2Δ.
In particular r=R iff y1=y (constant norm required), and Δ=0 then. The reverse implication Δ=0⇒r=R does not follow from these inequalities alone. This records the two defects separately (length/endpoint), not merely an orbit assertion.

## 2. Approximate composition and ramification

For k≥1 and units t,s over the algebraic closure of F_p, t≠1, let y'=η(t), φ(u)=t u^k, ξ=φ*η, N=k n. At t off the three marks, FullContact 138–151 applies with two finite marks and factor 1 (2≤2) without requiring HasOrbit; local term of y' is r² by the upper bound. At 0,1,∞ the lower multiplicities k,1,k suffice. Pullback preserves norm r, is finite-degree, and degree ≤k d. The pullback inequality gives P_new(ξ)≥r²−kΔ. Let b be HN for (N.down,y',N.up). Then ||b||≤||y'||=r and <b,ξ>≥P_new(ξ). Thus
    dist(b,ξ)²≤2kΔ≤2k r(R−r)≤k(R²−r²).
Fibre contraction and fibre-pullback identity imply
    dist(N_s(n_t(y)), n_(t s^k)(y))≤sqrt(2kΔ),
where n_t denotes n.orbitMap t and N_s denotes N.orbitMap s. This is an explicit error bound in the cone metric, not an approximate equality of classical matrices. For t=1, use the mixed local degree inequality (LocalParabolicDegree 80–85 with comparison bundle zero, whose local term vanishes) to obtain C_1(y1,η)≥r²+Δ−r dist(y,y1); the same calculation yields dist(b,ξ)²≤2[(k−1)Δ+r dist(y,y1)]. For HasOrbit these bounds are zero for all t. For k=0 the zero splitting fixes the input, so the original composition is exact. No estimate assumes unproved general HasOrbit.

Correction to informal Splitting line 343: multiplicities are not always k,1,k; the middle one is p^e when k=p^e m, p∤m. In local parameter z=u−1, t((1+z)^k−1)=t((1+z^{p^e})^m−1), whose first nonzero coefficient is tm at z^{p^e}. At 0 and ∞ the valuations are k (use reciprocal parameter at ∞). In particular inseparable k=p gives middle multiplicity p, not 1. The formal inequality on line 349 only asks for a lower bound of 1, so this is a comment-level correction, not a counterexample to the proof. The degree of this rational function is k (coprime numerator and denominator), regardless of inseparability.

For commuting splittings n,n' whose sum exists as in Splitting 291–311, retain the superadditivity inequality before replacing the two norms by R. Opposite endpoint cross-products cancel because n splits both endpoints of n'; the common middle y contributes the subtracted R². Therefore r_sum²≥r_n²+r_n'²−R². With D_n=R²−r_n², D_sum≤D_n+D_n'. In a compatible flat family this iterates over any finite list by induction; dist(y, sum.orbitMap 1 y)≤sqrt(ΣD_i). This uses the candidate superadditivity theorem, not merely cone convexity.

## 3. Fixed-domain lattice and graded transport (conditional)

The candidate uses nonnegative digit weights, represents the negative endpoint by (ρ−a)−ρ for a common bound ρ, and cancels the opposite constant information filtration. Signed flatness makes the bound choice irrelevant and gives additive splittings. Subspaces 265–300: add ρ to the middle-output family, use monotonicity with the zero middle and the upper digit family, subtract the constant, and apply representability of self-absorbing families below the top. This assumes the family order and representation lemmas. The mass identity preserves val even if the HN norm shortens; these are distinct quantities.

For an equal-degree matrix the endpoints compare entry-by-entry, so monotone fibre functoriality transports inclusions in both directions (335–349); adjunction yields exact image/preimage transport on reversible translates (395–407). Given x→y and y→x by inverse unit, the meets translate by monotonicity + strict order detection by val (409–418). New dual argument: N_t(x∨x')≥y∨y' and N_(t^-1)(y∨y')≥x∨x'; the two inequalities force equalities since val is preserved and strictly increases on strict inclusion. At t=1 this establishes closure of the HasOrbit domain under finite nonempty joins and meets; top and bottom are fixed by strict valuation and preservation (or digit representation). For k=1 exact composition shows that translated points have HasOrbit (take s=1), inverse map is N_(t^-1), and hence N_t is a lattice automorphism of *that domain only*; preserves v(x∨x')−v(x∧x'), where defined. This is not a claim of automorphism of all subspaces, nor a substitute for the represented module or Teichmüller action.

## 4. Elementary degree bound for the osculating profile

This part is independent of HN. At fixed μ and for one polynomial with orders l=0..r, let a_lj≥0 be supported on 0≤j<n, with adjacent rows interlaced: a_lj≥a_(l+1,j)≥a_(l,j+1) (zero tail). Then
    Σ_l (r−2l) a_lj = Σ_(l<r) (l+1)(r−l)(a_lj−a_(l+1,j)).
Proof: boundary weights r and −r, and interior coefficient (l+1)(r−l)−l(r−l+1)=r−2l. Consequently each summand is nonnegative. Also for each l<r the sum over j of adjacent row gaps is ≤Σ_j(a_lj−a_(l,j+1))=a_l0. Combining and integrating with Lebesgue dμ gives the exact algebraic bounds
    0≤B≤Σ_(l<r)(l+1)(r−l)∫a_l0 dμ≤binom(r+2,3)∫a_00 dμ.
Sum over polynomials for the full B in OsculatingCurve 199. Assumptions: integrable profiles (finite digit support and bounded parameter interval suffice with bounded weights); r=0 gives zero. No additional n multiplier is needed. Sharp for n≥r>0: a_lj=1 if j<r−l, else 0 (multiply by any nonnegative integrable function of μ supported in the window to meet the support condition). Each row gap accounts for exactly one digit, and all first digits except the last are one, so B=binom(r+2,3) times the integral of that function. This is an upper estimate for the algebraic expression, not proof that the geometric degree always equals it.

Conditional geometric implication: OsculatingCurve 499–533 tests a split weight c=a+d∘rev after chart change, adds b=l·parameter (so a+b rises), uses the lower profile-inner bound and exact rising inner product, then subtracts that b term via the torus bound. Lines 540–555 scale the forcing decomposition, 560–575 specialize to a=A,d=0 with small A and obtain exact prescribed fibres by the norm equality criterion. Lines 581–610 bound degree by endpoint terms; reversing the profile in the ∞ fibre produces (r−2l) times its Lebesgue weights (not dμ/μ). Lines 625–667 scale A into the small box, use local contacts and the degree bound together as a test against the HN gradient, then compare global with fibre pairing. This is a coherent implication chain conditional on the Taylor-profile/chart/orbit lemmas (not all yet reconstructed). Distinct residues, positivity of h and n, interlacing, support and the forcing decomposition are indispensable hypotheses. The independent bound above can replace the degree penalty by a larger explicit nonnegative penalty but does not prove the missing geometric identities.

## 5. Exact reproducible checks

Python 3.12.16, no dependencies, no cryptographic targets. Exhaustive antitone/interlaced arrays at r=0..3, n=1..3, entries 0..2; finite coefficient calculations at p=2,3,5,7, k=1..30 and t∈F_p^×. Ran locally:
    interlaced arrays, sharpness examples, ramification cases: [472, 6, 390]
Exact integers; zero rounding error; do not extrapolate tests to abstract HN.

```python
from itertools import combinations_with_replacement,product
from math import comb
counts=[0,0,0]
for r,n in product(range(4),range(1,4)):
    rows=[tuple(reversed(x)) for x in combinations_with_replacement(range(3),n)]
    for a in product(rows,repeat=r+1):
        if not all(a[l][j]>=a[l+1][j]>=(a[l][j+1] if j+1<n else 0)
                   for l in range(r) for j in range(n)): continue
        direct=sum((r-2*l)*sum(a[l]) for l in range(r+1))
        gaps=sum((l+1)*(r-l)*sum(a[l][j]-a[l+1][j] for j in range(n)) for l in range(r))
        bound=sum((l+1)*(r-l)*a[l][0] for l in range(r))
        assert 0<=direct==gaps<=bound<=comb(r+2,3)*a[0][0]
        counts[0]+=1
    if n>=r and r:
        a=[[int(j<r-l) for j in range(n)] for l in range(r+1)]
        assert sum((r-2*l)*sum(a[l]) for l in range(r+1))==comb(r+2,3)
        counts[1]+=1
for p,k in product((2,3,5,7),range(1,31)):
    q=1;m=k
    while m%p==0:q*=p;m//=p
    for t in range(1,p):
        coeff=[t*comb(k,j)%p for j in range(1,k+1)]
        assert next(j for j,c in enumerate(coeff,1) if c)==q
        assert coeff[q-1]==t*m%p
        counts[2]+=1
print("interlaced arrays, sharpness examples, ramification cases:",counts)
```

## Status and next obligation

Elementary telescoping, sharpness and ramification proof complete; orbit estimates and lattice transport conditional on named source interfaces. No Lean/lake executable in this environment, no kernel validation or axiom census. No proof that the manuscript's non-tree seed, ERH or BSD holds, and no decisive global contradiction shown. Next: reconstruct OsculatingCurve Taylor-profile comparison and chart/orbit transformation (roughly lines 215–498), in particular which interlacing/smallness conditions make the graph of the translation exact; then inspect downstream use of the HN-fibre inequality in the global comparison. Keep the manuscript and candidate dependency chains separate. 
