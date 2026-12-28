# 133 — Sparse bundles, simultaneous mask witnesses and additive envelope

2026-12-27 Central. Continued 132, main 509ad19b48295f405e8e1903f131d76436cea161. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, current log fd1c4c4ef6e159ba34fb27528ec90c6a317583b8 and audit 132 blob b58840f97af1029b874c40da1196cd0880bfce2c. Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; pp.11–12 reference [66,67] for [36,34] restriction families. This is an ordinary trivially valued tensor argument, not a cryptographic experiment. Historical baseline unchanged.

## 1. Sources, hypotheses and scope

[36] Dec 19 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521, §6.2.6 13976–14261: folds/list sparsity 14001–14070, simultaneous edge test 14071–14187, expansion 14188–14261. §6.2.7 additive envelope 14262–14313; geometry, common auxiliary tensor and height transfer after 14313 are separate next steps.

Located [ERH] cited by [36] 13979, 14073: bibliography 47702–47706 identifies *The extended Riemann hypothesis for Dedekind zeta functions*, Dec 11 2026. [Pinned main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L8291), blob d2783a3cb8cda729d9eec750c3a06c4036ba12ce, 8291–8372 twist lemma, 8374–8446 wire witness, 8448–8463 unfolding lemma (16.6–16.8 by [36]'s numbering). Direct dependence is on ordinary tensor/permutation arguments, not the asserted zeta-function theorem. The older two-page construction uses finite-field regular bipartite matching of full row rank matrices (Hall), whereas [36] has independent masks of bits and simultaneous tests across every edge over number field K. The latter can be proved directly without importing that matching argument. Historical source, separate from candidate claims: I. Csiszar and P.C. Shields, *Information Theory and Statistics: A Tutorial* (2004), [§2.1 Lemma 2.1](https://www.renyi.hu/~csiszar/Publications/Information_Theory_and_Statistics%3A_A_Tutorial.pdf#page=17), exact number of types binom(J+A-1,A-1) (stars and bars). Also I. Csiszar, *The Method of Types*, IEEE Trans. IT 44 (1998), 2505–2523, [public PDF](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf), §I. No assumption about probabilistic independence of tensor coefficients.

Assume X finite product of stars and Euclidean coordinates, rational placement subset, countable number field K with trivial valuation. For every n assume a compatible H_n on X x R^n with prescribed metric, product, scalar, restriction, transport and width-indexed direct-sum axioms (in particular ordinary sum bound max + W log_2 number), homogeneous and height-compatible as in source. The cube tensor result of 132 remains conditional on spectral extension, CAT(0), joint convexity and all-dimensional whole-flat normalization. Take r>=2 pages. All logs below binary, weights nonnegative. Nothing here independently constructs H_n. We do not invoke the height property until a later step.

## 2. List laws and explicit padding cost

Let N=2^n and fold every page by (x,s)->(x,s u_i) at fold index i. A bundle b of L_b>=1 copies has a fold index. At each letter omega, each page has an arbitrary permutation of bundles within classes of equal (i,L_b), keeping all subcopies in order and all legs on that page together. Set m=sum L_b, S=sum log_2(1+L_b), h=number of bundles, M0=number of letters (including duplicates), and twist mathcal T(T)=sum e_omega tensor T_omega with central letter index at origin. Supply preorder = exact local linear restrictions, retaining separate legs at coincident sites. Define t(T) as source supremum of subsequential limits of H_n(mathcal T(T))/m over n->infinity with (log M0+N S)/m->0.

Nonzero bounds: select any one letter, then product of nonzero tensors is nonzero; unit extraction gives >=0. For upper bound send each individual input leg of each copy from origin by a wire of the appropriate size, prepare the entire central tensor conditional on the letter locally; this realizes the twist without any charge for the central leg itself. The uniform bound per copy is C(T)=sum_j d(o,x_j) log d_j. One letter and one bundle L=N^2 satisfies sparsity and supplies nonempty possible limits by boundedness. Hence 0<=t(T)<=C(T); zero value convention for zero tensor is -infinity. A fixed scalar multiplier in K* is invertible, so t invariant. Page-local restrictions commute with permutations, including tensor grouping at the same page/site. At shared boundary the two page copies are initially distinct labels, to be identified only after calibration.

For any nonzero T,Z, the product of separate twists using the same list supplies twist of TZ by equality matching their two letter indices at origin and regrouping. Divide by m; along a subsequence with a limit for TZ, refine to subsequences where T,Z have limits (bounded), each <=t. Therefore t(TZ)<=t(T)+t(Z). There is no claim that separate optimizing lists are identical.

For fixed q>=1, a list on T^q yields a list on T by increasing every L_b to q L_b, same permutation, m'=qm, and log(1+qL_b)<=log q+log(1+L_b), h<=S. Thus sparsity preserved and t(T^q)<=q t(T). Conversely put L'_b=q ceil(L_b/q). Extra copies count 0<=m'-m<q h, more precisely <=(q-1)h. Since N h<=N S=o(m), m'/m->1 and log(1+L'_b)<=log q+log(1+L_b). Regard padded list as a T^q list with lengths L'_b/q; permutations preserve the original length classes and therefore preserve new lengths and positions originally added. Even if distinct old lengths round to same new length, the permitted subgroup can retain the old classes. Extract the padded copies of T to a fixed nonzero entry by maps at their added positions, with one local scalar normalization; selecting the same positions works for every letter. Thus H_n(padded twist)>=H_n(original). As number of T^q copies is m'/q, take limits to get t(T^q)>=q t(T). This is fixed-q homogeneity, not a uniform estimate if q varies with n.

A tensor W supported on one page factors out of a twist of TW: in each individual fold its whole copied tensor W^L is unchanged by permuting identical copies simultaneously at all sites. For a single-page wire its folded values equal prescribed wire length times log dimension, so t(TW)=t(T)+value(W) exactly, for any nonzero T. For a wire between the separate copies of boundary point (x,0), both folded legs lie at x for every fold index. The necessary permutations can be produced locally at x conditional on a copy of the letter sent by a wire from origin; overhead <=d_X(o_X,x) log M0=o(m). Projecting both wire ends onto first coordinate gives reverse inequality. Thus this wire has additive effect zero on t. These stronger additive-factor properties are retained when constructing p in §5.

## 3. Simultaneous mask witness and improved explicit errors

Let F=product of one binary wire for every unordered pair among r pages, both ends at radius one over o_X. Transport gives t(F)<=r(r-1). The target is equality on the entire product, not merely possibly separate witnesses for each edge.

For each n use 132's conditional cube tensor V on o and all u_i, of common index dimension D and each outer leg dimension d, with
    H_n(V)/(N log d)>=1-3/(2n+2), log D/(N log d)<=1/(2 sqrt(n)).
A symbol c in alphabet A consists of r-1 indices in [D], in fixed local order of incident edges (the same symbol is assigned at each end, but that edge may have different index positions). A=|alphabet|=D^(r-1). Take J copies of V^(r-1); restrict central index to one word type V_*. Width of {o,u_i}<=N by tree transport. Number of types T_J=binom(J+A-1,A-1)<=(J+1)^A; padding central labels with zeros gives the original tensor as ordinary sum. Thus some nonzero V_* has
    H_n(V_*)>=J(r-1) H_n(V)-N log T_J.
This finite error permits J arbitrarily large at fixed n,D,d.

Orient edges arbitrarily (one per unordered pair), masks Q in {0,1}^(E x alphabet), E=r(r-1)/2, B=2^(E A) masks. For each fold i, each mask Q, and each position j=1,...,J prepare one bundle of L=ceil(log(2d)) binary edge copies; each folded edge is a wire of dimension 2^L>=2d. Choose a fixed word w of the selected type. For a letter, independently prescribe a word w_(Q,p) of same type for every output mask Q and page p, using the same words at all folds. For original bundle (Q,j) with symbol c=w_j, at page p let Q'=Q XOR bits (e,c) for all edges e entering p. Send j to the position of the same occurrence number of c in w_(Q',p). Map is bijective because given destination (Q',j') one first reads c and its occurrence number from its prescribed word, reverses the bit flip at c, and recovers j in w. Same word type ensures each inverse exists. This proof works with repeated symbols and duplicate permutations. For edge e=(p_-,p_+), the output mask rows for e differ exactly at column c, since only its head flips that bit. Other rows may differ; they need not match.

At a fixed fold i and edge, let a_c=v_(i,c_{j_-(e)}) and b_c=v_(i,c_{j_+(e)}) be d-vectors. Define A_e(Q)=sum_c Q(e,c) a_c b_c^T. At output block tail and head apply [A_e(Q_-),I] and [I,-A_e(Q_+)^T] respectively to first 2d coordinates of wire and zero on remaining coordinates. This gives signed rank-one matrix A_e(Q_-)-A_e(Q_+)=(Q_-(e,c)-Q_+(e,c)) a_c b_c^T. The sign only depends on the original symbol and mask (in particular on letter at most), can be corrected on central letter index, requiring no remote access to it. The local maps themselves depend solely on output block mask and edge; no hidden dependence on the chosen word or its occurrence order. Reordering per page yields exactly prescribed word vectors at every output fold i. All letters label Cartesian product of independent word choices; relabeling central index after sign correction gives product of rB copies of V_* (zero vector terms, if any, agree as zeros). Hence
    H_n(mathcal T(F))/m >= r(r-1) H_n(V)/(N L) - r log T_J/(J L),
    m=NBJL.
This formula has no hidden dependence on number B of masks in its error.

Sparsity ratios are
    log M0/m <= r log A/(N L) <= r(r-1)/(2 sqrt(n)),
    N sum_b log(1+L_b)/m=N log(1+L)/L.
By powers of V we can take L>=N^3, in which case second ratio <=(3n+1)/N^2 (decrease of log(1+L)/L). Choose J for each fixed n,D,d so r log T_J/(J L)<=1/n, possible since log T_J<=A log(J+1). These choices need not be computationally feasible; the normalized errors are mathematical. As 0<=L-log d<2, get explicit lower bound
    H_n(mathcal T(F))/m >= r(r-1)(1-3/(2n+2))(1-2/L)-1/n,
converging to r(r-1) for fixed r. Thus t(F)=r(r-1) under the stated premises, and **one** witness attains the value asymptotically for all edges. No circular use of the desired star metric: every wire used for the input twists lies in already assumed X x R^n. No tensor of astronomical dimension was actually instantiated.

## 4. Split expansion and its uniformity (fixed A,B,G,q)

For nonzero A, B,G of one format, expand before page permutation mathcal T(A(B+G)^q), selecting fractions f in a subset of possible values k/(qm); let retained sum Z, discard zero terms. In each bundle record number k_b of B choices among q L_b, both pre-permutation and post-permutation for each page. Number of groups <=prod_b(1+q L_b)^(r+1), even if some groups impossible. Folded support width <=N C where C=sum distances of all distinct original format sites from origin (including A), so sum-bound overhead <=N C (r+1)(1+log q) S=o(m) for fixed A,B,q,r. This tracks dependence on q; it is not valid if q grows inside n-limit without additional uniformity.

Fix a group. Keep its letters; undo at each output page the permutation of one reference letter. Then all remaining permutations preserve pre-count k_b as well as fold and length, because post-count was fixed within group. Local leg permutations realizing this change preserve H_n. For each bundle construct two separate twists on AB^q and AG^q with respective new lengths ceil(k_b/q) and ceil((qL_b-k_b)/q); omit zero bundles, match label indices at origin. For each bundle keep k_b copies B, q L_b-k_b copies G, and exactly L_b copies A from the two lists; surplus copies can be restricted to nonzero entries of the discarded tensors. Count-independent A factors are tensor factors, not shared unknown choices. Extra copies and deletions are uniform within each (fold,length,count) class, hence commute with the restricted permutations. If B or G is zero omit any group requiring it.

For arrangements within each bundle use a qL_b-bit pattern (shared among the folded B,G format sites), restrict to bit patterns of weight k_b, interleave ordered B/G factors by pattern, fold pattern label to realize ordinary sum with correct multiplicity. The pattern diagonal can be supplied by preparing letter and patterns at origin, then sending each symbol by wires to its sites; all patterns are sent in one local linear tensor construction, not a separate factor for each of exponentially many patterns. Copies at coincident sites may be counted separately for upper bound. The cost of sending at every B-format site x is at most m q d(o,x); their total R_B=m q sum_x d(o,x). If the format is empty one may add a dummy origin leg with zero charge. The controlled maps depend only on count class and pattern, so commute with each surviving permutation. The matching letter index stays at origin; patterns are discarded only after producing the requested sum. Consequently each group value <= sum of values of the two new twists + R_B.

Total length of first list m_B=fm+O(h), second m_G=(1-f)m+O(h), where h is number of old bundles and O(h)/m->0. Each sparsity numerator is <=log M0+N S (new lengths at most original L_b, with only removal of bundles). For a subsequence with f bounded away from zero, first normalized list remains sparse; its limit per own copy cannot exceed t(AB^q). If f->0 use transport bound C(AB^q) m_B=o(m). Same for G. Take for each n a group of largest H_n and refine subsequences to obtain limits of fractions and normalized values; the estimate is then valid for the limsup along arbitrary original sparse sequences:
    H_n(Z)/m <= max_(allowed f) [f t(AB^q)+(1-f)t(AG^q)] + q sum_(x in S_B) d(o,x)+o(1).
Fractions with zero weight omit that term; max can be restricted to nonvanishing groups. The o(1) is along n->infty at fixed tensors and q; proof by subsequence contradiction permits allowed sets and chosen groups to vary with n. It does not claim a uniform convergence rate. This is the expansion inequality of 14199–14203, conditional on the preceding list laws. It is precisely the version needed for repetition of fixed lists in the later height argument, not yet that argument itself.

## 5. Additive envelope without separate optimizers

Using §4 with q=1 and all fractions allowed gives t(A(B+G))<=max(t(AB),t(AG))+C_B, C_B=sum distances of common format sites from origin. Define b=t initially on nonzero tensors, and for any Y nonzero repeatedly replace by
    b^Y(X)=lim_(l->infty) [b(Y^l X)-l b(Y)].
The sequence is nonincreasing by subadditivity, bounded below by zero because X supplies the unit and b(Y^l)=l b(Y). More strongly b^Y(X)<=b(X). Monotonicity, scalar invariance and grouping pass to limits. Subadditivity uses exponent 2l and b(Y^(2l)XZ)<=b(Y^l X)+b(Y^l Z); homogeneity for integer q uses subsequence ql, where b(Y^(ql)X^q)=q b(Y^l X). Shift index gives b^Y(YX)=b(Y)+b^Y(X), and b^Y(Y)=b(Y). If Z already satisfies b(ZX)=b(Z)+b(X) for all X then b^Y(ZX)=b(Z)+b^Y(X), b^Y(Z)=b(Z), so existing additive factors survive unchanged. The spectator sum inequality remains valid by applying it with Y^l A and subtracting l b(Y) from both sides, since constant depends solely on B,G format, not spectator. Zero sums treated separately; if a nonzero summand has coefficient cancellation giving zero total, upper inequality trivial.

Enumerate nonzero tensors on rational page placements (countable K and finite leg lists), beginning with F. Successive bounds decrease pointwise to p>=0; each enumerated tensor is an additive factor thereafter, so p is additive in products, p(F)=t(F). Single-page wires and boundary wires are additive factors from the outset. For any particular X put X first instead of F to obtain an additive p_X with p_X(X)=t(X); hence t is pointwise supremum of the resulting additive functionals. No claim that one such p attains t on all tensors.

To check p is ordinary tensor functional, for sums of k terms of common format split into halves recursively, giving ordinary sum bound max + C ceil(log k), with C for same format. For shared binary label Delta_S, p of Delta_S(m) equals w log m, w=p(Delta_S(2))>=0, by restrictions between adjacent powers of two after tensor powers, as in 010/130. For disjoint direct sum U of a fixed finite list T_i with k tags independent at every specified site S, U^l grouped by count vector m_i gives type block locally isomorphic (up to zero pads) to (prod T_i^m_i) tensor Delta_S(l!/prod m_i!). Thus largest type price L_l bounds p(U^l) below by projections, and above up to C' ceil(log binom(l+k-1,k-1)); C' only depends on sites, not dimensions (as required for these powered formats). For w>0, multinomial identity yields max type price between l w log(sum_i 2^(p(T_i)/w)) and that minus w log(number types); for w=0 maximum equals l max_i p(T_i). Divide by l and let l grow to recover exact intrinsic direct-sum rule. Restriction, scalar, and grouping laws already preserved. This proves the needed additive-envelope step, conditional on t's construction, without importing a simultaneous-maximizer assertion.

At this point p has same-page distances, boundary identifications, and all inter-page unit-radius distances over origin equal two: their sum is p(F)=r(r-1), each is at most two by t transport. No conclusion yet about every cross-page distance away from origin or homogeneous H on the glued metric. Next use CAT(0) extension/convexity and projection lines 14314–14361, common auxiliary tensor 14362–14405 and height transfer 14406 onward. There is no height-condition preservation established here.

## 6. Reproducible exact checks

Executed standard-library Python, integer/rational combinatorics only. Two model cases r=2 and r=3, common index dimension 2, all masks, repeated symbol zero, deterministic but mask/page-dependent prescribed words. Two folding indices tested. Tests check permutation bijectivity and local matrix map equality, not spectral existence or actual maximizers. Also type counts and padding for q=1,...,8.

```python
from itertools import combinations,product
from math import comb
def outer(a,b):return tuple(x*y for x in a for y in b)
def diff(a,b):return tuple(x-y for x,y in zip(a,b))
def v(i,c): return (1+c+i, 2-c+i)
edges_checked=0; perms=0; blocks=0; matrices=0
for r in (2,3):
    E=list(combinations(range(r),2)); inc=[[e for e,(a,b) in enumerate(E) if a==p or b==p] for p in range(r)]
    A=list(product(range(2), repeat=r-1)); C=len(A); B=1<<(len(E)*C)
    word=list(range(C))+[0]; J=len(word)
    def target(mask,p):
        k=(mask+p)%J; w=word[k:]+word[:k]
        return w[::-1] if (mask^p)&1 else w
    def flip(mask,p,c):
        return mask ^ sum(1<<(e*C+c) for e,(a,b) in enumerate(E) if b==p)
    dest=[{} for _ in range(r)]
    for mask in range(B):
        for j,c in enumerate(word):
            k=word[:j].count(c)
            for p in range(r):
                out=flip(mask,p,c); w=target(out,p)
                pos=[h for h,x in enumerate(w) if x==c][k]
                dest[p][mask,j]=(out,pos)
                assert target(out,p)[pos]==c
                blocks+=1
    for p in range(r):
        assert len(set(dest[p].values()))==B*J
        perms+=1
    for i in range(2):
        for e,(a,b) in enumerate(E):
            ja,jb=inc[a].index(e),inc[b].index(e)
            rank=[outer(v(i,c[ja]),v(i,c[jb])) for c in A]
            M=[tuple(sum(rank[c][h] for c in range(C) if (mask>>(e*C+c))&1) for h in range(4)) for mask in range(B)]
            for mask in range(B):
                for j,c in enumerate(word):
                    lo,hi=dest[a][mask,j][0],dest[b][mask,j][0]
                    row=(lo^hi)>>(e*C)&((1<<C)-1)
                    assert row==1<<c
                    sign=((lo>>(e*C+c))&1)-((hi>>(e*C+c))&1)
                    expected=tuple(sign*x for x in rank[c])
                    assert diff(M[lo],M[hi])==expected
                    x=M[lo]; y=M[hi]
                    P=((x[0],x[1],1,0),(x[2],x[3],0,1))
                    Q=((1,0),(0,1),(-y[0],-y[1]),(-y[2],-y[3]))
                    assert tuple(sum(P[u][k]*Q[k][w] for k in range(4)) for u in range(2) for w in range(2))==expected
                    matrices+=1; edges_checked+=1
rounds=0; types=0
for q in range(1,9):
    for lengths in product(range(1,8),repeat=3):
        m=sum(lengths); padded=[q*((L+q-1)//q) for L in lengths]
        assert m<=sum(padded)<=m+(q-1)*len(lengths)
        assert all(L%q==0 for L in padded)
        rounds+=1
for C in range(1,5):
    for J in range(1,8):
        hist={tuple(w.count(c) for c in range(C)) for w in product(range(C),repeat=J)}
        assert len(hist)==comb(J+C-1,C-1)
        types+=1
print(perms,blocks,edges_checked,matrices,rounds,types)
```
Actual results: 5 complete page permutation checks, 61,464 bundle destinations, 122,904 edge rows and 122,904 matrix checks, 2,744 length cases and 28 type counts. All passed; zero rounding, no Lean/kernel run.

## 7. Status

Conditional sparse bundle and additive-envelope steps through 14313 reconstructed, including explicit witness errors and exact sign/mask tests. Next: [36] 14314 onward full product metric, homogeneous limit and common auxiliary tensor, then height-condition transfer (especially repetition-uniform savings and place-weighted Frobenius cost). Must retain all-dimensional modular H, CAT(0) spectral extension and cube capacity assumptions. AR, AH/SA, ERH and BSD remain independently unestablished; no decisive global gap found.
