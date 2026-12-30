# Audit 193 — Remote-feed mass and mask penalty

2026-12-30 (Central). Continued from Audit 192 and private main 13d6b7adb78ba87819ca6362fe6ef035222c9235. Read charter, log and prior audit. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.417–420, Defs.7.1–7.6; read ahead pp.421–423, 426–428. SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked. Pre-Dec-19 baseline unchanged. Conditional reconstruction, with independent elementary implications below.

## 1. Normalization and direction

Chapter 7 assumes r_alg>0 (Prop.3.1). Comparator X fixed on each slot before selecting slots in a column. At fixed positive mass M, H(F)=−deg(F)/M, P_X(F)=H(F)+(λ/2)ρ(F,X)^2. For finite degree,
P_X(F_old)−P_X(F_new)=(deg F_new−deg F_old)/M−(λ/2)(ρ_new²−ρ_old²).
Degree contribution has opposite sign to degree loss; penalty telescopes over rounds only with fixed comparator, mass and degree structure. λ>0 standard is not λ_0 in the return construction. Definition 6.1 p.353 defines deep cuts at Ω'; Theorem 3.38 pp.54–55 probe lower degree bound assumes two-sided hypotheses and dyadic index bound (Def.3.35); cannot discard these on passage to paired structures.

Use R=R', J=J', T=T', W=W', f=f', g=g', Ω=Ω', δ=1/J, with power gaps f≪W≪T≪J≪R≪working scale≪Ω. Global band (R,R exp δ) has thickness D=TJ, mass Dδ=T. For slot (s0,s1), t>0, l=log(s1/s0)>0, μ=tl, ν=t(1/s0−1/s1). Thus μ/s1≤ν≤μ/s0. ν is inverse-frequency mass, not ordinary length. Anchor a0=1/Q0, l=a0^(1/20), t≈sqrt(a0) as rounded to grid, μ≈a0^(11/20), ν≈a0^(−9/20), ν/μ≈a0^−1. Relative thickness rounding error ≤1/(2n sqrt(a0)) for nearest rounding. These estimates require n sufficiently large and a0→0; ordinary anchor length is small, inverse-frequency mass is not.

## 2. Remote-feed count and explicit error (independent implication)

Definition 7.3 p.418: checked page image, lower prime bound is **sqrt(R)<p<R²**, NOT R<p (text extraction dislocates radical). Feed (R/p,R exp(δ)/p) lies inside (s0,s1) exactly when A=exp(δ)/s1≤p/R≤B0=1/s0 (endpoint conventions harmless with stated error below). If δ>l no full-feed hit possible; proof uses δ≪l. With endpoints and reciprocals g-moderate, power gap R≫g puts A,B0 inside (R^−1/2,R) and excludes fixed exceptional primes. Incorrect lower bound R<p would omit high-frequency slots.

Conditional on Lemma 3.87 and common reduction maps, each hit contributes (tD/T)(log p)∫_R^{R exp δ} ds/s² = t c_δ (log p)/R, where c_δ=(1−exp(−δ))/δ. Integrating exp(−u) gives 1−δ/2≤c_δ≤1. Thus total normalized length L_R is t c_δ times weighted count.

Assume |θ(x)−x|≤C x^α for all real x≥2, with θ(x)=Σ_{p≤x}log p, fixed C and 0<α<1. For RA≥2 and A≤B0, direct subtraction gives
|R^−1 Σ_{RA≤p≤RB0} log p −(B0−A)|≤E_R,
E_R=C R^(α−1)(A^α+B0^α)+2 log(max(R B0,2))/R.
The last term bounds endpoint effects. For α=2/3 as p.419, error is J-negligible using R≫J power gap and g-moderate endpoints. For 0<δ≤min(1,l), exp(δ)−1≤2δ, so
|L_R−ν|≤t E_R+tδ B0/2+2tδ/s1.
Proof: approximate count, remove c_δ, then change A to 1/s1. Feed trimming and c_δ errors generally O(1/J) times moderate factors, not J-negligible, but T-negligible since T≪J. Relative error to ν bounded by (s1/l)E_R+δ(s1/(2s0)+2)/l, using ν≥tl/s1. No uniform relative bound without moderate reciprocal l and endpoints. Transfer the fixed constant before varying internal endpoints.

Read-ahead p.427 uses feeds *containing* a cell (s_j,s'_j): p/R∈[1/s_j,exp(δ)/s'_j]. For cell log length L_c≤cδ²≤δ, continuous count times (1−4δ)/δ equals (1−4δ)(exp(δ−L_c)−1)/(δ s_j)=(1+O_c(δ))/s_j, using exp(u)−1=u+O(u²). Counting error ≤E_R/δ remains negligible at J. Boundary cells are separate, not automatically covered; this is the mass calculation, not yet the cut-image proof of Prop.7.7.

## 3. Analytic dependency, historical comparison, and limits

Newer [36], *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, Dec.19 2026, pinned [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L10226), commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Exact statement located at lines 10220–10255, title “Dedekind zeros and prime ideals”, stable label B:dedekind (legacy ares:3.7; BSD cites printed Lemma 3.20, PDF numbering not separately checked). Explicitly assumes zero result [ERH] Theorem 1.1 and cites a claimed Lean formalization; θ_F(x)=x+O_F(x^.6) for fixed field and degree-one primes. Actually read proof dependency lines 24325–24395: Hadamard comparison with zeros on the 1/2 line yields −ζ_F'/ζ_F=1/(s−1)+O_F(log(2+|Im s|)) on 11/20≤Re s≤2. Smoothed Mellin inversion with x(e^(s/x)−1)/s² yields x^(11/20)log² x error and removes higher powers. For Q no field-uniformity needed. Weakening .6 to 2/3 is safe, but no independent ERH proof follows.

Historical comparator: A. J. Harper, Cambridge Part III 2014 lecture notes 3, §12 p.1, https://warwick.ac.uk/fac/sci/maths/people/staff/harper/zetacoursenotes3.pdf, explicitly conditional on RH: ψ(x)=x+O(sqrt(x)log² x). Higher powers contribute O(sqrt(x)log² x) trivially (≤log₂ x exponents, each ≤sqrt(x) integers, each log p≤log x), giving the required estimate under ordinary RH, without stronger new elliptic/symmetric-power result. Conversely θ(x)=x+O(x^(2/3)) implies no zeta zeros with Re s>2/3: ψ has the same bound; initially for Re s>1,
−ζ'/ζ(s)=s∫_1^∞ ψ(x)x^(−s−1)dx=s/(s−1)+s∫_1^∞(ψ(x)−x)x^(−s−1)dx.
Last integral holomorphic on Re s>2/3 by absolute locally uniform convergence. A zero there would give pole not present on right. This is not full RH, but qualitative PNT does not provide the power rate.

Alternative candidate, not established for whole proof: any fixed α<1 power error suffices here; a uniform short-interval estimate with error smaller than every inverse power of J after division by R also suffices. Merely invoking qualitative PNT or log-power relative error does not prove that rate under arbitrary power gaps. One would need to demonstrate a compatible full scale hierarchy allowing weaker estimates (not assumed). Analytic dependency remains unresolved, not a decisive refutation.

## 4. Independent mask-penalty lemma

In an ordinary finite-length object V, let U,M be subobjects, G_i length-preserving automorphisms under finite probability weights. In application U=n(X), M mask, G_i=2^i (invertibility and legal action conditional), m=T/W>2. Write r(U|Y)=ℓU−ℓ(U∩Y), Δ(U,Y)=r(U|Y)+r(Y|U). Penalty C(U,M)=E_i r(U|G_i M)+ℓM/m. Exact identity
m C(U,M)=ℓU+E_i Δ(U,G_i M)+(m−2)E_i r(U|G_i M),
by Δ=2r+ℓY−ℓU. This is p.427; C/W equals bracket/T. Mask weight zero in metric does not mean zero penalty.

For m>1 even when m≤2, r≥max(0,ℓU−ℓM) gives C≥ℓU/m. Equality requires ℓM=ℓU and r=0 at all positive-probability indices, so G_i M=U by faithful length. If identity sampled equality requires M=U invariant under all sampled G_i. Whole U=V uniquely optimized at M=V. Deep invariant U similarly; actual deep-cut node equivariance and legal lifting remain later obligations. Inf over masks c(U) satisfies ℓU/m≤c(U)≤min(ℓU,ℓV/m) by M=0,V; no legal attainment claim. If E=C−ℓU/m then
−mE/(m−1)≤ℓM−ℓU≤mE, and E_i r(U|G_i M)≤mE/(m−1).
Separate cases ℓM≥ℓU and ℓM<ℓU prove these estimates.

For any U,U' and fixed M, −r(U'|U)≤C(U,M)−C(U',M)≤r(U|U'). Insert U+U' and use monotonicity of leakage in source with increments at most the length increment, by modularity. Inf preserves directed bound. C jointly submodular on product lattice: sum of intersections (U∩G_i M)+(U'∩G_i M') lies in (U+U')∩G_i(M+M'), their meet exactly (U∩U')∩G_i(M∩M'). Modular length yields
C(U+U',M+M')+C(U∩U',M∩M')≤C(U,M)+C(U',M').
Using minimizing or ε-minimizing masks gives submodularity of c(U). This alternate finite-length argument does not prove separation for cold cuts because n(X∩Y) may differ from n(X)∩n(Y) before Prop.7.7 (Example 7.4).

Whole slot raw degree affine in w of slope ν by p.420; width increase W adds Wν. Whole optimal penalty ℓV/m=W L_R because ℓV=T L_R. Thus corrected whole degree equals original plus W(ν−L_R), negligible at f by §2 and W≪T. Rounding Q_W=2^floor(nW/log2) gives logarithmic shift in [W−log2/n,W], error ≤ν log2/n under affine formula. For arbitrary cuts do NOT infer raw increase equals W times its node image/T; (7.2)–(7.3) remain to be proved.

## 5. Orbit discrepancy supplement for p.428

Let d=Δ lattice metric, G an isometry, H positive integer, A=(H+1)^−1 Σ_{i=0}^H d(U,G^i M). If k≤ceil(H/2), overlap i=0,…,H−k and triangle give
(H−k+1)d(M,G^k M)≤Σ_i[d(U,G^i M)+d(U,G^{i+k}M)]≤2(H+1)A.
Overlap size≥(H+1)/2, hence d(M,G^k M)≤4A. Any k≤H splits into at most two such shifts: ≤8A. Some i has d(U,G^i M)≤A, whence d(U,M)≤9A. This gives deterministic uniform constants independent of H, even H=1; transfers with legal representatives. If mean discrepancy/T is negligible, so are all sampled-power discrepancies/T and image-mask discrepancy/T. This is an alternative to the nine-tenths argument at p.428. Does not imply Def.7.6 balanced invariance under all simultaneous units merely from powers of two; other hypotheses needed.

## 6. Degree source, reproducibility

Newer [34] *Finiteness of Tate–Shafarevich groups…*, pinned same commit, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Fetched lines 12620–14500, particularly 13098ff internal weak curve axioms, legal simultaneous representative arrays, exact sums, degree upper bounds, separation, strictification and optimizers/clipping requiring attainment. These are not proved by the mask lemma. Historical length additivity Stacks Algebra Lemma 10.52.3 [00IV](https://stacks.math.columbia.edu/tag/00IV), previously verified in Audit 188, concerns ordinary modules.

Exact Python 3 controls: F₂³ and four abstract isometries (not powers of two in characteristic two), 24,576 mask bound cases, 24,576 optimal cost directed-Lipschitz/submodularity cases, 8,192 orbit estimates, 313,600 rational interval membership cases; total 370,944 exact checks. The last uses rational E as proxy for exp δ and integer p candidates, checks only geometry and mass coefficient, not primality or analytic theorem. 672 noninvariant instances of strict optimum counted separately. No floating error, Lean run, external compute service or cryptographic target.

```python
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
S={frozenset([0])}
for x in range(1,8):
    S|={v|frozenset(y^x for y in v) for v in S}
V=frozenset(range(8))
def dim(x):return len(x).bit_length()-1
@lru_cache(None)
def jo(x,y):return frozenset(a^b for a in x for b in y)
def r(x,y):return dim(x)-dim(x&y)
def d(x,y):return r(x,y)+r(y,x)
def rot(x):return ((x<<1)&7)|(x>>2)
def swap(x):return (x&4)|((x&1)<<1)|((x&2)>>1)
def trans(x):return x^((x&1)<<1)
def identity(x):return x
n=opt=0; orbit=0; noninv=0
for g,H in product((identity,rot,swap,trans),range(1,9)):
    powers={}
    for N in S:
        a=[N]
        for i in range(H):a.append(frozenset(g(x) for x in a[-1]))
        powers[N]=a
    for U,N in product(S,repeat=2):
        avg=Q(sum(d(U,N1) for N1 in powers[N]),H+1)
        assert max(d(N,N1) for N1 in powers[N])<=8*avg
        assert d(U,N)<=9*avg
        orbit+=1
    for m in (Q(3,2),Q(2),Q(5)):
        def f(U,N):
            return Q(sum(r(U,X) for X in powers[N]),H+1)+dim(N)/m
        cost={U:min(f(U,N) for N in S) for U in S}
        for U,N in product(S,repeat=2):
            c=f(U,N); e=c-dim(U)/m
            assert e>=0
            assert -m*e/(m-1)<=dim(N)-dim(U)<=m*e
            assert Q(sum(r(U,X) for X in powers[N]),H+1)<=m*e/(m-1)
            if e==0:assert all(X==U for X in powers[N])
            n+=1
        for U,U1 in product(S,repeat=2):
            assert -r(U1,U)<=cost[U]-cost[U1]<=r(U,U1)
            assert cost[jo(U,U1)]+cost[U&U1]<=cost[U]+cost[U1]
            opt+=1
        for U in S:
            assert dim(U)/m<=cost[U]<=min(dim(U),dim(V)/m)
            invariant=all(X==U for X in powers[U])
            assert (cost[U]==dim(U)/m)==invariant
            noninv+=not invariant
print("mask bounds, optimal cost pairs, orbit estimates, noninvariant strict optima:",n,opt,orbit,noninv)

# Rational E = exp(delta) proxy, test full-feed hits and exact mass coefficient.
cnt=0
for R,E,s0,s1,J,t in product((100,400,900),(Q(101,100),Q(11,10)),(Q(1,4),Q(1),Q(2)),(Q(1),Q(3),Q(4)),(10,20),(Q(1,2),Q(3))):
    if s1<=s0:continue
    for p in range(2,4*R+2):
        remote=p*p>R and p<R*R
        hit=remote and Q(R,p)>=s0 and R*E/p<=s1
        equivalent=remote and E/s1<=Q(p,R)<=1/s0
        assert hit==equivalent
        if hit:assert t*J*(1-1/E)/R==t*J*(Q(1,R)-1/(R*E))
        cnt+=1
print("rational interval membership cases:",cnt)
```

## 7. Disposition and next task

Independently derived remote-count error under explicit θ assumption; mask identity, bounds, submodularity and uniform orbit discrepancy lemma. Analytic input [36] is conditional on ERH, older RH-based alternative for Q, not established. Mass formula conditional on normalization and common-node maps. Next Prop.7.7 pp.421–423, reconstruct two-sided local ideal/power inclusions, stabilized cokernel lengths and global-cut specialization; then legal mask maximization pp.423–426 and raw degree cancellation pp.426–428. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD still independently unestablished. No decisive global gap established.
