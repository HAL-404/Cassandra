# Audit 185 — short probe, corrected bin exchange and sorted-update accuracy

Run: 2026-12-30 (Central). Continuation of audit 184, starting private main e90e3128f6b642138873bcee82d3be601b370284. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.400–402, §6.4.2, Def.6.53, Example 6.54, Lemma 6.55, cross-checks Def.3.35 and Thm.3.38 pp.54–55, (6.8) pp.382–383, (6.10) pp.387–388. SHA-256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

**Finding: a definite local algebra error on p.401, with a repair under the existing affine-direction hypotheses.** The two displayed join/meet identities for exchange on a velocity bin are false as written. Corrected identities and proof below; no decisive global gap follows. All arithmetic realization/return, legal length and probe-estimate assumptions remain conditional. No independent BSD proof.

Historical comparator (separate from newer claims): D. M. Topkis, *Supermodularity and Complementarity*, Princeton University Press, 1998, ISBN 9780691032443, https://press.princeton.edu/books/hardcover/9780691032443/supermodularity-and-complementarity . Publisher bibliographic record and description checked; no theorem imported from text not inspected. The needed supermodular translation lemma is proved below. New manuscript evidence: [34] CAT/degree common-grid and hinge estimates pinned and inspected in audit 184; [34] is post-cutoff candidate evidence. Here the critical new specific inputs are the BSD manuscript's own (6.10) sorting transfer and Thm.3.38 estimate, not historical theorems. In particular the dyadic index bound in Def.3.35 is expressly assumed in Thm.3.38's two-sided degree estimate; we do not infer it from the ordinary finite code.

## 1. Short probe layout and quantitative discrete mask

Fix N>=1, 0<eta<0.1 dyadic, K in [N^2,2N^2) such that wK is dyadic, R=epsilon wK<1 dyadic. For fixed R, require nR integer and divisible by fixed dyadic sector count m', and n divisible by 1/R. This is the inner size regime; no simultaneous growing-sector estimate. With i0 remainder modulo 1/R, write i=i0+floor(iR)/R. For storage alpha=0 and main alpha=j+2 (j=1,...,N), node
J0=floor(iR)+nR alpha/(2eta)
satisfies n alpha/(2eta)+i+(1-n)/2=J0/R+i0+(1-n)/2. Multiplying by the even integer prefactor of (6.2) gives one integral affine marker rule on both lists (eta is a reciprocal power of two in the stated convention, and nR integer). The distinct consecutive lists have nR nodes each, disjoint since alpha/(2eta)>1. Their total span is <= (1+(N+2)/(2eta)) nR <= (5N/eta)nR. The fixed dyadic sectors are consecutive on each chunk. All statements are about formal integer layout, not existence of the arithmetic return isomorphisms.

Write M=nR, T=nt, coefficient positions i=0,...,2M-1. For real d in [-1/K,2], start with h_i=clip(floor(i-dM),0,T) and batch down to multiples of b>=1, retaining T. This is nondecreasing, has positive entries >=min(b,T), and at most T/b+2 distinct values. Bias from the unbatched real clipped threshold <= b+1 orders. Difference h_k-h_i<=k-i+b, since the unrounded clip has integer-slope increments <=k-i and batching loses less than b in the first entry. Hence Def.3.35 ramp when b<=T/(1+RK), with the candidate moderation requirements on count and positive ratios (e.g. b=floor(T/cacc) positive in the stated regime, see p.382). This assumption on cacc and RK is not a consequence of finiteness alone.

For an actual probe with Thm.3.38's proportional length formula, its fraction is p_M=(1/(2M)) sum_i (1-h_i/T). Let q(xi)=clip(d+xi/K,0,2) for uniform xi in [0,1]. The intended limiting normalized selected region is 0<=y<=q(xi), with y uniform on [0,2]. Its mass p0=(1/2) integral_0^1 q(xi) dxi. Explicit error:
|p_M-p0| <= (b+1)/T + 1/(2M) + |T/M-1/K|/4.
Proof: the unbatched grid samples y=i/M of the nonincreasing [0,1]-valued function 1-clip((y-d)/(T/M),0,1). Its left Riemann sum for uniform y differs from the integral by at most 1/(2M), telescoping oscillations. Fubini gives integral (1/2) integral clip(d+xi T/M,0,2) dxi. Clip is 1-Lipschitz and integral xi=1/2. Add batching/rounding error. Thus the fixed-epsilon inner limit with M,T infinite and b/T negligible, T/M ->1/K gives the mask. Endpoint ties are null in continuous y; the retained value T is essential to forbid nonempty falsely selected coefficients beyond the top.

## 2. Degree estimate and saturation assumptions

Def.3.35 p.54 imposes moderate group count and ramps and the dyadic index bound comparing permuted/plain probe index gains. Thm.3.38 pp.54–55 gives subbundle/stability and length under one-sided hypotheses, and degree under two-sided hypotheses AND dyadic index bound. Equation (6.8) p.382 uses those estimates and ratio enlargement, with L'=2R and B'=W. Its algebraic cost term is (R log(2W)+t log(2/L))/s0 up to uniform constant (and participating copy factor). With W=5N/eta, L<=0.10, s0=s* exp(-L/2), t<=2epsilon w in the ordinary-slot inner regime, both logarithms <= log(2N/(eta L)). Since R<2N^2epsilon w and N>=1, the sum is <=4 exp(0.05) (N^2 epsilon w/s*) log(2N/(eta L)). Centering subtracts p0 deg(1) and can worsen the bound by at most |deg(1)|; the manuscript asserts whole-degree control of order t log(2/L)/s0. For singleton suffixes use R replaced by t and W=2 as p.382. This recovers the functional form of H in Thm.6.8(1) subject to actual degree/separation and dyadic index hypotheses, not their validation. Equal two-register averages versus total degree must be normalized consistently (audit 184). Fixed real epsilon first, dyadic tangent limit second, sector refinement last.

Equation (6.10) assumes a common aligned phase and fixed probe while varying a monotone staircase in any fixed order of consecutive sectors; on p.387–388 it uses common replica, Newton-basis invariance, specialization with (6.7) and bounded score differences to transfer the sorted-position mask pairing to the arithmetic probe. This is still conditional on the earlier candidate mechanisms. At each fixed epsilon its infinitesimals are taken before rescaling by delta (positive at this stage), so multiplication of staircase by delta and division of differences by delta is allowed. The line's trace is zero by audit 184's centered marginal law, hence beta(xV) is zero relative to zero, and the mask formula for fixed-order bounded layer staircases follows from (6.10) and L1 continuity under step approximation. No independence of velocity bins assumed a priori.

## 3. Corrected exchange identities (p.401)

Let the direct-sum chart domain be the convex sublattice of square-integrable labels nondecreasing in the layer variable on each sector. The pairing beta is concave, supermodular and 1-Lipschitz in L1, with 0<=beta(F+H)-beta(F)<=E H for admissible H>=0. These follow conditionally from audit 182. Full translation directions given by common functions of velocity (constant across sectors and layer) leave the domain invariant for every real multiple. Constants and V are affine directions by the fixed-order mask calculation and aligned line. To extend:
- If beta(tv) affine on the line through zero, then beta(F+tv) differs by a bounded constant (<=E|F|) from beta(tv), so concavity on the full real line forces identical slope. Thus translation increments depend only on v.
- Directions with this property form a closed vector subspace by translations, continuity; sorting tv,-tv and concavity as audit 182 gives stability under absolute value. This works on the convex chart cone because every common translation direction has full lines and its own absolute value remains a common translation.
- The resulting common direction lattice contains the bounded indicator of each velocity interval, by clipping affine ramps and L2 dominated convergence (one-sided ramps handle endpoint atoms). Thus all finite-bin common D have linear translation increments ell(D), not just xV.

Now let F',G' be F,G exchanged on I, unchanged outside I. Take common D positive on I with D>=2B+1 and negative outside I with D<=-2B-1, where |F|,|G|<=B. The manuscript p.401 asserts
F vee (G+D)=F'+D, F wedge (G+D)=G'.
These are false: outside I, the join is F, whereas F'+D=F+D, and the meet is G+D, not G'. Even F=G=0 and D=(1,-1) on two bins contradict both.

Repair: let D_+=max(D,0), D_-=min(D,0) (signed, nonpositive). Then **exactly**
F vee (G+D)=F'+D_+,  F wedge (G+D)=G'+D_-.
On I the join is G+D and meet F; outside I the join is F and meet G+D. Both signed pieces are common affine directions. Supermodularity implies beta(F)+beta(G)+ell(D)<=beta(F')+ell(D_+)+beta(G')+ell(D_-). Since ell(D)=ell(D_+)+ell(D_-), increments cancel; reversing the exchange proves equality. Therefore the desired conclusion survives this local repair without introducing a conjecture or a new arithmetic premise. The wrong equalities cannot themselves be used in verification.

Normalize beta(0)=0. Exchange with G=0 gives beta(F)=beta(F 1_I)+beta(F 1_{I^c}), since masking a bin by zero preserves layer monotonicity. Iterate to obtain finite-bin additive decomposition. This is restricted separability in velocity, not full linearity across layers/sectors. Necessity of affineness: beta(f_1,f_2)=min(f_1,f_2) is concave, supermodular, monotone, but beta((1,0))+beta((0,1))=0 while exchanged pair ((0,0),(1,1)) gives sum 1. Its translation along an individual bin is not affine. The manuscript's direction argument is essential.

## 4. Lemma 6.55 with sharp normalization

For a fixed trial velocity bin, suppose after temporary shifts the sector order is fixed over xi and successive labels are separated by >=a>0 for all layer depths (not merely at one representative depth). Take 2m' sectors of width 1/m' over [0,2]. At depth xi, the full-sector indicator W1 selects a sector iff its right endpoint q1<=q(xi). It is nondecreasing in xi. Increasing selected sectors by a preserves monotonic order in position by the gap assumption and preserves layer monotonicity. Thus the mask calculation for a fixed order and a staircase D extended identically over all velocity bins gives beta(D+a W1)-beta(D)=a E W1: the complete sector lies inside the selected mask for every depth where it is selected. If each bin has a possibly different staircase and order, for each such choice first repeat it globally over velocity; decompose by §3. Each bin's contribution is between zero and its mean increment, and equality of the global sum forces equality on every bin. Apply this to the particular bin and add the saturated increments over all bins. This justifies the varying-order assertion without assuming literal velocity projectors. For full sectors W1 has only finitely many layer jumps; if a breakpoint coincides with an endpoint use the null-set convention.

The centered pairing D_P with U=1_P-p0 gains a(1-p0) E W1 upon moving from F to F+a(W1-p0), because uncentered translation by -ap0 changes beta by -ap0^2, and the centered trace contributes -p0 a(E W1-p0). In other words the net is a(1-p0) E W1. Apply (6.12) (audit 184) to the proposed target G=F+a(W1-p0), with pre-update difference norm-square a^2 E(W1-p0)^2. Centered probe norm-square p0(1-p0) in limit. Hence squared error /a^2 <= E(W1-p0)^2-2(1-p0)E W1+p0(1-p0)=p0-E W1. At each depth the length lost by full-sector counting is <1/m'; after normalization over both registers it is <=1/(2m'). Thus the averaged RMS error is <=a/sqrt(2m'); the aggregate RMS over the two equal-length registers is <=a/sqrt(m'), agreeing with the stated safe bound. A boundary at y=0 or 2 has zero loss. Convex mixtures of alternatives preserve the bound by CAT interpolation convexity (for averaged targets in the chart), given the same duration and valid gap hypothesis for each alternative.

Example 6.54 p.402: m'=4, K=1, d=1/4 gives p0=3/8 and E W1=5/16, difference 1/16. For general K,d define positive part x_+; p0=(K/4)[(d+1/K)_+^2-d_+^2-(d-2+1/K)_+^2+(d-2)_+^2]. Also E W1=(1/(2m')) sum_{j=1}^{2m'} clip(1-K(j/m'-d),0,1). These exact expressions were used in tests. The conditional bound does not show existence of temporary shifts with required gaps or the target path approximation; next audit handles that.

## 5. Reproducibility controls

Python 3 exact integer/rational tests: 1,170 mask mass/accuracy identities, 2,241 batched ramp/rounding bounds, 6,561 finite bin exchange identities with beta equal to the sum of bin minima. First harness had accidental floating division when all terms were integer zero; corrected by forcing Fraction endpoints and zero. Subsequently the originally printed join/meet identity failed as expected, then the signed-piece corrected identities passed. No floating arithmetic in final harness and no Lean run. These are finite pure math checks, not a test of deployed cryptography or generalized-category legality.

```python
from fractions import Fraction as Q
from itertools import product
def cl(x,a,b):return max(a,min(b,x))
def pos(x):return max(Q(0),x)
def integ_pos(d,h):return (pos(d+h)**2-pos(d)**2)/(2*h)
def mass(d,K):
    h=Q(1,K)
    return (integ_pos(d,h)-integ_pos(d-2,h))/2
def full(d,K,m):
    return sum((cl(1-K*(Q(j,m)-d),Q(0),Q(1))
                for j in range(1,2*m+1)),Q(0))/(2*m)
n=0
for K,m in product((1,2,3,4,8,16),(1,2,4,8,16)):
 for j in range(-16,33):
    d=Q(j,16)
    if d<-Q(1,K):continue
    p=mass(d,K); e=full(d,K,m)
    assert 0<=p-e<=Q(1,2*m)
    assert e*(1-p)**2+(1-e)*p*p-2*(1-p)*e+p*(1-p)==p-e
    n+=1
assert mass(Q(1,4),1)==Q(3,8) and full(Q(1,4),1,4)==Q(5,16)
print(n)
n=0
for K,M,T,b in product((1,2,4,8),(8,16,32),(3,7,16),(1,2,3)):
 for j in range(-8,17):
    d=Q(j,8)
    if d<-Q(1,K):continue
    h=[]
    for i in range(2*M):
        z=cl((Q(i)-d*M).__floor__(),0,T)
        h.append(T if z==T else z//b*b)
    p=Q(sum(T-z for z in h),2*M*T)
    assert abs(p-mass(d,K))<=Q(b+1,T)+Q(1,2*M)+abs(Q(T,M)-Q(1,K))/4
    assert all(h[k]-h[i]<=k-i+b for i in range(2*M) for k in range(i,2*M))
    n+=1
print(n)
n=0
for f,g in product(product(range(-1,2),repeat=4),repeat=2):
    beta=lambda z:min(z[:2])+min(z[2:])
    fp=(*g[:2],*f[2:]);gp=(*f[:2],*g[2:])
    D=(4,4,-4,-4)
    gD=tuple(x+y for x,y in zip(g,D))
    fpD=tuple(x+max(y,0) for x,y in zip(fp,D))
    gpD=tuple(x+min(y,0) for x,y in zip(gp,D))
    assert tuple(map(max,zip(f,gD)))==fpD
    assert tuple(map(min,zip(f,gD)))==gpD
    assert beta(f)+beta(g)==beta(fp)+beta(gp)
    n+=1
print(n)
```

Expected stdout: 1170, 2241, 6561 on separate lines.

## 6. Next obligation

Continue §6.4.2 pp.402–405 clipping path: quantized v and u, f,g time derivatives, x-dependent sector shifts, crossing and tie orders, finite averaging over d,x and tie permutations, rounding correction and gaps, cumulative duration/error and degree bound. Examine possible discrepancy in active-case ordering for v outside clipping range (check exact conditions against coefficient differences). Do not assume existence of all sorted updates from Lemma 6.55. Found a repairable local formula error, no decisive global gap. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Historical baseline unchanged.
