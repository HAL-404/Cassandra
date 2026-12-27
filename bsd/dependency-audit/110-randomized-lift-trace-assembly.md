# 110 — Randomized algebraic-integer lift, second moments and trace assembly

2026-12-27 Central. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log 3303a7dac0fb10e922f7195a12836fd8ebbebc6c (Dec 26; Dec 27 log did not exist) and audit 109 (b87b003431d68d293982e887f71be49c7d7ffefc) at HEAD 0214341f2cdfad87240b9a434fa9be9ead056592. Prior searches for random integral lift, mean-zero contraction and trace error found no completed audit of this A6 chain. Uploaded BSD PDF SHA256 checked again 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; PDF pp.11–12 citation route [66,67].

Candidate [AH] *Adelic comparison for tensors and Hodge filtrations*, Dec 11 2026, openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob c9f3e651efefe398c041b98ee0825b394d040f81, https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex . Lines 324–335 conventions (K totally imaginary, normalized absolute values, Frobenius/max norms), 561–598 blocked test and rounding, 683–749 comparison and batching, 1174–1301 A5 (audit 109), 1302–1501 A6 (this audit), 846–858 Aheight. Natural logs except explicit powers of two. This is a pre-Dec-19 dated candidate manuscript, not established baseline. Aplane/Asquare and blocked comparison remain premises. All statements below are independently derived classical algebra/probability or conditional reconstructions, not a proof of BSD.

Historical references verified: MIT 18.785 Number Theory I, Fall 2021 Lecture 15, Prop.15.11 and Thm.15.12 (log-unit lattice in trace-zero hyperplane), https://math.mit.edu/classes/18.785/2021fa/LectureNotes15.pdf ; Fall 2015 Lecture 13 §13.3 Prop.13.14 (Minkowski integral basis lattice), https://math.mit.edu/classes/18.785/2015fa/LectureNotes13.pdf ; Fall 2021 Lecture 3 (unique factorization of ideals in Dedekind domains), https://math.mit.edu/classes/18.785/2021fa/LectureNotes3.pdf . Classical Chinese remainder theorem for pairwise comaximal ideals, trace via embeddings, integrality via finite valuations, and the elementary second moment inequality are applied directly below. These historical dependencies do not imply spectral existence.

## 1. Anisotropic integral rounding lemma and sharp necessary threshold

AH 1342–1376. Let K be totally imaginary, L/K of degree D, hence L totally imaginary. Choose one complex embedding per K archimedean place, and select one extension over each as distinguished. All selected L embeddings (and the extensions of those fixed K embeddings) represent distinct L archimedean places; conjugate embeddings are determined automatically. Given B>0, delta>0 with (D-1)delta>B, prescribe log tolerances -B l at the distinguished places and delta l elsewhere, for integer length l. Let sigma be their mean per length, sigma=((D-1)delta-B)/D>0. The common mean is correct with AH's local-degree weights because all places are complex. Extensions of arbitrarily large degree exist: choose a rational prime unramified in K, a prime ideal over it, and use x^D-p, Eisenstein in that DVR. L remains totally imaginary. This is a mathematical existence argument, not a requirement to compute high-degree fields.

Take a lattice basis of logs of units of L. Subtract sigma l from the tolerance vector to get a vector of mean zero; nearest-integer rounding of lattice coordinates yields a unit u_l with
 |log|u_l|_w - (t_w-sigma)l|<=C_u,
 where t_w=-B or delta, C_u=(1/2)max_w sum_j |log|u_j|_w|, fixed once L chosen. Let b_i be an integral Z-basis of O_L, embedded in the real vector space of chosen complex embeddings, and set M_w=sum_i |b_i|_w. The basis u_l b_i has row 1-norm <=M_w exp(C_u+(t_w-sigma)l). For l>=max(1,(C_u+ln max_w M_w)/sigma), this is at most exp(t_w l).

Given a target tuple z_w (arbitrary desired values at distinguished w, zero elsewhere), express it as a real linear combination sum_i r_i (u_l b_i) in the Minkowski space. Randomly choose N_i=floor(r_i) or ceil(r_i), probabilities 1-frac(r_i), frac(r_i) respectively, rounding independently; integer r_i deterministic. Then z=sum_i N_i u_l b_i belongs to O_L, has expectation z_w at every w, and always has coordinate error <= exp(t_w l), since |N_i-r_i|<=1. In particular at non-distinguished embeddings it is exactly centered with absolute bound exp(delta l). For bounded tuples and fixed l, real coordinates r_i range in a bounded set, so the possible outputs form a finite set. Distinct map entries and scalar entries may be lifted with independent draws, even when their original values agree; dependence of different embeddings of the SAME draw is harmless. The threshold does not depend on target magnitude. A deterministic nearest rounding alone would not generally be centered.

Necessary condition (new): for arbitrary rational target 1/2 at every distinguished w and zero elsewhere, any sequence of algebraic integers satisfying the two magnitude/error bounds must have (D-1)delta>=B as l->infinity. Indeed 2z-1 is a nonzero algebraic integer (1/2 not integral). Its complex norms at distinguished w are <=2 exp(-Bl), elsewhere <=3 exp(delta l), l>=0. The product over all embeddings equals the absolute rational integer norm, at least one; if K has r complex places, this product is <=2^(2r)3^(2r(D-1)) exp(2r[(D-1)delta-B]l), tending to zero under the strict reverse inequality. Thus the strict sufficient threshold is sharp up to the equality case (not claimed). This is an obstruction to using too small a field degree, not to the candidate theorem. It also explains why imposing arbitrary simultaneous exponential smallness at all embeddings cannot work.

## 2. Chunk coarsening and distinguished-embedding error

AH 1313–1341, 1377–1401. Conditional on A5, fix accuracy c integer>=1, 0<epsilon<1, h=(c+4)J, tau=epsilon/100. Choose J large so J²>=100h and J²>=100 times the natural log of total coordinate count of D^J. Inputs R fixed for this J. Given seed bound b_0, use D^J preceq R at 2h and tau to obtain target (D^J)^n=P+E_high+E_low. E_high entries in 2^(2hn)O_K, E_low <=2^(-2hn) at all arch embeddings, and <=exp(tau n) terms in P. R itself may not be integral, but multiplying to an integral representative puts the clearing factor into the scalar, keeping integral block maps. Original finite map list, scalar sizes and block bound are now fixed uniformly in n/seeds.

Let d exceed the old block bound. Order whole old blocks and accumulate until reaching d positions; each full chunk is in [d,2d-1], and a final remainder of length <d can be merged into the preceding chunk. For n>=d this gives chunks of length in [d,3d-1], number <=n/d, all unions of old blocks hence coarsen every seed. Reordering tensor powers uses only local coordinate permutations. Original point-map dimensions, entries and operator norms grow at most exp(C l) on chunks of length l, with C independent of d: tensor product multiplies norms and dimensions, finite list bounds on original blocks; if desired use dimension times entry max to control operator norm.

At distinguished embeddings lift each point-map entry as in §1. On a chunk write product of maps A_l=tilde A_l+Delta_l. Using coordinate bounds and telescoping across the fixed s points, enlarge one constant C0 independent of d, B and l so that ||A_l||op,||tilde A_l||op<=exp(C0 l) and ||Delta_l||op<=exp((C0-B)l); sizes counted via Frobenius/operator bounds, lift error <=exp(-Bl)<=1 for B>0. Each scalar a (one per original term) has |a|<=exp(Cn); its lift tilde a satisfies |a-tilde a|<=exp(-Bn) and |tilde a|<=exp((C+1)n). Also ||R^n||F<=exp(C_R n), where constants may depend on J and original lists, but not on d or B.

Expand product over chunks, discard difference subsets with total length >theta n for 0<theta<1. Retained subsets expand each Delta_l back to A_l-tilde A_l, giving <=3^(n/d) terms, all integral point maps, integral scalar tilde a and signs, each with unlifted chunks total length <=theta n. For omitted terms the extra factor <=exp(-B theta n). Including the original term count, input norm, scalar and all expanded subset counts gives arch error <=exp((C1-B theta)n) + exp((C1-B)n) for a fixed C1 independent of d and B (e.g. absorb C,C0,C_R, ln 3, tau and 2 into it). The second term is scalar replacement on the unmodified product. Choose B theta>C1+2h ln2+1. Then for sufficiently large n the error is <=2^(-2hn), uniformly at all distinguished embeddings. Choose d large enough that ln3/d<=tau after L is fixed. This avoids incorrectly assuming single-block errors decay in n; the retained low-order correction expansion is essential.

## 3. Exact centered contraction identity and simultaneous probabilistic bound

AH 1402–1427. For arbitrary fixed complex array x(i_1,...,i_k), and independent centered complex random variables Z_(j,i) indexed by each contracted component j and input coordinate i, take a fixed output row. Then
 E|sum_i x(i) prod_j Z_(j,i_j)|² = sum_i |x(i)|² prod_j E|Z_(j,i_j)|².
Proof: expand squared absolute value. For distinct multi-indices i!=i', some component differs and uses two distinct independent centered entries, making that factor of the mixed expectation zero. Diagonal terms factor by independence. Extra independent scalar multiplies by its second moment. If k=0 the statement is the single uncontracted coefficient. This identity needs independence across entries within a chosen row and across maps/chunks, not independence across output rows or embeddings. Counterexample: reusing the same centered random sign for both coordinates of (1,1) gives second moment 4 rather than 2. It is not legitimate to replace entrywise independent lifts by a shared random multiplier.

In each expanded term of P', first contract unlifted chunks on F_small,v (norm <=exp(-10J²n) from 109) with operator bound <=exp(C' theta n), C' determined before theta,delta. Lifted maps have at non-distinguished embeddings entry bound exp(delta l), scalar exp(delta n). By the identity, root mean square at each output entry <=exp((-10J²+C'theta+(s+1)delta)n). Signs do not matter. Choose theta,delta>0 so C'theta+(s+1)delta<J² before choosing B. Then each RMS <=exp(-9J²n). Minkowski L² triangle inequality for <=exp(2tau n) expanded terms gives total RMS <=exp((-9J²+2tau)n), even though terms share lifted entries. Markov for squared modulus bounds failure of threshold exp(-3J²n) by exp((-12J²+4tau)n) per output and embedding. There are <=exp(J²n/100) output entries, and a fixed finite number M of non-distinguished embeddings, so total failure probability <=M exp((-11.99J²+4tau)n)<1 eventually. Thus one realization works simultaneously at every such embedding and coordinate. At finite places integrality bounds every map coefficient by one and ultrametric addition bounds even exponentially many terms by their largest norm, so no stochastic requirement at finite primes. This resolves the source's norm-vs-dimension step conditionally.

## 4. Trace, fixed lists and explicit coefficient patching

AH 1428–1501. With chosen lifts set U=Tr_(L/K)(P') entrywise. At every finite place outside Sigma, R is integral and all applied maps/scalars integral in L, so U integral there, using the sum of conjugates or integrally closed valuation rings. At finite v in Sigma use V_v obtained by replacing R^n by C_v (the nonnegative-weight portion) in the whole trace. Every extension of the normalized |.|_v to an algebraic closure restricts to |.|_v on K. Hence integral maps have norm <=1 at all such embeddings, and |U-V_v|_v <=exp(-10J²n) entrywise by the ultrametric, with no factor D. No averaging by D (which could introduce finite-place denominators). At each fixed complex embedding of K exactly one among the D extensions is distinguished; trace is their sum, not a doubled sum over conjugates. Let A_v be the sum on C_v at the other extensions. Using §§2–3,
 |U-P-A_v|_v <=2^(-2hn)+(D-1)exp(-3J²n)<=2^(-hn)
 eventually. Conjugate embedding follows by conjugation.

Per term, chunk type count <=(3d+1)^(a n/d), a=m0 k_J fixed, and after expanding point maps in a fixed K-basis of L there are <=D^(s n/d) further terms. Choose d large so a ln(3d+1)/d<=tau and s ln D/d<=tau. These constraints are feasible even for huge fixed field degree, with no uniformity in d as n varies required. Each lifted map is chosen from a finite list at fixed d; thus coordinate K-maps belong to a finite list too. The product of selected basis elements can be moved into the scalar. Their arch magnitudes, the coordinate denominators, and the lifted scalar sizes are at most exponential in n, with fixed constants. For V_v trace acts solely on the scalar, producing K coefficients with denominators dividing B0^O(n) for a fixed positive rational integer B0 and arch magnitudes exp(O(n)); for A_v coefficients at one complex embedding have the same exponential magnitude, no need to be in K at this stage. Each chunk-closure product has nonnegative total weight, so apply 109's conditional Asim at tau, with blocks coarsening whole chunks. Total terms, including the original e^(tau n), correction factor, type choices, basis choices and Asim, are <= fixed const * exp(5tau n) for each fixed v. This count treats fixed number of embeddings/places as constant. Original seeds preserved through all regrouping.

CRT patching lemma (explicit). Let S_f be finite primes of K (prime ideals p), given K-scalar targets c_p with denominators dividing fixed B0^(An) and arch bounds exp(O(n)), and desired p-adic precision |z-c_p|_p<=2^(-2hn) for p in S_f, integrality elsewhere. Put denominator Q_n=B0^ceil(An) (enlarge A to an integer if needed), q_p=ord_p Q_n. Let k_p=ceil(2hn log 2 /(-log|uniformizer_p|_p)); since p and h fixed, k_p=O(n). Find y in O_K satisfying
 y == Q_n c_p mod p^(k_p+q_p) for p in S_f,
 y == 0 mod p^q_p for p dividing Q_n outside S_f.
Targets Q_n c_p integral, distinct prime powers comaximal, so CRT applies. The moduli involve a fixed finite set of prime ideals, powers O(n). Choose positive rational integer M_n with ord_p M_n at least each prescribed ideal exponent, e.g. product of underlying rational primes to powers equal to the maximum of those exponents. Thus M_n O_K lies in the modulus intersection and ln M_n=O(n). In any integral Z-basis, replace y's integer coefficients by residues in [0,M_n), giving same congruences and arch size O(M_n). Set z=y/Q_n; then ord_p(z-c_p)>=k_p inside S_f and ord_p z>=0 outside, denominator Q_n, arch size exp(O(n)). This is a scalar patching lemma; it does not require similar-sized coefficients at distinct places.

For each simulation term of each V_v use c_p equal to its scalar at that v, zero at other finite primes; patch independently as above and sum terms to get V. Since Y integral and maps integral, ultrametric addition implies |V-V_v|_v<=2^(-2hn) no term-count factor; V integral outside Sigma. Then U-V integral everywhere finite, with |U-V|_v<=2^(-hn) at every v|2 since exp(-10J²n)<=2^(-2hn). In AH's normalization |2|_v=1/2, so at every such prime ord_p(U-V)>=hn ord_p(2); hence U-V in 2^(hn)O_K entrywise. This is a genuine global high error, not an independent local approximation.

At all chosen arch embeddings, P=(U-V)+(V-A_v)+error <=2^(-hn). To get a single blocked expression P_Y, take V terms with their K scalars, and each arch simulation term with scalar tuple zero outside its chosen place. Dyadic scalar rounding: for any such tuple use the full Minkowski lattice 2^(-kn)O_K with fixed integral basis and nearest real-coordinate rounding. Sup error <=C_b 2^(-kn), uniform in target. Since total term count and all selected integral map/output entries grow at most exp(C2 n) with some C2 fixed after d and simulation, choose integer k with k ln2>C2+h ln2+1. Then all final low error from rounding <=2^(-hn) eventually. Rounded coefficients are in O_K[1/2] with denominator dividing 2^(kn) and arch sizes exp(O(n)). Importantly freeze U-V before rounding; no finite-place accuracy is claimed for rounding, nor is it needed. Final sum of high errors E_high+(U-V) in 2^(hn)O_K, low error E_low plus trace and rounding <=3*2^(-hn)<=2^(-(c+1)Jn) for J,n>=1. Term count after place constants <=exp(epsilon n) since 5tau<epsilon; finite bounded maps and seeds already verified. Therefore the blocked test for D^J,Y^J holds with accuracy (c+1)J, arbitrary seed bound, assuming the stipulated A5 premises.

To transport to D,Y: for a prescribed partition of N original copies into seeds of size <=b_0, group J seeds of each common size r at a time. Align their r positions as r macro-positions of J copies apiece, treating all r macro-positions as a single macro-seed. Any macro-block coarsening respects every original seed. Unbatched remainder has at most (J-1)b_0(b_0+1)/2 original positions, in whole seeds; denote N=Jn+r0. Tensor macro-test equality with D^r0, integral, so high error retains divisibility 2^((c+1)Jn) in particular 2^(cN) eventually, low norm multiplied by a bounded constant. Produce each bounded remainder D^r0 from finite sum of restrictions of nonzero Y^r0, clearing fixed denominators then rounding scalars only at the end for low error. (When r0=0 no remainder.) The extra bit margin Jn-c r0 absorbs fixed constants; if necessary request macro accuracy (c+2)J instead and repeat with that chosen c. Term rate controlled by choosing macro epsilon smaller than final epsilon; finite remainders and permutation maps preserve uniform lists. Thus D preceq Y contradicts H(Y)<H(D) if H is a modular functional satisfying A5. The complete inference is **conditional on the already identified Aplane/Asquare/Acomparison inputs** and preceding norm/closure premises. It is not independent verification of those inputs.

## 5. Exact finite evidence

Python 3 standard library. Test the integral-lift expectation and anisotropic errors in L=Q(i,sqrt2) over K=Q(i), with real targets at the chosen positive-root embedding and zero at the negative-root one. Real subring Z[sqrt2] suffices and all rounding probabilities/comparisons are exact in Q(sqrt2), not approximated floats. The test uses explicit powers of the unit sqrt2-1, not a computed arbitrary-field unit group. Also test independent second moments and finite-place CRT scalar patching over Q (toy arithmetic); the general number-field arguments are proofs above, not extrapolations from tests. No real cryptographic targets.

```python
from fractions import Fraction as Q
from itertools import product
from math import prod

# Exact arithmetic in Q(sqrt(2)), embedded positively for comparisons.
def pair(a,b=0):return (Q(a),Q(b))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def sub(x,y):return add(x,neg(y))
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def sgn(x):
    a,b=x
    if not a:return (b>0)-(b<0)
    if not b:return (a>0)-(a<0)
    if a*b>0:return (a>0)-(a<0)
    return ((a>0)-(a<0)) if a*a>2*b*b else ((b>0)-(b<0))
def le(x,y):return sgn(sub(y,x))>=0
def absolute(x):return x if sgn(x)>=0 else neg(x)
def floor(x):
    M=int(abs(x[0])+2*abs(x[1]))+2
    lo,hi=-M,M
    while hi-lo>1:
        m=(lo+hi)//2
        if le(pair(m),x):lo=m
        else:hi=m
    return lo
def rounded(x):
    n=floor(x);r=sub(x,pair(n))
    return [(n,sub(pair(1),r)),(n+1,r)]

# L=Q(i,sqrt2), K=Q(i); real subring suffices for real targets.
# u=(sqrt2-1)^t, anisotropic box with distinguished positive root.
lift=0
u=inv=pair(1)
for t in range(9):
    for n,d in product(range(-5,6),range(1,6)):
        target=pair(Q(n,d))
        a=mul(mul(target,inv),pair(Q(1,2)))
        b=mul(a,pair(0,Q(1,2))) # a/sqrt2
        ep=em=pair(0);ps=pair(0)
        for (i,p),(j,q) in product(rounded(a),rounded(b)):
            weight=mul(p,q)
            if sgn(weight)==0:continue
            z=mul(u,pair(i,j));zp=conj(z)
            assert le(absolute(sub(z,target)),mul(u,pair(1,1)))
            assert le(absolute(zp),mul(absolute(conj(u)),pair(1,1)))
            ep=add(ep,mul(weight,z));em=add(em,mul(weight,zp));ps=add(ps,weight)
        assert ep==target and em==pair(0) and ps==pair(1)
        lift+=1
    u=mul(u,pair(-1,1));inv=mul(inv,pair(1,1))

# Independent centered contractions: exact second moments.
mom=0
for a in product(range(-1,2),repeat=4):
    for b in (1,2,3):
        # row entries independently uniform +/- b, scalar uniform +/-2
        vals=[sum(a[2*i+j]*x[i]*y[j]*s for i,j in product(range(2),repeat=2))**2
              for x in product((-b,b),repeat=2)
              for y in product((-1,1),repeat=2)
              for s in (-2,2)]
        assert Q(sum(vals),len(vals))==4*b*b*sum(z*z for z in a)
        mom+=1
assert Q(sum((x+x)**2 for x in (-1,1)),2)==4 # correlated counterexample

# General finite-place coefficient patching over Q, with outside-S integrality.
def vp(a,p):
    if not a:return 10**6
    a=Q(a);n,d=abs(a.numerator),a.denominator;e=0
    while n%p==0:n//=p;e+=1
    while d%p==0:d//=p;e-=1
    return e
def crt(res,mods):
    M=prod(mods)
    return sum(r*(M//m)*pow(M//m,-1,m) for r,m in zip(res,mods))%M
patch=0
for D in (2,3,5,6,10,15,30,60):
    for a,b,k in product(range(-8,9),range(-8,9),range(1,5)):
        c2,c3=Q(a,D),Q(b,D)
        mods=[2**(k+vp(D,2)),3**(k+vp(D,3))]
        res=[a,b]
        if vp(D,5)>0:mods.append(5**vp(D,5));res.append(0)
        N=crt(res,mods);z=Q(N,D)
        assert vp(z-c2,2)>=k and vp(z-c3,3)>=k
        assert vp(z,5)>=0 and 0<=N<prod(mods)
        patch+=1
print(lift,mom,patch)
```

Output: 495 243 9248. All 9,986 exact cases passed plus one exact correlated-entry counterexample; zero rounding. No Lean kernel run.

## Status and next obligation

A6 reconstructed with explicit anisotropic-lift threshold (necessary up to equality), second moments, union-bound rate, fixed-list/seed transport, and trace/CRT/dyadic error separation. Together with 108–109 this gives a conditional Aheight chain, not proof of its foundational spectral premises. Next audit Aplane's midpoint insertion and minimal modular extension (AH 751–834), especially descent of blocked comparison under replacing az,bz wires and continuity/coherence of modular completions, then AR source obligations not yet resolved. Check previous audits before repeating. Aheight as a whole, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global gap or conjecture refutation proved.
