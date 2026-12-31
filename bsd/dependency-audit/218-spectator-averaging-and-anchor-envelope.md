# Audit 218 — spectator swap averaging and anchor-envelope recovery

2026-12-31 (America/Chicago). Continuation from audit 217, uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §7.6.6, printed/PDF pp.487–488; SHA-256 recomputed `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Read §6.2.2.2 pp.363–364, Lemma 6.12 pp.360–361, Prop.7.9 pp.430–431, Thm.7.29/Cor.7.32 p.452, Def.7.47 p.482, §7.6.2 pp.481–482. Ordinary lemmas below proved; generalized-category realizations conditional. Historical baseline before 2026-12-19 unchanged.

## 1. From sector exchange to swap identity (conditional)

Fix the low-slot parameters h,v,c>0, standard λ>0, r=r_alg>0 (§7.6 p.479 explicitly assumes positive algebraic rank); e is the positive tangent parameter. With one spectator axis I of internal finite size n>0, let t=(u_i) be a table of normalized insertions. Let F(t) be the maximum over a common legal grid and fixed score cap of the negative of scaled corrected height plus penalty (i.e. maximize −H_t(Z)−(λ/2)ρ(Z,X_t)^2, with H_t the height in the chosen slot normalization and X_t the shifted center). The manuscript uses the same degree structure for all tables; t labels the shifted center, or equivalently conjugated costs. It asserts legal internal representatives and exact simultaneous selection by §3.7.3; audit 216 records hypotheses still outstanding. A finite maximum is needed, not a formal supremum over inadmissible tables.

The p.487 exchange proof is reconstructible on the following premises. A sector swap of two equal-width copies is an underlying length-preserving bundle isomorphism, also for corrected degree; it maps the direct sum of two shifted centers to that of the swapped tables in strictification. The unshifted flags split on each sector, and after common denominator clearing the gates intertwine the swap and preserve the cap in legal representatives. Each summand has the same length for normalized objectives. Transport the two optimizers as one direct-sum flag, then grade along the two copies. The sum of degrees of graded cuts is at least the transported degree by separation; integration with positive layer weights preserves this inequality, including a common bottom term. The squared-distance penalty cannot increase by grading when the comparator is split. For ordinary flags this last fact can be checked directly: grading preserves all cut lengths, hence the first flag's squared norm. For any split center cut C=(C_A,C_B), the sum of lengths of graded intersections is at least |U∩C| by projecting U∩C onto B and taking its kernel in A. Both bottom-score terms of the pairing are preserved; the remaining step coefficients are nonnegative, so the cross pairing increases. Expanding squared distance proves contraction. Thus the sum of the two maximizing objectives cannot decrease. Applying the reverse swap gives equality.

Consequently F(t)+F(s)=F(t')+F(s') for each subset S⊂I, where t',s' exchange entries in S. Permutation invariance follows from analogous transport without grading. The algebra is proved conditionally; p.487 invokes spectator projectors, vertical return, gate intertwining, deep lifts, legal representatives and degree separation/contraction. In particular an isometry of the limiting flag metric alone does not prove it is a degree-preserving bundle isomorphism. A cap in strictification alone does not give a legal capped lift with matching degree. If only approximate transport is available see §2 below. Separate normalized whole constants and cap errors must be controlled uniformly. If grid scoring gives a legal joint flag via cumulative joins, use the audit 216 telescoping and monotone optimizer argument; merely maximizing all cuts independently without nesting would not suffice.

## 2. Swap averaging: exact and quantitative (proved)

Let I={0,…,n−1}, alphabet A nonempty, F:A^I→K finite-valued in an ordered field. Assume permutation invariance up to σ≥0 and uniform two-table exchange residual at most δ≥0 in absolute value for every relevant table pair/mask. For any fixed auxiliary table z and mask S, define B_S(t) by taking t on S and z elsewhere. Exchange gives
|F(t)−[F(B_S(t))+F(B_(I\S)(t))−F(z)]|≤δ.
No sum across all individual spectator coordinates is needed.

Put m=ceil(log2 n) (m=0 for n=1), j_{<k}=j mod 2^k. For uniform i∈I define t_i^(k)(j)=x_((i+j_{<k}) mod n). Initially constant x_i; at the kth step d=2^k, positions whose kth bit is zero are unchanged, the rest take entries of t_(i+d)^(k). Partition along this bit. Applying the auxiliary-table identity before and after, average both over i. On the changed block the shift merely permutes i, so the block averages are identical; each application costs at most δ. Therefore |mean_i F(t_i^(k+1))−mean_i F(t_i^(k))|≤2δ. At k=m every t_i^(m) is a cyclic permutation of x, including non-power-of-two n. Permutation error adds σ. Hence
|F(x)−mean_i F(const(x_i))|≤2 ceil(log2 n) δ+σ.   (A)
For δ=σ=0 this is precisely §6.2.2.2 and p.487. It uses only binary partitions, uniform finite means and telescoping over m steps. For internally finite n the transfer requires that the scalar values, auxiliary table, index permutations, mask swaps and all finite sums/telescopes have legal joint representatives; moderate log n is not itself a substitute for legality. If errors are negligible at a scale at which m is moderate, (A) preserves negligibility.

Alternative elementary proof for ordinary n: swap single entries against anchored constant z to express F(x)=F(z)+Σ_i(F(z with x_i in position i)−F(z)); permutation invariance makes the summands depend only on x_i. Applying this to constant tables proves the averaging formula. This needs n exchanges, so the manuscript's logarithmic proof is genuinely stronger for very large internal lists.

Counterexample to using merely standard-part equality of every swap at a much larger n: let F_n(t)=H(empirical distribution of t)/log_2 n for n≥2, H the Shannon entropy in bits. This is symmetric and lies in [0,1]. For any partition S, the entropy of a table equals the weighted within-block entropies plus mutual information between the value and the block bit. The latter lies in [0,1], by the entropy chain rule and nonnegative conditional entropy/mutual information. In a two-table swap the sum of the within-block terms is identical; the remaining sum on each side lies in [0,2]. Thus δ≤2/log_2 n uniformly over *all* pairs and masks. Yet F_n on a table of n distinct symbols is 1 and on every constant table is 0. Hence infinitesimal per-swap errors with merely moderate log n are insufficient for the claimed exact conclusion; this does not counterexample exact swaps or the manuscript if its equality in residue is established. Even symmetry alone fails (e.g. square of mean on binary tables). Historical reference: Stanford EE376A lecture 2, Jan.12 2017, §2.3 and mutual information discussion, https://web.stanford.edu/~kedart/ee376a_winter1617/Lecture_2.pdf . This is a pure scalar counterexample, no security inference.

## 3. Constant-table calibration, uniformity and scale

Let L_λ(j)=min over real ξ,ζ of j exp(ξ+ζ)+(λ/2)(ξ²+(r/2)ζ²) (Def.7.47). It is continuous and 1-Lipschitz on j≥0: the objective is coercive for r>0 and λ>0; stationarity gives ξ=−j exp(ξ+ζ)/λ and ζ=−2j exp(ξ+ζ)/(λr), both nonpositive. Thus when j₂≥j₁, use the minimizer at j₁ to obtain 0≤L_λ(j₂)−L_λ(j₁)≤j₂−j₁. Also holds at j=0 directly. If |u|,|u'|≤B, |L_λ(rcvu²)−L_λ(rcv(u')²)|≤2rcvB |u−u'|, uniform for standard λ>0.

Suppose the constant-insertion result from §7.6.2/Cor.7.32 holds for every internal bounded constant shift, in particular with parameter z=st u, and the maximum and L expression have joint legal representatives over the alphabet. The inequality above passes from z to u in the residue for each bounded u. The maximum discrepancy across the internal finite alphabet is attained on representatives; the maximizing index is another allowed constant shift, so the discrepancy must have zero standard part. This is uniform in the table *for fixed standard λ,e,h,v,c and fixed bound B*. Pointwise results only for fixed standard u would not imply this: functions with value 1 at 1/n and 0 elsewhere converge pointwise to zero on every fixed real u, yet the max stays 1. The manuscript needs its formula for arbitrary bounded internal shifts and joint legality; no claim of uniformity in unbounded/internal λ.

Specifically if the constant error is at most ε_c, grid/relaxation discrepancy at most ε_grid, and exchange errors δ,σ as in (A), then the difference between the true envelope and mean L across the table is at most ε_c+ε_grid+2mδ+σ in the same normalized units (before standard part if all approximations have that meaning). The grid variance/perturbation estimates from audit 216 can bound ε_grid when scaled to this slot; the degree and joint law must admit the same rounding and normalization. For bounded u, 0≤L_λ(rcvu²)≤rcvB², so its internal mean is limited. Only after finite averaging and all relevant errors vanish may one take its standard part. Arbitrary large tables cannot be replaced a priori by finite standard averages. This reconstructs p.487–488's envelope conditional on all listed hypotheses, including theorem 7.29's prior arithmetic construction.

## 4. Anchor height and supporting inequality (ordinary lemma)

With r>0, λ>0 and j≥0, exp(ξ+ζ)≥1+ξ+ζ gives
j exp(ξ+ζ)+(λ/2)(ξ²+(r/2)ζ²)
≥ j−j²(1+2/r)/(2λ)+(λ/2)[(ξ+j/λ)²+(r/2)(ζ+2j/(λr))²].
Evaluating at zero yields L_λ(j)≤j. Thus j−j²(1+2/r)/(2λ)≤L_λ(j)≤j (and L≥0 separately). For u_i with |u_i|≤Ce, define p=rcv st avg u² and K=(1+2/r)(rcv)² st avg u⁴/2≥0. This gives E_λ(X)∈[p−K/λ,p] when the envelope equality is established, with K≤K0 e⁴, K0=(1+2/r)(rcv)² C⁴/2. This keeps the fourth moment, stronger than worst-case bound. For r=0 the application is trivial j=0 but displayed 2/r not valid; manuscript assumes r>0 here.

Ordinary metric lemma: let H≥0 be lower semicontinuous extended real on a metric space, E_λ(x)=inf_y(H(y)+λd(x,y)²/2). If E_λ(x)≤p<∞ for all λ>0, choose y_n with H(y_n)+n d²/2≤p+1/n (no attainment assumption). Then distance ≤√(2(p+1/n)/n)→0, so LSC gives H(x)≤p. Since E_λ(x)≤H(x), lower bound E_λ(x)≥p−K/λ implies equality H(x)=p. No compactness is needed. If H only bounded below by −B, replace p by p+B in the distance bound. LSC is essential: H(0)=1,H(x)=0 for x≠0 on R gives E_λ(0)=0 but H(0)=1. Historical check: Rockafellar–Wets, *Variational Analysis* (1998), Def.1.22 and Thm.1.25, pp.20–21 (PDF pp.28–29, author-hosted https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf), Euclidean proper lsc prox-bounded case; proof above is self-contained for a general metric space and uses λ reciprocal to their envelope time.

For any finite-distance competitor Y, H(Y)≥E_λ(X)−λρ²/2≥p−K/λ−λρ²/2. If K,ρ>0 choose λ=√(2K)/ρ to get
H(Y)≥p−√(2K)ρ≥p−C²rcv√(1+2/r)e²ρ.
If ρ=0, take λ→∞; if K=0, λ↓0 for finite ρ. Infinite distance gives a vacuous lower bound when K>0; when K=0 use only nonnegative H and p=0. For limited internal distances choose standard λ from standard parts, then take standard limits; no simultaneous vanishing-e versus internal-λ assertion. These are explicit constants for Prop.7.9(2).

Theorem 7.29 states nonnegative LSC convex relaxed costs on complete CAT(0) components, finite-value attainment; Cor.7.32 assumes coordinate calibration and upper bound for pairwise sum/difference energies. These statements are claimed within newer proof; ordinary envelope calculation does not establish them. For Definition 7.8's infinitesimal-neighborhood relaxation, standard metric LSC can be used only after it is justified on the relevant limiting flags and admissible cap. Alternatively, if the capped admissible representatives form one definable/type-definable family in a countably saturated common model, the near-minimizers with distance <1/n and H≤p+1/n for every standard n give a finitely satisfiable type and hence a representative with infinitesimal distance and standard height ≤p. The lower bound follows by fixing λ and then letting λ→∞. Saturation without a common type or without legal representative of the limit is insufficient. §7.6.2 says Theorem 7.29 is applied with M or 20M; p.488 claims recovery at M and Prop.7.9(2) allows 2A (A=M). It is necessary to obtain E_λ≤p (or an explicit recovery sequence) with the smaller cap, not merely lower-bound competitors in cap 20M. Retain this as a conditional cap/attainment obligation, not a contradiction.

## 5. Normalization and global comparator

With low-slot length l>0 and q=(1−exp(−l))/l, 0<q≤1 and 1−q≤l/2 by integrating exp(−t)≥1−t for 0≤t≤l. For l≤1, |1/q−1|≤l/(2−l). To pass from s0 H=q(−d/ν) to −d/ν, divide the *finite lower bound* B=p−√(2K)ρ by q. Its discrepancy is ≤|B| l/(2−l), negligible for limited B and infinitesimal l. No assumption of bounded actual competitor cost required; dividing an unbounded cost itself and asserting absolute error negligible would be false. The relaxed value at comparator X1 and reference Y1 has respectively c* factor versus 1 by preceding formula with v=1, hence x=c*y given common u table; symmetric insertion preserves global minimum only if it is a bijective symmetry of admissible capped global flags preserving degree and metric (including inverse). Standard prime/test conditions and ordinary-slot degree bound invoked on p.488 remain conditional on the earlier construction. This completes the ordinary analytic part of Prop.7.9, not its arithmetic hypotheses.

## 6. Evidence and remaining source dependencies

Historical sources cited above are independent of the December 19 candidate proof. Public search of OpenAI math release [34], https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026 , confirms the newer paper's identity but not its family/separation results (§§7.3,7.5) or the generalized category's exact spectator projector rules. These dependencies remain open; no reliance on the paper's headline claim as an axiom. All sources accessed 2026-12-31.

Exact tests (Python standard library): 29,385 binary stage identities, 9,840 final table identities (sizes 1–8, ternary entries), 4,680 swap residual measurements for symmetric nonadditive binary observable, 30 robust mean bounds, 2,187 completing-square cases; total 46,122 enumerated checks. Initial script used mixed integer division yielding floating artifacts; fixed by casting all parameters to Fraction before evaluating, and reran successfully. Final tests use exact rationals only. No Lean or arithmetic-security target.

```python
from fractions import Fraction as F
from itertools import product
counts=[0]*5
# Exact binary averaging, including spectator sizes not powers of two.
for n in range(1,9):
    for x in product(range(3),repeat=n):
        val=lambda a:F(sum(t*t-2*t for t in a),n)
        tab=[(x[i],)*n for i in range(n)]
        for k in range((n-1).bit_length()):
            d=1<<k
            nxt=[tuple(tab[(i+d)%n][j] if j&d else tab[i][j]
                       for j in range(n)) for i in range(n)]
            assert sum(map(val,tab))==sum(map(val,nxt))
            tab=nxt
            counts[0]+=1
        assert all(tab[i]==tuple(x[(i+j)%n] for j in range(n)) for i in range(n))
        assert val(x)==sum(val((a,)*n) for a in x)/n
        counts[1]+=1
# Nonadditive symmetric observable; measure swap residual exhaustively.
for n in range(1,5):
    X=list(product(range(2),repeat=n))
    val=lambda x:F(sum(x),n)**2
    delta=F(0)
    for a,b in product(X,repeat=2):
        for mask in range(1<<n):
            u=tuple(b[j] if mask>>j&1 else a[j] for j in range(n))
            v=tuple(a[j] if mask>>j&1 else b[j] for j in range(n))
            delta=max(delta,abs(val(u)+val(v)-val(a)-val(b)))
            counts[2]+=1
    for a in X:
        assert abs(val(a)-sum(val((z,)*n) for z in a)/n)<=2*(n-1).bit_length()*delta
        counts[3]+=1
    if n==2: assert delta==F(1,2)
# Completing squares and envelope lower bound from exp(t)>=1+t.
for r,c,v,u,lam,xi,zeta in product(
        [1,2,3],[F(1,2),1,2],[F(1,2),1,2],
        [F(-1,2),0,F(1,3)],[F(1,2),1,3],
        [F(-2,3),0,F(2,3)],[F(-1,2),0,F(1,2)]):
    r,c,v,u,lam,xi,zeta=map(F,(r,c,v,u,lam,xi,zeta))
    j=r*c*v*u*u
    q=j*(1+xi+zeta)+lam/2*(xi*xi+F(r,2)*zeta*zeta)
    low=j-j*j/(2*lam)*(1+F(2,r))
    assert q==low+lam/2*((xi+j/lam)**2+F(r,2)*(zeta+2*j/(lam*r))**2)
    assert q>=low
    counts[4]+=1
print(counts,sum(counts))
```

stdout: `[29385, 9840, 4680, 30, 2187] 46122`.

## Verdict and next obligation

Proved ordinary logarithmic averaging and error estimate, a uniform-error counterexample, scalar envelope sandwich, general metric recovery and explicit support bound. The swap and cap/LSC realization in the manuscript category remains conditional. No decisive global contradiction, no independent BSD proof; AR/AH/SA, generalized category realization, all-dimensional modular seed and ERH remain unestablished. Next: §7.6.7 pp.488–490, extra-copy contribution (7.12), mixed-distance inequality, large-v relative eigenvalue asymptotics, insertion exchange and error constants. Keep historical baseline unchanged.
