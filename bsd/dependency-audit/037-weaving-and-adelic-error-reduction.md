# 037 — Finite weaving and adelic error reduction
2026-12-22 | Continuation of audit 036 | Addison James / Cassandra independent reproducibility study

**Status:** independently proved finite combinatorial identities and a scalar product-formula lemma; conditional reconstruction of the tensor-hull transfer, not an independent Lean certificate, ERH proof, or BSD proof. The uploaded BSD manuscript (SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, introduction and Theorem 1.1, p. 1) claims rank equality only, not the general leading coefficient formula. This checkpoint is on its indirect analytic dependency identified in 032–036. The dated baseline is unchanged.

## 1. Source audit

Candidate proof chain, distinct from the historical baseline: [pinned Sernau revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16).

- src/New/Model/Geodesic/ValuedPoints/Weave.lean (dea76b3b7fd46446a78253a5d4fb5fc6cd93ba08), 46–150: arrangements, exchange, balanced color sum, and weaving.
- src/New/Model/Geodesic/ValuedPoints/Segments.lean (a5bc64672731d81c09399b77468e84cd0b9f8858), 123–162 (divide coefficient by word length and take roots), 167–189 (coordinate copies and jump mass), 213–232 (finite jump bounds), 255–299 (single arrangement), 309–339 (weaving), 366 onward (isLong_adelicLogBounds).
- src/New/Model/Geodesic/ValuedPoints/AdelicLogBounds.lean (6ccaa23bb17ede1babd3dc6ec74d30920149953b), 46–68 (weighted product formula), 124–136 (finite dependency), 148–174 (single hull), 180–210 (products).
- src/New/Seed/Tensor/AsymptoticRestriction.lean (3011972b598a97b05960c1d308049d67a91c8da6), 93, 121–141, 150–184, 263–277; src/New/Seed/Tensor/Hull.lean (584e93ebf4dec2a1d668e6388f4c5123d1e3439e), 144–190, 258–302. Root, scaling and finite-witness quantifiers inspected explicitly.
- src/New/Model/Geodesic/RandomPoint.lean (b49e7b5570019f5434fd71b9307dec09309ac7e7), 47–77 (evaluation of a whole product, not independently evaluating factors).

Historical literature, pre-2026-12-19: MIT 18.782 Arithmetic Geometry, Fall 2013, Lecture 7, §7.3, [Theorem 7.6](https://ocw.mit.edu/courses/18-782-introduction-to-arithmetic-geometry-fall-2013/809d3d3d9f68d4d6eff3c4f064eee30d_MIT18_782F13_lec7.pdf), establishes the ordinary normalized product formula for a number field. Péter Vrana, [A Generalization of Strassen’s Theorem on Preordered Semirings](https://doi.org/10.1007/s11083-021-09570-7), Order 39 (2022), 209–228, published 2021-07-01: the classical theorem compares powers in a compatible preordered semiring under its Archimedean hypotheses. It is background only; it does not establish the candidate's tensor-hull duality or geodesic seed.

## 2. Independent finite weaving lemma

Let A and B be finite indexed sets, N=|A|, m=|B|>0. Let Ω consist of all colorings c:A→B and all ranks r:A⊔B→{0,...,N+m-1} that are bijections; T=|Ω|=m^N(N+m)!. Marks are the B summand. Put w_ω(a)=q_c(a) if r(a)<r(mark c(a)), and p_c(a) otherwise. Endpoints may repeat; the indices, not distinct endpoints, are counted.

For a∈A,b∈B define E(ω,a,b) to set c(a)=b, then swap ranks of a and mark b. The map (ω,a,b)↦(E(ω,a,b),a,c_old(a)) is bijective: given (ω',a,d), read b=c'(a), swap the same two ranks and restore color d. This supplies both inverse directions. Thus in any commutative additive monoid,
m Σ_{ω,a} f(ω,a) = Σ_{ω,a,b} f(E(ω,a,b),a).
Uniformly coloring each position (or relabeling colors) also gives m Σ_{ω,a} L_{c(a)} = TN Σ_b L_b, for any real lengths L_b. Both identities are exact; for N=0 the sums vanish.

For fixed arrangement and color b define a path word at integer t∈[0,N+m]: at positions colored b set q_b if r(a)<t, p_b otherwise; leave all other positions at w_ω(a). Each step changes at most one letter, and exactly one update of each position occurs across the paths. For E(ω,a,b) the step at the new rank of a is precisely w_ω with coordinate a replaced by p_b then q_b: for other positions colored b, the threshold is the original rank of mark b; for other colors the mark and position ranks are unchanged. This is an equality of words, not an estimate.

For any ordered additive monoid-valued distance-like ρ satisfying triangle inequality (no symmetry needed), choose start/stop words β_b,γ_b. Let J_ω be the sum over b of the jumps from β_b to the path start and from the path end to γ_b; let M_ω be the sum over a,b of ρ(w_ω[a←p_b],w_ω[a←q_b]). Summing the triangle inequality over paths and then arrangements, multiplying by m, applying the exchange identity, yields
m T Σ_b ρ(β_b,γ_b) ≤ Σ_ω (m J_ω + M_ω).
This proves the finite weaving lemma independently of the candidate's tensor-specific triangle inequality. The latter is an additional hypothesis (wire_le_add_wire); not proved here.

## 3. Independent scalar estimate and conditional hull transfer

Let K be a number field of degree d, z a nonzero algebraic integer, H(z)=max over embeddings |σ(z)| (house). For a nonempty finite set of prime ideals S, write u_p=log Np / d, U=Σ_S u_p. By ideal factorization (all finite valuations of z nonnegative), Σ_S ord_p(z) log Np ≤ log |N_K/Q(z)| ≤ d log H(z). For t>0 choose abs_p(z)=exp(-t ord_p(z)), w_p=u_p/U and λ=t/U. Then Σ w_p log abs_p(z)+λ log H(z)≥0. This derives the source's selected-place inequality directly from the ordinary product formula. It is valid for integral z, not automatically arbitrary field elements when places are omitted. For example z=1/2 over Q, using only the prime 3 gives negative archimedean log and zero local log, so the analogous inequality fails. The structure in the source abstracts the inequality for all integral nonzero z with upper bounds; plugging z=1 and varying a single nonnegative upper bound proves w_i≥0 and λ≥0, while Σw_i=1 forces at least one place.

Now assume the local hull-to-image estimates at a finite family of s≥1 valued points hold as in AdelicLogBounds:148–174; each supplies ≤exp e alternative images and, if a test form φ vanishes on terms of log bound ≤τ, the estimate |φS|_i ≤exp(u_i+e−τ). Assume the integral image and form have mass ≤exp h and ≤exp c respectively, with H(φS)≤exp(h+c). Choose e'>e+log s and τ=Σw_i u_i+λh+e'+λc. If φS≠0 then the scalar lemma, or the abstract product formula, yields
0 ≤ Σw_i(u_i+e−τ)+λ(h+c)=e−e'<0.
Contradiction proves vanishing; the combined number of alternatives is ≤s exp e<exp e'. This is the trivial-absolute-value hull criterion. No archimedean normalization was silently substituted for the local absolute value, and the strict inequality is necessary for this contradiction.

For products of k from a fixed finite family, sum the local log bounds and mass exponents; given rate ε>0 take D'=max_i D_i from the local hull estimates and e'=εk+D'+log s+1. The loss is εk+O(1) with explicit constant, while the exponent on form mass is λ. Finiteness: first choose a finite family Y of adelic alternatives, then for every (y,i) choose a finite original witness set Z_{y,i}; their finite union Z is fixed before ε. Composition of hulls adds exponents and losses and multiplies cardinality bounds (use ε/2 at each of two stages). This gives the indicated conditional transfer R_0(q,adelic(B))⇒R_λ(q,B). Actual local hull premises, base-change compatibility, image/mass bounds, and the tensor lemmas remain dependencies rather than independent conclusions.

## 4. Conditional coefficient removal and root, quantifiers checked

Write R_δ(B,C) for the source relation: ∃ fixed finite C'⊆C, ∀ε>0 ∃D, ∀k and all products of k members of B, a hull using k members of C' exists at exponent δ+ε and loss εk+D. For the trivial absolute value over O_K, a hull says that a form with mass ≤exp c vanishing on all alternatives with log bound ≤x+e+δc vanishes on the target; the number of alternatives is ≤exp e. Scaling all log bounds by t≥0 preserves it at exponent tδ and e'≥max(e,te). The count constraint requires e'≥e even if t<1. Given ε, select η>0 with η,tη≤ε, and take D_new=max(D,tD). This proves the rate conversion from the hull criterion and retains one finite witness; it is not a scaling of a nontrivial local absolute value.

For words of N≥1 positions a, a diagonal target of log bound Nx has R_λ before scaling. Divide log bounds by N to get R_{λ/N}. Every alternative has coordinate costs with mean equal to its scaled bound. For each product of k alternatives use ONE common position a with sum of costs ≤sum of means (finite averaging). The projection fixes the diagonal target, and costs of projected products add. The choice may depend on the product only. A finite union of outcomes of the original finite witnesses suffices. Different independently chosen positions for factors would not generally correspond to one map on that product: cost vectors (0,2) and (2,0) illustrate the mismatch, with total cost always 2 at a common position despite separate minima summing to 0. The source's reposition lemma is needed for the product-specific map; this check does not independently construct the tensor image reposition operation.

Root: assume R_δ({T p},T C) with C finite, positive integer T. Write k=Tj+r, 0≤r<T. For each bounded remainder r, choose a fixed loss d_r for the hull from r p to scalar unit at exponent zero (finite number of samples, bounded absolute weights; Hull:261–276). Take d=max_r d_r. Adding the Tj p common factor costs nothing at exponent zero, by Hull:169; the remainder can be dropped. Apply R_δ to j powered factors, then pad the resulting Tj members of C by r scalar units (unit bound zero). The total loss ≤d+εj+D≤εk+(d+D), exponent δ+ε. Thus R_δ(p,C∪{0}), where 0 denotes the scalar 1 with log bound 0, not the zero tensor. Finally, if this holds for every δ>0 with the same finite C∪{0}, choose δ=ε/2 and rate ε/2 to obtain R_0. T may vary with δ, but not with k or the later rate; the finite final witness is independent of δ. No interchange of nonuniform limits is necessary.

## 5. Conditional quantitative detour

Let L=Σ_b ℓ_b, Λ=Σ_b len_b, len_b=F.dist(p_b,q_b). Assume the source's through/along bounds and cheap wire product with log bound (Λ−2m)log 2. For one arrangement the projection of the jump tensor at position a costs at most (L−len_{c(a)})log 2 by the through/along premises. Its mass is ≤2^(2m). Thus the log bound for jumps divided by log 2 is X=N L−Σ_a len_{c(a)}+2mλ. Moves cost Y=N(Λ−2m). The combined bound is
mX+Y = mN(L−2)+2m²λ + surplus,
surplus=NΛ−mΣ_a len_{c(a)}.
If N≥2mλ this is at most mN(L−1)+surplus. The projected jumps take finitely many possible pairs determined by a color and an endpoint (≤2m² possibilities); pick these once. Pick a finite source witness for the cheap relation by §3, before choosing word length. Hence D=mC+goods is finite, independent of Ω, N, δ, ε. Summing over arrangements exactly cancels surplus by §2. Applying tensor order weaving and the word transfer at N≥max(1,2mλ,λ/δ), then the T-th root where T=m^N(N+m)!, then all positive δ with fixed D∪{0}, gives the bound for m copies of the far wires (assuming source monotonicity). Multiplicativity and positivity of F allow taking the m-th root of the numerical inequality and dividing by log 2. Therefore Σ_b dist(start_b,stop_b) ≤ L−1, conditional on the stated cheap relation and tensor hypotheses. Choosing ℓ_b=dist(start_b,stop_b)+η with 0<mη<1 contradicts that bound if the required near-straight through/along paths exist (audit 036). The separate functional separation/duality step converting failure of simultaneous long lengths to the cheap relation has not been independently proved. This is not proof of non-tree seed, exact metric existence, or the analytic prime inequality.

## 6. Exact reproducibility check

Python 3 standard library only; no network, cryptographic data, or floating point. Enumerate all arrangements for nine small (m,N) pairs. Use sup metric on integer words, including N=0; check the inverse, exact two endpoint word identities, total arrangement count, surplus cancellation, and final weaving inequality. This is a finite sanity check, not evidence of unbounded tensor claims.

```python
from itertools import product, permutations
from math import factorial
cases = [(1,0),(1,1),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)]
def check(m,n):
    p = tuple(2*b for b in range(m))
    q = tuple(2*b+1 for b in range(m))
    lengths = tuple(b+1 for b in range(m))
    def word(c,r):
        return tuple(q[b] if r[a]<r[n+b] else p[b] for a,b in enumerate(c))
    def line(c,r,b,t):
        w=word(c,r)
        return tuple((q[b] if r[a]<t else p[b]) if x==b else w[a] for a,x in enumerate(c))
    def ex(c,r,a,b):
        d=list(c); s=list(r)
        d[a]=b; s[a],s[n+b]=s[n+b],s[a]
        return tuple(d),tuple(s)
    def dist(x,y): return max((abs(u-v) for u,v in zip(x,y)),default=0)
    T=m**n*factorial(m+n)
    far=sum(dist((p[b]-1,)*n,(q[b]+1,)*n) for b in range(m))
    counts=exchanges=surplus=jumps=moves=0
    for c in product(range(m),repeat=n):
        for r in permutations(range(n+m)):
            counts+=1; w=word(c,r)
            surplus+=n*sum(lengths)-m*sum(lengths[b] for b in c)
            for b in range(m):
                jumps+=dist((p[b]-1,)*n,line(c,r,b,0))+dist(line(c,r,b,n+m),(q[b]+1,)*n)
            for a in range(n):
                for b in range(m):
                    d,s=ex(c,r,a,b)
                    old=list(d); back=list(s); old[a]=c[a]
                    back[a],back[n+d[a]]=back[n+d[a]],back[a]
                    assert (tuple(old),tuple(back),d[a])==(c,r,b)
                    x=list(w); y=list(w); x[a]=p[b]; y[a]=q[b]
                    assert line(d,s,b,s[a])==tuple(x)
                    assert line(d,s,b,s[a]+1)==tuple(y)
                    moves+=dist(x,y); exchanges+=1
    assert counts==T and surplus==0 and m*T*far<=m*jumps+moves
    return counts,exchanges
total=[0,0]
for m,n in cases:
    a,b=check(m,n); total[0]+=a; total[1]+=b; print(m,n,a,b)
print("total",*total)
```

Observed output:
```
1 0 1 0
1 1 2 2
1 3 24 72
2 1 12 24
2 2 96 384
2 3 960 5760
3 1 72 216
3 2 1080 6480
3 3 19440 174960
total 21687 187898
```
All assertions passed. Counts: 21,687 arrangements, 187,898 indexed exchanges; zero exact arithmetic error. Lean and lake were not present in the accessible environment, so no kernel execution or certification of the candidate source is claimed.

## 7. Next obligation

Audit non-tree seed and tensor separation/duality (including the mean extension used by the midpoint closure), squared-distance and polar convexity bounds, then actual spreading gain/rank limits, upper/lower heights, [ACH] comparison/compactness and finally the BSD local lens/bridge law. No decisive global mathematical gap established; no new conjecture used as a premise; no professor decision required. No changes to the baseline or other repositories.
