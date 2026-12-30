# Audit 199 — bounded exchange, width comparison, and spectator averaging

2026-12-30 Central. Continued audit 198, §7.6.3–6 pp.482–488 of uploaded candidate *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*. SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read Defs.7.48, 7.1, 6.6, 6.13, §6.2.2, Lemma 6.12, and Prop.6.16 location. Printed page numbers. Newer manuscript claims remain conditional, historical references dated separately.

## 1. Ordinary finite filtration lemmas — independently proved

Let V be a finite-dimensional vector space, decreasing real upper-cut flags A_s, B_s, with finite score support. Denote by A_{>s} the strict upper cut, and use normalized faithful dimension as mass. The joint law of two flags is their relative position: weight at (a,b) is the mixed difference of dim(A_a∩B_b) in the two thresholds / dim V. It is nonnegative by inclusion and modularity, with the two marginals equal to the individual grade masses. Generalization to a finite modular length lattice requires an additive faithful length and the modular identity; extension to legal internal flags and limiting distances is not automatic.

Def.7.48 graph exchange: in V⊕V with diagonal graph Γ, shift first score by −2k and second by −k. At threshold s the flag after addition of 2k times the graph indicator has cut
D_s+(D_{s−2k}∩Γ), with D_s=A_{s+2k}⊕B_{s+k}.
This follows by choosing a common split basis of D and the graph flag (two finite filtrations admit one). Its second projection is B_{s+k}+(A_s∩B_{s−k}); its first intersection is A_{s+2k}+(A_s∩B_{s+k}), since cancelling the second coordinate requires that the graph entry belong to B_{s+k}. After +k on first output the two flags are exactly
A'= (B∧(A+k))∨(A−k), B'= (A∧(B+k))∨(B−k).
Here join is cut sum, meet is intersection, and +k shifts scores up. Each lies between its input ±k. No distributivity of a three-flag lattice used. If normalized degree has superadditivity for apartment addition and grading, and shifts change degree by shift times whole degree, the sum of output heights exceeds input sum by at most k(d_A+d_B−2d_Γ)/µ, equal to 2k(dwhole−dgraph)/µ for equal whole degrees (or mean whole degree). Sign: new total degree ≥ old total degree −k(d_A+d_B)+2kd_Γ. These degree assumptions are candidate arithmetic inputs, not proved by the ordinary vector-space argument.

## 2. Strong tail contraction (p.483) — proof

Define T(A,B)=Pr(A>B) in the pair law. For a score q of B the mass contribution is dim(image of A_{>q}∩B_q in B_q/B_{>q}) / dim V. Hence T increases when A increases cutwise. The complementary mass Pr(B≥A), calculated using grades of A and weak upper B cuts, increases when B increases; thus T decreases in B. Both assertions are about pair laws, not any joint law of three flags.

Join with Z: set B'=B∨Z. On each grade q of B', Z_{>q}⊆B'_{>q}. By modularity (A_{>q}+Z_{>q})∩B'_q=(A_{>q}∩B'_q)+Z_{>q}; the last term contributes zero in the grade quotient. Therefore T(A∨Z,B∨Z)=T(A,B∨Z)≤T(A,B). Meet: set A'=A∧Z. For every grade q of A', A'_q⊆Z_q, so intersecting B_q with Z_q does not change the contribution to Pr(B≥A') from this grade. Thus T(A∧Z,B∧Z)=T(A∧Z,B)≤T(A,B). Strict/weak convention is essential at tied scores.

For any of these fixed joins/meets, and their composite clamp C(D)=(D∧(Z+k))∨(Z−k), C(B+t)≤C(B)+t for t≥0: shift commutes with meet/join and enlarges the fixed flags. The same operations contract T, so
Pr(C(A)>C(B)+t)≤Pr(C(A)>C(B+t))≤Pr(A>B+t).
Swap orientation for negative differences. Integration gives contraction of E min(|A−B|,R), E |A−B|, and every E min(|A−B|^p,R^p) for p>0, including RMS after taking roots. This also proves the bound on moving the clamp center from Z to Z' by ≤2ρ(Z,Z') via triangle and fixed meet/join contraction (change one occurrence at a time).

For C(A), C(B) both lying between Z−k and Z+k, one has C(A)≤C(B)+2k and vice versa; the pair tails vanish beyond 2k (use monotonicity and T(D,D)=0). If k≥1 then x²≤4k² min(x,1) for 0≤x≤2k. Consequently if E min(|A−B|,1)≤δ, then ρ(C(A),C(B))≤2k sqrt δ, as used on p.484.

Grading by a fixed subspace W contracts RMS independently: for each pair of upper cuts the sum of intersection dimensions in W and V/W after grading is ≥ original intersection dimension, since the graded intersection injects into the intersection of the graded cuts. Marginal lengths unchanged; shifting both score ranges to nonnegative and integrating the joint upper-tail gives E(AB) no smaller, hence E(A−B)² no larger. Ordinary fixed-flag addition nonexpansion can also be obtained from the CAT(0) vectorial building: rays with common ideal endpoint and same speed have bounded distance, their separation is convex and thus nonincreasing. Apply to D+tI_Γ and corresponding comparator direct sum, then grade and shift; comparator pair (Z,Z) fixed by exchange. Thus sum of squared distances to Z does not increase. This is conditional on the metric identification for the actual strictified internal flags.

Historical source checked: Christophe Cornut, *Filtrations and Buildings*, arXiv:1411.5567 (first submitted 20 Nov 2014), author-hosted version 3.3, §5.7.4 p.117 and Remark 125, graded projection contracts metric and preserves norms, https://webusers.imj-prg.fr/~christophe.cornut/papers/FilBuiv3.3.pdf ; introduction p.6 describes common-endpoint CAT(0) ray contraction. Related dated paper *On Harder-Narasimhan filtrations and their compatibility with tensor products*, arXiv:1703.08047 (23 Mar 2017), §5.2.10, https://arxiv.org/pdf/1703.08047. These ordinary building results are pre-baseline and do not supply the candidate's legal arithmetic category, degree or cap recovery.

## 3. Thin-slot boundary comparison (§7.6.4) — conditional with explicit errors

Assume Prop.6.16's simultaneous truncated-distance and graph-degree comparison, uniform square integrability within each parameter family, cap recoveries, and nonnegative competing relaxed height. At fixed center C1 with near minimizer F of finite height, choose a small-height B from the second family with recovery B0. Choose k≥1 so that T_k=E(|C2−B|−k)_+² is small. By part 2 the exchanged and trimmed second output F' satisfies
ρ(F',C2)≤ρ(F,C1)+2k sqrt δ+sqrt(T_k)+2ρ(B,B0)
(up to identification/recovery infinitesimals); H(F')≤H(F)+H(B0)+2kδ plus negligible whole-degree and trimming losses. Put e=2k sqrt δ+sqrt(T_k)+2ρ(B,B0). Then excess over first objective ≤H(B0)+2kδ+λρ(F,C1)e+λ e²/2 plus negligible errors. Choose H(B) small FIRST, then k large at fixed B, then comparison tolerance δ small at fixed k, then take recovery errors to zero. Reverse roles to get equality of envelopes. Mere tightness of scores, without square uniform integrability, is insufficient: a variable equal to n with probability 1/n² and zero otherwise has truncated L¹→0 and nonvanishing squared tail.

For nonnegative cost H, E_λ(X)=inf_F(H(F)+λd(X,F)²/2) has sqrt(E_λ) Lipschitz constant sqrt(λ/2) by Minkowski for each competitor then inf. Joint convexity of distance squared and geodesic convexity of H imply geodesic convexity of E_λ by interpolating near minimizers (requires admissible interpolation or valid relaxation). For fixed first column (a,b), a>0, row SPD forms a(x+by/a)²+t y² with t>0 form the full log-t geodesic line by common congruence. Upper bound rc a throughout the line implies convex envelope constant on it. Taking t=1 gives continuous dependence on (a,b) from metric continuity, so for b≠0 choose θ=a/b, v=b²/a, and h↓0. The first column (h+a,b) tends to (a,b); shift z=θ removes shear, and constant insertion boundary formula of audit 198 gives L_λ(rca). Then b→0 gives diagonal by continuity. The degenerate SPD boundary itself is not in the metric manifold; continuity is only used after replacing t by 1. Conditional thin-slot envelope established from these premises, not yet a proof of Prop.6.16 or Thm.7.29.

## 4. Grid optimum, uniqueness, and width (§7.6.5 pp.484–487)

Unbiased rounding to adjacent scores on uniform mesh Δ with a single uniform random threshold is monotone. For a fixed score a, rounded score R(a) satisfies E R(a)=a, Var R(a)≤Δ²/4. The pair law with a comparator score b is pushed forward by rounding (group the A grades); hence exact expected change in squared penalty ≤λΔ²/8, since E(R(a)−b)²=(a−b)²+Var R(a). Flag degree expectation unchanged by linear layering over its original cuts. A common threshold avoids claiming independent rounding of nested cuts. Legal internal simultaneous maximization and uniform recovery must still hold.

Abstract width lemma: suppose an unnormalized cut payoff A(b)≥0 is finitely additive for exact interval partitions, translation invariant for equal widths and available on all positive widths under consideration, with additive length. Then m_1 b_1<m_2 b_2 permits packing m_1 pieces of width b_1 plus positive remainder into m_2 copies of width b_2, so m_1 A(b_1)≤m_2 A(b_2). Positive rational ratios approaching b_2/b_1 from below and exchange of b_1,b_2 give A(b_1)/b_1=A(b_2)/b_2. At internal scale must use arbitrarily fine *moderate* rational approximants with errors negligible uniformly under the number of pieces, not ordinary density in standard real numbers only. Width/reciprocal moderate and payoff moderate suffice for rational-approximation precision once uniform additivity and legal partitions are supplied. Candidate uses radix direct sums, split center in strictification and separation, with reverse inequality by direct sums of legal maximizers.

For supermodular cut score F on a lattice with modular normalized length x∈[0,1], add x²/f. For a global maximizer fraction α, replace quadratic by its affine tangent (2αx−α²)/f. At that cut equality holds and for every cut score loss from optimum at least (x−α)²/f. If width independence established for both all linear scores and quadratic scores, same bound at every width. For approximate tangents on mesh η, supremum of affine tangents differs from square by ≤η²/f, so the error needs to be included in the gap; if objective deficiency ≤δ, |x−α|≤sqrt(fδ) (add approximation error to δ). Maximizers of tangent have same fraction. If two maximize, supermodularity forces their join and meet also maximize; faithful length and same fraction force equality. Near-optimal translated cut join: if original tangent max M and translated cut has deficiency δ, supermodularity and meet≤M imply join deficiency≤δ, giving leakage length fraction ≤sqrt(fδ). Thus negligible loss at a higher station with f moderate there implies negligible leakage. Do not infer actual equality of internal cuts from equality in strictification.

For nested simultaneous optima: for q1≤q2, cuts U,V maximizing F−q1 x and F−q2 x respectively, supermodularity and modularity give [score1(U∨V)+score2(U∧V)]−[score1(U)+score2(V)]≥(q2−q1)(x(V)−x(U∩V))≥0. Both terms individually ≤max so join/meet optimize. Repeated joins make a decreasing chain of optimal cuts for monotone q. This proof requires a common base score and ordered effective linear coefficients after perturbation, which the candidate claims via power gaps.

Depth calculation: if successive cell lengths |U_j| and µ_j satisfy all prefix deficits E_j=sum_{i≤j}(|U_i|−αµ_i)≥0 (to specified precision) and s_j positive increasing, Abel summation gives weighted deficit L−α sum µ_j/s_j = E_m/s_m+sum E_j(1/s_j−1/s_{j+1}). With weighted upper bound ≤αν and weight quadrature negligible, forces E_m negligible at precision after accounting for min reciprocal frequency. If prefix errors ≥−δ and total weight error ≤η, explicit upper bound E_m≤s_m(η+δ(1/s_1−1/s_m)) plus weighted upper-bound error times s_m. Radial splitting follows from equality of image length with sum projection lengths and containment; width inclusion plus equal length gives equality in strictification. The actual upper node image bound and pinning arithmetic still rely on §7.2 and Prop.7.7, elevated-station realizability, critical evaluation/prefix maps, translation of legal scalar arrows and coarsening of optimizer. These are prerequisites, not consequences of this finite width lemma.

## 5. Spectator averaging (§7.6.6 pp.487–488) and standard-part order

Independent finite abstract swap lemma: on tables in alphabet S^n, let F be real-valued invariant under permutations, and suppose for any pair of tables swapping entries on arbitrary subset J preserves their total F. Fix baseline table U; swapping J between U and X gives F(X)=F(X_J,U_{J^c})+F(U_J,X_{J^c})−F(U). Thus F is a constant plus a sum of single-coordinate functions (finite induction); permutation invariance makes the coordinate functions equal up to constants, giving F(X)=n^(-1)sum F(constant(X_i)). Symmetry alone insufficient: F=(sum entries)^2 on n=2, table (0,1) yields 1 versus constant average 2. Without symmetry coordinate payoff F(X)=X_1 satisfies swaps but not the constant-table average.

For internal n with moderate log n but not necessarily moderate n, use the manuscript's binary route without n successive diagram operations. Let source a uniform mod n, p=0,…,n−1, T_{i,a}(p)=X_{a+(p mod 2^i) mod n}. At step i→i+1 split positions by bit i. On the bit-one group new entries are the old ones at source a+2^i, on other group unchanged. The rectangle identity relative to fixed U shows expectation F unchanged because translating a permutes the source distribution on that group; no assumption of independent coordinates. At i=0 table constant, at i=ceil(log2 n) cyclic permutation. If swap equality has absolute error ≤η uniformly, the rectangle identity error ≤η, giving step difference ≤2η and aggregate ≤2η ceil(log2 n). This only passes if error negligible after multiplication and internal averaging is legal. The actual swap identity requires transport of optimizing subbundles by integral sector interchanges preserving shifted center and objective as on p.487; the finite lemma does not prove such transport.

Clarification to audit 198 limit-order caveat: Def.6.6 p.356 defines tangent limit as a limit of **standard parts along dyadic ε↓0**, and §7.3.2 p.431 explicitly takes these inner limits only after standard parts. Def.7.1 p.417 fixes positive standard λ. For each fixed standard dyadic ε and competitor at finite positive standard distance d, choice λ=sqrt(2K)ε²/d in audit 198 is standard and valid if the envelope result holds at each λ and is independent of that choice (same relaxed metric component/cap). No need for nonstandard λ substitution. Bound on standard parts then uniform coefficient times ε²d and tangent limit occurs subsequently. At d=0 take λ→∞ in the standard problem. This resolves that particular formal order issue for the prescribed application, not uniformity/cap or arithmetic recovery. If any separate use treats ε internally infinitesimal before standard parts, the argument must not be reused without stronger uniformity. The direct support alternative of audit 198 remains available.

## 6. Exact finite test

22 distinct flags of F₂² with scores −1,0,1,2, including non-common apartments for triples. 106,480 join/meet positive tail cases, 106,480 clamp tail cases, 21,296 exchange squared-distance cases, 8,712 actual diagonal graph projection/intersection cases; 9,702 binary averaging stage cases on tables of lengths 2–7 with 3-symbol alphabet and additive payoff. Total 252,670 parameter checks in these categories, all integer arithmetic, no numerical error. Additional constant average identities checked in the same table loop. Test uses finite toy spaces, not security targets, and does not prove arithmetic category realizability.

```python
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
V=frozenset(range(4)); O=frozenset({0})
def dim(A):return len(A).bit_length()-1
def join(A,B):return frozenset(a^b for a in A for b in B)
# flags retain upper cuts at integer thresholds in [-6,6].
lo,hi=-6,6
def cut(A,t):return V if t<lo else O if t>hi else A[t-lo]
def mk(f):return tuple(f(t) for t in range(lo,hi+1))
def shift(A,k):return mk(lambda t:cut(A,t-k))
def jo(A,B):return mk(lambda t:join(cut(A,t),cut(B,t)))
def me(A,B):return mk(lambda t:cut(A,t)&cut(B,t))
def clamp(A,Z,k):return jo(me(A,shift(Z,k)),shift(Z,-k))
@lru_cache(None)
def law(A,B):
    # unnormalized atom masses (dimension units)
    out=[]
    for i in range(lo,hi+1):
        ai,as_=cut(A,i),cut(A,i+1)
        if ai==as_:continue
        for j in range(lo,hi+1):
            bj,bs=cut(B,j),cut(B,j+1)
            if bj==bs:continue
            c=dim(ai&bj)-dim(as_&bj)-dim(ai&bs)+dim(as_&bs)
            assert c>=0
            if c:out.append((i,j,c))
    assert sum(c for i,j,c in out)==2
    return tuple(out)
def tail(A,B,t):return sum(c for i,j,c in law(A,B) if i-j>t)
def D(A,B):return sum(c*(i-j)**2 for i,j,c in law(A,B))
flags=set()
for a,b in product(range(4),repeat=2):
    if a==0 or b==0 or a==b:continue
    for x,y in product(range(-1,3),repeat=2):
        flags.add(mk(lambda t:join(frozenset({0,a}) if x>=t else O,frozenset({0,b}) if y>=t else O)))
flags=sorted(flags,key=repr)
cnt=cl=ex=0
for A,B,Z in product(flags,repeat=3):
    for op in (jo,me):
        X,Y=op(A,Z),op(B,Z)
        for t in range(5):
            assert tail(X,Y,t)<=tail(A,B,t)
            cnt+=1
    for k in (1,2):
        X,Y=clamp(A,Z,k),clamp(B,Z,k)
        for t in range(5):
            assert tail(X,Y,t)<=tail(A,B,t)
            cl+=1
        # squared distance to common comparator after exchanging.
        A1,B1=clamp(B,A,k),clamp(A,B,k)
        assert D(A1,Z)+D(B1,Z)<=D(A,Z)+D(B,Z)
        ex+=1
# Explicit graph operation in V direct sum V.
graph=frozenset(x|(x<<2) for x in V)
def ds(A,B):return frozenset(x|(y<<2) for x in A for y in B)
g=0
for A,B in product(flags,repeat=2):
    for k in (1,2):
        A1,B1=clamp(B,A,k),clamp(A,B,k)
        for t in range(-4,5):
            def H(s):return join(ds(cut(A,s+2*k),cut(B,s+k)),ds(cut(A,s),cut(B,s-k))&graph)
            assert frozenset(x for x in H(t-k) if x<4)==cut(A1,t)
            assert frozenset(x>>2 for x in H(t))==cut(B1,t)
            g+=1
# Finite swap-average proof with arbitrary non-power-of-two n,
# signed additive coordinate payoff plus constant. Verify rectangle splitting and expectation.
sw=0
for n in range(2,8):
    for tab in product(range(3),repeat=n):
        def val(x):return 7+sum((a+1)**2 for a in x)
        assert n*val(tab)==sum(val((a,)*n) for a in tab)
        for i in range((n-1).bit_length()):
            tables=[tuple(tab[(s+(p%(2**i)))%n] for p in range(n)) for s in range(n)]
            nxt=[tuple(tab[(s+(p%(2**(i+1))))%n] for p in range(n)) for s in range(n)]
            assert sum(map(val,tables))==sum(map(val,nxt))
            sw+=1
print(len(flags),cnt,cl,ex,g,sw)
```

## 7. Disposition

Sections 7.6.3–6 reconstructed conditionally, completing analytic traversal of Prop.7.9; finite tail/graph/rounding/width/uniqueness/swap lemmas proved independently, explicit transfer and averaging error bounds, standard ε order checked. Remaining decisive dependency is Theorem 7.29 itself and preceding arithmetic realization/coordinate energies. Next: §7.5.2 pp.453–455, Def.7.33 scalar divisor bounds, Minkowski approximation, integral spectral arrays, Fourier denominator, product-formula and pole-control legality; then §7.5.3 onward verify interpolation lengths and (7.7). Also cap 2A actual recovery and legal exact maximum arithmetic remain conditional. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished; no decisive global contradiction. No pre-Dec-19 baseline changes.
