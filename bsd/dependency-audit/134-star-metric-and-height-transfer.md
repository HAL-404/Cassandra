# 134 — Star metric, common auxiliary factor and height transfer

2026-12-28 Central. Continued 133, main 12c436748c2a9a518cb702ec864febbf010b9968. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest Dec 27 log 5a1e31e6293de39645f1b42dc699c2d1f2565251, audit 133 blob f2cd2b368bedc868a19970494c34702f4b9eab46. Uploaded BSD PDF SHA256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; pp.11–12 cites [66,67] for restriction families [36,34]. No historical baseline changes.

## 1. Source and assumptions

[36] Dec 19 2026 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Height condition 13215–13343, §6.2.7 completion 14314–14498, specifically metric/homogeneity 14314–14361, common auxiliary factor 14362–14405, height preservation 14406–14490, induction 14492–14498. §6.2.8 number field normalization 14500–14590 is next, not audited in full here. Prior 131 established the conditional local wire-distance recovery, 132 cube resource and 133 sparse twists and additive selection.

Historical source checked separately: Bridson and Haefliger (1999), *Metric Spaces of Non-Positive Curvature*, [II.2.4 Proposition, pp.176–177](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=199), projection to a complete convex subset is unique and nonexpansive. Also K.-T. Sturm (2003), [*Probability Measures on Metric Spaces of Nonpositive Curvature*, §2](https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf), context for squared midpoint/quadrilateral inequalities. We derive projection inequality directly below rather than apply abstract product splitting.

Assume number field K (countable), binary log units, trivial valuation for global functionals. Fixed X finite product of stars and Euclidean factors with dilation about o_X. For every n assume a homogeneous tensor functional H_n on X x R^n inducing its metric and satisfying the height condition below. Retain spectral CAT(0) extension, convexity along simultaneous geodesics, transport and all-dimensional Gaussian width/capacity assumptions of 131–133. By 133, conditional sparse twist upper bound t is monotone, power homogeneous and subadditive; every additive envelope p' has the exact ordinary tensor laws and the same page and boundary wires, and t=sup p'. Select p by starting enumeration with F, the product of one binary wire between each pair of pages' unit-radius points over o_X; p(F)=r(r-1). In this audit p' without this choice need not have full cross-page metric. Retain expansion inequality of 133 at fixed tensors and q, for arbitrary sparse sequences of lists and varying allowed fraction sets. No unconditional construction of H_n or AR seed claimed.

## 2. Full metric and homogeneous limit

On each page, transport (moving a leg by distance d changes value by at most d log dimension) gives uniform continuity from rational placements, independently of other pages. Thus p extends to all real placements; boundary duplicates identify since their pair wire is zero. The same applies to each p'. Assume complete CAT(0) spectral extension as above; all statements about lines are in that extension after metric quotient.

For any distinct pages a,b write signed coordinate s on their two rays, positive on a and negative on b. Over o_X the unit endpoints have distance 2 (sum over edges attains its total upper bound). For 0<=s,t<=1, triangle from the two unit endpoints gives d(a_s,b_t)>=2-(1-s)-(1-t)=s+t, and via origin gives <=s+t. For equal radii R>1, geodesic convexity of distance along the two segments from common origin yields 2<=d(a_R,b_R)/R; upper bound 2R. For arbitrary s,t>=0 take R>=max(1,s,t) and use triangle from a_R,b_R to obtain d(a_s,b_t)>=2R-(R-s)-(R-t)=s+t. Therefore their union is an isometric line.

For x in X and s!=0, the signed point at coordinate s on the line over o_X minimizes distance from (x,s) along its corresponding half-line by same-page product metrics: distance squared is d_X(x,o_X)^2+(s-z)^2. The minimizer is interior to the half-line; convexity of distance along the whole line makes any local minimum global (a lower value elsewhere would give smaller adjacent points). For s=0 continuity or direct same-page formulas on both halves give same conclusion. A line is complete and convex in CAT(0) so projection is well defined.

For projections a',b' onto the line, CN along [a',b'] and minimality give
    d(a,b')^2 >= d(a,a')^2 + d(a',b')^2.
Indeed divide CN bound by segment fraction t>0 and take t down to zero. Same for d(b,a')^2. Apply four-point inequality to quadrilateral a,a',b',b (sum diagonal squares <= sum side squares, as proved in 131). The two lower bounds give d(a',b')^2<=d(a,b)^2 after cancellation. In particular opposite rays over x must have distance at least s+t, matching the upper bound via (x,0), so all vertical signed fibers are isometric lines.

For x,x' and signed coordinates s,t, f(z)=d((x,s+z),(x',t+z)) is convex on all R by CAT(0) and bounded by d_X(x,x')+|s-t| by first moving vertically to equal signed height, then within a common page. A bounded convex function on R is constant (nonzero secant slope forces unbounded growth in one direction). Shift far positive to use same-page formula. This yields all pair distances
    d((x,s),(x',t))^2=d_X(x,x')^2+(s-t)^2.
Every pair lies in at most two pages, so this proves product metric with full star, without claiming one common apartment for every tensor.

The CAT(0) premise matters. Counterexample to using just page metrics + boundary identification + unit endpoint calibration: take two Euclidean upper halfplanes, glue their entire horizontal boundaries by identity and additionally identify the two points (1,1). Give quotient the induced path distance. Each page remains isometric because folding both pages to one is 1-Lipschitz and paths inside a page attain Euclidean distance. Any cross-page path must meet the seam (base or extra point). Between (0,1) in each page the cheapest seam route via (0,0) has length 2 and via (1,1) also length 2. No route shorter by folding the pieces before/after first crossing, or equivalently distance through seam is infimum of sum of page distances. There are two distinct minimizing paths, so quotient is not CAT(0); the two points at (1,1) collapse, violating the desired star metric. This is a counterexample to the weakened inference only, not a tensor-functional or BSD counterexample.

For each nonzero T at placements z, define H(T)=lim_(alpha down to 0) p(T_alpha)/alpha. Collapsing to common origin gives p=0 (any nonzero one-site tensor is equivalent to unit under local maps), and geodesic convexity shows the quotient is nondecreasing with alpha, bounded by transport and nonnegative. Limit exists, equals inf, H is radially homogeneous (substitute alpha beta for dilation beta>0). Tensor products and scalar, grouping, restriction rules pass to limit. Width w_p(alpha S)/alpha converges by the same argument on binary diagonal. The exact direct sum soft_w formula passes by continuity as w down to zero (max <= soft_w <= max+w log number). Wire values divided by alpha are exact prescribed distances, so H has full metric still. Transport bounds hold for H directly as differences of rescaled prices; H(T)>=0 on nonzero. Joint convexity holds under scaling since dilation is a metric similarity of product of stars and maps geodesics to geodesics.

## 3. Auxiliary factor with arbitrary tolerance and fixed order of limits

We prove stronger tolerance version of 14373. For any finite list of nonzero rational placed tensors X_i and epsilon>0 there exists one nonzero integral A and q0>=1, such that for all integers q>=q0 and every i,
    0<=t(A(X_i)_(1/q)^q)-p(A)-H(X_i)<=epsilon.
Crucially same A works for all later q, not a separate A(q).

First a finite-list approximation lemma: for rational nonzero R_i there is A nonzero with 0<=t(AR_i)-p(A)-p(R_i)<=eta. Let b_0=t and b_l(X)=lim_m[b_(l-1)(Y_l^m X)-m b_(l-1)(Y_l)], enumeration defining p. Choose finite stage L by which all R_i have occurred; b_L(R_i)=p(R_i). In reverse order l=L,...,1, choose m_l sufficiently large for defining limit to be approximated within eta_l>0 at every current finite test (initial R_i, then tensor product with already selected later powers). This gives
    b_(l-1)(Y_l^m_l Z) <= b_l(Z)+m_l p(Y_l)+eta_l
since Y_l's value b_(l-1)(Y_l)=p(Y_l) is preserved once additive. Telescoping gives t(AR_i)<=p(R_i)+sum_l m_l p(Y_l)+sum_l eta_l=p(R_i)+p(A)+eta, with A=prod_l Y_l^m_l. Lower bound from p<=t and additivity. Clearing denominators via one nonzero integer changes none of t,p values (trivial valuation), so A integral. This is finite stage selection, not exchange of sup and limit.

Choose q0 so q0 p((X_i)_(1/q0))<=H(X_i)+epsilon/2 simultaneously, using convergence from §2. Apply lemma to R_i=(X_i)_(1/q0)^q0, eta=epsilon/2. For every p' in supremum family, radial movements occur inside individual pages (even if some cross-page distances for p' contract), hence geodesic convexity of p' from collapsed origin implies q p'((X_i)_(1/q)) nonincreasing in q. p' has origin value zero. Add p'(A) then take sup over p'; resulting t(A(X_i)_(1/q)^q) nonincreasing. For q>=q0 upper bound follows from q0 and lower from p'(=p) and H definition. No assumption that all suprema attained by same p'. Countability of rational tensor placements and K is used in enumeration.

## 4. Height transfer and repetition-uniform saving

Use n_v=[K_v:Q_ell]/[K:Q] at finite place v|ell, normalized |ell|_v=1/ell; nu_v(T)=-log_2 max entry |.|_v, h_inf(T)=[K:Q]^(-1) sum_sigma log_2 ||sigma T||_F, sigma all embeddings counting complex pair twice. Source height condition: if nonzero integral T and finite set S of v admit, for arbitrarily large integers k simultaneously,
    T^k=B_v+G_v, H(B_v)<=k(H(T)-delta), nu_v(G_v)>=k a_v,
with delta>0,a_v>0, then sum_v n_v a_v<=h_inf(T). Zero values -infinity, valuations +infinity. Valuation bound gives G_v integral at v, hence B_v integral there, not necessarily globally. G_v cannot be zero as then B_v=T^k contradicts positive delta. B_v may be zero.

Rationalize placements: choose nearby rational site for each original leg so transport error for T is at most eta<delta/2, and for *all* tensors on the k-power format at most k eta (leg dimensions powers, same shift for each copy). Thus retain same valuations, height, and saving delta'=delta-2eta>0. Now fix these rational placements, denote positive saving again delta. Width W of fixed original format is finite and invariant under powering at fixed places. Ordinary sum applied to G_v=T^k-B_v shows H(G_v)<=kH(T)+W, uniform in k,v, including B_v=0. Let C=sum distances of B/G format sites from origin (distinct page sites; duplications can only increase bound).

Fix 0<theta<1 and epsilon>0. Choose a single admissible k so theta k delta>=W+C+epsilon+4. This is possible because arbitrarily large simultaneous k exist. Apply §3 to T^k and all nonzero B_v,G_v for this one k. This produces one integral A, q0. For each fixed integer q>=q0 let U=A (T_(1/q))^(kq); choose a sequence of sparse lists n->infty approaching t(U). The supremum over subsequential limits has such a diagonal sequence: pick lists from sequences with errors tending to zero, increasing n and sparsity tolerances tending to zero; then a sequence converges to t(U). Put M=mathcal T(U), m total bundle length. H_n(M)/m >= p(A)+kH(T)-o(1) by §3 (or p<=t).

At each v, expand T^k=B_v+G_v in each of q factors per copy before permutations, with scaled placements 1/q. Separate low-value part L_v (fraction f of B choices >=theta) from high-divisibility part R_v (f<theta). For low part use 133's split expansion inequality (fixed tensors A,B_v,G_v and fixed q). Auxiliary upper bounds give
    H_n(L_v)/m <= p(A)+kH(T)-theta k delta+W+epsilon+C+o(1).
Indeed f H(B_v)+(1-f)H(G_v)<=kH(T)-theta kdelta+W, and auxiliary errors convexly average to <=epsilon. Pattern cost q sum_{z in B-format scaled} d(o,z)=C, independent of q,k because powers do not create new distinct sites. Constants from other grouping bounds may depend on fixed k,q,A but are o(1) in n, not uniform when q varies. If B_v=0 low part vanishes. For R_v each nonzero term arises from > (1-theta)qm factors G_v; valuation additive on tensor products (coefficient max exactly multiplicative), invariant under permutations, and sum respects ultrametric lower bound. Because A and B_v are integral at v,
    nu_v(R_v)>=(1-theta)qkm a_v.
The disjoint letter coordinate basis vectors have norm 1; exact sums retain valuation bound.

To apply H_n's hypothesis need arbitrarily high powers of one fixed M_n, not just a sequence of changing M_n. For j>=1, M_n^j is twist on repeated list with jm copies and M0^j letters, independent label tuple, permutations confined within copies. Both sparseness ratios exactly unchanged:
    log(M0^j)/(jm)=log M0/m, N(j sum log(1+L_b))/(jm)=N sum log(1+L_b)/m.
The normalized full value is unchanged by additivity H_n(M_n^j)/(jm)=H_n(M_n)/m. Split by total fraction over all j repetitions (not per repetition); same inequality yields H_n(L_v^(j))/(jm) <= p(A)+kH(T)-4+o(1) along *any* repeated sequence. Here superscript denotes chosen low sub-sum, not necessarily power of low part. To establish uniform threshold, suppose for infinitely many n in the chosen sequence there exists some j>=1 and v with H_n(L_v^(j))>jH_n(M_n)-jm. Choose such j=j(n) and one fixed v on an infinite subsequence (finite S). Repeated lists stay sparse regardless of size of j; the split expansion was proved for arbitrary sparse sequences with fixed tensors and q, so upper bound contradicts normalized lower bound on full value for large n. Therefore for all sufficiently late n, simultaneously all j>=1 and v:
    H_n(L_v^(j))<=j(H_n(M_n)-m),
    nu_v(R_v^(j))>=(1-theta)qk a_v jm.
No interchange of j and n limits, no assumption of explicit effective threshold. This is exactly form of the old height condition with fixed integral M_n, delta_old=m and rates a'_v=(1-theta)qk a_v m.

For any such n, old H_n height applies and gives
    (1-theta)qk sum_v n_v a_v <= h_inf(M_n)/m.
At each embedding sigma, each permuted summand has equal Frobenius norm ||sigma U||^m; permutations just reorder factors and coefficients. Independent letter index gives squared norm M0 ||sigma U||^(2m), even if some permutations repeat (orthogonal distinct labels). For A and T nonzero tensor product Frobenius norm is multiplicative. Thus exact identity
    h_inf(M_n)/m = h_inf(A)+qk h_inf(T)+(log M0)/(2m).
In particular finite bound
    (1-theta) sum_v n_v a_v <= h_inf(T)+h_inf(A)/(qk)+(log M0)/(2qkm).
First take n in chosen sequence to infinity with q,k,A fixed (remove last term), then q arbitrarily large at fixed A,k by §3; finally theta down to zero, constructing k,A anew for each theta. This proves star-height condition for H. Uniformity in q before n-limit is neither asserted nor needed. No factor depending on number of places incurred; weights retained exactly. This is a conditional proof of the passage, not a numerical estimate of global theorem truth.

## 5. Evidence checks

Executed Python standard library only; exact Fraction/integer arithmetic. Independent toy product metric R x tripod (projection and line-shift invariance), small 2x2 ordinary integer coefficient arrays and permutations of two bundles, plus binomial coefficient convolution for split by B-count. No actual H_n computed. The tests verify exact arithmetic accounting for chosen entries, not universal spectral conditions or full height inequalities.

```python
from itertools import product
from fractions import Fraction as F
from math import prod,ceil
pts=[(F(x,2),r,F(s,2)) for x in range(-2,3) for r in range(3) for s in range(1,5)]+[(F(x,2),0,F(0)) for x in range(-2,3)]
def d2(a,b):
    x,r,s=a; y,u,t=b
    return (x-y)**2+((s-t) if r==u else (s+t))**2
def signed(a,p,q):
    x,r,s=a
    return s if r==p else -s if r==q else F(0) if not s else None
g=0
for p,q in [(0,1),(0,2),(1,2)]:
    line=[a for a in pts if signed(a,p,q)!=None]
    for a,b in product(line,repeat=2):
        s,t=signed(a,p,q),signed(b,p,q)
        pa=(F(0),p if s>=0 else q,abs(s))
        pb=(F(0),p if t>=0 else q,abs(t))
        assert d2(pa,pb)<=d2(a,b)
        assert d2(a,pb)==d2(a,pa)+d2(pa,pb)
        for z in [F(-5),F(-1,2),F(0),F(5)]:
            u,v=s+z,t+z
            aa=(a[0],p if u>=0 else q,abs(u)); bb=(b[0],p if v>=0 else q,abs(v))
            assert d2(aa,bb)==d2(a,b)
        g+=1
T=((2,-1),(3,4)); A=7
norm=lambda T:sum(x*x for row in T for x in row)
def pairs(q,j,letters,coords):
    m=2*q; out=[]
    for l in range(j):
        a,b=coords[l]
        for i in range(m):
            h=(i+q)%m if letters[l] else i
            out.append((a[i],b[h]))
    return out
nc=0
for q in (1,2):
    m=2*q
    for e in (0,1):
        val=0
        for a,b in product(product(range(2),repeat=m),repeat=2):
            x=A**2*prod(T[i][h] for i,h in pairs(q,1,(e,),[(a,b)]))
            val+=x*x
        assert val==A**4*norm(T)**m
        nc+=1
nval=0
for p,q,j in product((2,3,5),(1,2),range(1,5)):
    m=2*q; n=m*j
    G=tuple(tuple(p**2*(1+i+h) for h in range(2)) for i in range(2))
    B=tuple(tuple(T[i][h]-G[i][h] for h in range(2)) for i in range(2))
    for seed in range(16):
        coords=[(tuple((seed>>(i%4))&1 for i in range(m)),tuple((seed>>((i+l+1)%4))&1 for i in range(m))) for l in range(j)]
        letters=tuple((seed>>l)&1 for l in range(j))
        ps=pairs(q,j,letters,coords); c=[1]
        for i,h in ps:
            d=[0]*(len(c)+1)
            for f,v in enumerate(c):
                d[f]+=v*G[i][h];d[f+1]+=v*B[i][h]
            c=d
        full=prod(T[i][h] for i,h in ps)
        for theta in (F(1,3),F(1,2),F(2,3)):
            high=sum(v for f,v in enumerate(c) if F(f,n)<theta)*A**(2*j)
            low=sum(v for f,v in enumerate(c) if F(f,n)>=theta)*A**(2*j)
            assert low+high==full*A**(2*j)
            assert high%p**ceil(2*(1-theta)*n)==0
            nval+=1
print(g,nc,nval)
```
Observed output 6075 4 1152; all assertions passed and no floating arithmetic. No Lean/kernel run, no real cryptographic targets.

## 6. Status and next step

Conditional completion of [36] branching induction 14314–14498: given all-dimensional Euclidean seed H_n, CAT(0) spectral extension, ordinary all-place envelope/sparse-twist laws and height equivalence, adjoining one finite star preserves full metric, homogeneity, and height. Inductively retain any finite number of Euclidean factors, thus obtain systems on arbitrary finite products and finite powers. Use 131's conditional metric recovery and finite-test restrictions for local systems; do not imply existence on infinitely many factors without compactness/compatibility. The initial all-dimensional seed and spectral extension are substantive open prerequisites. Next audit §6.2.8 14500–14590, especially nonintegral tensor scaling and normalized weights, embeddings of Qbar into C_p and nonmeasurable transport/Hahn–Banach averaging; then reconnect Theorem 3.5 to pressure/restriction-family and BSD Proposition 3.43/4.108. No decisive global gap found; AR, AH/SA, ERH and BSD remain independently unestablished.
