# Audit 060 — exponential scale, reduction iteration and conditional seed closure
2026-12-23 | continuation of 059; paper-level conditional reconstruction, not kernel certification.

## Pinned sources and baseline

Candidate lsernau/abc-lean, commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16, paths relative to [src](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src):
- Lib/Growth/Scale.lean, blob a1e3c2b838944ffd6fbad4eca651081d2baf6f80, 42–52, 77–105, 321–336.
- Lib/Growth/Exponential.lean, blob 7020bb897f3d332afa29a89aeb0b415837ef62b6, 30–48.
- New/Seed/Diagonalization/NoVertexReduction.lean, blob bdc51157a38ae04966b922d53e8788c9a7610863, 116–177, 186–216.
- New/Seed/VertexReduction/Defs.lean, blob fd15d89ea6a834035d1ddd290141ca0ea0b043e1, 135–188.
- New/Seed/VertexReduction/Main.lean, blob 27be1bb0be121795dd4b9cf6b3acb28208d2c1ec, 43–74, 83–117.
- New/Seed/VertexReduction/PatchReplacement.lean, blob f04d998efc0171bd87bfc79406a6c75c6cd70f5f, 455–519.
- New/Seed/VertexReduction/Weight.lean, blob e4cb8733c8bc72bbeb2161292597123db9e2fb42, 101–124, 152–181.
- New/Seed/VertexReduction/Truncation.lean, blob 90a0c3f3856df7178f6a85f64ef300357f574069, 45–90.
- New/Seed/Main.lean, blob 8022616a73f5cf2a9b8df1010061312ce08728ed, 95–119.

Historical comparison: Peter Buneman, *A Note on the Metric Properties of Trees*, J. Combinatorial Theory B 17 (1974), 48–50, [author-hosted article p.48](https://homepages.inf.ed.ac.uk/opb/homepagefiles/phylogeny-scans/metricproperties.pdf). Confirmed four-point inequality for tree path metric (weighted version discussed in article). The opposite inequality at a particular pairing violates tree metric; existence of a tensor functional inducing such a metric is not supplied by Buneman's result. No pre-December-19 baseline modification. Uploaded BSD manuscript hash rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Prior audit 038 already derived the original numerical outer contradiction and original per-stage error propagation. Here independently prove growth-scale existence, improve the scale and failure quantifiers, and strengthen the iterated budget and credit cap. None changes source code.

## 1. Exact exponential scale and smallest possible base scale

A GrowthScale consists of natural dimensions D_s and sizes S_s satisfying 2≤D_s≤S_s, 2D_s≤D_(s+1), S_s^D_s≤S_(s+1). In particular 2S_s≤S_s²≤S_(s+1). For B≥2, define D'_s=S_s and S'_s=B^S_s. Then 2≤D'_s; D'_s≤S'_s since S_s≤2^S_s; 2D'_s≤D'_(s+1) by previous inequality; and (S'_s)^D'_s=B^(S_s²)≤B^S_(s+1)=S'_(s+1). This proves exp (Exponential 30–37) directly.

The source slowest (Scale 325–327) deliberately minimizes dimensions only. It uses D_s=2^(s+1), S_s=2^(2^(s(s+1))). A smaller valid scale τ is
  D_s=2^(s+1), E_s=2^(s(s+1)/2), τ_s=2^E_s.
Here E_s is integral as consecutive integers have even product. E_0=1; E_(s+1)=D_s E_s so τ_(s+1)=τ_s^D_s; D_(s+1)=2D_s. Show D_s≤τ_s by s+1≤E_s: true at 0, and E_(s+1)=2^(s+1)E_s≥2(s+1)≥s+2. Thus all axioms hold. Moreover every GrowthScale has D_s≥2^(s+1) by induction and size≥τ_s since size at zero≥2 and monotonicity of exponentiation gives S_(s+1)≥S_s^D_s≥τ_s^(2^(s+1))=τ_(s+1). Hence τ simultaneously attains the pointwise minimum dimensions and sizes, a new elementary refinement. Symbolic only; τ_1100=2^(2^605550) is infeasible to expand. No computation of its actual integer value.

## 2. Sharper outer diagonal parameters and stronger failure form

Assume the two-reduction obstruction (059), with full growth-scale and evaluator/realization premises. Fix the minimal τ above once. Set b=20 τ_1100, g=2^b, an integer ≥2 independent of l and eventual threshold. For **every integer l≥max(b,7)** choose z=16^l, B=z^5, σ=τ.exp(B). Then σ_s=2^(20 l τ_s); in particular σ_1100=g^l=2^(bl), σ40 a power of two. Put t0=bl, t1=16zt0, t2=16zt1. Monotonicity t0≤t1≤t2 exact.

The remaining bottom condition: 256 l²≤4^l for l≥7 (base 12544≤16384; induction because (l+1)²/l²≤(8/7)²<4). Since b≤l, t2=256blz²≤4^l z²=z^(5/2). Avoid real powers by writing t2²≤z^5, hence t2^4≤z^10=B²=σ0, since τ0=2. This is a stronger explicit family than source B=z^24. Among bases B=z^p with integer p≥1 in this particular construction and fixed τ0=2, p≤4 is impossible because t2^4=(256bl)^4 z^8>z^8≥σ0. Thus p=5 is optimal **within this family**, not across every possible construction. Corresponding b is 20 τ1100 rather than the source 96 times a larger slowest scale. This is a mathematical bound, not plausible machine runtime, and no source parameters are changed.

By the two-reduction obstruction, at least one of
  R(g^l,16t0,z*(16t0)),
  R(g^l,16t1,z*(16t1))
fails, where R=ReducesVertices. Thus for each sufficiently large l, one of two explicit starting sizes has a failure. Both sizes grow unboundedly as l increases; for any threshold T, choose l≥max(b,7,T), so both starting sizes are ≥T. This proves ∃g≥2 ∀T ∃t≥T ∃l ¬R(g^l,t,16^l*t), conditional on the cited obstruction, and the stronger per-large-l failure statement. In particular it proves source 186–216 without swapping ∀l and eventual t. It does not exhibit a particular failing model or determine which of the two starting sizes fails. Source 038's original outer arithmetic was already checked; only the new scale and optimal-in-family bound, stronger failure quantifier, and explicit axiom proof are new.

## 3. Opposing branch: cap interface and strengthened read lemma

Assume no non-tree functional over the ring of integers of the fixed number field K and fix g≥2. ReducesVertices R(g0,t0,t) is ∀V ∃c<t and cap, ∀I,e,D0 with 4I(e+1)<V, ∃D ∀x, norm≤2^(−V). Caps fixed before D0, I, e, x; D may depend on D0 and I but not x. In particular V=0 has no admissible models, I=0 does not obstruct V>0 arguments.

For the step old R at gV gives a model D of size t, c<t and cap. The rewrite theorem (PatchReplacement 455–459) for fixed r=32g supplies D' of size 16t and c+3 extra exponents, with the two identities for every x, provided its eventually-t threshold and conditional planar-count premise hold. The gain is G=2^r, not r: G≥32g since 2^r≥r. Let n=(16t)^4, A=nV. The new total cap vector is (A,A,A, t^4 gV,t^4 gV, cap). First two entries are new q',χ', third new π; final c+2 entries reproduce old caps. Extra count c+3<16t for t≥1. All new caps are independent of D0,I,e,x. At cap-nonzero old families total sites≤gV. Total ports L satisfy GL≤8gV+GI(e+1)<GV/2 (by r choice and 4I(e+1)<V), hence 2nL≤A. Adding π cap therefore discards no contributing term. Multiplication of rewrite equalities over copies and closure of twoAdic ensure read after forgetting q' equals old read after forgetting χ' and checking π, so the only remaining error is the new q'-truncation. This connects Weight/Truncation and Main 99–117 under the source's rewrite hypothesis.

**New one-unit credit improvement:** for any nonnegative integer port cap p, credit cap c, and Laurent polynomial in twoAdic (Weight 156), the exact reading equality after forgetting χ holds whenever c≥max(0,p−1). Proof: the subring is additively generated by the generators and their negatives, since a product of generators is another generator and 1 is the zero-exponent generator. A generator at exponents (χ,π,...) has coefficient (-2)^(χ−π). For terms within the remaining caps that are lost because χ>c, integer exponents imply χ≥c+1≥p≥π, so coefficient is an integer and vanishes modulo one. For p=0, any natural c works. Conversely for p≥2,c≤p−2, take χ=c+1,π=p, all remaining exponents zero: the generator passes the other caps but is lost, while its forgotten coefficient is a noninteger signed dyadic. Thus max(0,p−1) is the exact universal minimum credit cap in this read identity, not a heuristic. Source uses equal caps; reducing its actual model cap could impact separate cardinality/circuit hypotheses, so no downstream change made.

## 4. Iteration with improved error accounting and conditional non-tree conclusion

Fix g, choose threshold T≥2 for rewrite at all sizes t≥T, independent of g0,t0 and old models (PatchReplacement's order of quantifiers). Main 95–109 uses a threshold also independent of iteration length. For every t≥T the zero-step R(1,t,t) uses c=0 empty cap and the identical model, error zero. If R(g^l,t,16^l t), apply Main 83 at current size 16^l t≥T: obtain R(g^(l+1),t,16^(l+1)t). This proves all l with the same threshold; pointwise-in-l eventuality alone would not suffice for contradiction.

Sharpen the induction by carrying the actual error function E_0(V)=0 and E_(l+1)(V)=2^(-V-1)+E_l(gV), assuming each rewrite/truncation step is as above. All stages satisfy the same cap-before-model order. Then
  E_l(V)=sum_{j=0}^{l-1} 2^(-g^j V-1)
for V≥1, by induction. The ratio of successive terms is 2^(-(g−1)g^j V)≤q=2^(-(g−1)V)≤1/2, giving
  E_l(V) < 2^(-V-1)/(1−q) ≤ 2^(-V)
for finite l (strict first inequality even when l=0). This bound retains more information than resetting each step to 2^(-V). No convergence of models or infinite iteration is claimed; an infinite geometric sum is used solely as an upper bound on finite errors. Source 042's stronger local error could improve this further, but this formula uses only source's original bound.

Now let h=¬HasNonTreeFunctional K. Under the rewrite and two-reduction premises, h implies for **every** g≥2 eventual-in-t all-l reductions; the diagonal supplies **one** g≥2 incompatible with precisely that statement. Specializing the first to that g contradicts it, so classical double-negation elimination gives HasNonTreeFunctional K. This is New/Seed/Main 116–119's logical closure. It remains conditional on upstream constructions, especially 041's geometry-of-numbers transference and unresolved kernel certification. An elementary four-point check alone does not produce an admissible tensor functional; no BSD or even unconditional seed verification is asserted.

## 5. Reproducible bounded exact tests

Python 3 standard library. Symbolic log exponents rather than enormous actual scale values; small integer parameters are surrogates, not actual g values. No targets or cryptographic operations.
```python
from fractions import Fraction as Q
scale=0
for s in range(1101):
    d=2**(s+1)
    e=2**(s*(s+1)//2) # log2 of minimal size, not actual size
    en=2**((s+1)*(s+2)//2)
    assert s+1<=e and en==d*e
    assert 2**(s+2)==2*d
    scale+=1
outer=fail4=0
for l in range(7,101):
    z=16**l
    assert 256*l*l<=4**l
    for b in range(1,l+1):
        t0=b*l
        t1=16*z*t0
        t2=16*z*t1
        assert t0<=t1<=t2 and t2**4<=z**10
        assert t2**4>z**8
        outer+=1
        fail4+=1
# finite proxy test of exp construction for small arbitrary admissible adjacent terms
exp=0
for D in range(2,6):
    for S in range(D,9):
        for B in range(2,7):
            Sn=S**D
            assert 2*S<=S*S<=Sn
            assert S<=B**S
            assert (B**S)**S<=B**Sn
            exp+=1
# general credit cap, signed exponents, rational coefficients
credit=0
for pi in range(-4,6):
    for chi in range(-4,8):
        for p in range(6):
            for c in range(p,8):
                w=Q(-2)**(chi-pi)
                lhs=w if pi<=p and chi<=c else Q(0)
                rhs=w if pi<=p else Q(0)
                assert (lhs-rhs).denominator==1
                credit+=1
# Sharp failure for p>=2 and c<=p-2, with chi=c+1 and pi=p.
witness=0
for p in range(2,9):
    for c in range(p-1):
        w=Q(-2)**(c+1-p)
        assert w.denominator>1
        witness+=1
# One-unit credit-cap relaxation (p>=1).
edgecredit=0
for pi in range(-4,7):
 for chi in range(-4,8):
  for p in range(1,7):
   c=p-1
   w=Q(-2)**(chi-pi)
   lhs=w if pi<=p and chi<=c else Q(0)
   rhs=w if pi<=p else Q(0)
   assert (lhs-rhs).denominator==1
   edgecredit+=1
err=0
for V in range(1,9):
 for g in range(2,6):
  q=Q(1,2**((g-1)*V))
  for l in range(1,6):
   E=sum(Q(1,2**(V*g**j+1)) for j in range(l))
   assert E<Q(1,2**(V+1))/(1-q)<=Q(1,2**V)
   assert E==Q(1,2**(V+1))+sum(Q(1,2**(g*V*g**j+1)) for j in range(l-1))
   err+=1
print(scale,outer,fail4,exp,credit,edgecredit,witness,err)
```
Observed `1101 5029 5029 110 3960 792 28 160`: 1,101 scale-level symbolic checks; 5,029 outer parameter pairs and p=4 impossibility checks on those same pairs; 110 exponential-scale surrogate comparisons; 3,960 credit tests, 792 edge-cap tests, 28 sharp failure witnesses; 160 iterated error bounds. Zero floating-point error. These checks supplement rather than replace the arguments.

## 6. Next obligation

The seed's two opposing branches are now composed at paper level conditional on the retained dependency ledger. Next prioritize closing 041's geometric transference/first-minima proof (including arbitrary subgroups, not merely full-rank lattices) before promoting the seed to independent verification; then reconcile later geodesic/spreading/analytic interfaces from audits 029–038. Lean executable unavailable; no kernel replay, no decisive global gap proved. BSD/ERH remain unverified. No baseline edits or modifications to other repositories.
