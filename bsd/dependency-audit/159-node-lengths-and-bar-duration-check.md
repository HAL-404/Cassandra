# Audit 159 — node lengths, bar-duration check and pair laws

Date: 2026-12-29 (Central). Continues audit 158. Historical through Dec.18 baseline unchanged.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*: §§3.8.1–4 pp.112–117, Definition 3.84, Theorem 3.85, eqs.(3.11)–(3.15), Examples 3.86, 3.88, Definition 3.89, Example 3.90. Checked supporting Theorem 3.50 pp.72ff, Definition 3.64 pp.87–88, Theorem 3.65 pp.88–90 and audits 154–158. Recomputed PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L37120), main.tex blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Fresh examination 13255–13350 pole/calculus; 13645–13683 bar reduction and rebate; 13750–13826 specialization and intersection comparison; 37120–37230 nodes, branch labels and required diagram axioms; 37460–37523 joint-evaluation loss; 37775–37906 valuation lengths and regular factors. These are conditional on actual local diagrams and the weak-curve model, not independent evidence of their legal realization.
- Classical comparator: Stacks Project [Definition 10.68.1, 00LF](https://stacks.math.columbia.edu/tag/00LF) (regular sequences), [Lemma 10.52.3, 00IV](https://stacks.math.columbia.edu/tag/00IV) (ordinary module length additivity, page has 2018 discussion); ordinary ideal fiber-product sequence proved below without assuming ideals comaximal. Historical ordinary algebra, not the manuscript's nondiscrete normalized length.

## 1. Simultaneous restriction and trim comparison

Theorem 3.85 summarizes Theorem 3.82 for the elliptic parameters. The actual dependency chain is joint selection and tensor model, then Theorems 3.65 + 3.75 → 3.80 → 3.82 → 3.85. The system, branch labels and optimizers must be fixed before choosing bands/prime tests. Reuse audits 157–158 for this conditional transfer; no independent existence assertion.

For vertical matrix M, with infinity row-sum norm, the basis matrix is conjugate (up to permutations) to the embedding block diagonal by repeated copies of the integral basis embedding matrix B. The norms of repeated block diagonals equal the single-block norm. With C_B=||B||∞||B^-1||∞≥1, both directions give cost discrepancy ≤log(C_B)/n, including log^+ and zero matrix convention. By the basis-cost bounds this is negligible at g1. For matching, b=ceil(n/log 2) and t_q≥b_n(M_q)+1 ensure n b_n(M_q)+log C_B ≤ n t_q≤bt_q log 2, so the prefix graph satisfies the tape entry bound. Here log C_B/n ≤1 eventually; the premise is uniform over retained families. The tape/section identification follows from shared interval labels and radix compatibility, not any map between independently chosen models.

For eq.(3.13), one-sided length loss follows by induction along the nonduplicating computation: match leaf cuts and keep the trimmed cut contained in the untrimmed cut. A new graph on a prefix of length a−t_q costs at most t_q times the normalized source width factor (in the single-copy units of the theorem). Transport by the common graph and projection contract distance, and grading yields additive lengths of its kernel and projected cut. Thus for nested input cuts the two grading output losses are nonnegative and sum to input length loss. An acyclic computation with each output used at most once charges every graph restriction once (not once per subsequent split output). Theorem 3.50 gives normalized total ≤Σ_q t_q/a, and matching moves the trimmed result to the sections at g1. This argument relies on the stipulated graph-unit bound and legal jointly decoded gates; in a different convention with several parallel source copies the cost must include their normalized length. If an output is copied and used repeatedly, sum of output errors can multiply, so that qualification cannot be discarded. Fine rank/length estimates do not imply degree equality on intermediate wires.

## 2. Bar-duration check: extraction ambiguity, not a manuscript error

Let U⊂A⊕B, π projection to B, global kernel K=U∩A and image I=πU. Let bar J_v have duration u_v≥0; reduction has length u_v len(U), respects inclusion, coordinate shears and direct sums, but need not commute with projection or intersection. The local image π bar(U) lies in bar(I); local kernel K_loc contains bar(K). Exactness of both projection sequences gives
u_v len(I)−len(π bar(U)) = len(K_loc)−u_v len(K) ≥0.
This is precisely (3.14), with the second identity justified by additivity. It is a cokernel length as well. Formula is valid for arbitrary allowed bar durations, not just unit bars.

Now for X,Y finite-degree cuts in one bundle, U is the image of X⊕Y under (x,y)↦(x,x−y), with same degree by invertible integral shear and sign symmetry. The kernel on the first coordinate is X∩Y; local kernel is bar(X)∩bar(Y). Therefore the correct conclusion of separation with rebate is
Σ_v n_v [len(bar(X)∩bar(Y)) − u_v len(X∩Y)] ≤ deg(X∩Y)+deg(X+Y)−deg(X)−deg(Y).
Separation also ensures X∩Y and X+Y have finite degrees (finite left before applying it and independent finite upper bounds). [34] 13665–13683 explicitly subtracts the **reduced** global intersection, so supports this correction.

The initial pdftotext extraction of Example 3.86 p.114 appeared to subtract len(X∩Y) rather than u_v len(X∩Y). **Visual inspection of the original rendered PDF at 155 dpi resolves the ambiguity:** it actually subtracts len(overline(X∩Y)), with an overbar spanning the entire intersection, and the preceding sentence also has that overbar. This equals u_v len(X∩Y) by the bar length axiom. Therefore the actual printed formula is correct for arbitrary allowed bars, and no manuscript correction is needed. The PDF page render is decisive here; the text extraction drops the spanning overline.

Diagnostic counterexample to the *unbarred transcription only*: take X=Y a positive-length finite-degree cut (e.g. whole section of positive width), a single positive-weight place and duration u_v=2. The true deficit is zero since the reductions are equal. The incorrectly transcribed left is n_v len(X)>0, right zero. This example explains why preserving the overline matters; it does not refute the source equation. Keep the actual duration on long bars needed for nodes; no division of the degree rebate by u_v is permitted without a separate argument.

## 3. Node length: explicit regular-powers proof

Let A=W(O_{C_p^flat}) as in source. Coherent Teichmüller powers Θ_g with logarithmic valuation g multiply by addition of valuations. For shifts j_i<j_j, g_i=(log p)p^(-j_i)>g_j>0; put x=p−Θ_{g_i}, y=p−Θ_{g_j}, m=min(g_i,g_j)=g_j. Then
x−y=Θ_m(1−Θ_{g_i−g_j}).
The parenthetical element is a unit (its reduction modulo p in the valuation ring is a unit). Consequently (x,y)=(p,Θ_m), since both Θ_{g_i},Θ_{g_j} divisible by Θ_m. For a station and digit tag y=p the same ideal equality holds with m=g_i. By the station-kernel calculation [34] 37777–37795, A/(x) is the untilt valuation domain via θφ^{j_i}, and A/(p) is also a domain. Distinct shifts give nonzero image of y modulo x because the two evaluated terms have distinct valuations; the same holds with x,y interchanged. In a digit-station case p nonzero in the untilt and Θ_g nonzero in the characteristic-p valuation domain. In A itself x and y are nonzerodivisors (A domain under the Witt construction). These assumptions give regularity in either order without a Noetherian hypothesis.

General elementary lemma: if x is regular on R and y regular modulo x, then y is regular modulo x^a for every positive integer a. If ya∈(x^k), reducing mod x forces a=x a_1. Cancel x to obtain ya_1∈(x^{k−1}); induction proves a∈(x^k). Thus y^b regular modulo x^k. Apply the symmetric proof to x modulo y^b. In R/(y^b), multiplication by x^r now identifies each x-adic layer x^r/(x^{r+1}) with R/(x,y^b), for r<a, interpreted inside quotient by x^a. In R/(x), similarly filter by powers of y; each layer R/(x,y). Therefore R/(x^a,y^b) has a finite filtration with ab factors R/(x,y). Also x^a R∩y^b R=x^a y^b R: if y^b z∈(x^a), then by regularity z∈(x^a). This proves the two key algebraic consequences without invoking a Noetherian composition series.

For A the base factor A/(p,Θ_m) has valuation length m per basis coordinate by [34] §16.3, not ordinary composition length in a nondiscrete valuation ring. Assuming the additive valuation length on the finitely presented rectangle modules as established there, filtration gives exactly abm. On a free module of N0 D copies this multiplies by N0 D; tensoring by O_K as abelian coefficient lattice is finite free over A of rank D (including ramification). The length formula is for whole free coordinates; identifying arbitrary interval cut diagrams is still an imported realization condition.

## 4. Sharper long-bar threshold and exact fiber-product diagram

Let a=nt_i, b=nt_j, positive integers (for digit t_j=d'). Since Θ_m is a unit multiple of x−y, binomial expansion gives
Θ_{(a+b−1)m} ∈ (x^a,y^b)
by the pigeonhole fact that each term has at least a factors x or b factors y. The source uses exponent a+b, which is safe but loses one factor. Thus a truncating Θ_{nhρ} kills the node provided nhρ≥(a+b−1)m. In particular for two ordered bands I_i,I_j and s_j=p^k s_i,
h ≥ (t_i+t_j−1/n)(log p)/inf I_j
is sufficient, since m/ρ≤m/r=(log p)/s_j and ρ≥r. For station plus digit replace inf I_j by inf I_i. This improves the manuscript's uniform bound (t_i+t_j) log p / inf I_i; in the two-station case the higher frequency can be used. Choose rational bar with a strictly greater duration than the bound when strict comparison is required. Moderate thicknesses and reciprocal endpoints and log p≤log d (not necessarily p moderate) give a moderate common duration over the allowed test list. No sharpness claim for actual Witt modules.

For any two ideals I,J in a commutative ring R, the elementary exact sequence
0→R/(I∩J)→R/I⊕R/J→R/(I+J)→0
uses diagonal injection and difference map. Surjective since any element of last quotient has a lift to first summand. A pair agreeing mod I+J has representatives r,s with r−s=i+j; hence r−i=s+j gives common lift. No comaximality. In our regular-powers case I∩J=IJ. If δ kills R/(I+J), then every pair in truncated R/(I,δ), R/(J,δ) whose classes agree on node lifts to a pair in R/I,R/J still agreeing on node (because δ maps to zero there). Hence R/(IJ,δ) maps onto the truncated fiber product. Injectivity can fail after truncation, so only surjectivity is asserted. For lowering the first exponent from a to a−b0 (0≤b0≤a), the kernel layer in R/(x^a,δ) is (x^{a−b0})/(x^a,δ) interpreted as the image ideal. Its map to the node layer is onto because every generator multiple lifts; regularity identifies the layer quotient of exponent b0 when δ regular modulo x before truncation, as [34] 37883ff. This part of exactness transfers to interval cuts only by the local realization axioms 37151–37230, not because those cuts are Witt modules.

Both specialized evaluations are computed through compatible digit rectangles (§3.7.5 audit 157). On common shell pieces, quotienting by the two moduli gives the same map to the node whatever order they are imposed. Thus q_i ev_i=q_j ev_j, with q_i,q_j surjective. This does not assert ev_i or ev_j surj on the long bar. At critical global width, both onto their joint global slots (by Theorem 3.85); local failure is precisely the intended deficit.

## 5. Crossing integration, weights and pole lower bound

On shell r∈(1,p), a band log-width≤.54<log 2≤log p admits at most one shift j_i with s_i=p^{j_i}r. For disjoint ordered bands this gives k=j_j−j_i≥1 wherever both supports active. Regular-power length n²t_i t_j min(g_i,g_j) per coordinate, then integrate against dr/(n² r²) with coordinate factor N0D canceled. Step ρ approximates r with relative ≤1/n; node length on long enough bar independent of ρ since truncating element kills it. Since g_j=(log p)p^{-j_j},
g_j dr/r²=(log p) p^{-k} ds_i/s_i²=(log p)/s_j dlog s_i.
The crossing coefficient is exactly (3.15). In particular if C_k=I_i∩p^{-k}I_j=(L_k,R_k) (empty if R_k≤L_k), explicit node length is
t_i t_j log p Σ_k p^{-k}(1/L_k−1/R_k)
over nonempty crossings. Different k intervals are disjoint (at fixed s_i only one p^k s_i in I_j); shell shift collisions only occur at excluded endpoints. This is an exact finite internal sum, not a limit interchange. For digit t_j=d' and m=g_i, the entire band support contributes d' log p t_i∫_{I_i}ds_i/s_i²=d' log p ν_i. Example 3.88, p=11, I_i=(1,3/2), I_j=121I_i, t_i=t_j=1: coefficient of log 11 is (1/121)(1−2/3)=1/363. Source duration 5 sufficient; improved bound h≥(2−1/n) log11/121. Multiplication of density by sqrt(s_i s_j)/(t_i t_j) gives log p/p^{k/2}, the claimed kernel weight, provided t_i,t_j positive and we perform arithmetic before residue (if a thickness vanishes at the chosen scale, division in that residue is invalid).

Unramified branch indices: under the source's decomposition of A⊗O into components, choose a single component embedding τ before the shift. At shift j, ι_vσ_j=Frob_p^j τ. Thus for higher shift j+k, ι_vσ_{j+k}=Frob_p^k ι_vσ_j. With Galois field K and v unramified this amounts to *left* multiplication σ_{j+k}=φ_v^k σ_j, where φ_v is the arithmetic Frobenius for the chosen embedding. Do not reverse convention or assume componentwise separation at ramified primes; full coordinate length above does not require unramified splitting. Weight n_v=[K_v:Q_p]/D sums to 1 over a fixed p, since sum of local degrees equals D. Thus this already normalized node length counts once per prime, not D times or the number of places. For a distinct moderate prime list the total weight equals its cardinality. Repeated prime tests cannot be charged as independent node quotients without a separate bound.

For joint evaluation f:A=V[w]→B=S_i[w]⊕S_j[w], w≥μ_i+μ_j at g1 globally surj. Each entry integral, so matrix pole bound [34] 13340ff gives integral f. Its graph specializes by supplied local diagrams. The map (q_i,−q_j):bar B→C_v is surj and kills im(bar f), hence factors surjectively through coker(bar f). Therefore
d_v(Γ_f)=len coker(bar f) ≥ len C_v
using (3.14) with u_v*len B exactly equal to len bar B. Separation with rebate gives
deg A−deg ker f ≤ deg B−Σ_v n_v len C_v.
Kernel finite by separation since graph deg finite and target deg finite; left is induced quotient degree, not automatically deg B. At critical width ker f=0 by actual global iso, deg A=0. Thus slot degree sum bounds the weighted node length. If f underlying iso and both whole degrees finite, graph swap gives p(f^-1)−p(f)=deg B−deg A, and integral f need not have integral inverse. No additional factor of bar duration multiplies node length: node is unchanged once bar is long. This uses (3.14), consistent with the correctly printed overline in Example 3.86.

## 6. Pair laws and sharp quantitative obstruction

For decreasing flags X_1=Y_1=U, X_{m+1}=Y_{n+1}=0, define M_ij=len(X_i∩Y_j). The cell c_ij=M_ij−M_{i+1,j}−M_{i,j+1}+M_{i+1,j+1} is the quotient length of X_i∩Y_j by (X_{i+1}∩Y_j)+(X_i∩Y_{j+1}), because their meet is X_{i+1}∩Y_{j+1}. Thus c≥0 by exact additivity. Telescope rows/columns for prescribed marginals and whole sum len U. Positive finite ambient length is essential. Equal scores may be merged at the tail level using first cut at each score; sum associated adjacent rows/cols, hence same law. No common splitting basis is necessary for this proof in an abelian length category, and joint legal lengths permit internal finite array telescoping. This establishes two-flag pair law only.

Strengthen Example 3.90 to a sharp general bound. Consider n≥3 distinct lines in a two-dimensional vector space over a field with at least n−1 elements, each cut of normalized length 1/2 and pairwise intersections 0. For any joint law of Bernoulli indicators E_i with marginal P(E_i)=1/2, write S=Σ_i 1_{E_i}, E S=n/2. Let m=floor(n/2). For integer S, (S−m)(S−m−1)≥0, so
E binom(S,2) ≥ binom(m,2)+m(n/2−m).
Left is Σ_{i<j} P(E_i∩E_j). Consequently at least one pairwise intersection probability is at least (n−2)/(4(n−1)) for even n, and (n−1)/(4n) for odd n. Sharp by the exchangeable law uniform on subsets of size n/2 for even n; for odd n mix equal weights on the uniform size m and size m+1 subsets. All marginals 1/2 by symmetry and every pair equals the lower bound. For n=3 this recovers the 1/6 obstruction in the manuscript and proves sharpness. This does not invalidate the pair laws, only any unwarranted simultaneous probability coupling of three or more flags. Further minimax/correlation uses must respect this restriction.

## 7. Exact finite controls

Pure algebra and finite subspaces, no cryptographic targets. The model associated-graded reduction is an ordinary rank analogue, not an instance of all weak-curve axioms. Polynomial node checks over F2[t,x] truncated to x^a,t^H with H=r(a+b−1) use exact bitset rank; test length quotient by (x+t^r)^b. Crossing integrals remove common factor t_i t_j log p and use exact rationals; all sampled log-widths are ≤log(3/2)<.54; shifts −8..8 cover these sample intervals. Pair law and sharp Bernoulli law tested by enumeration.

```python
from itertools import product
from fractions import Fraction as Q
from math import comb
def spaces(n):
    return [frozenset(i for i in range(1<<n) if mask>>i&1)
            for mask in range(1,1<<(1<<n),2)
            if all(not(mask>>i&1 and mask>>j&1) or mask>>(i^j)&1
                   for i in range(1<<n) for j in range(1<<n))]
def dim(A):return len(A).bit_length()-1
counts=[0,0,0,0,0]
S=spaces(3)
# Monotone associated-graded reduction along the first coordinate line,
# with u copies to model bar-duration scaling of dimensions.
def R(X):
    return frozenset(a|b for a in X if a<2 for b in {x&6 for x in X})
for X,Y in product(S,repeat=2):
    assert dim(R(X))==dim(X)
    assert R(X&Y)<=R(X)&R(Y)
    for u in (1,2,3,5):
        excess=u*(dim(R(X)&R(Y))-dim(X&Y))
        assert excess>=0
        if X==Y and dim(X)>0 and u>1:
            assert excess==0 and u*dim(R(X)&R(Y))-dim(X&Y)>0
        counts[0]+=1
# Node length analogue over F2[t,x]: quotient (x^a,(x+t^r)^b).
def rank2(cols):
    piv={}
    for c in cols:
        while c:
            k=c.bit_length()-1
            if k in piv:c^=piv[k]
            else:piv[k]=c;break
    return len(piv)
for a,b,r in product(range(1,7),range(1,7),range(1,5)):
    H=r*(a+b-1)
    cols=[]
    # multiplication by (x+t^r)^b in F2[x,t]/(x^a,t^H)
    for i,j in product(range(a),range(H)):
        bits=0
        for k in range(b+1):
            v=i+k;w=j+r*(b-k)
            if v<a and w<H and comb(b,k)%2:
                bits^=1<<(v*H+w)
        cols.append(bits)
    assert a*H-rank2(cols)==a*b*r
    counts[1]+=1
# Shell integration vs frequency crossing; common factor log p and t_i t_j omitted.
def integral(a,b):return 1/a-1/b if b>a else Q(0)
bands=[(a,Q(a)*r) for a,r in product(map(Q,(1,2,3,4,6,8,11,16,24,32)),(Q(5,4),Q(3,2)))]
for p,(a,b),(c,d) in product((2,3,5,7,11),bands,bands):
    if b>c:continue
    shell=Q(0)
    for j,k in product(range(-8,9),repeat=2):
        pj,pk=Q(p)**j,Q(p)**k
        lo=max(Q(1),a/pj,c/pk);hi=min(Q(p),b/pj,d/pk)
        if hi>lo:
            assert k>j
            shell+=Q(p)**(-k)*integral(lo,hi)
    freq=sum(Q(p)**(-k)*integral(max(a,c/Q(p)**k),min(b,d/Q(p)**k)) for k in range(1,17))
    assert shell==freq
    counts[2]+=1
assert Q(1,121)*integral(Q(1),Q(3,2))==Q(1,363)
# Pair-law cells on every two flags U>=X>=Y>=0.
U=frozenset(range(8));Z=frozenset([0])
flags=[(U,X,Y,Z) for X,Y in product(S,repeat=2) if Y<=X]
for F,G in product(flags,repeat=2):
    m=[[dim(F[i]&G[j])-dim(F[i+1]&G[j])-dim(F[i]&G[j+1])+dim(F[i+1]&G[j+1]) for j in range(3)] for i in range(3)]
    assert all(v>=0 for row in m for v in row)
    assert sum(map(sum,m))==3
    for i in range(3):
        assert sum(m[i])==dim(F[i])-dim(F[i+1])
        assert sum(row[i] for row in m)==dim(G[i])-dim(G[i+1])
    counts[3]+=1
# Sharp bound for pairwise intersection of n equiprobable Bernoulli events.
for n in range(3,11):
    m=n//2
    law={s:Q(1,comb(n,m)) if n%2==0 else Q(1,2*comb(n,s.bit_count())) for s in range(1<<n) if s.bit_count() in ({m} if n%2==0 else {m,m+1})}
    assert sum(law.values())==1
    for i in range(n):
        assert sum(w for s,w in law.items() if s>>i&1)==Q(1,2)
        for j in range(i):
            p=sum(w for s,w in law.items() if (s>>i&1) and (s>>j&1))
            target=Q(n-2,4*(n-1)) if n%2==0 else Q(n-1,4*n)
            assert p==target
            counts[4]+=1
print(counts,sum(counts))
```

Observed exit 0: [1024, 144, 850, 4356, 164] 6538. Counters: duration/monotone reduction, node length analogue, shell-vs-frequency crossing, pair-law tables, sharp Bernoulli pair probabilities. Zero numerical rounding error; no Lean run.

## Disposition / next task

Resolved the apparent missing duration factor in Example 3.86 by inspecting the original PDF: the spanning overline was lost in text extraction; the source is correct. Derived the explicit duration formula from (3.14) and [34]. Independently proved regular powers filtration, improved long-bar threshold, fiber-product map and sharp n-event pair-law obstruction. Reconstructed Lemma 3.87, pole/rebate implication and pair law conditional on local realization. Theorem 3.85 still imports Theorem 3.82 and the upstream legal seed, not independently established. No decisive global gap. Next Chapter 4 §§4.1.1–2 pp.118 onward: canonical height normalization of marker translations, Poincaré trivialization and label-change orientation, translation/test operators, costs and flag height/stability. Preserve the reduction overline and duration in any later transcription. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No additional costs, other repo changes or publication.
