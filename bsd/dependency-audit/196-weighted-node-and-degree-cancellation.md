# Audit 196 — weighted node lower bound, degree cancellation and radial splitting

2026-12-30 | Private BSD rank reproducibility. Continuation of audit 195. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, Prop.7.7, §7.2.4–7.2.5 pp.426–428; read ahead p.429. SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 verified. Historical baseline through 2026-12-18 unchanged. Theorems on ordinary finite-length objects below are independent; manuscript applications are conditional.

## 1. Triangular lower bound and rebate accounting

Write ambient cold object E=⊕E_j in any finite ordered sequence (in manuscript, cells), K_j=X∩(⊕_{k≥j}E_k), G_j=pr_j K_j; K_{j+1}=ker(pr_j|K_j). This is the interpretation of p.426's notation for X_j: project the intersection with preceding kernels, NOT intersect pr_j X with the kernels afterward. Exact sequences give ℓX=ΣℓG_j and for any initial segment A, ℓ(pr_A X)=Σ_{j∈A}ℓG_j. If X⊆X', their G_j are nested.

Suppose reductions carry subobjects to subtowers and preserve inclusions and coordinate maps, and on a bar of duration h have length h times cold length. Let e_j=hℓG_j−ℓ(pr_j reduce(K_j))≥0. For a subset B of cells, let Y be the image of reduce(X) in the B-coordinates. In the induced order on B, the local leading piece at j∈B contains the j-image of reduce(K_j): every earlier coordinate, including those in B, vanishes. Length additivity on the finite coordinate filtration therefore proves
ℓY≥Σ_{j∈B}(hℓG_j−e_j).
No equality asserted between reduction of a projection and projected reduction, no choice of splitting complements. This is true in any abelian category with exact finite biproducts and appropriate compatible local maps. Also works after omitting cells or restricting the set of hits while keeping the original order.

Conditional manuscript input: radial restriction from slot to cell bundles is a rational isomorphism of underlying objects, with W-moderate pole, via common section coimage C with degree≥0 and integral isomorphisms C→slot and C→⊕cells. Graph reversal gives p(C→slot inverse)=d(slot)−d(C)≤d(slot); composition bounds the restriction pole. The specialized graph must be the joint cell graph, verified by inclusion into each component graph and equal length under the assumed reduction functor/calculus. Thus restriction loses at most a W-moderate degree on X. Each cell has upper bound on subdegrees via critical evaluation and degree formula, with total W-moderate: the sum of ν_cell is ν and log(2/l_cell) is bounded by O(log n) for grid-resolvable cells, under p.420 hypotheses. This avoids multiplying the whole-slot bound by the number of cells. Apply separation to K_j splitting off E_j, then telescope:
Σ_j Σ_hits e_{pj} ≤ Σ_j d(G_j)−d(X_restricted)=:B_W.
Here d(0)=0, mixtures/weights are those of the manuscript, h=h_− at hit; right side W-moderate for W-moderate initial raw degree. All sums require the legal internal arrays, and separation for the selected remote bars. By audit 194, the node on the feed projects onto this prefix of depth h_−, so the triangular bound at the hit applies to the node image. It does not imply each actual image fills a node.

## 2. Explicit weighted count and boundary loss, (7.2)

Notation from audits 193–194: δ=1/J, D=T/δ, h_−=(log p)/R × D(1−4δ), primes sqrt(R)<p<R², full feed (R/p,R exp(δ)/p). Let cell j have left s_j, log length l_j≤η=Cδ²≤δ, ordinary capacity c_j=t l_j per copy, 0≤x_j=ℓG_j≤c_j. For tuple of k copies replace capacities by k c_j, total M=kµ, inverse-frequency mass ν_total=kν; in this section write ν, M for total. Denote smin,smax endpoints including any block under discussion. Assume all moderate scale constraints and exclude fixed bad primes as before.

For a contiguous block B of cells take only hits with full feed contained in B. For a cell whose distance from either boundary is >δ, every feed containing the cell is counted: p/R in [1/s_j, exp(δ−l_j)/s_j]. With audit 193's θ bound |θ(x)−x|≤C0 x^α (α<1 fixed) and endpoint rounding, uniform weighted count error E_R=C0 R^(α−1)(A^α+B0^α)+2 log(max(R B0,2))/R, where A,B0 are the endpoints of this interval. Let E be a uniform upper bound over the cells. For δ≤1/4, u=δ−l_j∈[δ−Cδ²,δ], u≤exp(u)−1≤u+u², so the normalized weight w_j=Σ_{p covering cell} h_−/T satisfies
|w_j−1/s_j|≤(C+5)δ/s_j+ E/δ.
The error bound is absolute; no uniform lower bound on x_j is needed. For boundary cells collectively, their total capacity divided by smin is at most 2kt(δ+η)/smin; includes cells straddling the boundary strip. For a block shorter than 2δ the same upper bound covers the entire block. Thus the triangular lower bound gives, writing n_B(X) for entries on full-feed hits in B,
ℓ n_B(X)/T ≥ Σ_{j∈B} x_j/s_j − ε_B,
ε_B ≤ (C+5)δ M/smin + M E/δ + 2kt(δ+η)/smin + B_W/T + rounding/realization errors.
This is the quantitative version of (7.2), valid for every ordered grading (with its own B_W) and block. Sum over cells uses Σ x_j≤M, not a count times the largest mass. For moderate k,t,smin^−1 and earlier g≪f≪W≪T≪J≪R power gaps, δ terms T-negligible and rebate/T W-negligible. E/δ has required precision under the conditional analytic power-error estimate; see audit 193, [36] Lemma 3.20. The prime estimate is not independently proved. If radial cell endpoints are rounded, exact legal uniformity and negligible aggregate slack are further inputs. No substitution of qualitative PNT for this bound.

## 3. Slice loss bound, (7.3)

For d=W+w−µ≥0 (µ single copy), order cells by increasing frequency. Under the ratio-lattice twist/suffix bounds at two and three, to enforce the required modification on a subspace it suffices to kill its projection on each cell prefix of depth d_j=d/s_j (rounding and slack as in the manuscript). Give an ordinary abstract proof for exact depths. Partition the depth axis at the distinct d_j. At each slice [a,b] the set A of cells still requiring vanishing is an initial segment of the ordered cells. On the solution of the previous constraints, projection to the A-reduction vanishes on [0,a] since A was active at every earlier slice. It also lies in the reduction of pr_A X by functorial inclusion. The exact prefix/suffix sequence of that subtower identifies the available image at this slice with a subobject of its [a,b] bar; hence additional codimension ≤(b−a)ℓ(pr_A X). The processed set gets smaller, not larger, with depth. This avoids assuming that imposed conditions commute or that the reduced cut splits. Summing and using initial-segment length,
loss ≤Σ_slices (b−a)Σ_{j∈A}x_j = Σ_j d_j x_j=d L(X).
This argument is an upper bound on total kernel loss. For an exactly radially split cut and exact prefix conditions, equality holds componentwise; that is not assumed for arbitrary cuts. In the actual twist the summed error also uses that lattice modification degree loss is the integrated bar codimension and the scalar ratio model has the asserted suffix bounds, at the correct two/three normalization; this remains conditional (see below).

At critical width µ assume quotient slopes nonnegative, so d_critical(X)≤d_critical(whole). Whole degree increases by dν under the width modification, while subdegree can increase by at most dL; rearrange:
d_raw(X)≤d_raw(whole)−d(ν−L)+ε_2,
where ε_2 is the aggregate negligible error of twist/rounding. This is (7.3), not an equality in general. In particular equality for deep cuts must be proved with the opposite suffix bound and invariance.

Capacity precision: left-endpoint total C_left=Σ_j c_j/s_j satisfies 0≤C_left−ν≤η M/(2smin), by integrating 0≤1−e^(−u)≤u over each cell. Thus
−η M/(2smin) ≤ ν−L ≤ (M−ℓX)/smin.
The lower bound usually is NOT exactly zero before passing to the scale residue. In the second inequality use ν≤C_left. This handles tuples with k moderate.

## 4. Degree cancellation and quantitative saturation

Use m=T/W≥2. Audit 193 proves exact identity for penalty P: P/W=ℓn(X)/T+E_i Δ(n(X),2^i N)/T+(m−2)E_i r(n(X)|2^i N)/T. Define u=ℓn(X)/T−L and v=E_i Δ/T≥0; (7.2) gives u≥−ε_1. Whole penalty =Wν+ε_0 (signed rounding error). With (7.3) and nonnegative last penalty term, subtraction yields
d_pair(X,N)≤d_pair(whole)−(w−µ)(ν−L)−W(u+v)+ε_2+ε_0.
In particular paired upper bound with error ε_2+ε_0+Wε_1. A raw degree below all negative W-moderate bounds trivially satisfies the upper inequality because penalty is nonnegative. Coarsen to f given whole degree matches width w; at w=0 the capacity bound provides quotient slope ≥−µ/smin for any proper finite subbundle with nonzero quotient length at f (degree of quotient is difference of whole/subdegree). Zero-length cases excluded from a quotient-slope ratio.

For a finite paired degree at f, raw degree is W-moderate (bounded above and ≥paired degree). Let A=d_pair(whole)−d_pair(X,N)−(w−µ)(ν−L); A f-moderate. Then
u+v≤(A+ε_2+ε_0)/W,
v≤(A+ε_2+ε_0)/W+ε_1,
−ε_1≤u≤(A+ε_2+ε_0)/W.
All upper bounds tend to zero at f by power gap and W-negligible errors. This is the actual saturation implication, not assumed equality for general X. Audit 193's orbit discrepancy ≤8 mean, mask/image discrepancy ≤9 mean now identify n(X)=N=2^i N at f for every sampled power, provided normalized length is faithful there. No assertion of invariance under all units at this point.

## 5. Block saturation forces radial splitting

Independent order lemma: fix a block B, move B to the start of the ordering preserving the relative order in B. The preceding constraints for each j∈B are now a subset of the original preceding constraints; thus new pieces G'_j⊇G_j, and Σ_B ℓG'_j=ℓ(pr_B X). From (7.2) for original order and the disjoint hit sets of B and at most two complementary contiguous blocks, their deficits are each nonnegative up to ε. Global equality u=0 at f implies for each block that n_B/T=Σ_B x_j/s_j at f; omitted crossing-boundary hits have nonnegative mass, so cannot conceal a positive local excess. Quantitatively,
Σ_B (ℓG'_j−x_j)/s_j ≤ u+ε_{B,new}+Σ_complement ε_{C,old}.
Apply the reordered (7.2) on B and original lower bounds on the complement. Thus ℓ(pr_B X)−Σ_B x_j ≤ smax times the RHS. In strictification at f this vanishes. Taking a prefix and its complement, sum of projection lengths equals ℓX. Since X embeds in the direct sum of its two projections, length faithfulness forces equality: the radial split. Without testing multiple orders/blocks, a diagonal line can have artificial weighted graded length yet fail to split. No arbitrary grading commutation assumed.

For nested finite cuts X⊆X', G_j⊆G'_j in a fixed order, and subtracting block equalities gives horizontal length increment within [1/s_max,1/s_min] times ordinary length increment. Boundary cells hit by an interval endpoint have ordinary capacity O(ktη) and boundary nodes crossing have negligible length from weighted estimate (audit 193). For legal moderate meets/joins of finite paired subbundles, conditional on the degree/reward axioms they remain finite; mask meets/joins commute with coarsening/strictification (exact PP operations). Identification of mask with node image gives the desired lattice operations on finite subbundles. Faithful length plus lower horizontal bound detects equality for nested cuts; for arbitrary cuts compare their join. These statements are at strictification, not raw node functor exactness.

## 6. Vertical sampled-power invariance, p.428

Let U=2^i of cost ≤2W, positive exponent first; i≤2nW/log2 < nR under scale gaps. Set X'=X+UX. Assume the width-return pole for the map (1,U) is W-moderate and that graph specialization gives the compatible local action. Its restriction to X⊕X has graph degree ≥2d_raw(X)−pole (source [34] below). Project graph to output; separation with rebate bounds the sum of image deficits by upper bounds on the kernel and image degrees minus this graph degree. Each is W-moderate from earlier upper degree estimates, and the lower bound shows X' has W-moderate raw degree. Use the sufficiently long bars h_+ at each hit and the compatible quotient to the node: quotient projection cannot increase length of deficit. Thus ℓn(X')−ℓ(n(X)+U n(X)) ≤ B'_W with W-moderate B'_W (unnormalized), vanishing after division by T at f. As n(X) invariant under sampled powers by section 4, ℓn(X')/T=ℓn(X)/T at f. Apply (7.2) to X' (no assumption of paired finiteness for X'), nested grades and equality for X give 0≤L(X')−L(X)≤negligible. Ordinary length increase ≤smax times weighted increase, and vanishes at f; faithful strictification gives X'=X, i.e. UX⊆X. Invertibility and identical length give equality and negative exponents as well. This is conditional on the pole and graph/reduction rules; invariance of the image alone cannot prove invariance of X.

## 7. Dependency verification and limits

Newer [34], pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex. Read lines 13280–13343 (§7.5 pole reversal, restriction, subdegree inequality, integral diagonals/codiagonals and regular PP graphs); 13590–13689 (weighted tests, exact tower sequences, reduction respects coordinate maps, separation with varying bar rebate and difference of kernel lengths); 37965–38080 (§16.3 ratio lattice, scalar power shift and index, exact realization). These are specific source assumptions used in the conditional reconstruction. Does not independently establish realized tower axioms or the two/three modification comparisons; no reliance on unrestricted associated-graded exactness. Pre-baseline ordinary filtration and length additivity rechecked Stacks Project Homology Lemma 12.19.12, https://stacks.math.columbia.edu/tag/05SP and Algebra Lemma 10.52.3, https://stacks.math.columbia.edu/tag/00IV. Finite triangular and slice proofs above use induced filtrations only.

## 8. Exact finite checks (Python 3)

67 subspaces of F₂⁴, four 1-dimensional coordinate cells and strictly positive rational weights. 1,608 order checks (1,224 strict weighted gaps on nonsplit cases), 16,080 block-reordering checks, 2,345 exact replicated slice loss checks; 384 rational scalar cancellation checks; total 20,417. Model node mass uses sum of individual weighted projection lengths, not actual remote arithmetic quotients. Slice test assumes independent replicas to exhibit equality in this elementary setting; general upper bound proved separately. Cancellation tests saturate raw upper bound and take zero leakage-excess term as algebraic scalar controls, not realized masks. No floating error, no Lean, no security tests.

```python
from itertools import permutations, product
from fractions import Fraction as Q
V=set(range(16))
subs={frozenset({0})}
for x in range(1,16):
    subs |= {A|frozenset(y^x for y in A) for A in subs}
def dim(A):return len(A).bit_length()-1
def proj(A,mask):return frozenset(x&mask for x in A)
def grades(A,order):
    K=A; g={}
    for j in order:
        g[j]=dim(proj(K,1<<j))
        K=frozenset(x for x in K if not x&(1<<j))
    return g
weights=[Q(7,3),Q(3,2),Q(4,5),Q(1,4)]
blocks=[tuple(range(i,j)) for i in range(4) for j in range(i+1,5)]
checks=[0,0,0]; strict=0
for A in subs:
    node=sum(weights[j]*dim(proj(A,1<<j)) for j in range(4))
    split=dim(A)==sum(dim(proj(A,1<<j)) for j in range(4))
    for order in permutations(range(4)):
        g=grades(A,order)
        L=sum(weights[j]*g[j] for j in range(4))
        assert sum(g.values())==dim(A)
        assert L<=node and ((L==node)==split)
        strict+=L<node
        checks[0]+=1
        for B in blocks:
            reordered=tuple(j for j in order if j in B)+tuple(j for j in order if j not in B)
            gp=grades(A,reordered)
            assert all(gp[j]>=g[j] for j in B)
            assert sum(gp[j] for j in B)==dim(proj(A,sum(1<<j for j in B)))
            assert sum(gp[j]-g[j] for j in B)*min(weights)<=node-L
            checks[1]+=1
    # Replicated cold cuts over integer-depth slices: exact loss.
    g=grades(A,range(4))
    for depths in product(range(4),repeat=4):
        if tuple(sorted(depths,reverse=True))!=depths:continue
        loss=0
        for k in range(1,max(depths)+1):
            mask=sum(1<<j for j,d in enumerate(depths) if d>=k)
            loss+=dim(proj(A,mask))
        assert loss==sum(depths[j]*g[j] for j in range(4))
        checks[2]+=1
print('subspaces',len(subs),'order checks',checks[0],'strict',strict,'block checks',checks[1],'slice checks',checks[2])
# Scalar cancellation, nonnegative excess, capacity bound, exact rational data.
cnt=0
for W,T,w,mu,nu,L,b,avgD in product((10,20),(100,200),(0,2),(1,3),(2,4),(0,1,2),(0,Q(1,10)),(0,Q(1,5))):
    if L>nu:continue
    d=W+w-mu; node=L+b
    # choose no r-excess, raw upper bound saturated
    rawwhole=Q(30); raw=rawwhole-d*(nu-L)
    whole=rawwhole-W*nu
    pair=raw-W*(node+avgD)
    rhs=whole-pair-(w-mu)*(nu-L)
    assert rhs==W*(b+avgD) and pair<=whole-(w-mu)*(nu-L)
    cnt+=1
print('cancellation checks',cnt)
```

## 9. Disposition

Independently derived triangular lower bound, slice-loss inequality, explicit count and capacity errors under θ hypothesis, order and saturation implications. Reconstructed (7.2), (7.3), weighted cancellation, radial splitting and sampled-power invariance conditional on the stated realization, analytic and degree inputs. Next §7.2.6 pp.428–430: return along Q_W, comparison with original subdegree, deep-cut equality and unit lifting/balance, closure and vertical equivariance, then completion of Prop.7.7. Deep equality not claimed this run; generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global contradiction.
