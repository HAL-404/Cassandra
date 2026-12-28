# 142 — Mask implication, entropy residuals and local evaluation surjectivity

2026-12-28 Central. Continued main 3ac0684bb9830eb334bab2a7a0a12f93185a4c95. Charter, latest log (475c77eab591af9f49e6477e2001649a892b57cb), audit 141 (cb80bcbd69676646b679472f345eb0440b2933df) read first. Uploaded BSD PDF SHA256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Prop.3.43 pp.66–67 reread. Historical baseline unchanged.

## 1. Pinned dependencies

[34] December 19 candidate [TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52: 34430–34457 radix and height-zero reads, 34459–34559 implication, 34561–34676 critical evaluation, graphs and field implications; 35176–35344 local digit and kernel comparison; 15027–15069 common sectors, 15309–15337 revealing; 23800–23851 reduction and projection deficit. Its [I] is [36] December 19 [TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521: 18150–18260 (reveal and quiet), 18420–18491 (residual entropy), 18547–18615 (quiet implies zero entropy), 19364–19408 (global/local deficit and recovery), 16620–16667 (branch divisibility and p-inversion). These are candidates, not independently certified theorems.

Classical independent ingredient: [Stacks 07JV, Lemma 10.4.1](https://stacks.math.columbia.edu/tag/07JV), snake lemma for a commutative diagram with exact rows, and its abelian-category analogue (Homology §12.5); live page read December 28, historical revision not pinned. The exact image and rank arguments below have elementary proofs. Convex terminal-ray lemma likewise proved directly. No use of new manuscript as historical fact.

## 2. Finite algebra: a precise leakage identity

In an abelian category with nonnegative faithful additive length, let X be input, f:X→F, g:X→G, Y a subobject of G. Let I=image of h:X⊕Y→F⊕G, h(x,y)=(f(x),g(x)+y). Projection to F has image im f. Its kernel as a subobject of G is precisely Y+g(ker f). Proof in modules: any point of I with F-coordinate zero has a lift (x,y) with f(x)=0, and conversely; in the abelian category this follows by pulling back the short exact sequence ker h→X⊕Y→I along the kernel of I→F, using stability of epimorphisms under pullback. Hence
length(I)−length(im f)−length(Y) = length((Y+g(ker f))/Y) ≥0.
It vanishes iff g(ker f)⊆Y. This is exact, works for mixed precisions and does not need full entropy. It avoids the source's element-language shorthand in the abstract category. In particular equality by length applies in the strict quotient, not to literal prequotient modules with null length.

Field row implication: for finite matrices H,J over K, ker H⊆ker J iff each row of J is in the row space of H (elimination, or duality of a finite-dimensional vector space). Thus J=CH. In the branch extension T_spec=W(B)⊗_Z O, after inverting p this action admits K: O⊗Q_p is a finite product of fields and any nonzero element of K is invertible there. Clear coefficients after localization, not necessarily in O[1/p] before completion. The required tag is a divisibility ideal, not an equality at a finite p-truncation. If β is regular mod p and p is regular before reduction, then β^m divisibility is p-saturated: from pz=β^m v, reducing mod p gives v=pv', cancel p. Induct for higher p-powers. [36] 16620–16667 proves β divides ξ, and ξ mod p is a nonzero scalar regular by scalar division, hence β mod p regular. Thus the field implication can be checked in the localized spectral branch ring and descended to the integral ideal, conditional on the spectral ring axioms. Localization of a p^M-killed rectangle itself is zero and would not justify the implication there. Counterexample without saturation: in Z/(p²) every element becomes zero after inverting p but 1 is not divisible by p.

## 3. Reconstructing the candidate pressure argument, with error accounting

Assume the common-system/actual-tier hypotheses of [34], valid reveal, independence, monotonicity/subadditivity/recovery, type cap saturated by the independent input masks/boxes and by target mask, and faithful categorical rank realization. For an input residual k after revealing f(x), [36] 18150–18173 and 18420–18458 give e(k)=e(x)−e(f(x)) and all positive-band projections of the revealed function vanish. The quiet criterion 18547–18585 gives e(f(k))=0; preservation under continuation and merger is itself a spectral dependency. A reveal is not an ordinary conditional probability construction unless a separate model establishes it.

Assume input tags and the vanishing of f on positive bands imply tags of g. For fresh independent x,y (target y in Y) and residual k, the sums x+k and y−g(k) satisfy the appropriate input and target tags. The all-width cap in [34] 34505–34521 bounds their entropies by e(x),e(y) up to width slack. This requires common type and saturated nominal dimensions, not merely preservation of tags. No assumption that arbitrary entropy is translation-invariant under random additions.

Let A=(f(x),y+g(x)), B=x+k. Upper bound e(A,B)≤e(x+k)+e(f(k))+e(y−g(k)) follows since f(x)=f(x+k)−f(k) and y+g(x)=g(x+k)+[y−g(k)]. Lower bound e(A)+e(k)≤e(A,B) is obtained by shifting fresh inputs and first two read depths together, holding k and last read fixed. If the resulting real function F(s) is convex and equals C=e(A)+e(k) for s≥s0, then F(0)≥C: choose s≥max(s0,1) and t>s, use convexity at s between 0,t, rearrange. Same if F(s)→C as s→∞ (finite limit; fixed s then t→∞, or monotonic secants). A terminal upper bound alone is insufficient. Convexity, eventual free copy and independent additivity are pressure-specific assumptions, explicitly traced to [36] Rule 1/2 above, not deduced from the finite algebra.

With exact identities the two bounds give e(A)≤e(f(x))+e(y); §2 proves the mask inclusion. More quantitatively if e(k)≥e(x)−e(f(x))−ε_r, e(f(k))≤ε_f, the two caps have errors ≤ε_x, ε_y and the lower joint inequality loses ≤ε_c, then leakage length of §2 (assuming exact rank interpretation) is ≤ε_r+ε_f+ε_x+ε_y+ε_c. All errors nonnegative and in the same normalization; they must be controlled on the eligible family before passing to residue. If rank interpretation is approximate add its errors separately. An averaged small cap does not imply each place is small if that place's weight tends to zero.

Independent finite entropy model: uniform independent x∈X and y∈Y for finite groups and k uniform independent in ker f. Entropies are logs of sizes; images and sums uniform on their image subgroups. The lower inequality holds even without convexity for ordinary Shannon entropy with independent k: H(B|A)≥H(B|X,Y)=H(k) since A is determined by X,Y and translation by X preserves entropy. The sum cap holds in the uniform group model when g(ker f)⊆Y, not for an arbitrary law supported on a stable mask: on Z/2, independent Bernoulli(1/4) x,k have P(x+k=1)=3/8, strictly higher binary entropy than 1/4 (binary entropy strictly increasing on (0,1/2)). Thus Shannon analog alone cannot certify candidate pressure cap or reveal. The exact finite tests in §6 distinguish these.

## 4. Critical section and graphs

Assume mask length |K_w|=v(w−μ) at wide w, |B_w|=vw, nested sections, inclusion rule and e cap for the critical section after revealing a difference. For the map B_μ⊕K_w→B_w, (x,k)↦x−k, reveal the difference. In residual, x has target tags on a section of width μ, so its cap is zero; the residual difference has zero entropy and recovers k from x. Thus the whole residual has entropy zero; the difference map has full rank. Its kernel is diagonal B_μ∩K_w, so B_μ→B_w/K_w monic. Both lengths vμ imply isomorphism by strictness. Enlarge two chosen widths into one wide section and use the inclusion rule, proving independence of choice. This is conditional on the pressure cap and the rank realization, not a classical assertion that all arbitrary sections intersect a mask trivially.

For unary action mask M⊂B_(w1)⊕B_w suppose its length is v(w1+w−μ) and its zero-input fiber is K_w (via implication rule in both directions). Projection image length is then vw1, hence full input. Containment of K_(w1)⊕0 means graph descends to quotient of input; quotient by the output fiber gives uniqueness. For multiple inputs the common intersection contains output fiber and lifts each input summand separately; their sum covers the biproduct of inputs, so full length forces equality. The field implication step after adjoining variables for composite terms proves ring laws and partition compatibility if each hypothesis is tested in the same system on the same records. A collection of individually surjective coordinate projections alone would not suffice (diagonal counterexample); the source explicitly supplies lifts with *other input coordinates zero*.

## 5. Local comparison: surjectivity, threshold, pointwise control

Height-zero exact reads: [36] Rule 1 gives nonnegative deficits Q−Q_v with sum over retained places Σ weight_v(Q−Q_v)≤sum input heights; [34] uses fresh inputs of height zero. In exact arithmetic each positive weight forces equality. For a nonnegative residual bound H, any fixed place deficit ≤H/weight_v. For a fixed field K, weights [K_v:Q_p]/D≥1/D; thus negligible H implies negligible deficits after normalization at such places (provided same weight convention and normalized bounds). Counterexample if weights can shrink: weight_1=1/n, deficit_1=1, others 0, averaged deficit 1/n→0 but first never zero. A tiny averaged error with no lower weight bound gives no pointwise conclusion. The stronger free-on-mask proof is per system, not an averaging argument.

For local evaluation assume exact cutting sequences on both reduced source sections B_w and target lattice bars L/δ_uL and commuting evaluation arrows. The source's digit-bound from 141 says p^l kills the small bar of duration a when z=lℓ/n≥h0+a M, with h0=(ℓ/n)Σ_j m_j (take supremum over steps), M=max_active p^jρ. If w exceeds max(μ,h0) by positive residue Δ and digit spacing η=ℓ/n negligible, choose rational a≤Δ/(2M) when M>0, with η≤Δ/2, and choose z as smallest matching digit width ≥h0+aM; then z≤w. M=0 or empty profile trivial. Partition total rational u into r=ceil(u/a) rational subintervals (or choose r≥2uM/Δ and equal pieces). On each, matching-width digit isomorphism at z followed by canonical projection is epic; if w>z, source inclusion suffices. Under short M,u and moderate reciprocal Δ, r is moderate. For a commuting exact two-row cutting diagram the snake lemma gives exact coker(left)→coker(middle)→coker(right)→0, hence middle cokernel length ≤sum of outer lengths. Iterate using common digit precision and legal family telescoping as source 35229–35233. Thus epic for entire bar at positive excess. No assumption that epimorphisms at all finite lower levels automatically yield a spectral limit epimorphism.

At threshold w, let c(w) be cokernel length in strict local category, fixed target, nested source, evaluation compatible. Increasing width ε can increase image length by no more than source quotient length vuε (quotient of source enlargement maps onto image quotient). Thus c(w+ε)≥c(w)−vuε. If vu=0 then target length vuμ=0. Otherwise suppose c(w)=c0>0; choose rational increment of positive residue at most min(1,c0/(2vu)), rounding down while keeping a positive residue and moderate reciprocal, possible by the internal rational representation assumptions. Then c(w+ε)>0 contradicts positive-excess surjectivity. This argument also works for ordinary reals by choosing ε directly; does not require a topological continuity theorem for morphisms. For internal families, the needed legal choices and rank identities remain candidate obligations.

For masks with dependent inputs, [34] 35300–35324 and BSD p.66 require direct free probes: transport residual by inverse Frobenius on W(B) fixing coefficient basis; take projected branch-tag divisibility before applying scalar row. Row kills β^m times each basis vector mod the rectangle; hence kills all spectral multiples by expansion in the finite basis and scalar linearity. On strictly interior cells chosen rounded ρ≥r, depth nuρ dominates nur. Free-probe and continuity hypotheses of [36] §6.3.33–34 then give no additional joint local cost at each system. This avoids applying a full-entropy independent-row estimate to an already dependent mask. Removing boundary strips costs at most (1+1/n)(2vu/(nD))Σ_records t_i, where normalized bar weight is as in 141; apply per color then sum, not union before weighting. Finite list and scale assumptions must make this negligible; summing over a growing list without this control is invalid.

Use longer separated bar u+c: by 141, a canonical residual in δ_(u+c)L+ is in δ_uL. More categorically the kernel of the map L/δ_(u+c)L→L+/δ_(u+c)L+ lies in the kernel of the short canonical projection; exact realization preserves this inclusion. Thus null discarded summands in the strict category do not require literal prequotient divisibility; use inclusion of kernels and prefix epimorphism. Assuming exact local realization and free observation property, the reduced mask lies in the local kernel. At sufficiently wide output w≥max(μ,h0), local evaluation epic and equation includes output identity, so local kernel colength vuμ equals reduced global mask colength; strict length then gives equality. At other widths only containment follows. No independent proof of the spectral algebra or legal pressure transfer here.

## 6. Exact finite tests

Python 3 standard library (no cryptographic targets). X=F2², f,g run over all two-by-two binary matrices, Y all five subspaces. Verify leakage identity, equivalence of equality and actual inclusion, and uniform joint triple on valid instances. Separately exhaust all 4096 upper-block-triangular maps with 2D diagonal blocks, verifying cokernel-length inequality from exact cutting.

```python
from itertools import product
V=list(product(range(2),repeat=2))
Z=(0,0)
M=list(product(range(2),repeat=4))
Ys=[{Z}]+[{Z,v} for v in V if v!=Z]+[set(V)]
def add(a,b): return tuple(x^y for x,y in zip(a,b))
def f(A,x): return ((A[0]*x[0]+A[1]*x[1])%2,(A[2]*x[0]+A[3]*x[1])%2)
count=valid=0
for F,G,Y in product(M,M,Ys):
    K=[x for x in V if f(F,x)==Z]
    S={add(y,f(G,k)) for y in Y for k in K}
    I={(f(F,x),add(y,f(G,x))) for x in V for y in Y}
    iF={f(F,x) for x in V}
    assert {z for a,z in I if a==Z}==S
    assert len(I)==len(iF)*len(S)
    assert (len(I)==len(iF)*len(Y))==all(f(G,k) in Y for k in K)
    if S==Y:
        valid+=1
        # Uniform independent x,k,y: joint triple is image of a group map.
        J={(f(F,x),add(y,f(G,x)),add(x,k)) for x in V for y in Y for k in K}
        assert len(J)==len(I)*len(K)==len(V)*len(Y)
    count+=1
# Snake inequality for every upper block triangular map on two 2D blocks.
for A,B,C in product(M,repeat=3):
    I={(add(f(A,x),f(B,y)),f(C,y)) for x in V for y in V}
    assert len(I)>=len({f(A,x) for x in V})*len({f(C,y) for y in V})
print(count,valid,len(M)**3)
```

Output 1280 905 4096: all 1280 leakage/implication comparisons, 905 valid joint triple identities, 4096 exact diagram inequalities passed. Integer cardinalities, no log approximation, zero rounding error, no Lean run. These toy models do not establish pressure axioms.

## 7. Next task

The mask implication and local evaluation deductions are now reconstructed conditional on named pressure/realization axioms. Next audit [34] 35346 onward a:app:extraction-17 scale changes, degree and pole calculus, compare BSD Prop.3.43 p.67 saturation and optimization references §§15.3–15.4; trace legal family localization and exactness at changing scales. Prior unresolved all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap found in this increment.
