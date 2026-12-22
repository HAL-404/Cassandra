# 039 — Wire simulation, common-factor hulls and the thin-cycle threshold
2026-12-22 | Continuation of 038 | Addison James / Cassandra independent BSD reproducibility

Read RESEARCH_CHARTER.md, current December 22 log and audit 038. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This continues the candidate's indirect analytic dependency, not a proof of BSD rank equality. Historical baseline unchanged.

## 1. Source map
Candidate sources pinned at [revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/Lib/AsymptoticSpectrum/Tensor/Image.lean (915a5f9e47bac6c9f73590c1f8dce437a9fb7212), 51–80 partitions/box hull, 196–217 images/simulation, 230–259 injection witness.
- src/Lib/AsymptoticSpectrum/Tensor/Classes.lean (fcf551590deb603899a19b22ca08b747eb639611), 184–234 class order/currying, 272–296 GHZ powers/embedding, 319–342 index transfer and triangle, 349–375 leg relocation.
- src/New/Seed/Tensor/Hull.lean (584e93ebf4dec2a1d668e6388f4c5123d1e3439e), 107–120 definition, 131–159 comparison and composition, 169–195 common factor, 203–232 reposition, 238–276 scalar loss.
- src/New/Seed/Tensor/AsymptoticRestriction.lean (3011972b598a97b05960c1d308049d67a91c8da6), 93–141 finite witness/composition, 161–184 roots, 189–247 common factors and finite union, 283–305 order and addition.
- src/New/Seed/Tensor/Functional.lean (2e08247811e179e559ff15815c1ae2f38b7cc198), 204–250 GHZ value and wire metric.
- src/New/Seed/Tensor/Duality.lean (99ff89ceddc5c6f75d6bb43ba14e7e2ca98a9b0c), 62–76 finite cost from wires.
- src/New/Seed/Uncrossing/Network.lean (16b29ab878a2a1a8212347542572e3a092819028), 173–203 ring simulation, 210–240 images are counts; src/New/Seed/Uncrossing/ThinCycles.lean (caefe1c7fbb80a9fe3cb1e98e5acbaf995fbb227), 75–104 separation, 115–151 orthogonality, 161–195 threshold, 207–226 further approximation obligation.

Historical reference: Jeroen Zuiddam, *Algebraic complexity, asymptotic spectra and entanglement polytopes*, 2018, §1.2 [CWI institutional repository](https://ir.cwi.nl/pub/28021/Thesis_J_Zuiddam#page=19): usual tensor restriction uses local linear maps; spectral points are multiplicative, direct-sum additive, normalized and monotone. Candidate weighted samples, merged points, 0–1 images, and log-bound hulls are not merely that definition. Below reconstruct their finite algebra directly.

## 2. Injection simulation and transfers (independent finite proof)
Let S,T be finite weighted sample sets over a commutative ring K, with weights μ,ν. At vertex v each sample has an equivalence class (local view) given by partitions κ_v,κ'_v. A merged vertex w under g:V→W sees all views with g(v)=w; empty collection is the universal partition. For finite output A with partitions τ_w, an image at a is the sum of selected sample weights where the allowed pairs (a,s) lie in a box: intersection of inverse images of local-pair subsets. The box hull of E consists of pairs that at every vertex agree locally with some possibly different member of E. This is a box and the smallest box containing E (directly by the projection description).

Suppose h:S→T injective, H the κ'-box hull of h(supp μ), ν(hs)=μ(s) whenever hs∈H, every t∈H with ν(t)≠0 lies in h(S), and for s,s' in supp μ coincidence of κ'_v views of hs,hs' implies coincidence of κ_v views of s,s'. These are precisely the source conditions. Given an arbitrary merged image on output A selected by box E, take E' to be the box hull of {(a,hs):(a,s)∈E, μ(s)≠0} in the new merged product partitions. Every (a,t)∈E' has t∈H, since for each original v a witness at g(v) supplies the requisite local view. If μ(s)≠0 then (a,hs)∈E' iff (a,s)∈E: forward follows from the view-determination hypothesis at all v over each merged vertex and closure of E; reverse follows by construction. Sum over E'_a. Outside h(S) contributions vanish, on h(S) weights agree, and zero original weights contribute nothing. Injectivity avoids duplicate summands. Therefore fibre sums coincide at every a for every merging and output partition. This proves the sufficient injection simulation lemma, including cancellations or zero weights; no positive-weight premise.

**Transfer of one view.** Suppose p already knows the index i:S→I, and the desired new collection of views is determined by the previous ones plus i at q (all other vertices need only the previous views). Form product with a unit wire of alphabet I shared by p,q. Inject s↦(s,i(s)). The new sample weight is μ(s), and a pair (s,j) in the box hull must satisfy j=i(s) by the local test at p; this also holds if p=q. At q the wire index supplies i(s). Thus the preceding lemma proves transfer, not only a rank inequality. Applying this to move one leg v at a time, its old point supplies its κ_v-class label; merge of coincident old/new points does not invalidate knowledge of the label. For N=|S|≥1, choose b_v=ceil(log₂ number of classes of κ_v), at most ceil(log₂ N). Inject each class label into b_v bits, a GHZ embedding (unused labels excluded by one vertex); for one class no extra wire is needed. For N=0 the zero tensor has only zero images, so the transfer claim is immediate. Hence one may sharpen the source's N-bit bound to b=ceil(log₂ max(1,N)) wires per leg:
    push(y') a ≤ push(y) a + Σ_v b · wire(y(v),y'(v)).
Induction over the finite leg support proves the inequality uniformly over maps y,y'. For monotone multiplicative F this gives the corresponding multiplicative bound with log coefficient b log 2. The case of zero F values uses multiplicativity directly, without taking their logs.

**Wire path/ring.** On a connected finite graph with at least one edge, attach one independent binary sample to each edge; weight one; vertex sees incident bits. The two all-equal samples are the images of GHZ's two symbols. The box hull consists exactly of these samples: every vertex forces its incident bits to be equal; connectedness propagates equality along edges. Every vertex has at least one incident edge and can recover the common symbol. Injection lemma gives GHZ on the vertices ≤ product of edge wires, for all merged images. Taking a path of length two and forgetting the middle view proves the source wire triangle. A disconnected graph is not covered: two disjoint edges yield four accepted samples rather than two when only equality at each vertex is imposed. This explicitly isolates connectivity.

For GHZ alphabet sizes n≥1 and m≥1 the embedding and tensor powers show F(GHZ(n))≥1 and multiplicativity under multiplying alphabet sizes; n^k lies between 2^floor(k log₂ n) and 2^ceil(k log₂ n). Monotonicity sandwiches k log F(GHZ(n)) between these powers times log F(GHZ(2)). Dividing by k and taking k→∞ proves the exponent identity, with finite-k log error at most log F(GHZ(2))/k. Applied after any fixed placement map, it yields the wire metric triangle via the exact simulation and F monotonicity. Nonnegativity of binary wire logs follows from embedding the one-symbol scalar unit. This is conditional on F being an admissible multiplicative functional (not existence of a non-tree one).

## 3. Hull primitives underlying the abstract duality
Use the source's nonarchimedean multiplicative absolute value |·| and submultiplicative seminorm for mass. Hull H(δ,e;(a,x),B): for any merged image S, there exist at most exp e witness images R_j of q_j=(b_j,y_j)∈B, such that for each φ with mass≤exp c (c≥0), and each real t, |φR_j|<exp(y_j+t) for all j implies |φS|<exp(x+e+δc+t). Witnesses precede φ,c,t. All tensor products below are written additively.

Comparison to a larger class of no greater price: use the target image as the single witness. Substitution: replace each R_j by its own witnesses with (δ',e'), same merging and output partition. Apply its condition at t, then original at t+e'+δ'c. Total cardinality ≤exp(e+e'), new exponent δ+δ', loss e+e'. No archimedean sum estimate required. The scalar one has class 0; do not confuse it with zero weight.

**Common factor.** A representative U of u has sample weights ν. Any image S of a+u is obtained by contraction Φ(S')(a_out)=Σ_s ν(s)S'(a_out,s) of an image S' of a, with output partitions enlarged by the U-views. To see equality of image sets, identify boxes on A×(samples(a)×samples(U)) with boxes on (A×samples(U))×samples(a) by associating products; summing in either order gives Φ. All merging commutes with this reassociation. Apply hull to S'. The witnesses Φ(R'_j) are valid images of b_j+u. The form pulls back as φ⊗ν, with mass≤exp(c+m) if mass(U)≤exp m, m≥0. Indeed submultiplicative coefficient seminorm and finite double sum give the inequality. For common price z use threshold t+z. Result: exponent δ unchanged, loss e+δm, witness count unchanged (bounded by larger loss for δ,m≥0). For δ=0 loss is independent of mass, even when the factor grows with product length.

At the asymptotic rate level with δ=0, take finite common-factor families of uniformly bounded mass exp M, M≥0, including unchanged factors. A product of length N with k≤N replaced factors has unchanged part of mass≤exp(NM); use η=ε/[2(1+M)] in the starting relation. Total loss ηk+D+ηNM≤εN/2+D and exponent η≤ε. Witness set C' + U union U' is finite before ε and N, and padding with the unchanged factors keeps exactly N factors. This establishes common factors and adjoining finite unchanged sets. For a finite union of input classes, replace each singleton family in turn keeping the others unchanged; finitely many fixed witnesses and transitivity with subdivided rate give the full finite-set relation. For arbitrary right sets choose the finite intermediate witness before doing substitution. Reflexivity/membership follows by one witness at equal price each length; order-lowering/price-raising as above. Thus the relation axioms used in 038 have concrete proofs at the finite-sample level, subject to the source model's ring and mass assumptions.

**Bounded remainder and root.** Every finite tensor decomposes as weighted sum of one-sample unit tensors. For a fixed class representative with N samples of weights w_s and price x, take e≥max(0,log max(1,N), log max(1,max_s |w_s|)−x), using max over empty set as zero. Each one-sample image is a scalar-unit image (local box tests on singleton); there are ≤exp e of them. Under hypothesis |φR_j|<exp t, nonarchimedean triangle gives |φS|<exp(x+e+t) (empty sum also satisfies). Thus H(0,e;p,{0}). For powers m p, use source root rounding k=mj+r with 0≤r<m and choose d=max over the fixed residues of this bound. Multiply the discarded remainder relation by jm p at exponent zero: no additional loss. Apply given asymptotic hull for j blocks, pad the alternatives with r scalar units, giving total e≤d+εk+D and exponent δ+ε. In particular R_0(p,{0,mp}) follows by taking C={0,mp}: mp is the product of one mp plus m−1 zeros, so its relation to mC is membership. No unproved mass asymptotic is used. This supplies the root property previously required by abstract duality.

**Reposition.** Let target be pushed along f and each alternative q be allowed r_q with r_q∘f=g and no greater price. To handle a target image after merging along k, first push all old vertices w to tuples (k(r(w))) indexed over the admissible maps r. Target f-vertices become constant tuples, so the target image embeds by pushing output partitions along the constant embedding. Apply the old hull once. For each selected alternative evaluate tuples at its r_q; this only merges partitions and preserves the selected image. Lowering prices strengthens the witness test. No dependence on φ. If the admissible family of maps is empty, then either the alternative set is empty (no witnesses) or premise fails; a nonempty family is used for the constant-embedding argument. In the empty-alternative case one can instead apply the source hull to the old target via a simultaneous tuple map without witnesses; if f has nontrivial identifications not respected by g, the comparison can fail. In the actual applications (common point projection, fixed push, diagonal evaluation) an admissible map is explicitly available. Thus this reconstruction proves the needed nonempty-map case, rather than asserting the completely general degenerate case.

## 4. Conditional thin-cycle bounds and next obstruction
Given the two opposite side pair costs 1, the connected ring supplies shared GHZ on the four points, hence a wire from basepoint to every other vertex. Any fixed tensor can be moved to that basepoint using the bounded-leg simulation. At a single vertex the weights are an ordinary vector in one local view. The source Duality:62–76 also uses exists_push_const_rel_scalar_one; this is stronger than the fixed-loss hull lemma above and still needs audit (the latter alone does not prove a vanishing asymptotic loss for powers). Thus the all-class finite-price premise of separation is not yet independently discharged.

Assuming the finite-price premise and abstract separation, the negated four-point property implies R_0((diagonals,1+ε),U) as in audit 038. For n diagonal pairs, choose ε>0 with Cε<1/4 (if C=0 any positive ε), use same rate ε, D fixed before r,n, then r>max(0,4D), n≤Cr. Hull exponent ε, loss e=εn+D, target price t=n+εn. On the trivial absolute value of O_K, a linear form of log mass c vanishing on witnesses with y_j≤t+e+δc vanishes on the target: use test threshold −t−e−δc. Exp(y_j−t−e−δc)≤1 for cheap terms and >1 for expensive ones, so all witness inequalities hold and conclusion is |φS|<1. For integer forms with L1 norm≤2^(Cr) take c=Cr since house of an integer equals its absolute value, 2^c≤exp c. The integer embedding in O_K is injective, so orthogonality transfers exactly. The log cutoff is n+2εn+D+εCr<n+r; each side-pair factor costs one, so these cheap witnesses have ≤n+r incident chords per corner. Their number ≤exp(εn+D)<exp(r/2)<2^r (log 2>1/2). For a wire graph any image with product input A^V is the count of allowed assignments of binary edge labels: at each vertex a 0–1 local matrix is precisely an allowed relation between its input and incident-label view. Each global assignment weight one. Conversely such local tests define a box, hence an image. Therefore hull witnesses are actual integer counts, even if the image is initially over O_K, with precise orthogonality as ThinCycles:115–195. This is only a finite-price-conditional implication; not yet a proof of the stronger patch approximation or of the seed.

## 5. Exact finite verification
The connected-graph simulation is tested for every connected simple graph on 2–4 indexed vertices, all placements to two points and all pairs of Boolean 2×2 local tests with both output rows. For each edge assignment, equality at every incident vertex is imposed; the two constant samples are checked, then all merged images are counted. Python 3 standard library, no network or cryptographic data.

```python
from itertools import combinations, product
graphs=cases=assignments=0
for n in range(2,5):
    edges=list(combinations(range(n),2))
    for mask in range(1,1<<len(edges)):
        E=[e for i,e in enumerate(edges) if mask>>i&1]
        reach={0}
        for _ in range(n):
            for u,v in E:
                if u in reach or v in reach: reach.update((u,v))
        if len(reach)!=n: continue
        graphs+=1
        inc=[[j for j,e in enumerate(E) if v in e] for v in range(n)]
        good=[]
        for z in product((0,1),repeat=len(E)):
            assignments+=1
            if all(len({z[j] for j in I})==1 for I in inc):
                good.append(tuple(z[I[0]] for I in inc))
        assert sorted(good)==[(0,)*n,(1,)*n]
        for place in product((0,1),repeat=n):
            for T in product(range(16),repeat=2):
                for row in product((0,1),repeat=2):
                    def test(v,b):
                        w=place[v]
                        return (T[w]>>(2*row[w]+b))&1
                    lhs=sum(all(test(v,z[v]) for v in range(n)) for z in good)
                    rhs=sum(all(test(v,b) for v in range(n)) for b in (0,1))
                    assert lhs==rhs
                    cases+=1
print(graphs,assignments,cases)
# Counterexample to connectedness: two disjoint edges, four allowed samples.
assert len(list(product((0,1),repeat=2)))==4
```
Observed output:
```
43 646 659456
```
43 graphs; 646 edge assignments; 659,456 output image checks (all passed, exact integer arithmetic). Disconnected case independently exhibits four locally consistent assignments. Enumeration supplements the general finite proof.

## 6. Next obligation
Audit the source's gathered single-vertex scalar-one asymptotic price lemma; then obtain the thin-cycle-to-patch estimate, evaluator/patch constructors and subsequent squared-distance and polar convexity. This run does not establish the full non-tree seed, ERH, BSD or refined BSD. Lean/lake absent; no kernel run claimed. No decisive global gap identified, no professor decision needed, no baseline or other repository changes.
