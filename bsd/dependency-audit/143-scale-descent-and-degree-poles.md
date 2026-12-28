# Checkpoint 143 — Scale descent, degree and pole calculus

Date: 2026-12-28 (Central). Continuation of audit 142, not a new proof of BSD.

## Sources and scope

- Read charter, current log and audit 142 before analysis; starting main 5e2205dffcf124729287433f07b100800f3604ed.
- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, Prop. 3.43 pp. 67–68 (PDF SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465). Read the pages again. The PP mask/kernel and height bounds in the proof feed the following saturation construction, not an independently established unconditional degree estimate.
- New-claim dependency [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, December 19, 2026: [pinned main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Inspected lines 35346–36082 (scales, local degree, centered and generated bundles), 13207–13430 (weak curve, graphs, slopes) and 13481–13718 (scale and reduction).
- Established categorical background, separate from December 19 claims: Stacks Project, [Lemma 12.10.2, Tag 02MP](https://stacks.math.columbia.edu/tag/02MP) (Serre criterion), [Lemma 12.10.6, Tag 02MS](https://stacks.math.columbia.edu/tag/02MS) (exact essentially surjective quotient with kernel the specified Serre subcategory, universal for exact functors annihilating it). Checked the statement against public Stacks text, not just a citation name. The theorem does not supply the internal family axioms or the arithmetic reduction functor. Historical comparator, not an invoked theorem: C. Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2) (2018), 3–49, published online 2019-03-04, DOI [10.5802/cml.49](https://www.numdam.org/articles/10.5802/cml.49/) and arXiv:1703.08047 (2017). The abstract concerns finite-length modular lattices and compatibility of HN filtrations, not the source's internal scale construction. Historical baseline files untouched.

## 1. Bounded lemma: coarsening and strictification

Work in an ordered nonstandard real field with infinite g, G, with g^k < G for every positive standard integer k. Define O_g by |x| <= g^k for some standard k, and I_g by |x| <= g^-k for every standard k. O_g is a convex subring (sums cost an extra exponent); I_g is an ideal therein, and a moderate element not in I_g has moderate inverse, so the quotient is a field. O_g ⊂ O_G and I_G ⊂ I_g. The map O_g/I_G → O_g/I_g is well-defined. It is defined on the g-moderate subring of the G-residue, not on the entire previous residue field: e.g. g-null but G-nonnull positive elements become zero, so a unital whole-field map cannot exist.

Assume an abelian category with nonnegative additive length in the G-residue. The full subcategory on g-moderate lengths is stable under subquotients and extensions (monotonicity and addition). The objects whose g-residue length is zero form a Serre subcategory there, by the same argument and nonnegativity. Stacks 02MS then supplies the exact localization; length descends since an arrow with null kernel/cokernel preserves length. Quotient length is faithful on objects in the sense that length zero implies zero. To lift a subobject of the image of A, write the localized monomorphism as a fraction f s^-1 (s a null-kernel/null-cokernel arrow); the ordinary image of f inside A maps to the desired subobject by exactness. Two lifts X,Y of the same subobject satisfy

  Δ(X,Y) = ℓ(X+Y)−ℓ(X∩Y) = ℓ(X)+ℓ(Y)−2ℓ(X∩Y) = 0

in the new residue. Conversely this equality implies identical images by faithful length. The triangle inequality is exact: ℓ(X∩Z)+ℓ(Y∩Z) <= ℓ(Z)+ℓ(X∩Y∩Z) <= ℓ(Z)+ℓ(X∩Y). Substitution gives Δ(X,Y) <= Δ(X,Z)+Δ(Z,Y). To lift ordered cuts, replace the larger by the sum of it and the smaller lift.

An exact length-preserving functor Base→Full reflects and preserves null objects, hence descends by the universal property. The induced functor is exact and faithful: if the image of an arrow vanishes, the image object of that arrow maps to zero; reflection of zero makes the original image zero. Faithfulness does not imply fullness or existence of arbitrary Full cuts in Base.

Family qualification: objectwise localization alone is insufficient. For representatives in an actual internal finite array of scalar lengths/errors, select an index attaining the internal maximum. If every internal index has g-moderate length (resp. g-negligible error), the maximum does too. For <=g^C terms or weights of total <=g^C, nonnegative weighted errors sum to at most g^C times the maximum, again negligible. This verifies the scalar bound needed for null preservation by sums and repetition; exactness of the family operations, legal lift choices and adjunctions must still be supplied by the source's joint realization (not proved by Stacks). Counterexample to unrestricted summation: N=floor(G) errors 1/N, each g-negligible, sum exactly 1 at G and g.

## 2. Why the intermediate Strict stage is needed

For the source infinite cutoff d, e_j=exp((log d)^j), e_i^k/e_j is negligible at e_i for i<j and every standard k: the logarithm has dominant term −(log d)^j. Thus the height Lipschitz constant e16 is moderate at e17 (Strict), not at e13 (Middle). If the degrees of two cuts have finite height at Strict and |h(X)−h(Y)| <= e16 Δ(X,Y), strict-null difference implies equal Strict degree. A direct Middle strictification is not justified: a length δ=e16^-1 is Middle-null but e16 δ=1. Concrete abstract counterexample: ordinary finite-dimensional vector spaces with length δ dim and degree −dim; degree is e16-Lipschitz and nonzero on a one-dimensional object killed by Middle strictification. This is a counterexample to the shortcut, not to the source's staged proof.

On a duration-u bar, assuming reduction preserves order and length scales by u, reduced intersection contains the reduction of the intersection. Therefore Δ(reduced X,reduced Y) <= u Δ(X,Y). Exactness and faithful *local* length identify the lifts with distance zero. For Strict-null differences the extra e16, Middle-moderate duration and total weights <= d remain Strict-moderate factors, uniformly on the internal representative arrays. Middle-moderate durations are <e14; shortening the high bar first needs the source's tower/width estimates. The global category is coarsened but NOT newly strictified at Middle/Fine; the local categories are strictified.

Rebate ([34] 35705–35712): for I=fX, K'=X∩ker f, high defect D <= h(X)−(1−1/e15)(h(I)+h(K')). Height separation gives 0<=h(I)+h(K')<=h(X). When h(X) is Middle-moderate, the correction is between zero and h(X)/e15, Middle-negligible (power separation), so D <= h(X)−h(I)−h(K') in Middle residue. Without finiteness this does not follow: h(I)+h(K')=e15 yields correction 1. Coarsening preserves the inequality for moderate terms; extended degrees require the separate extended-value convention, not subtraction of infinities. This reproduces the finite-degree rebate conditional on the actual High inequality and its uniformity.

## 3. Bounded lemma: finite degree graph calculus

Assumptions (weak curve [34] 13207–13430): degree of zero zero, additive on direct sums, invariant under block permutations and identical-label shears, separation d(X)<=d(X∩A)+d(pr_B X) for X inside A⊕B. Work with finite-degree bundles and rational graphs, and use induced degrees on interval quotients by subtracting denominator degrees. No assumption that degree is additive on arbitrary subobject sums.

- Shear X⊕Y by (x,y)→(x,x+y); its intersection with first block is X∩Y, projection X+Y. Separation proves d(X)+d(Y)<=d(X∩Y)+d(X+Y). If both left degrees are finite and degrees bounded above, both right degrees are finite.
- p(f)=d(A)−d(Γ_f)>=0 by separation projecting onto A. For invertible rational f, swapping factors gives p(f^-1)−p(f)=d(B)−d(A). For a finite-degree cut S of A, use Γ_f and S⊕B, whose sum is the whole A⊕B and intersection Γ_(f|S). Supermodularity and projection onto S give d(S)−p(f)<=d(Γ_(f|S))<=d(S).
- For rational f:A→B, g:B→C, Γ_f⊕C and A⊕Γ_g sum to A⊕B⊕C (solve the B mismatch by splitting coordinates) and intersect in the triple graph. Supermodularity yields triple degree >=d(Γ_f)+d(Γ_g)−d(B). Projection forgetting the determined middle coordinate cannot decrease degree by separation (kernel zero). Hence p(gf)<=p(f)+p(g). For f,g:A→B use the two graphs inside A⊕B⊕B, intersect to obtain the graph of (f,g), then shear the two B blocks to add and project; gives p(f+g)<=p(f)+p(g). All finite bounds propagate.
- The coimage→image arrow has the same pole: precomposition by an induced quotient adds the denominator degree to both source and graph; postcomposition by an induced inclusion leaves graph degree unchanged. For source slopes >=s (whole maximizes d−sℓ) every induced quotient has degree >=sℓ; for target slopes <=t every cut has degree <=tℓ. Taking coimage and image of equal length r gives sr <= d(coim) <= d(im)+p(f) <= tr+p(f), so (s−t)r<=p(f). In particular integral maps across a strict descending slope gap have zero image length (zero image only in a faithful-length category).
- Integral maps specialize only if the reduced graph is the whole prescribed local graph; pole zero alone without the reduction axioms is not a substitute for this premise.

## 4. Centered and generated degrees, conditional arithmetic step

[34] 35729–35966. For wide width w≥e10 the section evaluation is onto by the thresholds of audit 142 (conditional on the stated mask/evaluation hypotheses). Section degree zero and kernel height bound give 0<=deg R(w)<=v(wν+H), with notation μ=t log(b0/a0), ν=t(1/a0−1/b0), H=Ctν log(2/λ). Work at Middle on mesh log(p)/n, p=2 or 3. At T near ceil(e11)^10 shrink the lattices of R(T) above p by Q_(T−w)=p^(n(T−w)/log p) for mesh w<=T, then transport along the scalar. Provided regularity, long-bar index identity and the modification rule hold, the degree loss is v(T−w)ν after summing the weights above p (sum 1). Therefore

  deg C(w) = d0 + vwν,     d0 = deg R(T)−vTν <= vH.

At the ceiling of μ, the source section quotient is nonnegative and integral into the centered bundle, so d0 >= −v μν after the rounding error <=vν log(p)/n vanishes at Middle under the source's infinite n and moderate product bounds. The scalar transport is not an ordinary global quotient by a nonzero kernel: scalar is a global isomorphism but changes local lattices. A proof of lattice regularity and the mask graph identification is a separate dependency (audits 140–142).

[34] 35969–36082. A generated bundle is the quotient of O⊕I by Γ_(-A), with quotient arrow (y,x)→y+Ax. Given centered twists Q_I,Q_O satisfying A'Q_I=Q_O A, kernel and quotient diagrams commute. Assume graph specialization and rebate for these integral invertible-on-global-object twists. The lower degree increments on kernel and quotient are respectively sums of v z ν over inputs and outputs, by the long-bar scalar deficits. They sum exactly to the known increment of the total centered domain, and additivity for the induced interval quotient is exact. Two nonnegative residual differences with zero sum must each be zero. Hence centered excess deg G(A)−deg O is invariant under such compatible twists. If a single row is within budget, translate all widths to wide raw sections; the wide mask upper bound v((w+z)ν+H) and rebate lower increment vzν give deg G(A)<=v(wν+H). This bounds a row, not yet a simultaneous saturating choice.

For a prefix and appended row, dropping the last row is an induced quotient (nesting), and its fiber F dominates the last centered base output C(w) since the base output inclusion is integral. The marginal excess is deg F−deg C(w)>=0. Adding previous rows maps the new fiber integrally to the old one and cannot increase this excess; specialization/identification of the fiber tower uses the source's faithful local length and full reduced graph, not abstract degree alone.

## 5. Exact finite linear algebra control (not arithmetic BSD evidence)

Run with Python 3, standard library, no external packages, all exact integers. Model degree d(S)=dim(S∩H) on each fixed binary filtered space. On products the high subspace is the product of the high subspaces, so separation follows from projection and kernel dimensions, and the permitted shears preserve it. Graph degree counts those source x in H_A with f(x) in H_B. This model verifies the finite categorical calculations, not the nonstandard legality or the arithmetic reduction construction.

```python
from itertools import combinations, product

def subs(n):
    u=set(range(1<<n))
    return [
        frozenset(s) for k in range(1,len(u)+1) for s in combinations(u,k)
        if 0 in s and all(x^y in s for x in s for y in s)]

def dim(s): return len(s).bit_length()-1
def plus(a,b): return frozenset(x^y for x in a for y in b)
def delta(a,b): return dim(a)+dim(b)-2*dim(a&b)
S=subs(3); H=frozenset(range(4)); c=[0]*6
for x,y,z in product(S,repeat=3):
    assert delta(x,y)<=delta(x,z)+delta(z,y); c[0]+=1
for x,y in product(S,repeat=2):
    assert dim(x&H)+dim(y&H)<=dim(x&y&H)+dim(plus(x,y)&H); c[1]+=1
T=subs(2); M=list(product(range(4),repeat=2))
def ap(f,x): return (f[0] if x&1 else 0)^(f[1] if x&2 else 0)
def pole(f,a,b): return dim(a)-dim(frozenset(x for x in a if ap(f,x) in b))
for a,b,h in product(T,repeat=3):
    for f,g in product(M,repeat=2):
        gf=tuple(ap(g,x) for x in f)
        assert pole(gf,a,h)<=pole(f,a,b)+pole(g,b,h); c[2]+=1
for a,b in product(T,repeat=2):
    for f,g in product(M,repeat=2):
        assert pole(tuple(x^y for x,y in zip(f,g)),a,b)<=pole(f,a,b)+pole(g,a,b); c[3]+=1
    for f in M:
        for s in T:
            d=dim(s&a); gr=dim(frozenset(x for x in s&a if ap(f,x) in b))
            assert d-pole(f,a,b)<=gr<=d; c[4]+=1
        if len({ap(f,x) for x in range(4)})==4:
            inv=tuple(next(x for x in range(4) if ap(f,x)==y) for y in (1,2))
            assert pole(inv,b,a)-pole(f,a,b)==dim(b)-dim(a); c[5]+=1
print(c)
```

Output (exit 0): [4096, 256, 32000, 6400, 2000, 150], respectively triangle, supermodularity, composition, addition, restriction, inverse difference checks. 44,902 total exact assertions, zero rounding error. No Lean run.

## Status and next obligation

Independently proved the finite categorical/numeric lemmas above conditional on explicit axioms; reconstructed the finite-degree specialization and centered/marginal excess step from source assumptions. The counterexamples establish why the Strict stage, moderate total weights and finite-height rebate conditions cannot be skipped; no contradiction to [34] under its actual hypotheses. The internal family lifting/transfer and source height/evaluation/regularity assumptions remain imported, not established by these lemmas. Next: [34] 36079 onward through single-prime greedy row saturation, uniform near-maximizer and pole bound, then intersect 2/3 constructions and audit nested-cut score optimization (compare BSD Prop. 3.43 pp.67–68). In particular check scale of accumulated errors and the legal height-table optimizer with equality at both coefficient constraints. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap yet. No cryptographic targets, workflows, other repository changes or spending changes.
