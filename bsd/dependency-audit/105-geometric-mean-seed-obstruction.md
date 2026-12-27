# 105 — Obstruction to producing a non-tree seed by geometric averaging

2026-12-26 | Continuation of 104. Read charter, latest research log and audit 104 before work; starting main 217e50b4da0925a2dacf33bdc9977c901d42d0c1. Revisited audit 060 (seed closure), 061 (transference, closing the specific obligation retained in 060), and 062 (two-cut product counterexample). Do not restart the seed argument: these earlier conditional results are retained. This run independently rules out a broader alternative construction, rather than taking a Euclidean metric or a product of known ranks as an admissible seed.

## Sources and dependency boundary

- Candidate pin [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), src/New/Seed/Main.lean, blob 8022616a73f5cf2a9b8df1010061312ce08728ed, 95–119; src/New/Seed/Tensor/Functional.lean, blob 2e08247811e179e559ff15815c1ae2f38b7cc198, 66 (monotonicity), 113–136 (multiplicativity), 228 (wire values), 288–299 (sum inequality), 314 (positive powers, trivial absolute value), 349–355 (two-cut obstruction and non-tree proposition); src/New/Seed/Uncrossing/ThinCycles.lean, caefe1c7fbb80a9fe3cb1e98e5acbaf995fbb227, 61–97 (duality step). Seed/Main opposes the all-tree assumption via uniform vertex reduction and diagonalization, not via ordinary metric averaging.
- Historical mathematics (separate pre-Dec-19 baseline): M. Christandl, P. Vrana, J. Zuiddam, *Barriers for Fast Matrix Multiplication from Irreversibility*, Theory of Computing 17(2) (2021), pp.1–32, §2, p.6, [author-institution copy](https://pure.uva.nl/ws/files/127089225/Barriers_for_Fast_Matrix_Multiplication_from_Irreversibility.pdf#page=7). Verified direct-sum and Kronecker rules for standard flattening ranks. Their algebraic tensor restriction is not the candidate's arithmetic multi-antecedent asymptotic restriction. Peter Buneman, *A Note on the Metric Properties of Trees*, J. Combin. Theory B 17 (1974), 48–50, p.48, [scan](https://citeseerx.ist.psu.edu/document?doi=a360024cd23ff8e4229b64efc3773f2f0c95f3ca&repid=rep1&type=pdf#page=1): four-point condition, largest two sums equal, necessity for path tree metric. No reliance on a contemporary claim of a BSD proof.
- Uploaded BSD manuscript unchanged SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read organization paragraph printed p.11: restriction families [36,34] use [66, Theorem 5.8], [67, Theorem 1.3]; [66] is *Arithmetic tensor geometry*, [67] *Simultaneous adelic comparison and arithmetic tensor geometry*. The manuscript does not there identify these with the distinct candidate's Tensor.Functional structure. The required bridge remains a separately stated implication, not established by matching metric terminology.

## 1. General no-conflicting-preferences lemma (independent proof)

Fix a nonempty finite set of leg placements P (at least two if nontrivial wires). Work on the candidate tensor classes over the integers of a number field. Let F_i, i=1,...,s, be nonnegative multiplicative evaluations monotone under local 0-1 restriction, and let weights a_i>0. Define
  G(T)=∏_i F_i(T)^{a_i}.
Assume G is a candidate Functional, so its sum inequality applies. To prove a necessary condition, suppose two tensors T,U have all F_i(T),F_i(U)>0, and some indices prefer T strictly while others prefer U strictly. Put x_i=log F_i(T), y_i=log F_i(U). Let
  S=Σ_i a_i max(x_i,y_i), L=max(Σ_i a_i x_i,Σ_i a_i y_i), Δ=S−L.
Then Δ=min(Σ_i a_i (y_i−x_i)_+, Σ_i a_i (x_i−y_i)_+)>0. No sign condition on x_i,y_i themselves.

For each integer n≥1 pad T^⊗n and U^⊗n into disjoint blocks on every leg (including trivial legs) and sum them to form D_n=T^⊗n ⊕ U^⊗n. Padding by zeros gives exactly the original class since 0-1 inclusion and deletion give restrictions in both directions. Projection onto either block is a 0-1 restriction of D_n. Therefore
  log G(D_n)≥ n S.
The source sum inequality with two terms, common leg set P and b=max(G(T)^n,G(U)^n) instead gives
  log G(D_n)≤ n L + log G(GHZ_P(2)).
The last term is fixed and nonnegative (GHZ dominates scalar one), not dependent on n or dimension of the blocks. Note the necessary use of all original leg placements, not a merged variable number of legs. Contradiction for any n>log G(GHZ_P(2))/Δ. Hence **no admissible positive weighted product can contain a strict pairwise conflict of preference on jointly positive tensors**. The proof uses only the necessary sum inequality, monotonicity, and multiplicativity. It does not require each F_i separately satisfy the full candidate asymptotic monotonicity predicate, nor does the absence of conflict suffice to prove it.

## 2. Consequence for non-tree seed constructions (independent proof)

Now suppose each F_i actually satisfies the source Functional axioms. For a binary wire e={p,q}, all F_i(w_e)=2^{d_i(e)}>0, with d_i(e)≥0. Take any two nonzero wire distance vectors d_i,d_j that are not positive multiples. There exist edges e,f with
  d_i(e)d_j(f)>d_i(f)d_j(e)
(after interchanging e,f if needed; all two-by-two minors vanish only for proportional nonzero vectors). Thus d_i(e)>0,d_j(f)>0. Choose a positive rational q/p strictly between d_j(e)/d_j(f) and d_i(e)/d_i(f), treating an upper denominator zero as +∞. Such a rational exists even if the lower endpoint is zero. Use T=w_e^⊗p, U=w_f^⊗q. Their logs are (log 2) p d_k(e) and (log 2) q d_k(f), so i and j strictly disagree. All values are positive, including zero-distance wires. Section 1 forbids G being a functional.

Therefore if a finite positive weighted product of admissible functionals remains admissible, its nonzero constituent wire metrics must lie on a single positive ray; zero metrics are harmless for this necessary condition. The resulting metric is Σ a_i d_i, again on that ray. In particular **no finite geometric mean of tree-metric functionals can yield an admissible non-tree metric**, even though a sum of tree metrics can violate the four-point condition as an abstract metric. The set of all pseudometrics satisfying all permutations of the four-point inequality is closed under pointwise limits (finite sums and maxima are continuous) and positive rescaling. Accordingly even repeated admissible geometric averaging, rescaling and pointwise limits starting from tree metrics cannot yield the required metric; this statement concerns only these operations, not the full seed duality/construction. Ordinary convex averaging of distances is not the same as averaging valid evaluations. No contradiction to the existence asserted in Seed/Main.

## 3. Broad cut-rank classification and concrete witness (independent proof)

Let C be a finite collection of distinct nontrivial bipartitions of P, identified up to complementary sides, with weights a_c>0. Let F_c be ordinary flattening rank across c over any field (for candidate ring of integers use the fraction field and integral tensor coefficients). Take P(T)=∏ rank_c(T)^a_c. This is multiplicative and restriction-monotone even without proving candidate asymptotic monotonicity. If C contains distinct c,d, their crossing edge sets cannot contain one another. Indeed, if every pair crossing c also crosses d, fixing one vertex on each c side forces d to be constant on each side and opposite between sides, hence c=d. So choose e crossing c not d, f crossing d not c.

Use wires of size m on e and f with trivial vectors on all other legs and zero-pad in disjoint blocks. Each flattening has rank m if its cut crosses the wire, otherwise 1. On every nontrivial cut the sum D has disjoint row AND column blocks, giving rank exactly sum of the two ranks, including when both are 1. This holds over any characteristic (no cancellation between disjoint blocks). All entries 0 or 1. Put A=Σ_{b crosses e} a_b, B=Σ_{b crosses f} a_b, U=Σ_{b crosses e or f} a_b, W=Σ_b a_b. Then P(X)=m^A, P(Y)=m^B, P(D)≥m^U, P(GHZ_P(2))=2^W. We have U−max(A,B)>0 from the chosen two cuts. For
  m>2^{W/(U−max(A,B))}
the candidate sum inequality fails. Thus any weighted product which mixes two distinct cuts is excluded; repeated identical cuts simply combine their weights. This leaves a single-cut positive power as the only possible nonconstant candidate among such products (sufficiency not independently certified here; source cites single-cut rank as an example without formalizing it). This generalizes audit 062's exact two-square-cut obstruction; it is not a new claim about BSD or the original seed proof's correctness.

## 4. Reproducible exact finite checks

Test all distinct nontrivial cuts on 3–5 vertices (each canonical representative contains vertex 0), construct exclusive crossing edges, verify the ranks of two padded wires and their sum over F₂,F₃,F₅ for m=2,3 using exact elimination. Separate integer-weight exponent budget tests and integer nonproportional nonnegative vector tests check the strict-ratio witness. These vectors need not be pseudometrics; they exercise the algebraic inequality only. No real-number rounding or large tensor powers constructed.

```python
from itertools import combinations,product
from fractions import Fraction as Q
def sparse_rank(points,cut,p):
    rows={}; cols=sorted({tuple(x[i] for i in range(len(x)) if i not in cut)
                         for x in points})
    for x in points:
        a=tuple(x[i] for i in sorted(cut))
        b=tuple(x[i] for i in range(len(x)) if i not in cut)
        row=rows.setdefault(a,{})
        row[b]=(row.get(b,0)+1)%p
    A=[[r.get(b,0) for b in cols] for r in rows.values()]
    r=0
    for j in range(len(cols)):
        k=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r]
        inv=pow(A[r][j]%p,-1,p)
        A[r]=[a*inv%p for a in A[r]]
        for i in range(r+1,len(A)):
            z=A[i][j]; A[i]=[(a-z*b)%p for a,b in zip(A[i],A[r])]
        r+=1
    return r
def crosses(c,e):return int((e[0] in c)!=(e[1] in c))
def wire(n,e,m,offset):
    return [tuple(offset+i if j in e else offset for j in range(n))
            for i in range(m)]
pairs=ranks=weighted=0
for n in range(3,6):
    cuts=[frozenset([0]+[i for i in range(1,n) if mask>>(i-1)&1])
          for mask in range((1<<(n-1))-1)]
    edges=list(combinations(range(n),2))
    for c,d in combinations(cuts,2):
        e=next(e for e in edges if crosses(c,e) and not crosses(d,e))
        f=next(f for f in edges if crosses(d,f) and not crosses(c,f))
        pairs+=1
        for m,p in product((2,3),(2,3,5)):
            X=wire(n,e,m,0); Y=wire(n,f,m,m)
            for b in cuts:
                a=m if crosses(b,e) else 1
                z=m if crosses(b,f) else 1
                assert sparse_rank(X,b,p)==a
                assert sparse_rank(Y,b,p)==z
                assert sparse_rank(X+Y,b,p)==a+z
                ranks+=3
        for w,v in product(range(1,6),repeat=2):
            k=(w+v)//min(w,v)+1
            assert k*(w+v)>k*max(w,v)+w+v
            weighted+=1
print('cut pairs',pairs,'exact rank checks',ranks,'weight budgets',weighted)
vectors=[x for x in product(range(4),repeat=3) if any(x)]
ratios=0
for a,b in product(vectors,repeat=2):
    candidates=[(j,k) for j in range(3) for k in range(3)
                if a[j]*b[k]>a[k]*b[j]]
    if not candidates: continue
    j,k=candidates[0]
    lo=Q(b[j],b[k])
    q_over_p=(lo+Q(a[j],a[k]))/2 if a[k] else lo+1
    p,q=q_over_p.denominator,q_over_p.numerator
    assert p*a[j]>q*a[k] and p*b[j]<q*b[k]
    ratios+=1
print('strict wire tradeoff witnesses',ratios)
```
Output:
```
cut pairs 129 exact rank checks 31158 weight budgets 3225
strict wire tradeoff witnesses 3864
```

## Next obligation
The elementary product route is now excluded in general; earlier seed closure still depends on the actual asymptotic restriction, patch, and evaluator constructions and kernel verification. Next audit the first precise cross-source transport by obtaining [66, Theorem 5.8] and [67, Theorem 1.3] at the recorded manuscript versions, compare the restrictions and joint error/valuation predicates with those actually supplied by the candidate, and identify which cannot yet be derived. Do not repeat already reconstructed seed bounds. Lean/lake unavailable, no kernel run. Neither a decisive gap in the full proof nor BSD/ERH independently established.
