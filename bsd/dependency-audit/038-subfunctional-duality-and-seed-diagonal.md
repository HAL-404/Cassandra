# 038 — Subfunctional duality and the non-tree seed diagonal
2026-12-22 | Continuation of 037 | Addison James / Cassandra independent BSD reproducibility

Read RESEARCH_CHARTER.md, current December 22 log, audit 037 and relevant audit 036. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Its Theorem 1.1 is rank equality; this is an indirect analytic dependency, not a proof of that theorem. Historical baseline unchanged. No cryptographic application developed.

## 1. Source statements and provenance

All candidate Lean paths are pinned at [revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16).

- src/New/Seed/Tensor/Functional.lean (2e08247811e179e559ff15815c1ae2f38b7cc198), 55–90 asymptotic monotonicity/closure, 113–117 multiplicative functionals, 355 HasNonTreeFunctional.
- src/New/Seed/Tensor/Duality.lean (99ff89ceddc5c6f75d6bb43ba14e7e2ca98a9b0c), 62–76 wire bounds suffice, 85–110 infimum, 120–126 power equality, 131–156 translation, 163–211 Hahn–Banach type extremal extension, 226–245 strict separation, 252–262 extension along additive map.
- src/New/Seed/Tensor/AsymptoticRestriction.lean, 121 finite witness, 134 trans_add, 216 add_right, 244 trans, 293 isAsympRestriction_zero_nsmul, 302 IsAsympRestriction.add.
- src/New/Model/Geodesic/RandomPoint.lean (b49e7b5570019f5434fd71b9307dec09309ac7e7), 47–77 common outcome projection; 141–206 mean extension; 221–268 geodesic construction.
- src/New/Seed/Main.lean (8022616a73f5cf2a9b8df1010061312ce08728ed), 95–109 iteration, 116–119 seed contradiction; src/New/Seed/Uncrossing/ThinCycles.lean (caefe1c7fbb80a9fe3cb1e98e5acbaf995fbb227), 75–104 the only four-point input, 115,161,226 further network and approximation results.
- src/New/Seed/VertexReduction/Defs.lean (fd15d89ea6a834035d1ddd290141ca0ea0b043e1), 80–100 model assumptions, 121–147 budget, 181–188 quantifiers; src/New/Seed/VertexReduction/Main.lean (27be1bb0be121795dd4b9cf6b3acb28208d2c1ec), 43–74 port cap, 83–117 reduction.
- src/New/Seed/Diagonalization/NoVertexReduction.lean (bdc51157a38ae04966b922d53e8788c9a7610863), 96–104 circle contradiction, 116–177 two reductions, 186–216 growth scale.

Historical literature checked separately: Wigderson and Zuiddam, *Asymptotic spectra: Theory, applications and extensions*, [Oct 24, 2023 draft](https://www.math.ias.edu/~avi/PUBLICATIONS/WigdersonZu_Final_Draft_Oct2023.pdf), Theorems 3.22 and 4.16 (the latter requires a semiring homomorphism that is an order embedding between Strassen preorders; spectral-point restrictions are surjective). Tobias Fritz, *Abstract Vergleichsstellensätze for preordered semifields and semirings I*, [arXiv:2003.13835](https://arxiv.org/pdf/2003.13835), Theorem 7.15 (preordered semiring, 1≥0, power-universal element, nonzero elements; real and tropical monotone homomorphisms test asymptotic comparison). Neither theorem by itself licenses replacing the candidate's monoid/log-bound relation with ordinary semiring order. Below is a direct reconstruction from the candidate's abstract relation properties, not an invocation of a stronger unidentified theorem.

## 2. Abstract extension and separation — independent proof under explicit axioms

Let S be an additive commutative monoid; write R((a,x),B) for a bound implication with B⊆S×R. Assume reflexivity/membership, right-set monotonicity, transitive substitution, upward target log monotonicity, finite witnesses, translation of all pairs by a common pair (d,z), addition of two bound relations, and the root rule R((a,x),{(0,0),(na,nx)}) for n≥1. These map to the preceding candidate source lines. We do not certify the underlying tensor-hull construction here.

Call g:S→[0,∞) admissible when, for every R((a,x),B), g(b)≤exp y for all (b,y)∈B implies g(a)≤exp x. It is enough to check finite antecedents with strict bounds: shift every log bound by ε>0 using the common pair (0,ε), extract a finite witness, apply strict-bound admissibility and send ε→0. This proves pointwise closedness of admissibility even for nets: finitely many strict inequalities hold eventually and intersect; pass the target inequality to the limit. It also proves the scaled implication with common multiplier r≥0: apply common log shift log(r+ε), then ε→0, including r=0. Without finite witnesses, closure of an infinite antecedent is not automatic: on coordinates (b_i) and target a, require “if g(b_i)≤1 for every i then g(a)≤1.” The sequence g_n(a)=2, g_n(b_n)=2, g_n(b_i)=1 for i≠n satisfies the implication but its pointwise limit does not.

Call an admissible g a subfunctional if g(0)≤1 and g(a+b)≤g(a)g(b). The root rule gives g(na)=g(a)^n: for any positive v>g(na), put x=log(v)/n; apply the root rule since g(0)≤1, obtaining g(a)^n≤v. Let v decrease to g(na); submultiplicativity gives the opposite inequality. This covers g(na)=0. Root closure is substantive: on N, g(n)=1+n is submultiplicative and g(0)=1, but no multiplicative h≤g can have h(1)≥2 (h(3)≥8>4). Submultiplicativity alone is not enough.

For d∈S and r>0 with g(d)≤r, define
    T_{d,r}g(b)=inf_{n≥0} g(b+nd)/r^n.
The sequence decreases by submultiplicativity; the limit is nonnegative and ≤g(b). Each finite-n function is admissible by common-factor translation and the scaled implication with multiplier r^n. Closedness yields admissibility of the limit. Its product inequality follows from the index 2n:
    T g(b+c) ≤ g(b+c+2nd)/r^(2n)
                  ≤ [g(b+nd)/r^n][g(c+nd)/r^n].
Send n→∞; T g(0)≤1. Thus T preserves subfunctionals, without dividing by zero.

**Extension theorem.** Let c be a subfunctional, i:M→S an additive monoid map, χ:M→[0,∞) a multiplicative character (χ(0)=1), a∈S, t>0, and suppose
    c(i(e))≤χ(e),   tχ(e)≤c(a+i(e))  for all e∈M.
The set of subfunctionals φ≤c with the same lower bound is nonempty (c itself), closed in the compact product ∏_{b∈S}[0,c(b)], and has a pointwise minimal element. In detail, any descending chain has a lower bound there: intersect the closed sets of elements below each member, using finite intersection property. Zorn applied to the reversed order gives a minimal φ. No countability assumption.

If r≥φ(d)≥0 and tχ(e)r^n≤φ(a+i(e)+nd) for all e,n, translation T_{d,r} preserves all lower bounds for r>0. Minimality forces T=φ, so at n=1, φ(b)r≤φ(b+d). If r=0 this last inequality follows from nonnegativity without translation. First use d=i(e₀), r=χ(e₀); the lower bound and character equation verify the hypothesis with e+n e₀. Hence φ(b+i(e))≥φ(b)χ(e). Also φ(a)≥t>0.

Next whenever φ(nd+a)≥φ(d)^n φ(a) for every n, apply the preceding factor rule with r=φ(d). Indeed the pinned inequality at i(e) bounds φ(a+nd+i(e)) below by φ(a+nd)χ(e)≥tχ(e)φ(d)^n. The power rule first verifies the hypothesis for d=a, proving φ(b+a)=φ(b)φ(a). For an arbitrary d, this established equality and the power rule imply φ(nd+a)=φ(d)^nφ(a) for n≥1 (n=0 trivial). Consequently φ(b+d)=φ(b)φ(d) for every d by submultiplicativity. Since φ(a)>0, φ(0)=1. Then the pinned lower inequality at b=0 and upper bound φ≤c prove φ∘i=χ. We have proved existence of an admissible multiplicative F≤c extending χ with F(a)≥t, including zero-character values. This is an independent abstract argument matching Duality:163–211. It depends essentially on the R axioms, not on unproven non-tree seed.

**Separation application.** For an additive submonoid U⊆S×R assume each b has an implied real bound. Put c(b)=inf{exp x:R((b,x),U)}. It is finite and nonnegative, obeys U and has c(0)≤1; if c(b)<exp x some implied bound strictly smaller than x exists by the definition of infimum, so R((b,x),U). Admissibility follows by transitive substitution from finite strict antecedents; product inequality follows from adding implied bounds with costs approaching their respective infima (positive approximations handle zeros). For a proposed (a,x) not implied, c(a)≥exp x. Apply the extension theorem with M={0}, t=exp x to obtain F obeying U and F(a)≥exp x. Thus universal strict F(a)<exp x implies R((a,x),U). For equations on a submonoid D⊆U take i(e)=e.first, χ(e)=exp(e.second); if no (a,x)+e is implied, the lower bounds in the extension theorem hold for every e∈D. The respective contrapositive proves the translated separation statement. No claim that the infimum bound itself is attained as a relation.

To extend a preexisting functional F₀ along i, assume transported log bounds belong to U and that every implied bound on i(b) is obeyed by F₀(b). Then c(i(b))=F₀(b): both inequalities follow by positive exponential approximation and the strict-infimum criterion. Apply the theorem with a=0,t=1. This recovers the statement of Duality:252, not just existence of a new unrelated functional.

## 3. Conditional random-point geodesics

For the source mean bounds U, finitely many outcomes on each finite tensor leg set ensure a finite maximum of F₀'s evaluated values; choose any positive bound above it. Constant random points transport old bounds. Audit 037's common-coordinate/outcome lemma, conditional on the reposition property, proves that any implied bound on old points is obeyed by F₀. The abstract extension just proved now applies. It supplies G with G restricted along constant-point placements equals F₀ and G(a)≤exp(mean of any log upper bounds of evaluated a). Source uses finite-valued random points on [0,1) and joint rather than independent evaluation of all legs. For wires G-dist≤mean of evaluated distances by positivity of log 2. In particular X_r equals b with probability r, a otherwise; original points embed isometrically. G.dist(a,X_r)≤rD and G.dist(X_r,b)≤(1−r)D where D=F₀.dist(a,b). Triangle gives both equalities. For 0≤r≤s≤1 use the same uniform threshold so G.dist(X_r,X_s)≤(s−r)D; reverse triangle along a yields ≥(s−r)D. Thus the entire path is exactly constant-speed, including D=0. This is stronger than checking a single midpoint. Still conditional on actual tensor admissibility/reposition and not a proof of squared-distance convexity.

## 4. Non-tree seed: identify both branches, audit numerical closure

Negation of HasNonTreeFunctional gives d02+d13≤max(d01+d23,d03+d12) for every candidate F on four points. The functional value of a product of two binary wires is exp((sum of the two distances)log 2); therefore if each opposite-side pair has F≤exp 1, so do the diagonals. With ε>0, strict separation from §2 gives R((diagonal wires,1+ε),U) where U is the monoid of the two side bounds, **provided** U supplies a bound for every class. ThinCycles:81–86 uses the four-edge ring and wire simulation to meet that premise. This is not the same as independently proving the wire simulation, thin-network hull/orthogonality and patch lemma. Read dependent source declarations to delimit the next proof obligations.

VertexReduction defines Rv(g,t₀,t) with the quantifiers: ∀V ∃ c<t ∃cap, ∀I,e,model D₀ with 4I(e+1)<V, ∃model D of size t, ∀ bit inputs x, modular error≤2^(−V) against original at budget gV. The caps precede model and bit inputs; the model may depend on D₀ and copy count but not x. A site has q+χ≥2t⁴; imposing separate upper caps t⁴V on sums of q and χ proves number of sites≤V for t>0 even with signed exponents. Not all configurations with ≤V sites survive. If graph division gives ports≤8*(gV)/G+I(e+1) with gain G≥32g, then ports≤V/2, and cap nV on the extra exponent 2n times ports loses no surviving term. New truncation error≤2^(−V−1) and old error≤2^(−gV)≤2^(−V−1) for g≥2,V≥1. Thus total ≤2^(−V) exactly. Large-t threshold uniform in g₀,t₀ is required for induction over l; Main:95–109 selects threshold for each fixed g, then all l follow since 16^l t≥t. This proves error and budget propagation only, not existence of patch representations or truncation estimate.

Other branch, the diagonal contradiction: in R/Z with nearest-integer norm, for any x,y and shifts α,β,
    ||α+β|| ≤ ||x−y−α|| + ||y−x−β||.
Proof: add the two residues and apply the triangle inequality. It forbids two approximations with respective error ε₁,ε₂ whenever ε₁+ε₂<||α+β||. The source uses α=β=1/4, ε₁=ε₂=1/8; error budget 1/4<1/2. This proves the final contradiction independently; threshold is sharp, as x=0,y=0 has each error 1/4.

The source needs two reductions, not one, because shortened models still need enough sites for their legs. With long=short*σ44, budgets v₁=long*σ43, v₂=short*σ43, verify 4v₂<long when σ44≥5σ43 and v₁≤short*σ45 when σ45≥σ44σ43. The two model constructors require these inequalities plus explicit encoding, evaluator and patch-evaluation hypotheses (NoVertexReduction:131–171). At the second model's table the first approximates x₂+1/4, second approximates x₁+1/4; then circle lemma applies. The fixed g in the contradiction is 2^b where b=96τ1100 for the fixed growth scale τ. Choosing l=b+T+16 after threshold T, z=16^l, t₀=bl, t₁=16zt₀, t₂=16zt₁ gives t₂=16²blz²≤z⁶, since each of 16, b, l≤z. Consequently t₂⁴≤z²⁴≤σ0 where σ_s=(z²⁴)^{τ_s}, σ1100=(2^b)^l=2^{t₀}, σ40 a power of two. The reduction hypothesis can be applied at 16t₀ and 16t₁ with the same l. No quantifier swap. The numerical outer contradiction is valid *if* the internal constructors and the patch approximation branches hold. Their substantive existence proofs remain unverified; in particular this audit does not independently establish the non-tree functional.

## 5. Exact bounded checks
Python 3 standard library, no floating point, no network, no cryptographic data. Test the circle triangle margin on all pairs of a 96-point grid and the stage error bound for V=1..60, g=2..10.
```python
from fractions import Fraction as Q
n=96
norm=lambda j:Q(min(j%n,(-j)%n),n)
count=0
for x in range(n):
    for y in range(n):
        assert norm(y-x-n//4)+norm(x-y-n//4)>=Q(1,2)
        count+=1
print('circle checks',count)
print('sharp',norm(n//4-n//4),norm(-n//4-n//4))
count=0
for V in range(1,61):
    for g in range(2,11):
        assert Q(1,2**(g*V))+Q(1,2**(V+1))<=Q(1,2**V)
        count+=1
print('error budget checks',count)
```
Output: circle checks 9216; sharp 0 1/2 (sharp sum); error budget checks 540. Exact rational arithmetic, no failed assertions. The finite check supplements rather than replaces the proofs.

## 6. Next obligation
Audit root/common-factor tensor relation prerequisites, wire simulation and thin-cycle orthogonal hull to patch approximation, then the evaluator/patch-evaluation constructors for non-tree seed; audit squared-distance/polar convexity and subsequent spreading and rank limits as planned. No Lean/lake executable in current environment and no kernel verification claimed. ERH/BSD remain unverified, no decisive global gap identified, no professor decision needed. No baseline changes.
