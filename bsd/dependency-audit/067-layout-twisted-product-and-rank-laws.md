# 067 — Twisted layout products, fibre growth, and conditional rank laws

2026-12-23 (Central). Continues 066 after reading charter, current log, and the full previous proof audit. Uploaded BSD PDF SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; restriction-family citation [66,67] located again in its text. This is the indirect candidate dependency, not direct BSD verification. Historical baseline unchanged.

## Sources and hypotheses

Pinned [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths beneath src/New/Model/Gaussian/Layout:
- Basic.lean a46c627025a970212573abb9cd584f5fb79198a0: 130–204 (directed supremum), 222–278 (simulation), 282–303 (product), 315–358 (mean), 364–393 (sum and GHZ).
- Comparison.lean bcd93859b8b5ccdc0e7fa8679dc53f4dffb6d3c3: 40–63 (dilation/convexity), 72–82 (difference), 92–112 (types), 120–147 (degeneration).
- TwistedProduct.lean a4ad728d6570d66b21407468a67b96dea2d37338: 42–54 (continuity), 77–140 (twisted), 149–173 (upper fibre estimate), 182–189 (orbit-stabilizer), 197–240 (lower symmetric estimate).
- Sums.lean 5d6568a4cf4ef7cb2c3e52f5770e2bc1cf5594af: 38–74 (triangle), 92–157 (indexed direct sum and sum), 168–194 (triangular rank inequality). Gaussian/Spreading/Triangle.lean 136–168 application as in 066.

Historical dependency checked separately: Christandl, Vrana, Zuiddam, *Universal points in the asymptotic spectrum of tensors*, [arXiv:1709.07851](https://arxiv.org/abs/1709.07851), version 3 dated May 26, 2018, Definition 4.9 and Proposition 4.10, PDF p.33 (printed p.32), [full text](https://arxiv.org/pdf/1709.07851), JAMS 36 (2023), 31–79, DOI 10.1090/jams/996. Proposition 4.10 converts a support subset cut out by locally additive integer weights (zero on retained support, strictly positive on discarded support) to a tensor degeneration. This statement concerns ordinary tensor degeneration; it is not taken to imply the candidate's layout-functional theorem over a ring of integers. Direct finite powers proof below checks the stronger interface separately. Original 2017 v1 PDF not retrieved in this run; the dated v3 is within historical cutoff.

Assume F exists with the functional axioms and previous geodesic/homogeneity, transfer/simulation, and log-convex estimates (039–040, 062, 064–065). Use ring of integers with **trivial** absolute value as specified in TwistedProduct, not the house. All samples are finite; each layout assigns equivalence relations to sample set Ω, trivial off a nonempty compact support. For weights μ let Z(L,μ) be sup over finite point subsets P of F on the tensor sum ∑_s μ(s) ⊗_{p∈P} e_[s]_p. Assume the candidate GHZ wire normalization and bounded compact-set rates. This is a conditional paper reconstruction; not kernel verification or a proof of existence of F.

## 1. Layout algebra and midpoint comparison

If one partition implies another, the corresponding deterministic index map coarsens a tensor leg; if a function of samples is known at one point, cutting to its fibre is a local deletion. Bijections of weighted samples preserving partitions preserve size. More generally deleting zero-weight samples is harmless: for each finite P the sums over nonzero support give the same tensor after removing unused basis labels (local inclusions and projections). Thus all these implications follow from monotonicity, not from counting matrix rank. A leg placed at a location where the layout refines its partition can be simulated by copying the class to every required leg at that location; apply the deterministic map from class to the tuple of target classes. This proves the relevant finite comparison without requiring distinct leg positions.

For nonempty compact support S and V=V(S), the finite values are bounded by exp(V log |Ω|) times the largest scalar absolute value, using the functional labelled-sum bound on single samples (039–040); for Ω empty the tensor is zero. They increase as P increases (coarsen by dropping added legs). Product layout at a common P gives exactly a tensor product with both labels placed at each point; since P is directed by union, the two nets tend to their suprema simultaneously, so Z(L×X,μ⊠ν)=Z(L,μ)Z(X,ν). In particular powers multiply. For a discrete m≥1 index told on compact S, the size is exp(V(S)log m) by definition of the GHZ rate (finite subsets and repeated locations, which copying preserves). A vector told at only one point with arbitrary integral weights has Z≤1 by the gathered estimate of 040 (trivial valuation); the collapsed zero tensor poses no exception.

For two layouts L_0,L_1 on the same samples, define their θ-mean partition at p as the intersection over pairs (a,b) with (1−θ)a+θ b=p of the joins of L_0(a),L_1(b). Here a join is the coarsest common coarsening. If this intersection refines L'(p), then
    Z(L')≤Z(L_0)^(1−θ) Z(L_1)^θ,   0<θ<1.
Indeed for any finite target P the set of partitions of finite Ω is finite; for each p and each distinct common coarsening occurring in such a pair choose one witnessing pair. A finite collection of legs, one for each (p,partition), jointly refines L' at p. At either endpoint these legs are simulated by L_i at the chosen endpoint positions. Functional log-convexity at the interpolated positions and monotonicity give the bound; then take the supremum of target finite subsets. This explains why an uncountable family of pairs in the definition does not force an infinite tensor. The cases θ=0,1 follow directly by refinement of the nonzero-weight endpoint (or by the statement with the source convention for zero to power zero). Only interior θ is used below.

Dilation and translation follow by moving finite leg sets; if X' at θq+(1−θ)o refines X(q), then Z(X')≥Z(X)^θ by homogeneity and translation invariance. For told-set continuity, the mean of layouts refined on S,T refines the layout told on (1−θ)S+θT: old partition comes from the same point at both endpoints; told label comes from x∈S,y∈T giving that mean. Weighted AM–GM implies convexity of the size. Together with monotonicity, the 066 §2 explicit local Lipschitz estimate proves Hausdorff continuity, even if sets are not convex. In particular shrinking X.support toward o tends to {o} with Hausdorff error ≤θ max_{q∈X.support}||q−o||. There is no uniform convergence assumption across all layouts.

## 2. Twisted lower bound

Let L on Ω, X on Θ, Y on M×Θ; c:Ω→M known at o, and for fixed a∈M the section of Y(a,·) refines X at **every** point. Define T on (s,x) as common refinement of L(s) with Y(c(s),x), weights μ(s)ν(x).

First suppose every point in the shrunken support Sθ=θ X.support+(1−θ)o knows c for fixed 0<θ<1. Let X' be the shrunken layout there, hence Z(X')≥Z(X)^θ. Let W=L×(discrete Θ only at o). At o, W knows the full pair (c(s),x), so it refines every Y(c(s),x) partition at every q. At p=θq+(1−θ)o the mean of W at o and T at q refines Y at q. The mean of W and T evaluated at (p,p) also refines L at p. At p∈Sθ the latter gives equality of c; using the fixed-c slice hypothesis in Y gives the X(q) class. This establishes mean refinement of L×X'. Consequently
    Z(L) Z(X)^θ ≤ Z(L×X') ≤ Z(W)^(1−θ) Z(T)^θ
                 ≤ Z(L)^(1−θ) Z(T)^θ.
For Z(L)>0 cancel and take positive θ-th root to find Z(T)≥Z(L)Z(X); for Z(L)=0 it is automatic. No assumption that Z(X) or Z(T) is positive required.

For general L knowing c only at o, tell c on Sθ and apply the proved case to refined L. This changes T only by telling c on Sθ. The refined Z(L) is ≥ original Z(L), so the same lower bound holds for T told on Sθ for every θ>0. As θ→0, continuity in the told set gives the original T size, because c was already known at o. Thus
    Z(L×_c Y,μ⊠ν)≥Z(L,μ)Z(X,ν).
Crucial: c known at a point and each fixed-c slice refinement; neither global equality nor arbitrary ordinary products alone is sufficient. Example within ordinary two-leg matrix model if no point knows c: L has two samples with all partitions trivial, weights (1,1), so its scalar tensor is 2 (rank 1). Let X have samples x∈{0,1} with weights (1,−1) and both legs know x; matrix diag(1,−1) has rank 2. Set c to the old sample label and make Y on both legs know x+c mod 2. Both fixed slices refine X, but T is the zero matrix (the two signed diagonal matrices cancel). This refutes dropping knowledge in this model, not the source theorem.

## 3. Upper telling bound and cardinal improvement

Let nonempty compact A⊆B and c known on A. Let M be a finite nonempty codomain of size m. Identify M with cyclic additive group Z/mZ solely for a finite reindexing. With a∈M as an additional sample index told on A, form twisted layout N: L on s, index a known on A, and a+c(s) told on B. For a fixed, equality of a+c(s) gives equality of c(s); hence the twisted result gives
    m^V(A) Z(L told c on B)≤Z(N).
Reindex by the bijection (a,s)↦(a+c(s),s). The product layout of L and the new index on B refines N: old class is known, and for p∈A⊆B one recovers a by subtracting the already known c(s). The weight μ(s) is unchanged. Therefore
    Z(N)≤m^V(B) Z(L),
and division by positive m^V(A) proves upper growth ≤m^[V(B)−V(A)].

Sharper finite bound: discard zero samples via §1 and shrink codomain to actual active image of c; if all weights zero the result is trivial. Put m_eff=|c({s:μ(s)≠0})|≥1, then the same proof gives m_eff instead of m. No unused alphabet penalty. This corollary is independent of the guessed size of any actual candidate functional. If m_eff=1 telling has exactly no effect. Taking L to be a discrete index on S, A=I⊆S∩T, B=T, and telling it gives GHZ on S∪T, hence V(S∪T)+V(I)≤V(S)+V(T) (use m=2). This supplies the submodular premise for 066 §1 from the prior estimates, avoiding circular use of rate additivity in proving twisted products.

## 4. Symmetric lower telling bound

Let finite group Γ act on finite samples and transitively on nonempty M; c equivariant, partitions invariant under simultaneous action, weights invariant. Require a point knowing c and B containing the entire compact support of L. Write H=stabilizer of a fixed a0, choose g_a sending a0 to a, then
    e_a(b,h)=g_b h g_a^(−1)
is a bijection M×H→Γ for each a and e_a(b,h)·a=b. Proof: given g, b=g·a and h=g_b^(−1) g g_a fixes a0. This elementary formula supplies the source's simultaneous orbit-stabilizer, including nonfree action.

Let X have independent indices b on B∪A and h on B. Let Y on (a,b,h) tell b on A and e_a(b,h) on B. For each a, that bijection guarantees X partitions are refined by Y. The twisted bound gives
    Z(L)m^V(B∪A)|H|^V(B)≤Z(N),
N the twisted layout. Define k=e_{c(s)}(b,h) and move (s,b,h)↦(k·s,k). This is a bijection: inverse applies k^(−1) to the moved sample, then e_{c(s)}^(−1) to k. The product layout P of L told c on A with independent Γ index on B refines N after this move:
- at p in L.support⊆B, equality of k is known, so simultaneous invariance recovers the old class of s from that of k·s; outside support old class is trivial;
- on A, new c(k·s)=k·c(s)=b, exactly the needed label;
- on B, k is the required e_{c(s)}(b,h).
Weights are preserved by Γ-invariance. Thus Z(N)≤Z(L told c on A)|Γ|^V(B). With |Γ|=m|H| and positive factors, cancellation yields
    Z(L)m^[V(B∪A)−V(B)]≤Z(L told c on A).
This uses no free-action assumption and is purely a finite group relabeling argument. It is not an inequality for arbitrary group-less refinements. In a block of n-fold products the position permutations preserve weights (commutativity of coefficients), and all partitions by simultaneous componentwise permutation. Row and column rearrangement orbits are transitive; the second refinement remains invariant because equality of column labels is invariant under their induced permutation. The source applies the estimate twice; since both rate increments nonnegative, gain at least total growth times log min(row count,column count), with error already bounded in 066 §5. This closes the two missing fibre estimates at the conditional layout level.

## 5. Types, degeneration and sums: quantitative proofs

For finite alphabet size m≥1, word length n, any permutation-invariant statistic has at most
    C_n=binom(n+m−1,m−1)
nonempty fibres (occupancy vectors). This sharpens the candidate's (n+1)^m; also C_n≤(n+1)^(m−1) since the last count is determined. The case m=1 has C_n=1. If all fibres of the power have size ≤b^n, the max-sum estimate gives Z^n≤b^n C_n^V, V fixed support rate, hence
    Z≤b exp(V log C_n/n)≤b exp(V(m−1)log(n+1)/n)
for n≥1. If b=0 the original size is zero. This yields the limiting type lemma with explicit smaller loss. For finitely many locally known integer functions f_i, take statistic their vector of word totals, which is invariant. Each fibre can be extracted from the original tensor power by local projections at the points p_i that know f_i (composition is allowed even if some p_i coincide). If ∑_i f_i(s)≥0 for μ(s)≠0, a nonzero-weight word has every summand nonnegative. Its total sum equals zero iff every per-letter sum equals zero. Thus the type fibre of the desired reduced power is either zero or exactly the projection of the original power onto the specified local totals. All fibres have size ≤Z(original)^n. The type bound gives the exact degeneration inequality. This proof is valid even with coefficient cancellations, since the projections operate on known classes, not arbitrary samples. No infinite field or polynomial interpolation assumed. For empty function family degeneration is identity. Without nonnegative support exponents it fails: all-ones 2×2 matrix, locally known row i and column j, f_1=i and f_2=−j; retaining i=j raises rank from 1 to 2. This is a counterexample to dropping that hypothesis.

Triangle bound: on three sides p q, q r, r p take independent indices x,y∈{0,...,N−1}, z∈{0,...,2N−2}. Local integers z(z−2x), (x+y)^2, −2yz known respectively at p,q,r add to (z−x−y)^2≥0. Retaining zero via degeneration gives z=x+y, N² samples distinguished by every pair of coordinates, hence each corner knows the whole sample. Even coincident corners strengthen rather than invalidate knowledge. For d_ij the wire distances,
    N^(2V({p,q,r}))≤N^(d_pq+d_qr)(2N−1)^d_rp .
For N≥2, rearrange:
    2V({p,q,r})≤d_pq+d_qr+d_rp+d_rp log(2−1/N)/log N.
This sharpens the dyadic source correction (log 2/log N); taking N→∞ gives half-perimeter. The full triangle inequality for V now follows from submodularity only in the source's insertion direction, not an assumption of ordinary perimeter.

Direct sum layout = L with index i known at every point of support, weight μ_i(s). Let V>0 and a_i=Z(L,μ_i)^(1/V). For a word of index type t with counts n_i, total n, there are C(t)=n!/∏n_i! rearrangements. Choose a deterministic permutation taking a fixed representative to each arrangement. In the corresponding component permute all sample coordinates back to fixed representative; since each point knows the index word, this identifies the type with product of fixed ordered factors plus independent tag among C(t) possibilities, weights correspond exactly. Outside support partitions are all trivial. Thus root of type size is C(t)∏ a_i^n_i. Since a type is known at a point, its size≤Z(D)^n, and since every type is bounded by (∑ a_i)^(nV) by the multinomial expansion, the finite max-sum bound gives
    max_t C(t)∏ a_i^n_i ≤ Z(D)^(n/V) ≤ C_n (max_t C(t)∏ a_i^n_i).
Also ∑_t C(t)∏ a_i^n_i=(∑a_i)^n, so for every n≥1
    (∑a_i)/C_n^(1/n)≤Z(D)^(1/V)≤(∑a_i) C_n^(1/n).
Let n→∞ to get Z(D)=(∑a_i)^V, including all-zero case; empty index yields zero. Subsequently forgetting the direct-sum index gives original weighted sum, so Z(L,∑μ_i)^(1/V)≤∑a_i. This supplies the exact sum law in 066 §3. For triangular rank inequality: if on nonzero support c'≤c, and each point of support knows one of c,c', the zero degeneration retaining c=c' is allowed using local integers c and −c'. On that diagonal every point knows the common tag and the direct sum of diagonal blocks has exactly the diagonal size, via injective support bijection s↦(s,c(s)). Its root size is therefore the sum of the diagonal roots, ≤Z(original)^(1/V). All rank laws here have V>0 where roots are used. No claim that the root equals ordinary matrix rank on all layouts.

The coarse difference inequality needed in 066 follows directly by expressing retained weight as total minus discarded with scalar −1 of trivial absolute value, and max-sum bound at two terms. In particular all finite layout inputs to the previously conditional contraction arithmetic are now paper-reconstructed given the geodesic functional and simulation axioms; the existence of these axioms' models remains an external obligation.

## 6. Exact reproducible toy checks

Python 3 standard library. Two-leg rational matrix rank experiments for twisting (not a proof of candidate functional existence), finite label tests for both fibre estimates including nonfree symmetric actions, triangle arithmetic and multinomial counts. Two explicit failed-hypothesis examples above included. No cryptographic targets/data.

```python
from itertools import product,permutations
from fractions import Fraction as Q
from collections import Counter
from math import comb,prod
def rank(A):
    A=[list(map(Q,r)) for r in A]; k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        z=A[k][j]; A[k]=[v/z for v in A[k]]
        for i in range(k+1,len(A)):
            z=A[i][j]; A[i]=[a-z*b for a,b in zip(A[i],A[k])]
        k+=1
        if k==len(A): break
    return k
# Ordinary two-leg matrix model: c is the old row, and both new labels
# are permuted within each value of c. Nonzero and signed weights included.
mats=[((0,0),(0,0)),((1,0),(0,0)),((1,1),(1,1)),((1,0),(0,1)),
      ((1,0),(0,-1)),((1,2),(3,4)),((1,-1),(-1,1)),((0,1),(1,0)),((2,3),(0,1))]
twisted=0
for L,X in product(mats,repeat=2):
    for bits in product(range(2),repeat=4):
        T=[[0]*4 for _ in range(4)]
        for a,b,r,s in product(range(2),repeat=4):
            T[2*a+(r^bits[a])][2*b+(s^bits[2+a])]+=L[a][b]*X[r][s]
        assert rank(T)>=rank(L)*rank(X)
        twisted+=1
# Lack of a point knowing c: two opposite copies cancel.
assert rank([[0,0],[0,0]])==0 and rank([[1,0],[0,-1]])==2
# Failure without nonnegative support exponent: all-ones matrix, i-j=0.
assert rank([[1,1],[1,1]])==1 and rank([[1,0],[0,1]])==2

# Upper refinement partition implication under cyclic relabelling.
upper=0
for m in range(1,6):
    W=list(product(range(m),range(m),range(2))) # index, c, ancillary value
    for u,v in product(W,repeat=2):
        a,c,z=u; b,d,w=v
        same=(a+c)%m==(b+d)%m
        for p in range(3): # 0 in A subset B, 1 in B only, 2 outside B
            old=(c==d) if p==0 else (z==w)
            P=old and (p==2 or same)
            N=old and (p!=0 or a==b) and (p==2 or same)
            assert not P or N
            upper+=1

# Symmetric refinement: S_m acts on first sample coordinate; nonfree orbit.
def comp(g,h):return tuple(g[h[i]] for i in range(len(g)))
def inv(g):return tuple(g.index(i) for i in range(len(g)))
sym=bijections=0
for m in range(1,5):
    G=list(permutations(range(m))); H=[h for h in G if h[0]==0]
    reps=[next(g for g in G if g[0]==a) for a in range(m)]
    W=list(product(range(m),range(2),range(m),H)) # old label, bit, new label, stabilizer
    def key(s):
        a,z,b,h=s
        return comp(comp(reps[b],h),inv(reps[a]))
    def move(s):
        a,z,b,h=s; k=key(s)
        assert k[a]==b
        return (k[a],z,k)
    assert len(set(map(move,W)))==len(W)==2*m*len(G)
    bijections+=len(W)
    for u,v in product(W,repeat=2):
        a,z,b,h=u; aa,zz,bb,hh=v
        k,l=key(u),key(v)
        for p in range(3): # B={0,1}, A={2}
            old=(a==aa if p==0 else z==zz if p==1 else True)
            moved=(b==bb if p==0 else z==zz if p==1 else True)
            P=moved and (p!=2 or b==bb) and (p==2 or k==l)
            N=old and (p!=2 or b==bb) and (p==2 or k==l)
            assert not P or N
            sym+=1

# Triangle degeneration: local exponent sum and pair recovery.
triangle=0
for N in range(1,13):
    sol=[]
    for x,y,z in product(range(N),range(N),range(2*N-1)):
        a=z*(z-2*x);b=(x+y)**2;c=-2*y*z
        assert a+b+c==(z-x-y)**2>=0
        if a+b+c==0:sol.append((x,y,z))
        triangle+=1
    assert len(sol)==N*N
    assert all(len({(s[i],s[j]) for s in sol})==N*N for i,j in ((0,1),(0,2),(1,2)))
# Multinomial bound with exact zero and nonzero weights.
types=0
for m in range(1,5):
    for n in range(0,7):
        C=Counter(tuple(s.count(i) for i in range(m)) for s in product(range(m),repeat=n))
        assert len(C)==comb(n+m-1,m-1)
        for a in product(range(3),repeat=m):
            vals=[c*prod(x**k for x,k in zip(a,t)) for t,c in C.items()]
            assert sum(vals)==sum(a)**n
            assert max(vals)*len(C)>=sum(a)**n
            types+=1
print(twisted,upper,sym,bijections,triangle,types)

```

Observed exit 0, output `1296 11748 114684 238 11518 840`. Columns: 1,296 twisted matrix ranks, 11,748 upper-refinement partition implications, 114,684 symmetric-refinement implications, 238 samples in checked action bijections, 11,518 triangle tuples, and 840 multinomial cases. All arithmetic exact. The two degenerate-hypothesis rank calculations are extra. No Lean/lake installed.

## 7. Next obligation

Move to common-pin and local-functional extension interface (Gaussian/ProductFormula/LocalFunctional, previously 035); then reconcile rank product cancellation, local/global rank limits and analytic comparison. The source's spread/fibre and layout sum/triangle laws are now conditional on the same earlier functional premises rather than additionally on unexamined layout inequalities. No independent non-tree seed, ERH or BSD proof; no decisive global gap established.
