# Audit 084 — Spectral compatibility, exact staircase shifts, Gram law

Date: 2026-12-25 (Central). Continuation of Audit 083 from main c4e699cd1f85ebb65c5da67cd06e113add63c566; charter, current log and full preceding audit read first. **Conditional mathematical reconstruction plus new abstract lemmas; exact finite toy tests; no Lean kernel execution** (lean/lake unavailable). Repository visibility checked private.

## Provenance

Uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf rehashed: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Theorem 1.1 (p. 1) is the universal rank equality claim; introduction invokes arithmetic tensor geometry [66, Theorem 5.8], [67, Theorem 1.3]. This audit verifies a bounded part of the candidate digit dependency, not that rank claim.

**Historical baseline through 2026-12-18, separate from the candidate:**
- J. Binder, *Tate’s Thesis on Zeta Functions on Number Fields*, University of Chicago REU 2009, §3.4 Proposition 3.8, p. 8, https://math.uchicago.edu/~may/VIGRE/VIGRE2009/REUPapers/Binder.pdf . Checked multiplicative invariance of dx/|x| on nonzero real numbers; on positive reals this is dx/x. The normalization below is explicitly the pushforward of Lebesgue measure under exp.
- Carnegie Mellon University, *Lecture Notes on Measure Theory*, 2022–23, Theorems 9.2 and 9.5 (Tonelli and layer cake), p. 18, https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/720-measure/pdfs/measure-tablet.pdf . Checked hypotheses of nonnegative product-measurable integrands and the nonnegative layer formula. Here all measures involved are sigma-finite and the profile products integrable by boundedness on a finite period.
Baseline files untouched.

**New-claim source**: public lsernau/abc-lean pin 6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Files read:
- src/New/ModP/SpectralMeasure/Defs.lean blob a188054f34280da56e04f2cbfc0858399f4a4c39 lines 64–290 (torsion, staircase, filtration construction).
- src/New/ModP/SpectralMeasure/Main.lean blob c07c4e82beddc816e365632fd2e15393d3662891 lines 105–137.
- src/New/ModP/SpectralMeasure/Laws.lean blob 1685cddcb6af7be048cf78162816147749bc1d7a lines 53–227.
- src/New/ModP/SpectralMeasure/ResidueReduction.lean blob 8ccfc65f33903f6db1ab19a181e3fd61048b6ad1 lines 19–49.
- src/New/ModP/DigitProfile/Basic.lean blob de49a0f528ae3d9fa03ac4c19473018b2abc62a1 (antitone profiles, truncation).
- src/Lib/Analysis/Integral/Profile.lean blob e7fcbc389d6a3e87d88894c6e26b3c941dd0c7b8 lines 28–105, 179–259.
- src/New/ModP/Arc/ArcPart.lean blob 1dcdcba847d06ed56dbb99fc109f895a83adf52a lines 63–75, 238–279.
- src/New/ModP/Family/Indicator.lean blob fbf6e1f0ae6498623dbf2b08eaf72a3aa5746e38 lines 209–280, 344–360; Family/Steps.lean blob 89d69eea9b563c2dd121d17fd53004693ef1931d lines 253–319, 340–end.

## 1. Period pushforward and exact restriction/torsion

Assume the Gaussian model and complete metric modular indicator lattice with strictly increasing modular valuation v, zero bottom, rank-nullity for restrictions, continuity and adjoints, the arc/outerPart identities of 083, and step calculus (positive thresholds commute with restriction and kernels; threshold reconstruction/uniqueness; layer formula). These are conditional interfaces, not supplied by ordinary finite groups. Fix prime p, h>0, n>=0. Put J=(1/h,p/h], m(dμ)=1_J dμ/μ and ℓ(U)=m(U). Let E_n(U) denote part n U. This is a bounded lattice homomorphism for measurable U with v(E_n(U))=nℓ(U).

Explicit pushforward: u↦p^u/h=exp(u log p−log h) maps (0,1] bijectively to J. Since log p>0, log p·du becomes Lebesgue measure on (−log h,log p−log h] and then exp-pushforward m. The singleton u=0 has zero measure, so using [0,1] is equivalent. This establishes the candidate normalization for all measurable U, not merely intervals; total mass log p. Finite measure justifies ordinary real-valued masses, not an unrestricted ENNReal-to-real conversion. h=0 is excluded for this construction.

For g: Z/p^n→Z/p^k (k≤n) the reduction is onto, every fibre p^(n−k); kernel p^k(Z/p^n). Contravariant restriction R_g maps indicators from k to n; balanced g preserves v (Indicator 359). Any homomorphism has R_g(e_k(s,t))≤e_n(s,t) by fixed-point preservation. For any eligible bound b for outerPart at n, its right-adjoint preimage is eligible at k, so R_g(outerPart_k(U))≤b; meeting over b proves compatibility. This also handles arbitrary homomorphisms between exponents, not just reductions. For θ>0, s=log_p θ, the parameter half-line hμ≥θ pulls back to u≥s; 083's killed-step identity gives Defs 141–143. No ambiguity from endpoints.

Write D=p⋆, D^j=p^j⋆, T_k=preimage(0,p^k). Defs 70–77 requires exactness of multiplication/reduction and the candidate family kernel/comap identity: T_k=R_g(1_k). (Ordinary integer exactness alone does not prove the family identity.) Let K_k(U)=E_n(U)∧T_k. R_g(E_k(U))∨R_g(E_k(U^c))=T_k. First summand lies in E_n(U); second meets E_n(U) in 0 by complement and compatibility. Modularity gives
K_k(U)=R_g(E_k(U)), v(K_k(U))=kℓ(U).
Thus exact torsion equality holds, not merely one-sided reduction compatibility. For j+k≤n, D^j K_(j+k)(U)≤K_k(U), since D is contracting and D^kD^j kills that input. The kernel of D^j on K_(j+k)(U) is exactly K_j(U), as T_j≤T_(j+k). Rank-nullity then gives image valuation kℓ(U); strictness proves equality. This slightly simplifies the source's lower-bound argument (Defs 172–183). For k≥n the torsion is all E_n(U); n=0 is the trivial lattice. No finite-character realization of all real masses is asserted.

## 2. General staircase and new exact image/kernel formulas

Let L_n(U)=meet_i preimage(E_n(U_i),p^i), for any sequence of measurable sets. By adjunction X≤L iff D^i X≤E_n(U_i) for every i. Indices i≥n are vacuous since D^n=0. Meet of staircases equals staircase of componentwise intersections (right adjoints preserve meets).

**New prefix lemma, without antitonicity:** put V_i=intersection_{0≤j≤i} U_j. Then L_n(U)=L_n(V). If X satisfies U, D^i X≤D^j X for j≤i (contracting D), hence D^i X≤intersection of E_n(U_j)=E_n(V_i). Reverse follows V_i⊆U_i. Thus no formula summing raw nonnested sets is valid in general. Example n=2 with U_0=empty and U_1=J: L=0 although ℓ(U_1)=log p>0.

For antitone V_i, L=L_n(V). For k<n, D^k L≤E_n(V_k). Conversely K_(k+1)(V_k)≤L, since its i-th image for i≤k lies in E_n(V_k)≤E_n(V_i), and for i>k is zero. Taking D^k gives K_1(V_k)≤D^k L by exact torsion freeness in §1. Thus (D^k L)∧T_1=K_1(V_k). Rank-nullity yields
v(D^k L)−v(D^(k+1)L)=ℓ(V_k).
Telescoping to D^n L=0 gives v(D^k L)=sum_{i=k}^{n−1}ℓ(V_i) for k≤n, zero for k≥n. This reconstructs Defs 225–248 and all intermediate dimensions.

**New exact shift lemma:** for k≤n define W_i=V_(i+k) if i<n−k, empty otherwise. Then D^k L_n(U)=L_n(W). Inclusion follows from composition D^iD^k and D^n=0. W antitone, so by the formula both valuations equal sum_{j=k}^{n−1}ℓ(V_j); strict valuation proves equality. For k≥n image=0. The zero tail is essential even when the input has an arbitrary continuation beyond n. For example at n=1, k=1 the image must vanish even if all original U_i=J.

**New exact kernel lemma:** L_n(U)∧T_k=L_n(V_0,...,V_{k−1},empty,...), truncating at min(k,n). This is immediate from adjunction: killed at level k means higher conditions vacuous; conversely an empty set at k forces D^k=0. The zero/nonzero threshold at an absent digit is not used at θ=0. Consequently kernel valuation is sum_{i<min(k,n)}ℓ(V_i). These are exact abstract statements, not analogies.

## 3. Digit family existence and Gram law

Profiles a_i: R→[0,∞) bounded measurable, pointwise antitone in i (hence common bound ||a_0||_∞ pointwise). Let U_i(θ)={a_i≥θ}. Their staircases Z(θ) decrease; at zero Z=top; above bound Z=bottom. For θ>0, as t increases to θ the sets U_i(t) decrease to U_i(θ), explicitly retaining equality at θ. Finite measure and continuity from above give convergence of ℓ for the finite sum. For nested Z(t)≥Z(θ), indicator distance v(Z(t))−v(Z(θ)) tends to zero. At θ=0 there is no approach from positive left in the nonnegative domain. The Steps.exists_step_eq construction thus produces self-absorbing ζ_n(a), unique by equality of positive steps. The raw profile is not determined by the family outside the period or beyond digit n−1.

With bounded profiles a,b, source Steps 270–276 gives the cone inner product as double integral of val(meet of positive steps). By §2 the meet is the staircase of U_i(t)∩V_i(s); these sets are antitone in digit. Therefore integrand is sum_i m{a_i≥t,b_i≥s}. Tonelli applied to the nonnegative measurable rectangle indicators on J×(0,∞)^2 yields
⟪ζ_n(a),ζ_n(b)⟫=sum_{i<n} integral_J a_i b_i dm.
At each μ the t,s rectangle has area a_i(μ)b_i(μ), unaffected by including upper endpoints. Absolute finiteness follows from n(log p) A B when A,B bound the profiles; no unlicensed exchange of signed or divergent integrals. Laws 192–214 uses cone equality from the three inner-product identities for additivity and the two norm identities for homogeneity, conditional on that cone's axioms. Not a general claim that conic addition of arbitrary families is linear.

The cone distance formula gives exact distance squared=sum_i integral_J (a_i−b_i)^2 dm. Thus equality of families is equivalent to equality m-almost everywhere in each of the first n digits, rather than pointwise equality. Quantitative approximation: for δ>0 choose a'_i=δ floor(a_i/δ), measurable, bounded, antitone. Then d(ζ(a),ζ(a'))≤δ sqrt(n log p). The error is at most A-independent δ for each coordinate; rounding does not change ordering. For similarly rounded b', the Gram deficit is nonnegative and ≤n(log p)δ(A+B), since a b−a'b'=(a−a')b+a'(b−b'). For n fixed this certifies finite bounded-profile simple-function approximations, not a uniform-in-n error tending to zero without δ shrinking.

## 4. Exact family shift and almost-everywhere converse to shear

For k≥0 define shifted/truncated profile a^[k]_i=a_(i+k) for i+k<n, else 0. It remains antitone and bounded. At positive θ the superlevels are exactly W_i in §2. Steps 340–350 says restriction commutes with positive steps, and Steps 296–306 gives uniqueness. Hence
restrict(p^k) ζ_n(a)=ζ_n(a^[k]).
Similarly kernel(p^k) ζ_n(a)=ζ_n(a truncated to first min(k,n) digits), by step_kernel and the exact kernel lemma. This generalizes the constant-low-digit versions in Laws 98–140. The maps on characters are contravariant to multiplication on the finite group; the digit index shift is downward, not upward. It does not equate ordinary p-adic carries with independent coordinates.

For positive θ, comparing two staircases of nested sets V_i,W_i, inclusion implies equality of first staircase and its meet with second. Comparing valuations gives sum_i ℓ(V_i\W_i)=0, hence each difference null. Conversely if each such difference null, the same mass identity and monotonicity of meet prove inclusion. The source step order (Steps 308–315 and LeAlong.step) now gives the exact criterion:
ζ_n(a) ≤_{p^k} ζ_n(c) iff a_(i+k)≤c_i m-a.e. for every i+k<n.
For necessity apply step inclusion at each positive rational θ and remove the union of the finitely/countably many exceptional null sets. Any point where a_(i+k)>c_i admits a strictly positive rational threshold between them. For sufficiency use the common null set at every real θ and the staircase inclusion criterion. Pointwise condition in Laws 53–61 is sufficient but not necessary. The converse to monotonicity therefore holds modulo null sets, not pointwise on R. In particular the identity restriction (k=0) recovers exact a.e. order in the first n digits.

Quantitative variant: meet of two digit families (along id) equals ζ of pointwise min by step_meetAlong, staircase meets and uniqueness. After applying the exact shift, squared distance from shifted family to its meet with ζ(c) equals sum_{i+k<n} integral_J max(a_(i+k)−c_i,0)^2 dm. This is a nonnegative exact obstruction certificate for the shear order, vanishing precisely under the stated a.e. criterion.

## 5. Ordinary finite checks

Test only toy modules (Z/p^n)^2 with a two-atom parameter space, where v=log_p cardinality, not the continuum Gaussian construction. Exhaust all 4^n sequences of atom subsets for p=2,3 and n=0..3; compare literal group-element images/kernels, cardinality, prefix staircase, reduction identity. Exact rational finite-atomic rectangle integration uses masses 1/3,2/3 and weights multiples of 1/3 in two antitone digits. Results: 170 staircase checks, 796 image, 796 kernel, 2,504 reduction checks (repetitions across profiles counted, not independent examples), and 10,000 ordered profile-pair Gram/metric checks; all passed. Standard-library Python 3:

```python
from itertools import product
from fractions import Fraction as F

counts=[0,0,0,0]
X=range(2)
for p in (2,3):
    for n in range(4):
        q=p**n
        G=list(product(range(q),repeat=2))
        D=lambda x,k: tuple((p**k*a)%q for a in x)
        E=lambda U: {x for x in G if all(x[j]==0 for j in X if j not in U)}
        masks=[{j for j in X if mask>>j&1} for mask in range(4)]
        for U in product(masks,repeat=n):
            def L(U):
                return {x for x in G if all(all(D(x,i)[j]==0 for j in X if j not in V) for i,V in enumerate(U))}
            A=L(U)
            V=[set(X).intersection(*U[:i+1]) for i in range(n)]
            assert A==L(V) and len(A)==p**sum(map(len,V))
            counts[0]+=1
            for k in range(n+2):
                W=V[k:]+[set()]*min(k,n)
                assert {D(x,k) for x in A}==L(W)
                counts[1]+=1
                K={x for x in A if D(x,k)==(0,0)}
                W=V[:k]+[set()]*max(0,n-k)
                assert K==L(W)
                counts[2]+=1
            for k in range(n+1):
                for U0 in masks:
                    B=E(U0)
                    image={tuple(p**(n-k)*xj for xj in x) for x in product(range(p**k),repeat=2) if all(x[j]==0 for j in X if j not in U0)}
                    assert image=={x for x in B if D(x,k)==(0,0)}
                    counts[3]+=1

# Exact finite-atomic analogue of layer cake / Gram and metric.
weights=[F(1,3),F(2,3)]
columns=[(F(i,3),F(j,3)) for i in range(4) for j in range(i+1)]
profiles=list(product(columns,repeat=2))
g=0
for a,b in product(profiles,repeat=2):
    def pair(a,b):
        return sum(weights[j]*a[j][i]*b[j][i] for j in X for i in range(2))
    # positive thresholds in units 1/3; integrate over rectangles
    s=sum(weights[j]*F(1,9) for j in X for i in range(2)
          for t in range(1,4) for u in range(1,4)
          if a[j][i]>=F(t,3) and b[j][i]>=F(u,3))
    assert s==pair(a,b)
    assert pair(a,a)+pair(b,b)-2*s==sum(weights[j]*(a[j][i]-b[j][i])**2 for j in X for i in range(2))
    g+=1
print('staircase, image, kernel, reduction:',counts,'Gram+metric:',g)
```

Limitations: finite example has only discrete dimensions; cannot establish existence of continuous-spectrum indicator or Gaussian models. No cryptographic target, key computation, paid services or external computation.

## Disposition

Conditional spectral existence packaging, reduction-torsion identity, full staircase mass and exact arbitrary-profile shift/kernel, Gram and a.e. converse established from the listed interfaces. No decisive global gap identified; no Lean kernel run. Next: Laws 159–185 saturation compatibility at π=p^(n−1), then Orbit.Lines/Characters Teichmuller/Witt extension, retaining the source's saturation-idempotence and cone assumptions. Non-tree seed, ERH and BSD rank equality independently unestablished. Historical baseline unchanged.
