# Audit 116 — Exterior compression, activity copies, and the exponent window

2026-12-27 (Central). Continuation of checkpoint 115. Read RESEARCH_CHARTER.md, research-log/2026-12-27.md (blob fc4872a97f34a50bef29ceb2c842c5c6091ed968), audit 115 (cc441dbbb594065177f307a70b5ce9efff6dfcc2), and prior relevant audits 018 and 026. Started at private main 26235d9afba91f5050e78f323861b851f19bfa1f.

## Provenance and scope

[AR], Arithmetic tensor geometry, candidate track, pinned [OpenAI/math revision 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read 2640–2714 (rail counts, SIMD and acceleration theorem), 2884–3012 (compressor assumptions and outputs), 3520–3650 (unsigned expansion and error ledger), 3755–3815 (canonical extension and plans), 3876–3905 (descriptor bounds), 5130–5222 (controller inputs), 5279–5345 (present target), 5346–5425 (next tile and plan obligations). Rehashed uploaded BSD PDF, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; introduction printed p. 11 invokes [66, Theorem 5.8], [67] for arithmetic tensor geometry. No manuscript theorem is adopted as established.

Historical sources, separately dated before 2026-12-19: Markov and Shi, *Simulating Quantum Computation by Contracting Tensor Networks*, SIAM J. Comput. 38(3), 963–981 (2008), https://doi.org/10.1137/050644756, publisher record and abstract checked; classical tensor-network contraction context only, not the AR compressor or its signed path bound. For next proof obligation Batcher, *Sorting networks and their applications*, AFIPS 1968, 307–314, https://doi.org/10.1145/1468075.1468121, bibliographic identity checked in CiNii (https://cir.nii.ac.jp/crid/1363951795753981824); not yet a proof of trace uniqueness or XOR tiling. Ordinary finite algebra below is independent of these references. Historical baseline untouched.

## 1. Equality-copy local tensor (independent exact lemma)

Fix legal selector d and accelerator descriptor theta. Let lambda be the padded capacity, ell <= lambda a multiple of Q, and a_i in {0,1} the activity mask with exactly the initial ell positions active (including ell=0). All activity controls derive from d, not from a guess of w. Define the local tensor
    C(a,x,y) = delta(x,y) * [ a + (1-a) delta(x,0) ],
for binary indices. Its entries are in {0,1}. The fixed-a contraction pairs x=y; in inactive positions both are forced zero; in active positions there are exactly two allowed choices, each of weight one. Product over i, followed by contraction with any finite signed tensor R(r,b,x,y), gives exactly
    sum_(w in {0,1}^ell) R(r,b,w0^(lambda-ell),w0^(lambda-ell)).
Any other unused array positions fixed to zero do not add multiplicity. This is a direct bijection even if R has negative entries or repeated values. An active mask with exactly ell bits but not the required prefix would generally change the tensor; require the prefix as part of d's legality.

Bounded-degree realization: split the equality wire from x to y with the binary copy tensor, and apply the unary-in-x activity constraint controlled by a; a truth-table factor is ternary. At each fixed x,y,a there is one assignment to any intervening copy wire or none. Use audit 115 broadcast from one control per Q-interval. The fixed mask leading lambda capacity positions and the next lambda positions can be set by base indices and local lane bits; the all-large-h divisibility assumptions guarantee whole intervals. The overhead is O(e polylog h) expanded vertices and O(e/H polylog h) base description, with activity controls <= lambda/Q up to a constant. This relies on the fixed interval-routing construction of audit 115, not a second new proof of that construction.

Rail ends must not be tied to one another: four-leg D(a,b,x,y)=delta(a,x)delta(b,y) transports both independent binary indices. It is the product of two identity wires, grouped at one base with four legs; for every fixed exterior a,b its contraction equals R(a,b). Replacing D by a constraint a=b would erase off-diagonal entries even for the tensor R identically one. Likewise leaving each copy of w independently free gives 2^(2ell) rather than 2^ell for all-one R; allowing an inactive position to carry an unchecked binary value doubles its contribution. These are counterexamples to incorrect alternatives, not to the written AR formula.

## 2. Exact application of exterior-map count (extends audit 026)

The labeled-fiber identity, with duplicate values retained, was proved in audit 026; we do not repeat its general proof. Here verify its specific application before the compressor, with w contracted *inside* the graph. From section 1 and the fixed compatible router controls, for valid (d,theta) the tensor A0(r,b_(u,d,theta)) equals the sum over w of the corresponding fixed accelerated program with all nonrail settings. The scalar exponent is independent of w. Let j0=j_d+j(theta). AR 2697–2701 bounds |j(theta)| by V^3; 5181–5188 gives |j_d|<=100E. Since E=V^(1+o(1)), for large h these imply |j0|<=V^4. Exterior label eta=j0 has O(h) bits and at most 2V^4+1 values, with unique signed integer encoding (no negative zero). Its linear map is precisely the sum of coordinate evaluations of A0 for each valid labeled pair meeting that exponent; repeated coordinates are not deduplicated. All coefficients of a repeated-coordinate fiber are the integer count of its labels. They may also be represented as repetitions of unit signs, as the compressor's hypothesis counts repetitions. Summing over j0 with coefficient 2^j0 is the original accelerated sum exactly, by finite distributivity.

If d has length at most integer m, there are 2^(m+1)-1 strings, and if theta has canonical length at most q(h)=V^o(1), there are <=2^(q+1) choices. Thus at each j0 at most 2^(m+q+2) terms, uniformly even for an invalid or differently chosen controller program u. No additional exponent factor for w: by the activity lemma its choices are already internal graph indices. Conversely if ell=lambda and w were placed in the exterior map, the log of number of terms could be lambda, outside the required o(X_*) bound because X_*<=lambda/256. Even if distinct labels lead to identical pins they are retained in this count; cancellation of signed values is irrelevant to the unsigned budget. This is an actual reason for the decomposition, not just a notational rearrangement.

Conditional realization criterion to carry forward: the side computation must have one accepting trace per valid *labeled* (d,theta), and all nonrail outputs must be equated to the main tasks' pin values once. For every fixed pair and each accepting main path the extension should be unique, by deterministic transitions, fixed initialization, forced padding, and exact output reads. This is the pointwise premise of audit 018; the tiled trace implementation at 5346 onward has not been certified here. Merely building a verifier accepting if a valid witness exists would not establish signed multiplicity.

## 3. Parameter and side-budget ledger

Use source parameters: V=2^h, e=TP=V^(1+o(1)), E=kpT in [e/128,e/64], lambda=sigma e with fixed dyadic positive sigma and lambda<E/100, H=h^K, U0<=h^.05, Q=H/U0 (with admissible exact divisibilities). The accelerator size <= e h^epsilon, router cost e polylog h by 115, activity/rail boundary cost O(e polylog h). Since eps>0 fixed, combined graph size <= e h^(2eps) eventually; this uses strict asymptotic exponent slack, not an equality of actual vertex counts. Round up to a multiple of H using isolated unit-scalar replicas if necessary, which preserve the contraction, to obtain S=H ceil(e h^(2eps)/H), s=S/H. Thus S=e h^(2eps)(1+o(1)), s=e h^(-K+2eps)+O(1), S<=V^1.2 and s>=V^.9 for large h. Local tables dependent on replica address are permitted by AR 2885–2898; do not invoke the compressor's stronger uniform-table work estimate.

Let b denote a finite basic exponent dominating description/planning costs, independent of K,A and fixed precision/capacity rates. Then s h^b+V^o(1) <= D=e h^(-K+c) eventually if c>b+2eps, as D=V^(1+o(1)) and ratio tends to zero. This clarifies the strict inequality required in choosing c before K,A. With B=e h^(-K+10c), m=e h^(-K+20c), K>100c, one has D=o(B), B=o(m), m=o(e) and all remain V^(1+o(1)). The side execution can read its initialization (Y,u,j0; length <=D+h^2+O(h)), read canonical d and theta, and evaluate the supplied descriptor-checking/output circuits using O(h)-bit address words and V^o(1) work. The controller itself is capped at m steps. Its legal outputs consist of O(B) auxiliary payload bits and interval assignment metadata O((e/Q)h^O(1)); accelerator settings have length V^o(1) by its theorem. The router planning reads interval records, O((e/H)h^O(1)) from audit 115. Designated control bits (including activity) <=(e/Q)polylog h, or <=e h^(-K+.05) polylog h; the side writes these, not the H-wide padded control arrays. Dense auxiliary and setting pins are processed in bundle order; unused pins are forced zero in main tasks. Under these premises the read/write and planning totals are m h^O(1) basic, with fixed advice, not requiring the side to scan every payload bit. In particular m h^b/e=h^(-K+20c+b)->0 for b<c and K>100c. The fact that zero positions are not generated as explicit side output is essential: explicitly listing e such bits cannot in general fit an m h^b budget. This verifies scale arithmetic and identifies required implementation constraints; no compilation of the controller or actual side trace has been supplied.

Advice Y built from parameters, fixed universal elementary-factor hardware, router advice, locations, compressor dictionary, deterministic descriptor circuits, and base graph does not depend on u if those components are indeed fixed as stated in accelerator/compressor. Route settings and actual d,theta are *not* fixed advice. This is the specific uniformity prerequisite to audit 026's self-parameter argument. Nonuniform existence of router/compressor advice remains conditional, not a uniform efficient construction algorithm.

## 4. Compressor and exponent truncation (new exact quantitative implication)

Assume the compressor lemma (AR 2935 onward) including its unsigned path count, and that the modular k-flat exists but no (k+1)-flat, its hypothesis. This is not an independent proof of the compressor's geometric energy/width invariants. Set
    t=256 C_S S/lambda,
    N=ceil(log2 t),
    X_*=C_S S 2^(-N), z=20E.
By t<=2^N<2t, X_* in (lambda/512,lambda/256], with equality at upper endpoint when t is dyadic power. S/lambda=h^(2eps)/sigma*(1+o(1)), so N=2eps log2 h+O_sigma,C_S(1); as 0<2eps<a, 1<=N<=a log2 h eventually. E integer, z integral, z>=h, z/X_*<10240 E/lambda<=160/sigma (using E<=e/64), a fixed precision ratio, so z<=c_z X_* for c_z=160/sigma. Also m/X_*<=512 h^(-K+20c)/sigma ->0; q(h)/X_* ->0 since X_*=V^(1+o(1)). Section 2 therefore meets exterior map bound uniform in u, |j0|<=V^4, and O(h)-bit eta. Conditional on graph realization these are all size/precision and exterior data hypotheses; the flat hypotheses remain independent and are not proved here.

Let C'(r) be the full compressed entry including all labels, per-path signs ±1, and integral exponent J. The compressor states C'(r)-Zhat(r)=2^(20E)k+delta, k integer, |delta|<=2^(-20E); reversing a sign convention changes neither conclusion. Its total surviving unsigned number P(r)<=2^(X_*+o(X_*)) includes all eta, reports, task paths and *all exterior summands*. This is explicit in AR 2949–2964 and proof 3600–3644; the latter counts exterior summands and histories with o(X_*) plus active width X_*. In addition, 3767–3774 requires unique accepting extensions and evaluation of absorbed sums in local tables. It would be invalid to derive P from |C'| alone: a sum of M positive unit paths and M negative unit paths is zero, but has unsigned count 2M. No extra 2^(m+q) multiplier is needed after invoking the lemma's stated bound (even adding that factor as an alternative accounting is o(X_*) in the exponent, provided it is counted exactly once at the algebra level).

Split into high H' (J>=20E), mid F (-30E<=J<20E) and low L' (J<-30E). At each high path, 2^J is an integer multiple of 2^(20E), including boundary J=20E, so H'=2^(20E)b, b integer. At each low path 2^J<=2^(-30E-1), because J and E are integers. Thus
    |L'| <= P(r) 2^(-30E-1)
           <= 2^(-30E-1+X_*+o(X_*)).
Since lambda<E/100, X_*<=E/25600; for sufficiently large h, o(X_*)<=X_*, uniformly for the admitted family of exterior maps, giving X_*+o(X_*)<=E/12800 < E. In particular |L'|<=2^(-29E-1)<=2^(-21E), with much slack. For uniformity, any adversarial sequence u(h) is an allowed family of exterior maps with the same count bound; if the lemma failed uniformly there would be such a sequence contradicting its family-level assertion. This does not establish uniformity beyond the lemma's stated quantification.

Now F-Zhat=2^(20E)(k-b)+delta-L'. By triangle inequality, |delta-L'|<=2^(-20E)+2^(-21E)<=2^(-19E) for E>=1, exactly the required AR diagonal-small inclusion, with no floating-point rounding. This proves the window implication under the compressor's unsigned bound, not the latter from scratch. Boundary counterexamples: moving J=-30E to the discarded low set violates the strict per-path bound 2^(-30E-1); moving J=20E-1 to the high set does not in general give an integer multiple of 2^(20E). The estimates are entrywise, not an operator-norm or rank inequality. Their later conversion to a contradiction depends on additional spectral and coordinate barriers as in 025/026.

## 5. Reproducible finite test

Python standard library, exact integer/rational arithmetic, seed 116. Tests the independent finite identities, not the AR geometric compressor or real-world security systems. No Lean kernel run.

```python
from itertools import product
from fractions import Fraction as F
from random import Random
rng=Random(116)
# Activity/copy tensor: summed y,z with local delta constraints.
local=0; entries=0
for lam in range(1,5):
    bits=list(product((0,1),repeat=lam))
    for a in bits:
        expected=[x for x in bits if all(ai or not xi for ai,xi in zip(a,x))]
        actual=[]
        for x,y in product(bits,repeat=2):
            c=1
            for ai,xi,yi in zip(a,x,y):
                c*=int(xi==yi)*int(ai or not xi)
            assert c==int(x==y and x in expected)
            local+=1
            if c:actual.append((x,y))
        assert actual==[(x,x) for x in expected]
        assert len(actual)==2**sum(a)
        for _ in range(8):
            table={(x,y):rng.randrange(-3,4) for x,y in product(bits,repeat=2)}
            assert sum(table[p] for p in actual)==sum(table[x,x] for x in expected)
            entries+=1
# Four-leg rails preserve independent bits rather than identifying rails.
rail=0
for A in product((-1,0,1),repeat=4):
    for a,b in product((0,1),repeat=2):
        assert sum(int(a==x)*int(b==y)*A[2*x+y] for x,y in product((0,1),repeat=2))==A[2*a+b]
        rail+=1
# End-to-end regrouping with activity, repeated labels and old exponents.
group=0; collisions=0
for _ in range(250):
    lam=3; B=list(product((0,1),repeat=lam))
    d=[(rng.choice(B),rng.randrange(-3,4)) for i in range(5)]
    theta=[(rng.randrange(2),rng.randrange(-3,4)) for i in range(4)]
    T={(a,x,y,r,t):rng.randrange(-2,3) for a,x,y,r,t in product(B,B,B,range(2),range(2))}
    for r in range(2):
        def val(a,t):
            return sum(T[a,x,x,r,t] for x in B if all(ai or not xi for ai,xi in zip(a,x)))
        direct=sum(F(2)**(j+k)*val(a,t) for a,j in d for t,k in theta)
        by={j0:[(a,t) for a,j in d for t,k in theta if j+k==j0] for j0 in range(-6,7)}
        regroup=sum(F(2)**j0*sum(val(a,t) for a,t in v) for j0,v in by.items())
        dedup=sum(F(2)**j0*sum(val(a,t) for a,t in set(v)) for j0,v in by.items())
        assert direct==regroup
        collisions+=direct!=dedup
        group+=1
# Exact integer exponents, endpoint inclusion, modular+small error.
win=0
for E in range(1,6):
    candidates=(-31*E,-30*E-1,-30*E,-30*E+1,0,20*E-1,20*E,20*E+1)
    for _ in range(500):
        P=rng.randrange(65)
        terms=[(rng.choice((-1,1)),rng.choice(candidates)) for i in range(P)]
        old=sum((s*F(2)**j for s,j in terms),F(0))
        low=sum((s*F(2)**j for s,j in terms if j < -30*E),F(0))
        high=sum((s*F(2)**j for s,j in terms if j>=20*E),F(0))
        keep=sum((s*F(2)**j for s,j in terms if -30*E<=j<20*E),F(0))
        assert old==low+keep+high
        assert (high/F(2)**(20*E)).denominator==1
        assert abs(low)<=P*F(2)**(-30*E-1)<=F(2)**(-21*E)
        # Abstract compressor residual: integer multiple and bounded small error.
        g=rng.randrange(-5,6); delta=rng.choice((-1,0,1))*F(2)**(-20*E)
        original=old+g*F(2)**(20*E)+delta
        k=-g-high/F(2)**(20*E)
        assert abs(keep-original-k*F(2)**(20*E))<=F(2)**(-19*E)
        win+=1
# Ceiling without floating point: X=lambda-independent dyadic.
ceilchecks=0
for a in range(1,100):
    for lam in range(1,100):
        n=0
        while 2**n*lam<256*a:n+=1
        if n==0:continue
        X=F(a,2**n)
        assert F(lam,512)<X<=F(lam,256)
        ceilchecks+=1
# Signed cancellation does not bound unsigned path count.
assert sum([1,-1]*100)==0 and len([1,-1]*100)==200
print(local,entries,rail,group,collisions,win,ceilchecks)
```

Observed output: `4680 240 324 500 345 2500 9801`. 4,680 binary local-copy assignments (all activity masks up through four bits), 240 signed copy contractions, 324 independent rail-end contractions, 500 labeled regrouping cases (345 change upon deduplication), 2,500 signed exponent-window cases with exact modular residuals and endpoint choices, 9,801 exact ceiling interval checks. All assertions passed. The dedup count is a subset of 500, not additional tests. Finite tests do not support probabilistic estimates about BSD.

## 6. Disposition

Conditional application of AR compressor at 5279–5344 reconstructed: explicit activity-copy tensor, exterior count including repeated labels, parameter inequalities, and stronger signed low-tail bound. Resource ledger requires the source's assumption of basic uniform exponents, nonuniform fixed advice and actual canonical side output protocol. No new evidence for the compressor's structural invariants or universal rank equality. Next obligation AR 5346–5409, tiled deterministic RAM trace: exact address/time sorting verification, unique canonical trace per labeled pair, XOR tile-crossing messages/partial output interval counts, public plan bounds independent of task acceptance. Compare audits 018–020 (do not replicate their abstract identities). Then return to remaining AR flat induction realization and seed dependencies. Rational modular-plane existence, AR full structural width/signed contraction, SA, ERH, BSD independently unestablished. No decisive global gap found.
