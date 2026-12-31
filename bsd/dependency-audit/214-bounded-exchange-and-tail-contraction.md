# Audit 214 — bounded exchange, two-flag tails and clamping

2026-12-31. Continue checkpoint 213 (final audit a34235c4905e57e406ddc310318ae88f2833bf2b); charter, log and latest audit read first. Candidate uploaded OpenAI *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Scope §7.6.3 pp.482–483, plus explicit metric error needed at start of §7.6.4 pp.483–484. Historical baseline through Dec 18 unchanged. Ordinary finite-dimensional vector space lemmas proved separately from candidate generalized-category assertions.

## 1. Ordinary cut calculation for Def.7.48

Let V be nonzero finite-dimensional over any field, with finite real-score decreasing upper-cut flags A_s, B_s (upper includes equality), and k>0. Identify copies by an actual linear isomorphism, written identity in chosen coordinates. Put W=V⊕V, graph D={(x,x)}. The shifted input flag F_s=A_{s+2k}⊕B_{s+k}. In a common adapted basis for F and D, adding 2k to scores in D gives cut E_s=F_s+(F_{s−2k}∩D). This formula is intrinsic; adaptation follows by extending nested intersections F_s∩D and lifting bases on W/D, or by the two-chain apartment property. Now F_{s−2k}∩D consists of the diagonal on A_s∩B_{s−k}; consequently
    π_2 E_s = B_{s+k} + (A_s∩B_{s−k}),
    E_s∩V_1 = A_{s+2k} + (A_s∩B_{s+k}).
For the second identity a vector (u,0) in E_s equals (a,b)+(x,x) with a∈A_{s+2k}, b∈B_{s+k}, x∈A_s∩B_{s−k}; b=−x implies x∈B_{s+k}. Conversely every such x gives (x,0) by taking b=−x. Characteristic two not required.

After the final +k shift on the first output, its cut is A_{s+k}+(B_s∩A_{s−k}). Thus outputs U=C_{A,k}(B), V'=C_{B,k}(A), where C_{B,k}(A)=(A∧(B+k))∨(B−k), flag order given by inclusion of all upper cuts. This proves both displayed formulas p.482 exactly in ordinary vector space geometry. The bounds B−k≤C_{B,k}(A)≤B+k follow from the included smaller cut and containment of both summands in the larger. Since A and B admit a common adapted basis, each output has scalar scores clamped to the corresponding interval in that basis. In particular one output's score shift relative to its original copy is bounded by k (and RMS by k), and the squared distance from C_{B,k}(A) to A is exactly E[(|a−b|−k)_+²] in their two-flag law. This only uses a common basis for two flags, not simultaneous laws for three flags.

## 2. Height budget, conditional candidate transfer

Use d_whole for the degree of either original copy and d_graph for that of the chosen graph subbundle before strictification. Suppose additive direct-sum degrees, translation of all scores by c increases flag degree by c d_whole, degree is superadditive under addition of flags, and grading by V_1 with projection to V_2 has sum of degrees ≥ original combined degree. These are precise hypotheses. Then shifts −2k and −k cost 3k d_whole in degree, addition of graph indicator gains at least 2k d_graph, and the final +k adds k d_whole. Hence
    deg U+deg V' ≥ deg A+deg B−2k(d_whole−d_graph),
or H(U)+H(V') ≤ H(A)+H(B)+2k(d_whole−d_graph)/μ for H=−deg/μ with equal slot lengths μ. This algebra explains the sign and factor exactly. It does not show that the graph subbundle is legal, that deg_graph is controlled by the chosen identification, or that the exact arithmetic degree rules hold. Candidate §3.6.2.5 pp.81–82 cites [34] §17.1 for grading inequality; Def.3.67 pp.90 onward and [34] §7.5 provide separation including nonnegative projection rebate. Public search for those precise [34] sections did not expose the exact text in this increment. The corrected/paired construction of Prop.7.7 and graph recovery remain dependencies; no degree rule follows solely from vector-space dimensions.

## 3. Ordinary metric comparator contraction

Define pair law of two flags by normalized dimensions of intersections of cuts, with double finite difference masses. Two adapted bases give the same law (dimension formula), nonnegative masses and marginals summing to 1. Let ρ be RMS of score differences. Ordinary finite-rank modular-lattice filtration space with strictly increasing additive rank is CAT(0), with the apartment addition of flags and Euclidean geodesic segments: Cornut (2018), §2.3.4, Proposition 6 (§2.3.8); see sources below. Here use the rank dimension, normalized by ambient dimension; constant factors do not change CAT(0).

Independent derivation of the nonexpanding addition needed here: for fixed flag D and any F,G, paths F+tD, G+tD (t≥0) are geodesic rays of equal speed, since each pair with D shares an apartment. Distance between these paths is convex in t by CAT(0) convexity, and is bounded by ρ(F,0)+ρ(G,0) via the intermediate tD, using the same apartments. A convex function bounded above on [0,∞) cannot increase: a strictly positive secant slope implies unboundedness. Thus ρ(F+tD,G+tD)≤ρ(F,G). No assumption that all three F,G,D share an apartment.

Grading by a fixed subspace Q is nonexpanding: for any cuts X,Y,
    dim(X∩Y) ≤ dim(X∩Y∩Q)+dim(π X∩π Y).
Indeed π(X∩Y)⊂πX∩πY and rank-nullity. Marginal cut dimensions are exactly preserved in (X∩Q,πX) by rank-nullity. Thus joint upper tails only increase after grading, while marginals stay fixed. To see why squared distance decreases, shift both finite score sets above zero and use E[ab]=∫∫ Pr(a≥s,b≥t) ds dt, with marginal squares unchanged; squared difference is E[a²]+E[b²]−2E[ab]. This is equivalent to Cornut §2.3.3 Lemma 4. With direct-sum normalization 1/(2 dim V), grading into equal copies yields half sum of squared distances. Apply nonexpanding addition and grading to the shifted pair A,B and shifted pair Z,Z, where Z is any common comparator. Original shifts and final +k are common for corresponding copies and preserve distances. The exchange of Z,Z fixes both by the exact clamp formula. Therefore
    ρ(U,Z)²+ρ(V',Z)² ≤ ρ(A,Z)²+ρ(B,Z)².
This is the manuscript's comparator bound without any common 3-flag apartment. To transfer to candidate strictification, need faithful additive length on relevant cuts, CAT(0) property or its nonexpanding addition substitute, grading inequality, exact images and the actual graph identification. Ordinary theorem does not establish those for the generalized category.

## 4. Directed upper tails under meet, join and clamp

Write T(A,B)=Pr(a>b). At each score b of B, take image of A_{>b}∩B_b modulo B_{>b}; its dimension divided by dim V contributes to T. This follows from a simultaneous adapted basis of A,B. Thus T increases with A by inclusion; it decreases with B by the complement 1−T=Pr(b≥a), computed on grades a of A using the weak upper cut B_a. Strict and weak thresholds cannot be interchanged at atoms.

For D=B∨Z (pointwise sum of upper cuts), first T(A,D)≤T(A,B). Fix a grade b of D. By finite flags (A∨Z)_{>b}=A_{>b}+Z_{>b}, and Z_{>b}⊂D_{>b}⊂D_b. Consequently modularity gives
    (A_{>b}+Z_{>b})∩D_b=(A_{>b}∩D_b)+Z_{>b}.
After projection modulo D_{>b}, the added term vanishes. This yields T(A∨Z,B∨Z)=T(A,D)≤T(A,B). Meet follows by duality: dual flags have reversed scores, with upper cut at s annihilator of strict cut at −s; meet becomes join, while T(A,B)=T(B*,A*) because pair score law is (−b,−a) in an adapted dual basis. Hence T(A∧Z,B∧Z)≤T(A,B). These exact ordinary arguments suffice for any modular setting admitting the same dimension/length identities and an order-reversing dual, or use candidate's weak complementary grade argument directly if no dual installed.

Let C be fixed join, meet, or composition of these with fixed bounds, including C_{Z,k}. Such maps are monotone and satisfy C(B+t)≤C(B)+t for t≥0: translating all inputs translates output, and shifting fixed bounds upward can only increase it. Thus
    Pr(C(A)>C(B)+t) ≤ T(C(A),C(B+t)) ≤ T(A,B+t)
for every t≥0. Reverse A,B and add to obtain Pr(|C(A)−C(B)|>t)≤Pr(|A−B|>t), even with ties at t=0. Integrate the tails: for p>0 and cap q>0,
    E[min(|C(A)−C(B)|,q)^p] ≤ E[min(|A−B|,q)^p],
since E[min(X,q)^p]=∫_0^q p t^(p−1)Pr(X>t)dt. Untruncated versions follow by q→∞. This proves truncated first and second moments and full L1/RMS contraction for ordinary flags. In particular fixed meet/join are individually 1-Lipschitz in either argument by symmetry, so changing a clamp center from B to B0 changes the output RMS by ≤2ρ(B,B0) by changing one bound at a time. Ordinary proof only: persistence of sharp threshold laws after quotient/coarsening should be checked via representatives and continuous integrated costs, not presumed at atoms.

## 5. Quantitative error for §7.6.4

For fixed common clamp C_{B,k}, clamped differences have absolute value ≤2k because both outputs are in [B−k,B+k]. This follows in the pair law by both inclusions C(A)≤C(A')+2k and vice versa. For k≥1 and x∈[0,2k], x²≤4k² min(x,1). Hence a tolerance E[min(|a−a'|,1)]≤δ gives
    ρ(C(A),C(A'))≤2k sqrt(δ).
This justifies the middle-term bound p.484 with fixed k. Last term for C(B,C2) is tail RMS above k by §1; it tends to zero as k→∞ for a fixed finite-second-moment pair, or uniformly if their squared differences are uniformly integrable. Counterexample to reversing order or omitting clamp/UI: on a common rank-n basis, one score difference n and all others zero has truncated mean 1/n→0 but RMS sqrt(n)→∞. Thus merely improving gauge tolerance does not control RMS before clamping, and uniform integrability cannot be inferred from bounded truncated mean. With height cost 2kδ (assuming d_whole−d_graph≤μδ), choose k after fixing B and tail tolerance, then δ with k fixed. No claim of full envelope equality this run: recovery, cap trimming, ability to discard the first output without losing height, and Prop.6.16 identification remain open.

## 6. Sources

Historical comparator: Christophe Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Mathematici 10(2), 2018, pp.3–49, publication 2019-03-04, DOI 10.5802/cml.49, https://www.numdam.org/articles/10.5802/cml.49/ ; arXiv:1703.08047 first posted 2017-03-23. Author PDF https://webusers.imj-prg.fr/~christophe.cornut/papers/HNtens.pdf, §2.3.3 Lemma 4 (chain grading increases pairing), §2.3.4 apartment pairing, §2.3.8 Proposition 6 CAT(0) and geodesics; text checked. Hypotheses finite-length modular lattice with rank function as defined there, not the candidate's unrestricted nonstandard legal category. Candidate [34] Dec 19 2026 remains separate; no new proof of its general rules claimed.

## 7. Reproducible exact evidence

Exhaustive all 22 ordinary flags on F2² with scores 0,1,2,3 (4 constant and 18 two-grade flags on three lines), k=1,2,3, all common comparators, directed thresholds 0..3. Graph computed explicitly in F2⁴ by XOR span; counts use normalized dimensions up to common factor 2. Passed 8,712 graph cut pairs, 31,944 comparator comparisons, 170,368 one-sided tail inequalities (all ordered triples for both fixed joins/meets and two clamps), 1,452 clamp-motion identities: total 212,476 exact checks. No floating error or Lean run; ordinary flags only, no real cryptographic objects.

```python
from itertools import product
from functools import lru_cache
# V=F2^2, scores 0..3, subspaces as sets of vectors encoded by two bits.
V=frozenset(range(4)); O=frozenset({0})
lines=[frozenset({0,i}) for i in (1,2,3)]
def join(U,W):return frozenset(x^y for x in U for y in W)
def dim(U):return len(U).bit_length()-1
def cut(F,s):return V if s<0 else O if s>=4 else F[s]
def flags():
    for a in range(4):
        yield tuple(V if s<=a else O for s in range(4))
        for b in range(a+1,4):
            for L in lines:
                yield tuple(V if s<=a else L if s<=b else O for s in range(4))
def clamp(A,B,k):return tuple(join(cut(B,s+k),cut(A,s)&cut(B,s-k)) for s in range(4))
def meet(A,B):return tuple(U&W for U,W in zip(A,B))
def jn(A,B):return tuple(join(U,W) for U,W in zip(A,B))
@lru_cache(None)
def law(A,B):
    d=lambda i,j:dim(cut(A,i)&cut(B,j))
    z=tuple((a,b,d(a,b)-d(a+1,b)-d(a,b+1)+d(a+1,b+1)) for a,b in product(range(4),repeat=2))
    assert sum(m for a,b,m in z)==2 and all(m>=0 for a,b,m in z)
    return z
def d2(A,B):return sum(m*(a-b)**2 for a,b,m in law(A,B)) # unnormalized
def tail(A,B,t):return sum(m for a,b,m in law(A,B) if a-b>t)
fs=list(flags()); assert len(fs)==22 and len(set(fs))==22
ncut=ncomp=ntail=nmove=0
for A,B,k in product(fs,fs,(1,2,3)):
    U,W=clamp(B,A,k),clamp(A,B,k)
    for s in range(-1,5):
        D=frozenset(x|(y<<2) for x in cut(A,s+2*k) for y in cut(B,s+k))
        G=frozenset(x|(x<<2) for x in cut(A,s)&cut(B,s-k))
        E=join(D,G)
        assert frozenset(x>>2 for x in E)==cut(W,s)
        # first output shifted by +k; at threshold s use graph sum at s-k.
        v=s-k
        D=frozenset(x|(y<<2) for x in cut(A,v+2*k) for y in cut(B,v+k))
        G=frozenset(x|(x<<2) for x in cut(A,v)&cut(B,v-k))
        E=join(D,G)
        assert frozenset(x for x in E if x<4)==cut(U,s)
        ncut+=1
    assert d2(W,A)==sum(m*max(abs(a-b)-k,0)**2 for a,b,m in law(A,B))
    nmove+=1
    for Z in fs:
        assert d2(U,Z)+d2(W,Z)<=d2(A,Z)+d2(B,Z)
        ncomp+=1
for A,B,Z in product(fs,repeat=3):
    for X,Y in [(jn(A,Z),jn(B,Z)),(meet(A,Z),meet(B,Z)),(clamp(A,Z,1),clamp(B,Z,1)),(clamp(A,Z,2),clamp(B,Z,2))]:
        for t in range(4):
            assert tail(X,Y,t)<=tail(A,B,t)
            ntail+=1
print("graph cut pairs",ncut,"comparator bounds",ncomp,"one-sided tail bounds",ntail,"clamp motion identities",nmove,"total",ncut+ncomp+ntail+nmove)
```

## 8. Disposition

Proved ordinary cut identities, comparator contraction via CAT(0) rays and grading, full directed tail contraction and quantitative clipping bounds. Candidate Def.7.48 height inequality reconstructed conditional on degree/separation, legality and graph realization. Next §7.6.4 pp.483–484 arbitrary competitor comparison, envelope equality, log-determinant independence and boundary continuity. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global contradiction.
