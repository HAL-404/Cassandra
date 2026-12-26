# 081 — Saturation residuals, monotone fixed-point iteration and exact dilation covariance

2026-12-25 Central. Continued 080 from private main a0ab66706da4c82a05259a19f9561a3701270929. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log (5c216a70adeb4996f046a6145dab59de45211a5f) and audit 080 (e2ba641d688be131a04838e68bca65e7e25a773d). Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Theorem 1.1 and extracted lines 568–570 confirm the rank claim and indirect [66,67] arithmetic-tensor dependencies. No identification of the candidate's family cone with the manuscript's registers. Historical baseline unchanged.

## 1. Sources and hypotheses

Candidate pin https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Paths relative to src:
- New/ModP/Saturation/Basic.lean 367bc6d6fb0d36b5ea0bb9b4643395a128ef0f72, lines 56–134, 147–230, 234–293, 299–325.
- New/ModP/Saturation/Least.lean f3e610e7e78b552259c163c4084d1e211dca61f5, 45–168, 178–192.
- New/ModP/Family/Order.lean 20ac1e4a0c4827b1d8c85c588f2338fc472968e0, 45–51, 104–128, 392–428, 453–521.
- New/ModP/Family/Lattice.lean 7cca8c1172a37ae6fdc1004ffc303cebcaff3a31, 40–122, 203–230, 368–424.
- New/ModP/Family/Basic.lean 33a91df688883215837e0b4f386784b18166e8ff, 72–126, 222–230, 318–346, 438–488.
- New/ModP/ParabolicBundle/HNFiltration/Basic.lean 5d928805f3ec2ac5f0e7046cea734053bb286289, 189–221, 469–519.
- New/ModP/Saturation/PencilFibre.lean 5535232e4bca78b8a9e83700b3a97c9ddf0ee4a5 and New/ModP/SpectralMeasure/Main.lean c07c4e82beddc816e365632fd2e15393d3662891, introductions and next dependency map.

Historical literature checked separately: Alfred Tarski, *A lattice-theoretical fixpoint theorem and its applications*, Pacific J. Math. 5 (1955), 285–309, §1 Theorem 1 p.286, https://msp.org/pjm/1955/5-2/pjm-v5-n2-p11-s.pdf#page=3. Its complete-lattice hypothesis and identification of the least fixed point as infimum of pre-fixed points are appropriate on a bounded self-absorbing interval, not on arbitrary centered families. We prove a metric alternative here; do not need a global top element. No Lean binary available.

Standing assumptions from 080: complete family metric cone with continuous closed LeAlong relation, cone pairing/distance identities, orthogonality for independent uniform variables, HN fibres (including marked points) respecting order and continuous with sum-of-input-distances Lipschitz bound, lattice modular mass and squared norm for self-absorbing families, contraction of pushforward / kernel and dilation laws. The gradient and geometric plane inequalities underlying these interfaces remain conditional at their required generality; no inference to BSD solely from this audit.

Let Γ, Δ be finite abelian groups, f on Γ and w on Δ self-absorbing (f≤f and f≤ρ I_Γ for finite ρ≥0; similarly for w). I is the information family, M(x)=⟨x,I⟩. Write x≤_ψ y for the exact absorption equality for independent uniform E,D, x(E+ψ(D))∔y(D)=x(E)∔y(D), not pointwise order or general reflexive relation. Order, meets, uniform boundedness, completeness and all claims below are restricted to self-absorbing families or explicitly noted general inputs.

## 2. Concrete obstruction to arbitrary self-absorption

On a finite abelian group Γ, for an ordinary finite-valued readout b:Γ→B, let P be the partition into fibres of b. The two joint readouts (b(e+d),b(d)) and (b(e),b(d)) induce the same partition of Γ² iff P is translation-invariant. For necessity, hold d fixed and use equality of the joint partitions to see b(e)=b(e') iff b(e+d)=b(e'+d), for every d. A translation-invariant equivalence relation is precisely the coset relation of H={h:b(h)=b(0)}: translation gives e~e' iff e−e'∈H, and H is a subgroup by transitivity and translation. Conversely if b records those cosets up to relabeling, the invertible shear on (Γ/H)² proves equality of the joint partitions.

Thus ordinary quotient information points can be self-absorbing, but arbitrary readouts need not be. Explicitly for Γ=Z/4, b=(0,0,1,1), the pairs (e,d)=(0,1),(1,1) have identical original readouts, different translated readouts. This is the carry obstruction noted in Order. In the information cone the argument uses its faithful partition readout identity, not a claim that every abstract self-absorbing family is an ordinary quotient. Exhaustive finite tests below enumerate partitions rather than redundantly all labelings.

## 3. Saturation: rank-nullity and quantitative marked-fibre deficit

Put N>0 translated weights f(E+φ_a D), a∈ι, and the distinguished weight w(D) at the extra point. Let H be their HN filtration and y_s its fibre. Set a=N•f, b=w, k_s=ker y_s, i_s=im y_s (on different groups); let z_a be the target family N f(E+φ_a D)∔w(D). Its norm squared is B=‖a‖²+‖b‖² by independence (shear preserves uniform product). Source Basic.lean 103–134 gives b≤k_s, i_s≤a, and mass equality
 M(k_s)+M(i_s)=M(b)+M(a).
These follow by translating the maps for the summands under second projection and first inclusion, HN monotonicity and modular rank-nullity. The squared norm identity ‖y_s‖²=‖k_s‖²+‖i_s‖² is the corresponding lattice identity with zero second input. Since norm monotone and mass strictly monotone on bounded self-absorbing intervals, k_s=b iff i_s=a; either implies saturation.

Independently reconstruct the reverse at a MARKED translated point. Basic HN gradient inequality gives N‖H‖²≤Σ_j⟨y_{νj},z_j⟩: write contribution of the extra weight less degree as ≤ product with constant weight; other contributions ≤ pairing at respective fibres, and cone-pair superadditivity combines these. Each fibre has norm ≤‖H‖. Expanding distance squares yields
 N‖H‖²+Σ_j d(y_{νj},z_j)²≤Σ_j‖z_j‖²=N B.
Consequently the deficit D=B−‖H‖² is nonnegative and
 Σ_j d(y_{νj},z_j)²≤N D.
For D=0 all marked targets coincide with their fibres and projecting to D-variable gives k_{νj}=w. Thus saturation iff D=0 iff the kernel at any FIXED translated marked point equals w. No claim of that last equivalence for arbitrary unmarked s. The mean squared marked-fibre distance is at most D. The kernel projection is a contraction and the kernel of z_j is w (map_comp_comap, map_snd_prod under shear), giving
 Σ_j d(k_{νj},w)²≤N D, and r_j²≤N D, where r_j=d(k_{νj},w).

There is also an upper estimate on D in terms of any such residual. For θ=Nρ with a≤θ I_Γ, exact exchange (Order 457) with x=i_s, y=p=a gives
 ‖a‖²−⟨i_s,a⟩ ≤ θ (M(a)−M(i_s)).
By metric identity, ‖a‖²−‖i_s‖²=2(‖a‖²−⟨i_s,a⟩)−d(i_s,a)². Since ‖k_s‖²≥‖w‖² and rank-nullity for both norm and mass,
 0≤D≤2θ(M(k_s)−M(w))≤2θ ‖I_Δ‖ d(k_s,w).
The last inequality is Lipschitz continuity of pairing with fixed I_Δ, not assumed Hilbert linearity. In particular for each fixed translated marked point:
 r_j²/N ≤ D ≤ 2Nρ ‖I_Δ‖ r_j.
If θ or I_Δ is zero the inequalities still apply, and force D=r_j=0. This is a new quantitative two-sided saturation certificate; the constants are finite with f,N fixed. It is not a distance estimate to the least saturating family.

## 4. Alternative construction of the least saturating family by ordinary iteration

Specialize Δ=Γ, N=p with φ_a multiplication by a.val, a=0,...,p−1. Choose the translated marked point 0 and define T(w)=k_0 for fixed f. Basic 103 and 82, HN family order and monotone kernel imply w≤T(w), T is monotone, and T preserves self-absorption. For the latter the input translates are self-absorbing, so HN fibre and map_snd are too. By §3 a self-absorbing w saturates iff T(w)=w.
The upper endpoint U=p f is a fixed point: f self-absorbs its integer multiples by Order 128, so each of the p translates plus f(D) equals the unshifted sum. With weight p f(D) at the extra point their p-fold balanced targets coincide. Basic HN balanced-weight identity or §3 plus the gradient yields saturation. This does NOT establish that p f is the least saturating family.

The candidate uses the Tarski infimum of all pre-fixed points. Its direct argument is valid using Lattice 211 for nonempty self-absorbing set: c=inf{w:T(w)≤w} satisfies T(c)≤T(w)≤w for every w in the set, so T(c)≤c (and c≤T(c)). There is an alternative that gives finite residual bounds and avoids transfinite iteration or a global top.

T is 1-Lipschitz on the indicated families: the only varying HN input is prod(0,w) at the distinguished point, whose distance is exactly d(w,w') by independent product identity. The HN fibre map is Lipschitz by sum of input distances and the kernel pushforward is a contraction. Thus d(Tw,Tw')≤d(w,w').

Start w_0=0; w_{n+1}=T(w_n). Inductively 0≤w_n≤w_{n+1}≤U; norms increase and are bounded. For m≥n, Order 423 gives ⟨w_n,w_m⟩≥‖w_n‖², whence
 d(w_n,w_m)²≤‖w_m‖²−‖w_n‖².
The right side tends to zero uniformly in m≥n as n→∞ since bounded monotone real norms squared converge. The family space is complete (closed centered/fixed-point locus in complete cone); limits preserve w≤w and w≤U by closedness, and U≤pρ I, so the limit c is self-absorbing. Continuity yields T(c)=c. For any self-absorbing fixed point z, all w_n≤z by induction and 0≤z; closedness gives c≤z. Thus c=leastSaturating(f) without assuming its existence in advance. This is an ordinary sequential metric proof conditional on the named source interfaces.

The lower endpoint f≤c follows from marked target equality and the translations at 1 and 0: the HN fibre dominates both marked input weights by absorption-preserving HN fibre monotonicity, so it absorbs the two maps (E,D)↦E+D and (E,D)↦E in f. Taking their difference proves absorption along the second projection; its marginal kernel equals c. This is Least 122–132. Now one may also start the iteration at w_0=f (same limit, since f≤every fixed point); no hidden reflexivity assumption for an arbitrary readout.

## 5. New finite iteration certificates and an obstruction to overinterpreting them

Let r_n=d(w_{n+1},w_n), D_n=B(w_n)−‖H(w_n)‖² and M_n=M(w_n). The residuals decrease by nonexpansiveness. Telescoping the ordered norm bound gives for L≥1,
 Σ_{n=0}^{L−1} r_n²≤‖w_L‖²−‖w_0‖²≤‖U‖²−‖w_0‖²,
 r_{L−1}≤sqrt((‖U‖²−‖w_0‖²)/L).
Starting from zero bound is p‖f‖/sqrt L; starting at f it is sqrt(p²−1)‖f‖/sqrt L.
By §3 (k_0=w_{n+1}),
 0≤D_n≤2pρ(M_{n+1}−M_n).
Summing gives Σ_{n<L}D_n≤2pρ(M(U)−M(w_0)), hence at least one n<L has D_n≤2pρ(M(U)−M(w_0))/L. Also D_{L−1}≤2pρ‖I‖r_{L−1} by the residual certificate. This proves an O(1/L) best-observed norm deficit and O(1/sqrt L) last residual/deficit bound for fixed f,p,ρ. No monotonicity of D_n is assumed. The actual family distance satisfies d(w_n,c)²≤‖c‖²−‖w_n‖², but no rate for this unknown norm difference follows merely from the previous certificates. A simple counterexample to a uniform residual-to-fixed-point distance estimate from these abstract axioms: on [0,1] with Euclidean distance and usual order let T_ε(x)=min(1,x+ε). It is monotone, nonexpansive, inflationary with fixed point 1. Starting at 0 and choosing ε=1/(100L) keeps the L-th iterate at .01 and residual at most ε even though distance to the fixed point is .99. This is a toy order-metric obstruction, not a counterexample to the specific HN map; a rate to the actual fixed point needs more geometry.

## 6. Exact dilation covariance and power scales

Least 187 proves one direction D_c(ceil(f))≤ceil(D_c f) for c>0, using D_{1/c} and minimality. Here D_c denotes centered-path dilation (not scalar multiplication). The opposite follows directly: D_c preserves self-absorption by D_c(I)=c I and monotonicity; Basic 234 says D_c of any saturating pair is still saturating at an unmarked fibre (both norm sides multiply by c²). Applying this to the least pair gives ceil(D_c f)≤D_c(ceil(f)). Thus
 ceil(D_c f)=D_c(ceil(f)) for every c>0,
and at c=0 both sides equal zero by norm scaling and 0≤ceil(0)≤p·0. Equivalently D_c bijects the saturation upper sets for c>0. This does not prove ordinary scalar commutation for all c. Frobenius pullback fixes the prime field nodes, with multiplicity and degree p^k; both sides of the saturation criterion scale by p^(2k), so scalar commutation holds for p^k as in Least 149; nonzero inverse powers follow by applying that law to p^(−k)f. No conclusion that the fixed-point operator is idempotent for all groups: PencilFibre's idempotence has the additional killed-by-p restriction, not inherited from T fixed points for fixed f.

## 7. Exact reproducibility checks (ordinary mathematics)

```python
from itertools import product
from fractions import Fraction as Q
# Enumerate set partitions, not label permutations.
def parts(n):
    def rec(a):
        if len(a)==n:
            yield tuple(a); return
        for j in range(max(a)+2):
            yield from rec(a+[j])
    yield from rec([0])
def canon(seq):
    labels={}
    return tuple(labels.setdefault(x,len(labels)) for x in seq)
def absorbs(f,g):
    n=len(f)
    pairs=list(product(range(n),repeat=2))
    return canon((f[(e+d)%n],g[d]) for e,d in pairs)==canon((f[e],g[d]) for e,d in pairs)
count=0; selfcount=[]
for n in range(2,8):
    cs=0
    for f in parts(n):
        inv=all((f[i]==f[j])==(f[(i+a)%n]==f[(j+a)%n])
                for i,j,a in product(range(n),repeat=3))
        expected=any(f==canon(i%d for i in range(n)) for d in range(1,n+1) if n%d==0)
        assert absorbs(f,f)==inv==expected
        cs+=inv; count+=1
    selfcount.append((n,cs))
assert not absorbs((0,0,1,1),(0,0,1,1))
print("cyclic partitions",count,"self-absorbing by size",selfcount)
# Ordinary componentwise cone, monotone nonexpansive toy iteration.
ct=0
for a,b,c,e in product(range(1,6),repeat=4):
    C=(Q(a),Q(b)); eps=(Q(1,c),Q(1,e))
    def T(x):return tuple(min(C[i],x[i]+eps[i]) for i in range(2))
    def norm2(x):return sum(v*v for v in x)
    def dist2(x,y):return norm2(tuple(u-v for u,v in zip(x,y)))
    w=(Q(0),Q(0)); budget=0; last=None
    for n in range(1,27):
        new=T(w); r2=dist2(new,w);budget+=r2
        assert r2<=norm2(new)-norm2(w)
        assert budget<=norm2(C)
        assert n*r2<=norm2(C)
        if last is not None:assert r2<=last
        last=r2; w=new;ct+=1
    assert w==C
print("monotone iteration steps",ct)
# Rank-nullity defect bookkeeping in scalar toy model.
cd=0
for A,W,e in product(range(1,11),range(11),range(11)):
    if e>A:continue
    a=Q(A);w=Q(W);im=a-e;k=w+e
    D=a*a+w*w-im*im-k*k
    if D<0:continue  # source requires nonnegative defect, not automatic in toy cone.
    assert D<=2*a*e
    assert D==2*e*(a-w-e)
    cd+=1
print("rank-nullity norm-defect examples",cd)
# No uniform residual-to-fixed-point distance from these axioms.
for n in range(1,101):
    eps=Q(1,100*n)
    assert n*eps==Q(1,100)
    assert 1-n*eps==Q(99,100)
print("slow toy iterations",100)
```

Observed stdout:
- cyclic partitions 1154 self-absorbing by size [(2, 2), (3, 2), (4, 3), (5, 2), (6, 4), (7, 2)]
- monotone iteration steps 16250
- rank-nullity norm-defect examples 330
- slow toy iterations 100

17,834 total cases. The finite partitions demonstrate the ordinary information-readout obstruction; Euclidean toy examples corroborate algebraic residual bounds but do not establish arbitrary HN cone interfaces. No cryptographic target, key or security experiment.

## 8. Status

Conditional reconstruction of saturation and least-family existence with new metric iteration, residual and deficit bounds and exact dilation covariance. Remaining: geometric hypotheses, PencilFibre Artin–Schreier marked graph and carry-control inequality, idempotence on p-killed family, then Arc.KeepArc and SpectralMeasure digit mass. Next audit PencilFibre.lean 99–230 and covers including Artin–Schreier distinctness, then spectral arc construction; do not assume scalar commutation outside p-powers or saturation idempotence without killed hypothesis. Non-tree seed, ERH and BSD independently unestablished. No decisive global gap established. Historical baseline and uploaded manuscript unchanged.
