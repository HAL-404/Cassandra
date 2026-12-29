# Checkpoint 163 — auxiliary digit detection, interpolation, and rank-profile stabilization

2026-12-29 (America/Chicago). Continuation of [162](162-weighted-pool-pp-transfer-and-rank-profile.md), specifically BSD §5.1.2.4 pp.306–310 after (5.1), not a new baseline survey. Main at intake: cd089bb1b298a75a353365bc22f35903999f89aa. Read charter, current log, and preceding audit before this increment. Uploaded BSD PDF SHA-256: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

**Status.** Finite integer interpolation, discrete profile inequalities, regular-width measure bound and conditional length arguments reconstructed. The manuscript's strictification, height, specialization, legal joint joins, scalar/twist and mass rules remain hypotheses, not independently constructed objects. No global verification or decisive global gap. All candidate claims here are post-baseline; historical material through 2026-12-18 is unchanged.

## 1. Precision, auxiliary detection (pp.306–307)

Rendering original p.306 corrects two ambiguities in extracted PDF text: the auxiliary scale is exp(ell_0^5), where the subscript 0 belongs to ell, and regularity requires t > 2 sqrt(delta), with oscillation on radius sqrt(delta). Not exp(ell^50) or a radius delta. Hence delta = j log(p)/n ~ exp(-ell_0^5); at f = exp(ell_0^4), every fixed positive power of delta times an f-moderate multiplier is f-negligible. A fixed negative power of delta is F-moderate under the earlier parameter hierarchy. Mesh rounding is relative o(1) because n delta tends to infinity. These comparisons use the manuscript's chosen hierarchy; no numerical asymptotic is inferred from the PDF extraction alone.

Fix the test radix p^j and height H <= delta^(-5). Auxiliary frequencies (delta^100, p delta^100) are tiled with log-length ~delta and thickness delta/log(p). Total length delta, to the designated mesh precision. On a single shell the active tag has form (p-X)^j, where valuation of X >= c delta^(-100). Set k=ceil(n delta^50). Eventually 0<k<j, since k/j = O(delta^49 log p + log p/(n delta)). In the quotient with p^(j-k)=0 and horizontal cutoff <= C n h, where h ~ delta^(-20), every binomial term with p-exponent >= j-k vanishes by the first relation; the remaining terms contain >=k+1 X's and have valuation >= c n delta^(-50) > C n h. Integral binomial coefficients do not lower valuation. Thus the tag is zero in the shorter rectangle. This proves the algebraic factorization criterion in the stated local quotient; gluing across shell pieces still uses the asserted free-module identity and compatibility of arrow diagrams. The cutoff constants must be uniform across the list; the scales make their ratio tend to infinity.

The shortening loses <= h k log(p)/n = O(h delta^50) for fixed p (including integer rounding under the given hierarchy). Conditional on separation/rebate, reduced projection to the first digit has length >= h d_1 - H after normalized averaging over places. Conditional on specialization, rank of reduced auxiliary evaluation <= h d_aux. Thus
d_aux >= d_1 - H/h - O(delta^50) >= d_1 - delta^10
eventually; H/h=O(delta^15). These are absolute lengths, so a subsequent division by delta gives profile error delta^9, not delta^10. No unweighted aggregation over places is justified: normalized place weights must sum to one. A finite monomial cutoff control below checks the algebra, not the drawn local diagrams or specialization.

## 2. Common degree comparison (pp.307–308)

Use a mesh a_* f-moderate exceeding the prospective width a and both total mask lengths by at least 1. Set w_*=4a_*. For auxiliary start u~delta^100 (fixed p factor allowed), old high frequencies f-moderate with f-moderate reciprocals, ratio N is delta^(-100) up to f-moderate factors. For reference [36]'s four mass-relative contributions, lower r~delta, w=delta/log(p), upper parameters R',t with f-moderate reciprocals; r/R', w/t, t/(Nw), N^(-.4)/r are respectively O_f(delta), O_f(delta), O_f(delta^99), O_f(delta^39). Here O_f permits an f-moderate multiplier. This checks substitution, not the prime estimate: [36] Appendix B's RH-dependent prime bound remains required as in audit 162. Summing over an f-moderate mask list preserves O_f(delta); separated crossings and the relevant prime range are prerequisites.

Scaling degrees by u, the whole modified slot of length m has degree (w_*-C+O_f(delta))m, from the unmodified (w_*+O_f(delta))m and projected colength (C+O_f(delta))m/u. Depth-sum (B+O_f(delta))/u and B<a_*-1 yield the asserted lower slope w_*-a_* provided the elementary slope and modification bounds hold. Independent extra zero test masks of total length mu cost v+O_f(delta) per unit on every subquotient (v=ceil(mu/delta)delta), by depth shift and disjoint first-power crossings at a given prime. Distinct source bands cannot receive the same dilated frequency inside disjoint bands. This is stronger than a whole-slot average; a degree-only estimate would not establish the later quotient bound. We retain the per-subquotient hypothesis.

## 3. Two-prime bounded interpolation (p.308) — finite lemma

Let p,q be distinct primes, j>=1. Let 0=e_0<...<e_L=E=floor(nD/log p) with successive increases <=j. Here D=w_*-b-delta+a_*>2a_* (b=s or s+v<=2a_*). Choose f_l=floor((nD-e_l log p)/log q) for l<L, and f_L=0. Then G_l=p^e_l q^f_l satisfies exp(nD)/max(p,q) <= G_l <= exp(nD), with the last also a pure p-power. For any integer R with |R|<=exp(2na_*), the following explicit construction works.

Start R_0=R; inductively p^e_l divides R_l. For l<L choose the least residue c_l solving
c_l q^f_l = R_l/p^e_l (mod p^(e_(l+1)-e_l)).
The inverse exists by coprimality; 0<=c_l<p^j. Set R_(l+1)=R_l-c_l G_l, so divisibility advances. Finally c_L=R_L/p^E is an integer, signed if necessary. This gives the exact identity R=sum c_l G_l with
|c_L| <= |R|/p^E + L p^j max G_l/p^E <= p + L p^(j+1).
Thus normalized log-plus cost <= delta+O((log(L+1)+log p)/n), with L=O(a_*/delta) for the chosen j-step mesh. Rounding errors are negligible only at the scales stated. The signed final coefficient is necessary in general; no nonnegative final coefficient assertion.

Apply this to R=z^(i+a_*/delta) (z=p^j, |i|delta<=a_*), then undo the common clearing factor z^(a_*/delta) at the slot. This provides an exact scalar sum algebraically. A second prime outside the crossing primes and p itself outside the crossings must be available; with finitely many f-moderate bands of ratio tending to infinity, fixed primes do not lie in the crossing range here. Its interpretation as maps to w_* relies on the slot ring laws, permitted signed twists/absolute cost O(a_*), and width precision. Coprimality alone cannot justify moving an inverse through an arbitrary lattice. This is a separate finite integer lemma, not a proof of those rules.

## 4. Area and smoothing (pp.308–309) — exact discrete lemma

Put N=a_*/delta integral, t_i=i delta. Let x_i=x(t_i), z_i=x'(t_i+v), y_i=normalized auxiliary join, all nondecreasing in [0,1], y_0=0, y_N=1. Uniform actual representatives or their legal residue analogues with the **same** bound are needed. First-digit detection gives y_i>=max(x_i,z_i)-epsilon with epsilon=delta^9. Assuming each new image quotient of length l has scaled degree >=(w_*-s-O_f(delta))l-u h_in, the lower slope for the terminal join, and legal degree telescoping, we have exactly
sum_(i=1)^N (w_*-i delta)(y_i-y_(i-1)) = w_*-a_* + delta sum_(i=0)^(N-1)y_i.
All slope errors sum against increments with total mass one, not against the number of summands. For height errors, per slot O((a_*/delta)^3) summands each with h_in f-moderate, u=O(delta^100); O(log p/delta) auxiliary slots and division by delta give O_f(delta^95), safely O_f(delta). Hence the desired area bound (5.4), delta sum_(i<N)y_i<=a_*-C+O_f(delta). Replacing the left sum by right sum changes precisely delta because y_N-y_0=1. This accounts for the endpoint term.

The right x sum is r(a_*)=a_*-C. The right z sum is r'(a_*+v)-r'(v)=a_*-C+(v-mu)-r'(v), with 0<=r'(v)<=v-mu<=delta if critical evaluation applies to just the new tests. The latter bound also follows for the enlarged list by inclusion in those tests' kernel. For either profile u_i in {x_i,z_i}, if E bounds the excess of the left y sum over its right sum, write g_i=y_i-u_i+epsilon>=0. Then
delta sum |y_i-u_i| <= delta sum g_i + epsilon a_* <= E+delta+2 epsilon a_*.
A valid nonnegative E is O_f(delta) here, hence both L1 errors D_x,D_z=O_f(delta). This bound controls every prefix, so
|r'(t+v)-r(t)| <= r'(v)+D_x+D_z <= delta+O_f(delta).
Absolute difference of profile prefix sums can be bounded by the global triangle inequality; no cancellation required.

For t regular, mesh intervals on either side have length ~sqrt(delta)/2 (a_* chosen beyond t); monotonicity bounds y(t) and z(t) between left and right averages. The original profile lies within its oscillation omega(t) of x(t) on those intervals. By L1 bound, the error of each average is <= D/(actual mesh interval length), for D=D_x or D_x+D_z as appropriate. Thus
|y(t)-x(t)|, |z(t)-x(t)| <= omega(t)+O_f(sqrt(delta))
which is f-negligible by regularity, providing the first two assertions of (5.2). The smoothing uses monotonicity, not pointwise convergence from a global mean alone.

**Additional finite bound for sampling.** For any nondecreasing profile with values in [0,1], mesh radius K steps, define omega_i=x_min(N,i+K)-x_max(1,i-K). Each nonnegative jump occurs in at most 2K windows, so delta sum omega_i <= 2K delta. Consequently the total mesh width of samples with omega_i>=eta is <=2K delta/eta. With K=ceil(delta^(-1/2)), eta=delta^(1/4), the bad width is O(delta^(1/4)), including excluded endpoint strips of width O(sqrt(delta)). This gives a quantitative sufficient regularity criterion; on intervals having f-moderate reciprocal length, the *relative* excluded width is also f-negligible. Does not establish sampling distribution or height clipping.

## 5. Generated-space inclusion and scalar stabilization (pp.309–310), conditional

Start with S=G_t(a)+G'_(t+v)(a). Number of shifts O(a/delta) and f-moderate input heights bound the height by delta^(-5) eventually. On imposing vanishing of the units digit and pulling back along the remaining block, separation and nonpositive degrees of the other terms ensure no height increase; this must apply to the actual subobjects at every step. After i strips the auxiliary evaluation is in the join at t: shifted generator z^j now appears with exponent j-i within the included range ±a_*/delta. First-digit detection there gives next-digit rank <=delta y(t)+delta^10. At remaining width t, the old mask tests and block compatibility give inclusion in T(t) in F-strictification. Length additivity along the digit kernels yields exactly the claimed bound
len(S)<=r(t)+(a-t)(y(t)+delta^9).
Because a is f-moderate and y(t)=x(t) through f, (5.1) implies len(S)=len(G_t(a)) through f; zero quotient length in the stated strictification gives G'_(t+v)(a) subset G_t(a). This is not equality of the actual subbundles absent strictification. Subtract (5.1) for the two generated spaces to get v x(t) through f, since the primed start is t+v. This bounds the test image above because G' lies in the test kernel. At a=t+v, G'=T'(t+v), the full kernel on T, and its inclusion in G gives equality. Prefix nesting then stabilizes the image of every subsequent width under consideration. Replace v by mu at error <=delta. Each slot can be treated separately, allowing different rounding v; positive lengths with f-moderate reciprocals justify the fractional statement. Compatibility under restriction comes from computing both at one common width; for a radial split the sum of projected lengths equals the original length, so the image is the direct sum in strictification by the exact length/kernel argument. Does not enforce equality of raw cut degrees.

Scalar step p.310: write coefficients of an integral scalar in a fixed integral basis of O_K, expand each signed integer in base z=p^j, combine entries into digit scalars. Each coordinate digit can have absolute value <z, with sign allowed. If B_K is the embeddings matrix and D_K=[K:Q], the normalized archimedean log-plus of each digit is <=delta+(log D_K+log^+||B_K||_infty+1)/n. Bounding number of digits from coordinates adds log^+||B_K^-1||/n (and harmless dimension/constants), so highest shift cost <= original cost+O(delta)+fine error. Spectator matrices add log spectator size/n to row norm. Lemma 3.11 is the input that makes these corrections fine-negligible; not merely a statement that digits cost literally <=delta at finite n. If the width/scalar rules allow these corrected digit maps, each takes T(t) into T(t+delta) through F, then shifts assemble into the larger generated space. Difference of nested generated lengths at common width a is exactly (a-t-delta)(x(t+delta)-x(t)), because r(t+delta)-r(t)=delta x(t+delta). Regularity and f-moderate width kill this difference through f. Evaluation yields scalar invariance of the stabilized image conditionally. If the width is not f-moderate, this inference would need additional quantitative control.

## 6. Dependency ledger and provenance

- Candidate BSD uploaded manuscript, §5.1.2.4 pp.306–310, (5.1)–(5.4), Definition 5.7. Original PDF p.306 rendered to settle notation; text extraction alone ambiguous.
- Candidate [34], pinned 25d68c071b4859f800ddbe07a3d51f37830104d2, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), lines 13645–13684 (separation rebate), 37224–37290 (power/width rules), 42790–43080 (real restriction area and delay mechanism, label initial:restriction). The latter works with fixed parameters and limit, using ordinary PNT; it is a thematic comparator, not independent verification of the residue quantitative bound with this moving delta. Number alignment to BSD citation Proposition 20.11 not independently confirmed in rendered [34].
- [36] pinned source identified and checked in audit 162 (10226–10255, B:dedekind/ares:3.7); RH-dependent prime input retained, not proved here. Do not transfer ordinary PNT validity from [34] to this relative short-scale formula.
- Classical comparators, distinct from new claims: [Stacks Tag 00IV](https://stacks.math.columbia.edu/tag/00IV) for exact length calculus and [Tag 00DT](https://stacks.math.columbia.edu/tag/00DT) for CRT/coprime ideals. Only use classical content as comparator, not as evidence of a legal category. No additions to the pre-Dec-19 baseline.

## 7. Reproducible exact finite controls

Python 3 standard library only; no real curves, targets or security computations. These check finite algebra/inequalities, not formal verification or construction of the manuscript's analytic-geometric categories. Output:

```
station=3003; CRT=672; area=31752; smoothing=190512; oscillation=1134; total=227073
```

All exact integer or Fraction computations, zero numerical rounding error. Counts are loop checks, not independent statistical samples. No Lean run.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

# Exact auxiliary quotient monomial cutoff (abstract valuation, not a model).
station = 0
for j in range(2, 15):
    for k in range(1, j):
        for h in (4, 10, 20):
            V = h // k + 1
            for i in range(j+1):
                assert j-i >= j-k or i*V > h
                station += 1

# Two-prime integer interpolation, target cost E log(p).
crt = 0
for p,q in ((2,3),(3,5),(5,2)):
    for j,E in product(range(1,5),range(1,9)):
        es = list(range(0,E,j))+[E]
        gs, qs = [], []
        for e in es:
            Q = 1
            while p**e*Q*q <= p**E:
                Q *= q
            qs.append(Q)
            gs.append(p**e*Q)
            assert p**E < q*gs[-1] and gs[-1] <= p**E
        for R in (-p**E,-p**E+1,-1,0,1,p**E-1,p**E):
            rem = R
            cs = []
            for i in range(len(es)-1):
                e, step = es[i],es[i+1]-es[i]
                m = p**step
                assert rem % p**e == 0
                c = (rem//p**e)*pow(qs[i],-1,m)%m
                assert 0 <= c < p**j
                cs.append(c)
                rem -= c*gs[i]
            assert rem % p**E == 0
            cs.append(rem//p**E)
            assert abs(cs[-1]) <= 1+(len(es)-1)*p**j
            assert sum(c*g for c,g in zip(cs,gs)) == R
            crt += 1

# Discrete area and local smoothing. Profiles use exact rational arithmetic.
N = 5
d = F(1,5)
W = F(4)
profiles = list(combinations_with_replacement([F(i,4) for i in range(5)],N))
area = smoothing = oscillation = 0
for x,z in product(profiles,repeat=2):
    for eps in (F(0),F(1,4)):
        y = (F(0),)+tuple(max(F(0),max(a,b)-eps) for a,b in zip(x[:-1],z[:-1]))+(F(1),)
        assert all(a<=b for a,b in zip(y,y[1:]))
        S = sum((W-i*d)*(y[i]-y[i-1]) for i in range(1,N+1))
        assert S == W-N*d+d*sum(y[:-1])
        L = d*sum(y[:-1])
        Ds = []
        for v in (x,z):
            # E is the positive surplus of the left y sum over right v sum.
            E = max(F(0),L-d*sum(v))
            D = d*sum(abs(a-b) for a,b in zip(y[1:],v))
            assert D <= E+d+2*eps*N*d
            Ds.append(D)
            for i in range(1,N):
                # Use the samples i-1,i,i+1 (where defined), including t.
                if i < 2: continue
                omega = v[i]-v[i-2]
                left = d*sum(abs(y[k]-v[k-1]) for k in (i-1,i))
                right = d*sum(abs(y[k]-v[k-1]) for k in (i,i+1))
                assert abs(y[i]-v[i-1]) <= omega+max(left,right)/(2*d)
                smoothing += 1
        assert d*sum(abs(a-b) for a,b in zip(x,z)) <= sum(Ds)
        for h in range(N+1):
            assert abs(d*sum(x[:h])-d*sum(z[:h])) <= sum(Ds)
        area += 1
for v in profiles:
    for K in (1,2,3):
        widths = [v[min(N-1,i+K)]-v[max(0,i-K)] for i in range(N)]
        assert d*sum(widths) <= 2*K*d*(v[-1]-v[0])
        for threshold in (F(1,4),F(1,2),F(1)):
            assert d*sum(w>=threshold for w in widths) <= 2*K*d/threshold
            oscillation += 1
print(f"station={station}; CRT={crt}; area={area}; smoothing={smoothing}; oscillation={oscillation}; total={station+crt+area+smoothing+oscillation}")
```

## 8. Remaining tasks

Next read §5.1.2.5 pp.310–314: verify rounding with common threshold, expectation of mask heights, clipping hypothesis/minimum and exact separation, monotone clipped increments, regular sample width and expected degree budget. Use the proved oscillation bound where suitable. Major open prerequisites persist: actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD. No cryptographic testing, spending, publication or unrelated repositories.
