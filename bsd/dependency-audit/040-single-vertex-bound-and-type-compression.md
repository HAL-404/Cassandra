# 040 — Single-vertex price and type compression
2026-12-22 | Continuation of 039 | Addison James / Cassandra independent BSD reproducibility

Read RESEARCH_CHARTER.md, current December 22 log and audit 039. Rechecked uploaded BSD manuscript SHA-256: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This concerns the indirect analytic tensor dependency, not the claimed rank equality itself. Historical baseline unchanged. No cryptographic application.

## 1. Sources
Candidate at [pinned revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Seed/Tensor/Sums.lean (12bb27ea0c02478e59adc1429b334d5d0b040b86), 36–43 scalars, 58–87 type permutations, 93–123 labelled sum, 129–157 binary compression of one-vertex unit, 163–178 gathered vector, 182–196 finite bound and zero log cost over integers.
- src/Lib/AsymptoticSpectrum/Tensor/Image.lean (915a5f9e47bac6c9f73590c1f8dce437a9fb7212), 280–297 sum over fibres, 309–312 one-sample embedding, 317–327 equivalence on support, 338 onward vector subset-sum criterion.
- src/New/Seed/Tensor/Hull.lean (584e93ebf4dec2a1d668e6388f4c5123d1e3439e), 107–120 hull, 238–276 sum of witnesses, one-sample loss; src/New/Seed/Tensor/AsymptoticRestriction.lean (3011972b598a97b05960c1d308049d67a91c8da6), 249–258 polynomial loss; both reconstructed in 039.
- src/New/Seed/Tensor/Duality.lean (99ff89ceddc5c6f75d6bb43ba14e7e2ca98a9b0c), 62–76 all-class finite-price criterion. src/New/Seed/Tensor/Functional.lean (2e08247811e179e559ff15815c1ae2f38b7cc198), 288–299 sum bound.
- src/New/Seed/Uncrossing/ThinCycles.lean (caefe1c7fbb80a9fe3cb1e98e5acbaf995fbb227), 75–104 separation, 115–195 orthogonality and threshold, 226–257 next approximation step.

Established background dated pre-Dec-19-2026: I. Csiszár and P.C. Shields, *Information Theory and Statistics: A Tutorial* (2004), §2.1 Lemma 2.1 p.429 [author's research institute PDF](https://www.renyi.hu/~csiszar/Publications/Information_Theory_and_Statistics%3A_A_Tutorial.pdf#page=17), counts length-k types on an N-letter alphabet by binomial(k+N−1,N−1). The elementary proof is the count of N-tuples of nonnegative integers summing to k (stars and bars). This validates the count used below, not the candidate's tensor theorem.

## 2. Direct alternative proof of one-vertex bound
Let K be a commutative ring with the source's multiplicative nonarchimedean absolute value |·| (|1|=1, |a+b|≤max(|a|,|b|)). Thus |m·1|≤1 for every integer m, by addition and |−1|=1; no archimedean inequality is being used. Let a be a finite weighted sample tensor, S its sample index set, N=|S|, w_s weights satisfying |w_s|≤exp ρ. Gather all its legs at a single point o (partitions combine there). Claim: R_0((gather_o(a),ρ),{0}), with 0 denoting scalar unit, price 0. This is the missing premise of 039. The direct proof uses fewer layers than Sums:129–178; it does not assume its labelled-sum theorem.

In the k-th power of the gathered tensor the samples are words s∈S^k and weight w(s)=∏_{i=1}^k w_{s_i}. Group by type t=(t_1,...,t_N) of counts of each letter, so all words in a type have one weight c_t=∏_i w_i^{t_i}, |c_t|≤exp(kρ). Empty product is 1; distinct types may have coincident weight, which is harmless.

Choose an arbitrary further merging g, arbitrary output set A with partitions τ, and image by a box E. Only point v=g(o) sees sample information. At every other point, sample partitions are universal, so its constraint on (row,sample) is independent of the sample. It is a 0–1 mask of its output-row class. At v there is a subset of words F_C for every local row class C; membership depends only on that row class (and any original coarse sample partition, which simply constrains the subsets). Thus S_k(a_out)=m(a_out)∑_{s∈F_[a_out]}w(s) where m is product of the other-point masks. This holds also for an empty box. The projection description of boxes in 039 proves this decomposition even if the point set is not finite: the conjunction of other masks has values 0/1. No assumption that distinct rows have independent local views.

For each type t and row class C let n_{t,C}=|F_C∩type(t)|. Then 0≤n_{t,C}≤N^k. If N≥1 set b=ceil(log₂ N), L=1+kb. The binary expansion has at most L digits since n_{t,C}≤N^k≤2^{kb}<2^L. For each t,j (0≤j<L) define a witness vector R_{t,j}(a_out)=m(a_out) times the j-th digit of n_{t,[a_out]}. This is a valid image of scalar unit: enforce the digit condition at v (one output-row class at a time) and the same masks at the remaining points. Its construction uses only the target image, not a test form. In K exactly
    S_k = Σ_{t,j} c_t (2^j·1) R_{t,j}.
The coefficient absolute value is at most exp(kρ). This identity works in positive characteristic as well: binary expansion is an identity of nonnegative integers before casting into K, and weights may be zero or signed. For N=0,k>0, the target is zero and empty witnesses suffice. For k=0, use the scalar unit itself (one witness). For N=1, b=0 and one digit suffices at every k.

For N≥1 the number J is at most L binomial(k+N−1,N−1), hence at most B(k+1)^{N+1}, B=max(1,b), by the elementary (k+1)^N bound. For any test form φ, if |φ R_{t,j}|<exp z for all witnesses, nonarchimedean triangle gives |φ S_k|<exp(kρ+z), including the zero target. Take e_k=log B+(N+1)log(k+1)≥0. This proves H(0,e_k;(k gather_o(a), kρ),{0}) with polynomial cardinality. In particular the finite witness set of priced tensor classes is always {0}; image columns can vary with k and target image, as allowed.

Explicit rate conversion: put d=N+1, α=min(1, ε/d)>0. From log u≤u−1 at u=α(k+1),
    d log(k+1)≤dαk+d(α−1−log α)≤ε k+d log(1/α).
Set D=log B+d log(1/α). Then e_k≤εk+D, and exponent 0≤ε permits the defining hull condition R_0. This proves the exact gathered-vector claim for all ε>0 with uniform D independent of k, row set, merging, test form and c, and no unproved asymptotic estimate. The price ρ can be chosen as log(max(1,max_s |w_s|)); with the trivial absolute value on O_K, ρ=0 works.

**Why absolute value matters.** If one changes the source to the ordinary real absolute value, the gathered vector of N>1 unit weights has an image on a single row equal to N^k. Every scalar-unit image on that row is 0 or 1. Test using φ=1 and threshold z>0 (all witnesses then pass). A hull with price 0, c=0 would force N^k<exp(εk+D+z), impossible for 0<ε<log N and all k. Thus the zero gathered cost is not a theorem for the archimedean absolute value. This is a counterexample to extending the lemma beyond its premises; not a counterexample to candidate BSD.

## 3. Reconstruct source's alternative labelled-sum argument
For finitely many tensors T_i on common sample partition κ, i=1,...,M, let T be their entrywise sum. T is simulated by the tensor with samples (s,i), weights w_i(s), and every point knowing i: forget the label and sum weights on fibres. For a box in T its pullback is a box in this tensor (local tests ignore i), and the fibre sums coincide. Assume finite nonempty point set as in Sums:93 and M≥1.

In the k-th power of the labelled tensor, group by the type of the word of labels. For each type pick one representative v of length k. For every rearrangement w of v choose a fixed permutation of the positions sending v to w. Reorder the sample tuple by that same permutation. The map from (representative sample tuple, rearrangement) to the restricted labelled sample words is bijective on that type. Products of weights are invariant under reordering, by commutativity of K. At any point both tensors reveal w; within a fixed w the same permutation carries each local view, hence the partitions correspond in both directions (including after merging). Zero weights of other types can be dropped by the support equivalence of Image:317. Thus the type portion is simulated by the product of chosen T_{v_j} with a GHZ label having at most M^k symbols. This GHZ embeds into GHZ(M)^k by alphabet inclusion. The k-th power is entrywise sum of at most (k+1)^M such portions. Each has a witness priced kx in kB where B={(T_i+GHZ(M),x)}. Apply the nonarchimedean sum-of-witnesses inequality with coefficient 1 and loss M log(k+1), or use the same box for all portions and sum their φ values. Therefore R_0((T,x),B) for every real x. When M=0, k>0 target zero, k=0 scalar unit; treat separately with empty witnesses for positive k.

This reconstructs Sums:58–123 independent of the gathered-vector argument. For any admissible multiplicative F, take B price x or rescale the implication by a common upper bound as in 038, yielding F(T)≤F(GHZ(M)) max_i F(T_i) for M≥1. It does not imply ordinary additivity. Using the placement GHZ formula verified in 039, it matches Functional:288. This additional lemma is relevant to later convexity estimates.

The source route to §2 now also follows: for a one-vertex vector of N^k ones, every entry in any image is a subset cardinality with row-class dependence and other-point masks as above. Replace by the binary vector of length kb+1 with weights 1,2,...,2^{kb}; each possible count is a subset sum of these. Its one-sample hull uses ≤kb+1 witnesses at price zero since integer absolute values are ≤1. This proves the one-vertex GHZ cost zero. Each basis summand with weight w_s has cost ρ via scalar power; multiply each by the one-vertex GHZ and use the labelled-sum result at price ρ. The two routes agree. Our direct proof bypasses GHZ for the gathered step and supplies a logarithmic residue-independent error.

## 4. Discharge all-class finite-price hypothesis, conditional consequence
Let U be an additive submonoid of priced classes on a point set P with basepoint o, supplying for every p∈P an element q_p=(b_p,z_p) such that wire(o,p)≤b_p. Let a be any class with finite support L and N sample weights. By 039 relocation, using b=ceil(log₂ max(1,N)), a≤gather_o(a)+Σ_{v∈L} b·wire(o,v)≤gather_o(a)+Σ_{v∈L} b·b_v. Set u=Σ_{v∈L} b q_v∈U. Section 2 gives R_0((gather_o(a),ρ),{0}). Common factor u gives restriction to {u}⊆U with price ρ+u.price; monotonicity in target class then gives R_0((a,ρ+u.price),U). Every term is finite; the choices are only over the fixed finite support. Hence the all-class finite-price premise in Duality:62 is now independently reconstructed in the candidate model, using 039's explicitly proved wire/hull properties and §2. Over O_K trivial valuation ρ=0.

In ThinCycles, U is generated by the two opposite-side wire pairs each priced 1. Their product is the connected ring, which simulates GHZ on the four vertices by 039; forgetting the other views gives every basepoint wire. Now apply abstract separation (038) to all classes using the finite-price result just proved. If all admissible multiplicative functionals obey the four-point inequality (the negation of non-tree seed), the diagonal pair's value is ≤exp 1, while threshold exp(1+ε) is strict. Consequently the asymptotic restriction of the diagonal pair at price 1+ε to U follows. Combined with the finite witness threshold and image-count/orthogonality proof in 039, this upgrades that implication: **under the negated seed and the documented ring/tensor definitions, the resulting thin-cycle orthogonality statement no longer requires an additional all-class finite-price assumption.** It is not yet the stronger approximate patch representation of ThinCycles:226–257, nor an independent proof that the non-tree seed exists.

## 5. Bounded exact checks
Test type counts, integer binary reconstruction of sums of selected samples, and coefficient absolute-value estimates at p=2,3 by comparing integer valuations of nonzero coefficients. We use six small signed/zero weight collections, k=0..6, coarse gathered views given by sum of sample indices mod q for q=1..4, all row-view subset masks. This is a finite test of the arithmetic compression, not a proof of asymptotic tensor or analytic claims. No security data, network or external package.

```python
from itertools import product
from collections import Counter
from math import prod, comb
def vp(z,p):
    if z==0: return None
    v=0; z=abs(z)
    while z%p==0: v+=1; z//=p
    return v
checks=coeffs=0
for weights in [(-2,0,3),(2,2,-1),(0,),(1,),(-3,4),(2,-4,0,1)]:
    N=len(weights); b=(N-1).bit_length()
    for k in range(7):
        words=list(product(range(N),repeat=k))
        types={tuple(w.count(i) for i in range(N)) for w in words}
        assert len(types)==comb(k+N-1,N-1)
        C={t:prod(w**j for w,j in zip(weights,t)) for t in types}
        L=1+k*b
        for q in (1,2,3,4):
            # Coarse gathered views: sum of indices mod q; local selection of row-view sets.
            for selector in range(1<<q):
                chosen=[w for w in words if (selector>>(sum(w)%q))&1]
                counts=Counter(tuple(w.count(i) for i in range(N)) for w in chosen)
                assert all(m<2**L for m in counts.values())
                rebuilt=sum(C[t]*(1<<j) for t,m in counts.items()
                            for j in range(L) if (m>>j)&1)
                direct=sum(prod(weights[i] for i in w) for w in chosen)
                assert rebuilt==direct
                checks+=1
                for t in counts:
                    for j in range(L):
                        z=C[t]*(1<<j)
                        for p in (2,3):
                            # compare exponent form: |z|_p <= (max |weight|_p)^k
                            vals=[vp(w,p) for w in weights if w]
                            if z: assert vp(z,p)>=k*min(vals,default=0)
                            coeffs+=1
print(checks,coeffs)
```

Output:
```
1260 121800
```
1,260 subset reconstructions, 121,800 valuation comparison iterations (including vacuous zero coefficient cases), all assertions passed. Exact integer arithmetic.

## 6. Next obligation
Audit the abstract mathematical approximation/transference input in ThinCycles:226–257 and its propagation through the patch lemma, then evaluator/patch constructors, squared-distance and polar convexity, spreading/rank limits and ultimately analytic/BSD bridge. No Lean/lake executable; no independent kernel run or full theorem certification. No decisive global gap identified. Historical baseline and all other repositories unchanged.
