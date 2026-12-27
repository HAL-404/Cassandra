# 126 — Homogeneous domination, fixed-exterior spectral cancellation and terminal schedule
Date: 2026-12-27 (Central). Independent BSD pure-mathematics track; continuation of 125.

## Source control and scope
Private HAL-404/Cassandra initial HEAD 9f5f1a31134654672e1ae8274bdf725b953e02e0; read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (bf0183da3091ab7ddbedd34569667df24a0fab5a), audit 125 (f8f02a18374e2d59022bcb24305bd25bc9f01a2c), comparators 014, 024–026, 120–121. [AR] candidate *Arithmetic tensor geometry*, December 11 2026 repository version (TeX title date December 9), [pinned main.tex 4890–5043](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4890), blob 0a77d073455e0aad605714aed0fc009598b633a6; also 639–721, 793–814 (ordinary spectral structure and homogeneous domination), 3908–3930 (speed-stage two errors), 4390–4445 (routing decomposition), 4807–4840 (height choice), 5044–5110 (outer assembly). [ET] candidate *Euclidean geometry in the asymptotic spectrum of tensors*, November 24 2026, [prices.tex 494–607](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L494), blob 408773173318cb2dc09b5d288d021c969b7fed76, joint convexity and geodesic extension (audit 014); [ew.tex 12–36](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L12), blob d01621a9ee40b50e75f67fb29fc972f6affb6eda, actual cited homogeneous flat-price lemma; [descent.tex 34–95, 144–171](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L34), blob 5cb781b316dd549f789f528e639fbaba64fb5433, grid lens comparison. Uploaded BSD manuscript rehashed, first-page rank-only claim reread: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Historical baseline separate from candidate claims: R. T. Rockafellar, *Convex Analysis*, Princeton University Press (1970), §8 Theorem 8.5 recession functions; [publisher DOI](https://doi.org/10.1515/9781400873173), bibliographic record checked. Only elementary convex slope monotonicity is needed here and proved below; no dependence on a particular recession theorem's unstated hypotheses. J. Zuiddam, *Algebraic complexity, asymptotic spectra and entanglement polytopes*, 2018, [institutional thesis](https://eprints.illc.uva.nl/id/eprint/2162/1/DS-2018-13.text.pdf), §4.2.2–4.2.3, restriction and ordinary spectral point axioms. Classical axioms are not a claim of placement-dependent joint convexity or the candidate modular comparison. Historical baseline files unchanged.

## 1. Domination of one ordinary real flat system by a homogeneous one
Use H for a compatible **ordinary real** spectral price system on an entire isometric Euclidean k-flat, k>=1. Assume joint convexity of placement (AR 699–706, ET proposition at 502–579; algebraic reconstruction 014), ordinary local restriction, tensor multiplicativity in logarithmic prices, direct-sum additivity in normalized spectral coordinates, trivial-factor compatibility, and equality of binary wire price and Euclidean distance. Do not assume the original H is homogeneous or that there is already a modular (k+1)-flat. To apply the assertion to AR's arbitrary functional on the k-flat, it must be a compatible system, not merely a normalized spectral point on a single finite set. This is the class explicitly used in AR 4890–4939 and 671–691. Existence of applicable systems is a distinct premise.

For a nonzero fixed coefficient tensor T with dimensions d_i and placement x=(x_i), H(T;x)>=0 (restrict each leg to a nonzero coefficient, producing a nonzero scalar) and H(T;x)<=sum_i ||x_i-x_1|| log_2 d_i by transport to one point (AR 660–669, audit 014). For a common translation by v times s∈R the upper bound is constant in s. The value is convex in s by synchronous joint convexity. Any finite convex function bounded above on all R is constant: if its value differs at s1<s2, the nonzero secant slope gives an unbounded lower linear continuation to the right if positive, left if negative. Thus H(T;x+v)=H(T;x); using individual coordinate convexity alone would not justify this synchronous translation step.

For t>0 let f_x(t)=H(T;t x), f_x(0)=0 (all legs grouped at one point). If 0<s<t, f_x(s)<= (s/t) f_x(t), so f_x(t)/t is nondecreasing. Transport bounds this quotient by sum_i ||x_i-x_1|| log_2 d_i. Define
    H_inf(T;x)=lim_{t→∞} t^(-1) H(T;t x)
              =sup_{t>0} t^(-1) H(T;t x).
Every finite T and placement has an individual finite limit, and they are limits along the same dilation parameter; no uncountable diagonal subsequence or interchange of suprema is required. Define H_inf(0;x)=-infinity. It dominates H by taking t=1, is translation invariant and convex by passage to finite-point inequalities, and H_inf(T;lambda x)=lambda H_inf(T;x) for lambda>0 by substitution u=lambda t. Monotonicity under maps at given points and logarithmic multiplicativity pass directly. Domination is generally an inequality, not an equality; the convex model f(t)=max(0,t-1) has f(1)=0 and recession value 1 (only a scalar convex example, not asserted to be a tensor price).

Most importantly normalization is not optional. Let S be a finite site set of positive diameter with binary all-site diagonal D_S(2), Delta_t=t^(-1)H(D_S(2);tS). From wire and tree restrictions, diam S<=Delta_t<=length of any spanning tree on S. Hence Delta_t→Delta_inf>0. For every tensor on S, the normalized spectral value under dilation equals
    phi_t(T)=2^[ (H(T;tS)/t)/Delta_t ].
For T nonzero it converges to a finite value phi_inf(T), positive and >=1; for T=0 it is identically 0. For fixed tensors, direct sums, products, restrictions and normalization equations, all finitely many terms converge, so phi_inf is an ordinary real spectral point: addition/multiplication pass by continuity, monotonic inequalities by closedness, diagonal normalization by definition. Compatibility with insertion, deletion and grouping of legs follows from the simultaneous limit (same scaling parameter at every site), including a singleton defined by ordinary nonzero price 0. Binary wire prices invariant under normalized dilation remain exactly their Euclidean lengths. This reconstructs ET ew.tex Lemma 5.1 and AR 793–806 with explicit domination and closure; no real-to-complex field extension or assumption of a modular homogeneous point. Therefore a bound proved for all homogeneous ordinary real systems on the same flat is an upper bound for each original H, by H<=H_inf. The source's earlier 014 joint-convexity argument is still the substantive upstream premise; this result does not independently establish all spectral systems.

## 2. Fixed exterior labels and local contraction of discarded factors
Keep all original factor labels, axis and signs within each label as in 125. Fix any assignment to all nonrail exterior pins *before* evaluating spectral price. When a descriptor groups old blocks and changes their factor-label assignment, carry that particular fixed assignment with each labeled pin. Contract the corresponding basis covectors at the old cell center; these are local maps, no price. The original rail-end labels must stay at their designated terminal -L e_j or +L e_j. Their owner/borrower events can change, not their axis or sign. A permutation within a terminal's grouped tensor factor is a local invertible map; moving an end across sites is not (e.g. a wire from -e_1 to +e_1 has price 2 at unit scale, versus sqrt(2) if the plus end is moved to e_2 for k>=2). Don't use invariance under arbitrary permutations of exterior indices to conclude spectral equality.

Choose homogeneous H_inf for the original H. Place each grid at the origin with spacing three, cell coordinate 3(a-(q-1)/2), for a in {0,...,q-1}^k, and catalyst ports at cell center ±e_j. All old hardware, including previous splicings/outstanding tags and new mask/compaction circuits, lies at the owning cell center; their internal indices are all at one site, other than the **new** connecting wires. After the original nonrail pins are fixed, the contraction of any such old cell tensor with noncatalyst ports of D_i is a local linear map; signed entries and dyadic scalar multiplication have no independent price. The cell centers and marked endpoints are actual sites of the same k-flat. For each cell the restriction/pullback of H_inf along the shifted isometric k-frame is an allowed ordinary real compatible system H_i. Hence for a fixed discarded descriptor the AR routing premise applies simultaneously:
    sum_i H_i(D_i) <= 2rmN_c-U_i/(2M).
The old hardware and D_i may be placed at overlapping points, and different grids can use the same coordinates; inserting trivial factors and grouping at coincident points preserve tensor product, not identification of the old independent labels. Form the product of D_i, the old local tensors, and the binary connecting wires of 125. Local contractions and insertion/deletion of trivial factors are restrictions. Ordinary product value is the sum; every nonzero local tensor at one point has value 0. If any factor is zero the output zero is immediate. Thus the discarded output tensor C(theta,zeta) on the actual fixed exterior rails has price no larger than the sum of connecting wire lengths plus the displayed sum, with exponent 2^{j+a(zeta)} harmless if nonzero (scale at any one terminal by a scalar and its inverse). This bounds each labeled summand; it is not a bound on a product with G or L, which are instead controlled entrywise. The only substantial remaining local estimate here is routing lemma's discarded-class inequality, not inferred from geometric smoothness or exact wiring.

## 3. Explicit uniform marked-length saving
Use q from 125, where K_N>=1 is a structural upper bound for N_c/R_i. U_i∈[W_i,2W_i], W_i>=E, q least power of two >=1+2kK_N W_i/E. Then q<=C_q W_i/E with C_q=2+4kK_N; in particular U_i/q>=E/C_q. Set L=L_0 q with fixed L_0>=4. For each rail of direction j, all events along one line are at the same perpendicular displacement; old event at owner is one point (two independent pin occurrences); borrowed event contributes a marked length-two interval. By §3 of 125 order is strict, no overlapping marked segments since cell spacing 3. The axial projections of connecting segments plus marked intervals telescope exactly to 2L. The rail's two sloping end segments each have axial length >=L-2q>=L/2, squared perpendicular displacement b²<=(9/4)(k-1)q², and length excess <=b²/(2a) for axial length a (square the upper bound a+b²/(2a)). Hence combined excess <=(9/2)(k-1)q²/L<=C_k q²/L for C_k=5k. Summing all E original rails subtracts exactly the total marked length 2rmN_c, even when distinct cells borrow the same rail. No subtraction for the old pair (zero axial length). Other end-segment length change is covered by this rational bound, so
    H_inf(C;±L e_j) <= 2LE - 2rmN_c + C_k E q²/L
                                     + 2rmN_c - U_i/(2M).
Homogeneity for this *same* H_inf permits division by L (not by q alone), with no movement of fixed coefficient indices. Thus
    H(C;±e_j) <= H_inf(C;±e_j)
       <= 2E + C_k E/L_0² - U_i/(2M L_0 q).
Choose L_0>=max(4,4 M C_q C_k). Then C_k/L_0²<=1/(4M C_q L_0) and the bound is <=(2-delta)E where delta=1/(4M C_q L_0)>0. All constants depend solely on the fixed dimension and structural parameters, not h, descriptor, particular fixed nonrail input, ordinary H, or numerical precision. This explicitly connects the earlier abstract Euclidean estimate (024) and actual label-preserving rail construction (125) to spectral domination for AR 4945–4987. A single nonhomogeneous system evaluated at the dilated frame without the recession construction would give no justified reverse scale equality.

For summing discarded descriptors use 121, not a sum of the individual H values. With fixed common output frame ±e_j, common diagonal scale <=2(2k-1) by a spanning tree, and log_2 count=V^{o(1)}=o(E), the ordinary sum costs <=o(E). One can shrink delta by half for sufficiently large h uniformly. For an individual discarded summand the stronger displayed delta already suffices. Supremum over compatible systems preserves the inequality. No assertion that the supremum is additive.

## 4. Joint routing errors are inserted linearly (not cellwise products)
Use 120/122–125's conditional all-cut absolute path ledger, with C1 structural fixed before c, all old descriptors included. AR 4390–4445 provides **one joint** G and L on the external indices of all rm parent/catalyst factors, plus retained/discarded products of D_i. For each old descriptor and fixed exterior assignment, prepared old hardware is an integer signed linear contraction map on that whole joint tensor, with coefficients indexed by old signed paths. Even if G,L entangle different cells, substitution is ordinary linearity; apply the sup bound per entry of the joint L, not per-cell product of errors. The bound on the number of contributing old paths with all incidences freed (old hardware and preparatory compaction/splicing from 125) controls the sum, not the witness count of the new D_i expansion. Old coefficients are ±1 pathwise, plus 2^j exponent. If one treated G,L as separate errors at each cell and multiplied independently many error factors, the routing lemma would not justify that expansion. Fix a single c>C1+5000 and only then take h sufficiently large for 124's uniform o(mR) control terms. Counting path magnitudes independent of c avoids circular choice of precision.

Let B=2048E, W=W_i>=E, U>=W. Retain old exponent window -B-(C1+2)W <=j<B. Above j>=B old tensors integral, high divisible by 2^B; below window mass <=2^(C1 W-B-(C1+2)W)=2^(-B-2W) (strict lower exponent truncation harmless). For retained j, C1 rounded upward to integer, c integer,
    cU+j >=(c-C1-2)W-B>=B;
    total abs contracted joint low <=2^(C1W+B-cU)<=2^(-B).
The two high pieces (old upper tail and contracted joint G) are integral multiples of 2^B. Each layer contributes at most 2*2^-B low; speed lemma (3908–3930) contributes one more 2^-B and same high divisibility. Telescope complete stage differences on original exterior labels instead of reusing prior errors as inputs to the next shortening. Old discarded summands remain untouched; their exponent denominators divide a common power 2^{O_c(W_i)}; |j+a|<=O_c(W_i) since old j in window, a=O_c(U), and U<=2W. Across J=O(log h) layers common denominator height <=e h^O(1), high divisibility implies 2^1800E and (2J+1)2^-2048E<=2^-1800E as E=2^{h+o(h)}. Log discarded descriptor count V^{o(1)} remains uniform: each local descriptor extends an old one by O(rh) bits plus the small public settings, not one bit per parent or rail.

## 5. Delayed-height admissibility and terminal volume
New rounding detail connecting 124 and 120. Fix structural t∈(0,1), b0>=0, d∈(0,1/10); g_{i+1}=floor(t g_i)-b0 and J first g_J<C=(log h)^2. For h large g_J>=t C-b0-1>0, so heights stay positive and strictly decreasing. For each i<J set a=g_i^{1-d}. It is <g_i and tends uniformly to infinity because g_i>=C. If first later j<=J has g_j<=a, then g_{j-1}>a, so g_j>t a-b0-1>=(t/2)a eventually and <=a. Choose l=g_j. Otherwise choose l=floor(a); since g_J>a, l<C, l>=a/2 and l<=a. Both choices satisfy the actual AR requirement (t/2)a<=l<=(2/t)a, exact positive integer height, and target a strictly later layer or terminal. No new scheduling or accumulation exponent assumed. Every delay not assigned to a further live height is below cutoff, including the case j=J. Total physical volume of terminal first children (from J-1) <=C_F U_(J-1), and all terminal delayed calls <=epsilon_c(h) sum_{i<J}U_i <=2 epsilon_c(h)*(8192/8191)W_(J-1) using 124's uniform estimate; no need to sum over the number of terminal height values. Initial speed-stage tags are only at g0, so none remain separately at terminal. If J=0 (not in asymptotic regime), direct terminal evaluation is used without W_(-1). Each terminal Tag fixed sort of output records by address with compare-exchange circuits (audit 120) has unique extension, with sorted index check and word comparison; inactive switchable branch uses full canonical zero/identity convention. Gate cost O(volume * l²) for bitonic sort (l=log length, g-bit tag, w>=g), hence polylog h factor uniformly for l<C. No terminal numerical error. This completes the conditional small-height schedule/cost implication without repeating 120's exact terminal truth table.

## 6. Exact bounded experiments
Python 3 standard library; rational square-bound checks rather than floating-point distances, scalar convex models rather than actual tensor spectral systems, synthetic height parameters rather than full compressor/compiler. No external compute or security targets.
```python
from fractions import Fraction as F
from itertools import product, combinations
from math import ceil
# Abstract finite convex recession model only; not a claimed tensor price.
convex=0
for a,b,c in product(range(1,5),range(5),range(5)):
    def fn(t):return max(F(0),a*t-b,(a+1)*t-c)
    ts=[F(j,3) for j in range(1,40)]
    ratios=[fn(t)/t for t in ts]
    assert all(x<=y for x,y in zip(ratios,ratios[1:]))
    assert all(x<=a+1 for x in ratios)
    assert fn(F(100))/100==F(a+1)-F(c,100)
    convex+=1
assert max(0,1-1)==0 and 1>0  # f(t)=max(0,t-1), f_infty(1)=1
# Rail coordinates and exact rational upper bounds (no square roots evaluated).
rails=ends=marked=0
for k,q,L0 in product(range(1,4),(2,3,4),(4,8)):
    L=L0*q
    Ck=5*k
    for j in range(k):
        for transverse in product(range(q),repeat=k-1):
            b2=sum((3*(F(c)-F(q-1,2)))**2 for c in transverse)
            for owner in range(q):
                others=[p for p in range(q) if p!=owner]
                for bits in product(range(2),repeat=len(others)):
                    visits=[p for p,x in zip(others,bits) if x]
                    events=[]
                    for p in sorted(visits+[owner]):
                        s=3*(F(p)-F(q-1,2))
                        events.append((s,s) if p==owner else (s-1,s+1))
                    ax=[events[0][0]+L]
                    ax +=[events[i+1][0]-events[i][1] for i in range(len(events)-1)]
                    ax +=[L-events[-1][1]]
                    assert min(ax)>0
                    assert sum(ax)+2*len(visits)==2*L
                    assert min(ax[0],ax[-1])>=F(L,2)
                    excess=F(0)
                    for a in (ax[0],ax[-1]):
                        e=b2/(2*a)
                        assert (a+e)**2>=a*a+b2
                        excess+=e;ends+=1
                    assert excess<=F(Ck*q*q,L)
                    assert sum(ax)+excess<=2*L-2*len(visits)+F(Ck*q*q,L)
                    rails+=1;marked+=len(visits)
# Uniform symbolic delta bound with exact rational parameter choices.
gaps=0
for k,K,M,W,E,U in product(range(1,4),(1,3,5),(1,2,5),(32,64,128),(4,8,16),(32,64,128,256)):
    if W<E or not W<=U<=2*W: continue
    Cq=2+4*k*K; Ck=5*k
    threshold=1+F(2*k*K*W,E)
    q=2
    while q<threshold:q*=2
    assert q<=F(Cq*W,E)
    L0=max(4,4*M*Cq*Ck)
    delta=F(1,4*M*Cq*L0)
    normalized=2*E+F(Ck*E,L0*L0)-F(U,2*M*L0*q)
    assert normalized<=2*E-delta*E
    gaps+=1
# Fixed rational d=1/20 or 1/25, dyadic t. Test height scheduler exactly.
def rootfloor(x,p,D):
    lo,hi=0,x+1
    target=x**p
    while lo+1<hi:
        m=(lo+hi)//2
        if m**D<=target:lo=m
        else:hi=m
    return lo
scheduled=terminal=levels=0
for ell,t,b0,D in product(range(8,20),(F(1,2),F(1,4),F(1,8)),(0,1,4),(20,25)):
    h=2**ell;cut=ell*ell
    g=[h-12*ell]
    while g[-1]>=cut:g.append(int(t*g[-1])-b0)
    assert g[-1]>0 and g[-1]<cut
    J=len(g)-1;levels+=J
    for i,gi in enumerate(g[:-1]):
        z=rootfloor(gi,D-1,D)
        j=next((j for j in range(i+1,len(g)) if g[j]<=z),None)
        l=z if j is None else g[j]
        assert l>0 and l<gi
        assert (F(2*l,t))**D>=gi**(D-1)
        assert (F(l)*t/2)**D<=gi**(D-1)
        if j is None:assert l<cut
        if l<cut:terminal+=1
        scheduled+=1
print("convex models",convex,"rails",rails,"end bounds",ends,"marked visits",marked,"gap cases",gaps,"scheduled heights",scheduled,"terminal delays",terminal,"routing levels",levels)

# The routing error is one joint tensor over cells; contract it linearly.
windows=0
for E,C1,offset,extra in product((1,2,3),(1,2,3),(0,1,2),(0,1)):
    B=2048*E;W=E+offset;U=W+extra;c=C1+5001
    low=-B-(C1+2)*W
    weights=(1,-1) if W*C1==1 else (1,-1,1,1)
    assert len(weights)<=2**(C1*W)
    G=[2**(c*U)*(i-2) for i in range(len(weights))]
    L=[F((-1)**i,2**(c*U)) for i in range(len(weights))]
    for j in (low,0,B-1):
        scale=F(2)**j
        hi=scale*sum(a*b for a,b in zip(weights,G))
        lo=scale*sum(a*b for a,b in zip(weights,L))
        assert hi.denominator==1 and hi.numerator%(2**B)==0
        assert abs(lo)<=F(1,2**B)
        assert hi+lo==scale*sum(a*(b+d) for a,b,d in zip(weights,G,L))
        windows+=1
    assert len(weights)*F(2)**(low-1)<=F(1,2**B)
print("joint error-window contractions",windows)

```
Observed: 100 convex scalar models; 4,600 marked rail layouts (9,200 end-segment rational upper bounds, 6,356 marked visits); 486 uniform gap parameter cases; 888 exact scheduled heights (216 terminal delays subset); 162 rational joint error-window contractions. Assertions passed. Models do not prove spectral system existence, nor establish joint convexity by sampling. No Lean kernel run.

## 7. Disposition and next proof obligation
Conditional spectral cancellation, joint error insertion, and terminal scheduling interface of AR descent reconstructed; 024 scalar descent and 121 final SIMD/spectral aggregation already covered. Return to the remaining actual induction-to-seed bridge around AR 5532–5558 and BSD p.11 cited [66, Theorem 5.8]/[67]. Compare 026, 113–114 and the audited structural hypotheses from 115–126; build an explicit premise ledger and resolve the next missing geometric/arithmetic implication rather than restate the finite dimension induction. In particular distinguish ordinary field extension from modular rational flat existence, and distinguish ordinary complex-plane systems from the quantitative modular comparison needed for the BSD seed. Full routing/discarded inequality and accelerator under all input conditions, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global gap found.
