# Audit 056 — local-value realization, unique states and uniform gluing error

Date: 2026-12-23 (America/Chicago). Continues [055](055-periodic-surface-residue-lifting.md). Scope: NodeSurface.exists_discModel_eq_sum, exists_eq_sum_valueModOne and exists_isSurface_of_isLocalValue (225–410). Finite paper-level reconstruction conditional on the stated vertex-reduction hypothesis and previously audited grid/certificate/periodic surface lemmas. No Lean kernel check or global BSD/ERH/seed claim.

## 1. Source lock and historical baseline

Candidate commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` of public lsernau/abc-lean:
- [NodeSurface.lean 225–410](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/NodeSurface.lean#L225-L410), blob `6a7b9b8987b8afe34f98cb0d86a1689b0e2f371e`.
- [Diagonalization/Defs.lean 231–237](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/Defs.lean#L231-L237), blob `a4b1ea0784e263d893b8d368a3b033582c187a86`; [VertexReduction/Defs.lean 181–188](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Defs.lean#L181-L188), blob `fd15d89ea6a834035d1ddd290141ca0ea0b043e1`.
- [Circuit/Local.lean 38–47, 86–157](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Local.lean#L38-L157), blob `d0c6d7430cfbff1e67318ce1bdffa8e1c0dcdfe4`; [Basic.lean 81–211](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Basic.lean#L81-L211), blob `d5d543ec28daa5876e6f505d68eda980b7393773`; [Logic.lean 94–124](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Logic.lean#L94-L124), blob `be1aa3b8229026679e503dcce05db5a4004897cc`.
- [Growth/Scale.lean 42–97, 127–138](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Growth/Scale.lean#L42-L138), blob `a1e3c2b838944ffd6fbad4eca651081d2baf6f80`; [Grid.lean 183–227](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/Grid.lean#L183-L227), blob `17f84383985f56b826daacd4291c2c5657ff8e29` (audit 052). Weight.lean 126–130 (read_prod_term, audit 055).
- Uploaded BSD manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf* SHA-256 rechecked `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. This is a combinatorial dependency of the claimed approach, not a new arithmetic conclusion.

Historical background, separate from the post-baseline proof claims: F. R. Kschischang, B. J. Frey, H.-A. Loeliger, *Factor Graphs and the Sum-Product Algorithm*, IEEE Trans. Inf. Theory 47(2), 498–519 (2001), [DOI 10.1109/18.910572](https://doi.org/10.1109/18.910572), [accessible author paper](https://web-static-aws.seas.harvard.edu/courses/cs281/papers/frey2001factor.pdf), §I–II. This supports the standard local-factor finite sum/product perspective, not the source's multiplicity-one on cyclic networks, complexity constants, signed modular approximation or a belief-propagation exactness claim. Local.lean cites F. Thomson Leighton, *Introduction to Parallel Algorithms and Architectures: Arrays, Trees, Hypercubes*, Chapter 3; [publisher catalogue](https://shop.elsevier.com/books/introduction-to-parallel-algorithms-and-architectures/leighton/978-1-4832-0772-8) confirms publication and scope, not the specific theorem. No historical baseline edits.

## 2. One circuit's weighted guesses as a disc model (225–287)

Write S=σ(s), q=e+1>=1, |code T|<=S, 2^n<=S. Given one circuit of level s for each shown bit and one for (p,a) on a finite coded type T, let a(r) in [0,2^n-1]. The source requires M=σ(s+40)<=2^t, t>=8 (indeed σ(s+40)>=2^(s+41) by Scale 95–97); gates are the source's multibit-read truth-table gates of width t^4+8 (not ordinary bounded-fanin Boolean circuits).

For fixed i use shown and p AND (a=i). The source has level s+30. **Direct tighter numerical estimate** under these same gate rules: union q shown circuits and the single (p,a) circuit (<= (q+1)S gates), at most n bitwise negations as needed to compare to fixed code of i, then at most n binary conjunctions to combine those comparisons with p, adding <=2n+1 gates even for n=0. Copying bits/constants uses no extra gates by Basic 134–172; distinct read strings union can only reduce cardinality. Since n<=2^n<=S, total <=S^2+3S+1<=S^4 for S>=2. Thus level s+2 suffices since σ(s+2)>=S^4. By the exact grid lemma of 052, with circuit g gates, the grid is bounded by (q+(size T+q+1+g)+1)^2 <=(S^4+3S+2)^2<=S^10<=σ(s+4) (for S>=2, S^4+3S+2<=S^5). This is a paper-level improvement on the grid bound σ(s+39), not a changed source theorem or a downstream scale substitution. Retain m=σ(s+39) and M=σ(s+40) for all following deductions.

For datum alphabet Bits(t^4+8), let G_i(x) count r with shown bits encoded as constant strings equal to x, p(r), a(r)=i. The gate-to-grid lemma produces a planar 0/1 contraction of size <=m. Define H=(16t)^4, χ=H M, τ(i)=(i,χ), and local tensor F(x)=sum_i G_i(x) term(τ(i)). Since σ values at least two and square growth, 2m<=M. Hence τ_0+τ_1>=χ>=2H m; each planar template is paid for at this price. Also i<=2^n<=M<=χ, and χ<=H2^t<=2^(16+5t)<=2^(15t) for t>=8 (t<=2^t). Data count 2^(t^4+8)<=2^(3t^4); old shape stock singleton carrying the q leg list, q<=S<=2^t, m<=2^t, terms 2^n<=2^t<=2^(120t^4). Thus every hypothesis of the disc-model drawing theorem audited in 053 is satisfied. Result: one disc model D0 of size 16t with only two exponents and formal value at boundary u exactly sum_{r: shown(r)=u,p(r)} term(τ(a(r))). Injectivity of constantString on bits justifies recovery of shown(r)=u, and grouping by integer i is a disjoint finite fiber decomposition.

For I<=V copies and prescribed u_j, expand the product of formal values first. Each surviving selection of guesses has aggregate exponents (sum_j a(r_j), Iχ). Both <=Iχ<=H M V. Hence neither of the two caps H M V removes any product (no other caps), and reading equals its dyadic coefficient modulo one, product_j(-2)^(-a(r_j)). Sum these by additivity. This proves exactly exists_discModel_eq_sum; no numerical error and no use of multiplicative reduction modulo one. Even an empty set of accepted guesses or I=0 obeys the identity. The formal count does not require original planar-size bound m to hold for the drawn disc's individual configurations; only the exact formal value and surviving caps matter.

## 3. Channel-state uniqueness and exact fiber contraction (298–350)

A local computation starts from deterministic f(j,x_j) and extends by reading n previously computed words at fixed offsets. ChannelProtocol replaces the sequence by a single state with stored input and old received values. Its uniqueness proof is inductive, not a fixed-point assumption:
- Start: the state is (j,x_j); all unused channels carry defaults, own condition directly fixes state.
- Round: extend the old state t_j by y_{j,d} in W for each new input. Old channel conditions and own input fix t_j uniquely by induction. Sent new word from node j is paddedCode(C.out(t_j)); receive word is paddedCode(y_{j,d}), and matching with offset j+δ_d gives y_{j,d}=C.out(t_{j+δ_d}) by injectivity of paddedCode when size W<=w. Thus the new tuple is uniquely determined; it exists by the actual round. Its output is exactly step with these inputs. This holds on rings with self-offsets, repetitions and cycles because the round relation is acyclic in time. State size grows by at most n w; circuits for projections/word padding copy existing bits, and new output composes the old input projection and current round step. Using Basic 93–180 and the source bounds, own projection has level s, output at most s+10, words at most s+20. No exponential enumeration of old states as gates asserted.

For a local value Φ on A-input ring of I=2^k nodes, use IsLocalValue: guesses Ω with size Ω<=σ900, exponent bound 2^n<=σ71, output verdict/exponent local circuit level 1000, rho=σ40 channels, word width w<=σ70. Fix any epsilon; assume size(Node k×A)<=rho and σ1100<=2^t0. Protocol C for inputs (A×Ω) has state size <=rho+σ900+rho*w <=σ902, since rho*w<=σ71, monotonicity and two additions. q=rho+2rho*w<=σ74 (indeed rho*w<=σ71 then 2-multiply and add at cost <=2 levels gives σ73). Own shown bit is the corresponding padded bit of projected pair (j,A_j) excluding guess; other shown bits are C.word. Copying/padding/projecting requires no gate, or a bounded number of compositions, hence level 1060 suffices by C.owns and C.words. C.outs level1010<=1060; bounds on q, state size and 2^n all <=σ1060, so section 2 applies with s=1060, M=σ1100.

For fixed external α define state(ω)=C.run(j↦(α_j,ω_j)), where ω is the global guess family. Each such tuple shows own input bits and satisfies wire equality by definition. Conversely a tuple t whose shown bits agree on wires with external α must have projected own pair (j,α_j): this uses injective paddedCode at length rho, so the node index is also fixed. Extract own-stored guess ω(t)_j. All received words match whole sent words by bit extensionality. C.unique for that reconstructed (α,ω(t)) input implies t=state(ω(t)). Extracting from state(ω) returns ω. Thus these two maps are inverse on all compatible states, before the accept predicate; restrict to all accepted outputs or give others zero weight. The projection to own bits does not lose guess identity because it remains in the full state.

Partition the compatible-state set by its shown-bit family u. The fibers are products of local state choices at each fixed u; after all node verdicts the product of local dyadic weights is the correct weight. Finite reindexing and distributivity yield

    Φ(α) = sum_{u agrees with α} D0.valueModOne(empty, σ1100 * V, u∘ε)

for any V>=I. No independent multiplication of values already reduced modulo one; each D0.valueModOne reads the entire family product as in section 2. This establishes exists_eq_sum_valueModOne. In particular, equality of an arbitrary system of local wire equations would not suffice without C.unique: a dormant unconstrained hidden bit per one-node state would double a single guess of weight 1/4 to 1/2. This is an explicit failure of the omitted uniqueness hypothesis, not an example allowed by C.unique.

## 4. Uniform reduction and gluing bound (367–410)

Assume the actual ReducesVertices(g,16t0,t) with g=σ1100, top g<=2^t0, t^4<=k<=σ0, σ40<b<=σ60. Set I=2^k, rho=σ40, w=b*rho, v=b*σ43, V=I v. By ReducesVertices quantifier order, choose c<t and cap (c additional entries) solely from V before A, Φ, and the old disc. Hence c+1<=t and t>0. Final cap is κ=caps(t,V,cap), first coordinate t^4 V; it has c+2 coordinates and PeriodicVertexModel index c+1. This is one global cap independent of local input and of the candidate evaluator, not dependent on u.

Check all size inequalities from Scale 42–97 (σ levels square):
- w=b*rho<=σ60^2<=σ61<=σ70.
- Every node has q=rho+2rho*w=rho+2b rho^2. Therefore 4q=4rho+8b rho^2 < b(8rho^2+4), since b>rho. σ43>=rho^8>=8rho^2+4 for rho>=2 (rho^6>=64). Thus 4q<v and with E=I q, 4E<V, exactly the strict hypothesis of ReducesVertices. In particular V>=I and E>=1.
- t^4 V/I=t^4 b σ43<=σ0 σ60 σ43<=σ60^3<=σ62<=σ70. Thus κ_0<=Iσ70, fixed before A/Φ.
- t^4<=k and t>0, rho>0 ensure periodic-surface construction of 055 with the ribbon epsilon; c+1<=t as above.

Now section 3 realizes Φ with D0 under chosen input coding. ReducesVertices gives **one** smaller D for all x:Fin I→Bits q with

    || D.valueModOne(cap,V,x) - D0.valueModOne(empty,gV,x) || <= 2^(-V).

The norm is distance to the nearest integer in R/Z; triangle inequality follows by taking representatives nearest zero and using absolute-value triangle inequality (or the induced metric). In particular the "for all x" is inside one D's existence. No choice per wire pattern or α is permitted. The periodic gluing identity of 055 reads D on exactly the same u as D0 and gives one Q independent of α; κ and c were fixed independently of A,Φ. Apply triangle inequality to difference of sums.

The source bounds admissible u by 2^E (all leg assignments) and uses E+3<=V from 4E<V. **Sharper bound:** let W=I rho w be the number of sent-wire bits. For fixed own bits α, every compatible u is uniquely determined by the W sent bits (receive bits given by translations, own bits fixed), even for zero or coincident displacements. Every assignment of these W bits extends, hence number of u is exactly 2^W. Consequently the actual paper-level uniform error estimate is

    || Q.valueModOne(κ,α) - Φ(α) || <= 2^(W-V)
      = 2^(-(V-W)).

Since E=I rho+2W, W<=E, V>=4E+1 implies V-W>=3E+1>=4, so this gives <=1/16 even by the weaker W<=E bound, and in fact W<= (E-1)/2 implies V-W>= (7E+3)/2 >=5, hence <=1/32. The source's 1/8 follows immediately. Exact (2^{W-V}) is the preferred quantitative statement. In a purely abstract family of circle-valued errors all equal +2^(-V), bound is attained because the sum <1/2. Without further cancellation hypotheses no generic gain beyond the counting bound is justified; this is not a claim of attainable extremum by actual disc models.

No factor depending on number of α inputs: the norm inequality is pointwise in arbitrary α with one D, and the same cardinality bound works for every α. No limit or approximation other than the explicitly conditional ReducesVertices estimate. The stronger local error and circuit bounds are optional paper refinements; no source change or improved final global theorem asserted.

## 5. Reproducible exact checks

Standard Python 3. Test a two-round Boolean local computation with one sent/received bit at each round, stored guesses plus two receive bits, fixed own inputs, several offsets including self-wires and repetitions, signed dyadic exponents. The table contraction is computed independently from local state factors, not merely summing the recognized authentic states. Check tuple uniqueness, exact weighted equality over the rationals (stronger than mod one), simultaneous sum-error bounds on R/Z, a uniqueness-omission witness, numeric scale/price inequalities and cap/product identities.

```python
from itertools import product
from collections import Counter, defaultdict
from fractions import Fraction
from math import prod
C=Counter()
def circnorm(q):
    r=q%1
    return min(r,1-r)
for N in (1,2,4):
    for d1,d2 in sorted(set((a%N,b%N) for a,b in [(0,0),(1,0),(0,1),(1,1),(1,2)])):
        for x in product(range(2),repeat=N):
            def run(omega):
                f0=[x[j]^omega[j] for j in range(N)]
                r1=[f0[(j+d1)%N] for j in range(N)]
                f1=[omega[j]^r1[j] for j in range(N)]
                r2=[f1[(j+d2)%N] for j in range(N)]
                return tuple(zip(omega,r1,r2))
            def shown(j,t):
                o,r1,r2=t
                return (x[j],x[j]^o,r1,o^r1,r2) # own, send1, receive1, send2, receive2
            def out(j,t):
                o,r1,r2=t
                return (r2==x[j],1+o+2*r1)
            def weight(t):
                p,a=zip(*(out(j,z) for j,z in enumerate(t)))
                return Fraction(-2)**(-sum(a)) if all(p) else Fraction(0)
            authentic={run(o):o for o in product(range(2),repeat=N)}
            assert len(authentic)==2**N
            fibers=defaultdict(list)
            for ts in product(product(range(2),repeat=3),repeat=N):
                u=tuple(shown(j,t) for j,t in enumerate(ts))
                valid=all(u[j][2]==u[(j+d1)%N][1] and u[j][4]==u[(j+d2)%N][3] for j in range(N))
                assert valid==(ts in authentic)
                if valid:
                    assert tuple(t[0] for t in ts)==authentic[ts]
                    fibers[u].append(ts)
                C["candidate state tuples"]+=1
            C["authentic states"]+=len(authentic)
            lhs=sum(map(weight,authentic))
            rhs=Fraction(0)
            # Direct per-node accepted weight tables, then contract over all sent bits.
            local=[]
            for j in range(N):
                L=defaultdict(Fraction)
                for t in product(range(2),repeat=3):
                    p,a=out(j,t)
                    if p: L[shown(j,t)]+=Fraction(-2)**(-a)
                local.append(L)
            for y in product(range(2),repeat=2*N):
                u=tuple((x[j],y[j],y[(j+d1)%N],y[N+j],y[N+(j+d2)%N]) for j in range(N))
                rhs+=prod(local[j][u[j]] for j in range(N))
                C["compatible wire assignments"]+=1
            assert lhs==rhs
            C["input/offset identities"]+=1
# uniform error bound, same-sign extremum attaining refined count bound
for N,rho,w in product((1,2,4),range(1,4),range(4)):
    E=N*rho*(1+2*w); W=N*rho*w
    for gap in range(1,4):
        V=4*E+gap
        err=Fraction(1,2**V)
        bound=(2**W)*err
        assert circnorm(bound)==bound<=Fraction(1,8)
        assert V-W>=3*E+1
        C["uniform error bounds"]+=1
# generic state relation without uniqueness: idle words constant, standalone hidden bit creates 2x overcount
assert sum(Fraction(1,4) for _ in range(2))==Fraction(1,2)!=Fraction(1,4)
C["multiplicity counterexample"]+=1
# Grid and direct circuit upper bounds depend only on S>=2, and price estimate on t>=8.
for S in range(2,1001):
    g=(S+1)*S+2*S+1
    assert g<=S**4
    assert (g+3*S+2)**2<=S**16
    assert 8*S*S+4<=S**8
    C["scale inequalities"]+=1
for t in range(8,257):
    assert (16*t)**4*2**t<=2**(15*t)
    assert t**4+8<=3*t**4
    C["price inequalities"]+=1
# Weighted guess count remains exact before caps: toy bound H, I<=V, chi=H*M.
for I in range(5):
    for V in range(I,6):
        for a in product(range(4),repeat=I):
            H=3; M=4; chi=H*M
            assert sum(a)<=I*chi<=H*M*V
            assert prod(Fraction(-2)**(-i) for i in a)==Fraction(-2)**(-sum(a))
            C["formal weight/cap combinations"]+=1
print(dict(C))
```

Actual output:
```
{'candidate state tuples': 328720, 'authentic states': 1348, 'compatible wire assignments': 20744, 'input/offset identities': 98, 'uniform error bounds': 108, 'multiplicity counterexample': 1, 'scale inequalities': 999, 'price inequalities': 249, 'formal weight/cap combinations': 794}
```

All arithmetic exact; tested synthetic protocols and numeric inequalities, not full DiscModel drawing or an actual ReducesVertices transformation. No Lean/lake executable available.

## 6. Handoff

The local-value realization and conditional pointwise surface approximation are reconstructed; the cap/model quantifier order and exponential cardinal factor have been checked. Remaining diagonal proof obligations include Diagonalization/Defs.lean 248–361 (exponent sharing, reading from residue and +1/4 branch), the evaluator's listing/patch-based global reconstruction and its uniform error, then NoVertexReduction.not_near_add_quarter and not_reducesVertices_twice (116 onward). The earlier 041 geometric approximation/first-minima gap remains open. ReducesVertices here is an assumed proposition for contradiction, not evidence that it holds; global non-tree seed, ERH, and BSD remain unverified. No public publication or expenditure.
