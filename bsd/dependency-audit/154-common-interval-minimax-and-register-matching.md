# Audit 154 — common-interval minimax and register matching

Date: 2026-12-28 (Central). Continues audit 153. Pre-Dec.19 baseline unchanged.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §3.7.1–2 pp.86–90, Definitions 3.63–3.64 and Theorem 3.65; Definition 3.46 p.70, Definition 3.12 pp.34–35, Definition 3.39 and Theorem 3.40 p.56, Lemma 3.45 pp.68–70, Theorem 3.50 pp.72–76. Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, public openai/math pinned 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L40844): Thm.18.5 proof lines 40844–40921 minimax and weights, 40923–41045 weighted product, slicing, degree bounds; 41047–41127 flag laws; Lemma 18.8 lines 41165–41290 transport of variable letters. Freshly checked. Previous audit 148 examined nonnegativity of critical increments and Ray mixtures; here the finite optimization and same-execution proof are the new focus.
- Historical comparators: MIT 18.310 linear programming lecture notes (Fall 2013), Zero-Sum Matrix Games, [chapter PDF](https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/11d00f8f0f460a5e59b5e97322a218a9_MIT18_310F13_Ch8.pdf#page=26), finite minimax via LP duality. Stanford hosted *CG 2013*, §3.2 Thm.3.10 (Carathéodory), [PDF p.29](https://graphics.stanford.edu/courses/cs268-14-fall/Notes/cg-2013-1.pdf#page=29), finite convex hull representation in dimension m by at most m+1 points. These are classical finite results; applying them to internal lists requires the transfer assumptions.

## 1. Count of slots and improved grid domination

Use manuscript e_a=exp((log d)^a), B0 dyadic within factor 2 of e_.48, Q probability denominator within factor 2 of e_.5 (Q here is not Q(t) of p.35). By Definition 3.46 the number of mesh slots m is at most (2B0 log B0+3)^2 B0²: endpoints each have at most 2B0 log B0+3 grid points, thickness at most B0², and log-length and positive-width restrictions only reduce the count. Consequently log m=O(log B0); m/Q→0 since (log d)^.5 dominates all constant multiples of (log d)^.48. In particular Q>2m. The menu has at most binom(Q+m−1,m−1)≤(Q+1)^m entries, whose log is ≤m log(Q+1), Tiny because this is d^o(1). Both m and Q, their needed reciprocals, and menu logarithm fit the stated scales/index bounds. This does not make the menu cardinality itself S-moderate. The ratio m/Q is small but is not asserted negligible at S=e9.

Let u=(u_ij) be the nonnegative critical increments of Definition 3.46, conditional on the slicing and critical evaluation laws already audited. Each row i is associated to a menu law ρ_i=(p_i+uniform)/2 and obeys Σ_j ρ_ij u_ij≤C0 in the S residue. The source uses a legal maximum of these internal weighted means and a larger standard C>C0 to secure an internal uniform bound before finite minimax; without that maximum, separate external bounds need not give the required internal statement. Nonnegative internal representatives may be chosen as positive parts: at S the entries are nonnegative and taking positive parts preserves their residues. Uniform legal representative control and moderate sums are assumed. In [34] 40894–40901, C0=3000 and C=3250; BSD itself states a uniform standard upper bound, so do not silently transplant these exact constants unless the same normalized mesh estimate is provided.

Source construction for any column law q: take a_j=ceil(Q q_j/2); then Σa_j≤Q/2+m<Q. Distribute integer remainder to get grid law p, so ρ≥q/4 and the menu row obeys q·u_i≤4C. **Stronger finite lemma:** take instead a_j=ceil((Q−m)q_j). Then Σa_j≤Q−m+m=Q, distribute any remainder, and
ρ_j=(a_j/Q+1/m)/2 ≥ (Q−m)q_j/(2Q).
Hence for every q there exists a row with
q·u_i ≤ 2C/(1−m/Q).
No row interpolation or smoothness is required, only legal round-up and the complete menu. For any fixed Q>m this is a precise finite bound. It tends to 2C as m/Q→0 and is at most 4C for Q≥2m; source used the looser constant 4. Since ρ_ij≥1/(2m) for each row's own law, nonnegativity also implies u_ij≤2mC for all i,j before minimax. This gives an independent upper bound on individual internal entries. Nonnegativity is essential: for q=(1,0), ρ=(1/4,3/4), u=(10,−10), a dominated menu mean is negative while the target mean is positive; no such constant-factor comparison follows for signed entries. This is not a counterexample to the actual nonnegative critical increments.

## 2. Finite minimax, sparse support and pruning

Let V=conv{rows u_i} in R^m, and C'=2C/(1−m/Q). The hypothesis is that for every probability q some row has q·u_i≤C'. Independent proof of feasibility without LP duality: if V avoids {x:x_j≤C' for all j}, minimize on compact V the continuously differentiable function (1/2)Σ_j ((x_j−C')_+)². At a minimizer x, let h_j=(x_j−C')_+≥0, not all zero. The directional derivative toward each row is h·(u_i−x)≥0, so h·u_i≥C'Σh_j+Σh_j². Normalizing h to a probability contradicts the hypothesis. Thus there is a convex combination π of rows with every column mean ≤C'. This is a finite-dimensional theorem, transferable to internal finite real matrices when the manuscript's bounded-type transfer is available. It neither constructs the rows nor proves legality in an external category.

Source uses finite minimax then Carathéodory ≤m+1. A sharper support bound ≤m is valid for an *optimal* π: let t*=min_x∈V max_j x_j. By finite minimax choose a dual q* attaining max_q min_i q·u_i=t*. Every row has q*·u_i≥t*, and any minimizing x* has q*·x*≤t*. Equality forces all rows with positive weights in its representation to lie in the supporting affine hyperplane q*·x=t*, of dimension at most m−1, so Carathéodory there uses ≤m rows. Alternatively, the usual m+1 argument is enough. For support k and any 0<ε<1 discard weights <ε/k; discarded mass <ε, so remaining π'_i=π_i/r with r≥1−ε. All new weights ≥ε/k and each column ≤C'/(1−ε) since contributions are nonnegative. With k≤m and ε=1/2, bound ≤4C/(1−m/Q) and reciprocals ≤2m; source's bound with k=m+1 is also valid. Use the same retained weights for *all* laws/lengths/degrees, not a new optimal distribution per column. Finite example U=[[0,2],[2,0]] shows row-by-row satisfaction need not have a single good row, while a mixture meets both at 1. Sharpness of pruning factor in limit: all column cost concentrated on the low retained mass near 1−ε while removed weights are zero-cost.

## 3. Normalization, positivity and degree bounds

For positive initial interval lengths L_i and stack volumes v_i, put c_i=π'_i/L_i and V*=Σc_i v_i. Assume the source's uniform S-moderate bounds for L_i,v_i, reciprocals of L_i, positive proportions, and the retained size/count. Then c_i and reciprocal are uniformly S-moderate, since π'_i≥ε/k with k S-moderate. Product length for family U is Σc_i ℓ_i(U_i). The product's volume normalization divides by V*, and the difference of endpoint proportions is Σc_i L_i/V*=1/V*. Thus slicing by this positive difference exactly cancels volume normalization. This algebra verifies why using π'_i rather than c_i in the product would generally be wrong: L=(1,2), π'=(1/2,1/2) would then induce sliced relative weights (1/3,2/3), not (1/2,1/2). All algebra applies equally to degree increments by additivity. Faithfulness of weighted length follows componentwise for any legal family: each nonnegative component length ≤ product length/c_i, and reciprocal weight uniformly moderate. Conversely uniform component negligible bounds imply negligible weighted sum under moderate counts and weights. Product and Base/Full comparison also require actual legal operations over the common joint component index, not just numerical identities.

At each mesh slot let M_j=C_mesh t_j ν_j log(2/λ_j)+µ_jν_j >0, µ_j=t_j λ_j, C_mesh the positive mesh constant. By definition d_ij^+−d_ij^−=L_i M_j u_ij; sliced product degree at critical width is M_j Σπ'_i u_ij≤M_j C'/(1−ε). Since λ≤.56, λ/log(2/λ)≤.56/log(2/.56) (derivative positive); thus µν≤[.56/log(2/.56)]tν log(2/λ), giving uniform constant for the asserted upper bound on mesh constant term after subtracting µν. Lower bound follows from the one-sided slice construction, not from the upper estimate alone. At positive λ, λ log(2/λ)≤2/e on the whole positive domain by differentiation; use bounded thickness/frequency parameters for whole degree and length. Retained parameters must be F-moderate including reciprocal endpoints as required by Theorem 3.65; one cannot presume this for all points of the finer mesh. If ambient degree ≤B and every quotient Q has degree ≥−Aℓ(Q), then any subobject U has deg U=deg V−deg(V/U)≤B+Aℓ(V). Uniform F-moderate B,A,ℓ(V) gives uniform upper bound at H. It does not bound subdegrees below; coarsening may admit −∞. For a sliced semistable degree-zero section A/B, every subobject lifts to V⊂A with nonpositive degree in original Full section, and deg B=0 gives deg(V/B)≤0. The two endpoints' degree zero is necessary. Actual degree and quotient slope rules (Theorems 3.34, 3.40, [34] Thm.16.10/16.13) remain imported.

## 4. Same weights for register and sections; Ray laws and variable letters

At width a in component i, ambient interval length is aL_i with external-lane-normalized volume, by radix/endpoint compatibility. Normalize by L_i then mix with π'_i: Σπ'_i ℓ_i(U_i)/L_i=Σ c_i ℓ_i(U_i) exactly. For N lanes carrying different letters U_(h,i) between the endpoints, componentwise packed cuts have mean length N^−1Σ_h ℓ_i(U_(h,i)). With same mixture the section of width w has length w·N^−1Σ_hΣ_i c_i ℓ_i(U_(h,i)) for normalized one-lane letters. This is w times mean letter length, and same argument for any slot/branch subset uses its ambient length in place of w. The same formula for intersections with permuted leaves follows from packing preserves finite meets and permutations, see [34] 41182–41187, 41270–41282; meets/joins between endpoints descend to their quotient. Passing letters at strict T extend to sections by the synchronization lemma: [34] 41200–41233 uses height zero, submodularity/nonnegativity of height for meets/joins, radix/prefix extension, evaluation and length equality to identify joins. Since preimages and lower endpoint have height zero, additivity gives degree zero at S. Distinct letters need not be invariant under arbitrary lane mixing; the spectator assertion of [34] 41189–41194 requires equality of the repeated letter on the mixed spectator lanes. Ordinary vector-space example: on two lanes pack (whole,zero); swapping lanes moves the cut. Do not replace this by a claim of arbitrary invariance. Common vertical scalar/branch projector actions are within each applicable copy.

The Ray certificate passes with these same weights provided the component tests were jointly legal and uniformly valid: squared distances linear in joint masses, so for common target z and tolerance η, average lower/upper bounds (z−η)_+² and (z+η)². For Gaussian target common to all components, mix approximate couplings with their same Gaussian marginal, yielding W2²≤Σπ'_i(W2_i²+ε_i) before letting ε_i decrease. Different Gaussian targets cannot be mixed and treated as the original target. Correction of internal mass representatives requires uniform error across all cells/labels/components (audit 148); one can bound perturbation on score grid diameter R by W2≤R sqrt(TV) via common-mass coupling, TV=half L1 difference. All e5-negligible errors remain Deep-negligible since Deep=e2 and e5 dominates its powers. This is preservation, not independent construction of any passing Ray certificate.

## 5. Shared execution and trimming

Scale arithmetic: b=ceil(n/log 2), hence 0≤b log 2/n−1<log 2/n, negligible at T=e17 because log n∼(log d)^100. log b is Tiny and b exceeds all standard powers of Deep=e2. A digit interval of width a therefore has section width a with discrepancy ≤a log 2/n, T-negligible for F-moderate a; width and tuple arity must be uniformly F-moderate to transfer this bound. Coarsening from T to Deep to g=e_.2 preserves negligible errors on retained moderate quantities. No claim that arbitrarily large arrays can be transported merely by shrinking scales.

For integral vertical matrix cost x=n^−1 log^+ max_σ||σ(A)||∞ (zero matrix cost zero), expand integral basis using Proposition 3.43. By hypothesis log max absolute basis entry of expanded matrix ≤nx+c_K for c_K with c_K/n<1 (c_K Tiny, n dominates), treating zero entries separately. With integer trim t_q > x+1 and t_q<a, nx+c_K≤nt_q≤bt_q log 2, so |entry|≤(2^b)^(t_q). Thus graph takes prefix a−t_q into width a under tape condition with C=0. The field/basis cost is independent of the number of external repetitions because block-diagonal repeated basis changes have the same row-sum norms; expansion must be integral and compatible with the same arrows. Existence of such t_q for every chosen graph is a hypothesis in Definition 3.64, not automatic if a too small.

Use actual component intervals with same quotient identifications at T; radix commutes with both endpoints, so quotient identifies binary packs and digit decompositions (direct sums of nested pairs exact). Natural leaf cuts identified at T by the previous step. Shears with 0,±1 coefficients act identically by regrouping external and basis axes. Trimmed graph on vertical side and tape is graph of same map with same domain prefix, so it's one relation. Projection/kernel at grading are local PP relations: respectively existentially project and impose zero first projection then retain remaining coordinates. Hence Unroll at T, conditional on legality, exactness, admissible units and Small depth, supplies one common execution, rather than comparing separately chosen potentially incompatible outputs. On restriction to S and descent to Deep, all wires retain legal relations simultaneously. For nonstandard depth this is categorical transport of a family of local relations; not external induction along gates. Need earlier nonduplicating trace comparison (audit 149) for legal uniqueness and trim budget.

On each wire w, if a-normalized section length equals trimmed tape length through g, and Theorem 3.50 gives 0≤ℓ_reg(w)−ℓ_tape(w)/a≤Σ_q t_q/a, then
0≤ℓ_reg(w)−ℓ_section(w)/a≤Σ_q t_q/a
through g. More generally if matching error ≤η in normalized length, bounds become −η≤difference≤Σ t_q/a+η. The comparison only concerns lengths, not equality of degrees of intermediate wires, and not arbitrary new subobjects of Full. Reusing an output more than once invalidates the nonduplicating budget, as earlier audit showed. The matrix clipping uses the exact same graph and prefix; a different graph of equal length is insufficient. This finishes the conditional inference in Theorem 3.65, but its genuine legal realizations, module synchronization, and antecedent Final construction have not been independently verified.

## 6. Exact finite controls

Standard-library Python. Exhaustive 3-row two-column nonnegative integer matrices with entries 0..3: dual lower-envelope extrema at endpoints or intersections, primal optimum from mixtures of at most two rows (proved support bound above). Exact equality and pruning checked. Also strengthened grid domination, weighted unit/letter normalization, integer toy trim bound. Finite controls, not an internal model or an elliptic-curve proof.

```python
from fractions import Fraction as F
from itertools import product,combinations
from math import ceil
counts=[0,0,0,0,0]
# exact two-column dual maximization and primal mixture with <=2 rows
rows=list(product(range(4),repeat=2))
for U in product(rows,repeat=3):
    qs={F(0),F(1)}
    for (a,b),(c,d) in combinations(U,2):
        den=a-b-c+d
        if den:
            q=F(d-b,den)
            if 0<=q<=1:qs.add(q)
    dual=max(min(q*a+(1-q)*b for a,b in U) for q in qs)
    cand=[]
    for i,j in product(range(3),repeat=2):
        a,b=U[i];c,d=U[j];ps={F(0),F(1)}
        den=a-c-b+d
        if den:
            p=F(d-c,den)
            if 0<=p<=1:ps.add(p)
        for p in ps:
            pi=[F(0)]*3;pi[i]+=p;pi[j]+=1-p
            cand.append((max(sum(pi[k]*U[k][l] for k in range(3)) for l in range(2)),pi))
    value,pi=min(cand)
    assert value==dual and sum(p>0 for p in pi)<=2
    counts[0]+=1
    mass=sum(p for p in pi if p>=F(1,4))
    assert mass>=F(1,2)
    for l in range(2):
        assert sum(p*U[k][l] for k,p in enumerate(pi) if p>=F(1,4))/mass<=2*value
    counts[1]+=1
# strengthened grid dominance for arbitrary rational distribution
for m in range(1,5):
    for Q in (m+1,2*m+1,3*m+1):
        for v in product(range(4),repeat=m):
            if not sum(v):continue
            q=[F(x,sum(v)) for x in v]
            a=[ceil((Q-m)*p) for p in q];assert sum(a)<=Q
            a[0]+=Q-sum(a)
            rho=[(F(x,Q)+F(1,m))/2 for x in a]
            assert sum(rho)==1 and all(r>=F(Q-m,2*Q)*p for r,p in zip(rho,q))
            counts[2]+=1
# mixture volume normalization, interval cut and lane means
for L1,L2,v1,v2,k,w in product(range(1,5),repeat=6):
    if v1<L1 or v2<L2:continue
    pi=(F(k,5),1-F(k,5));L=(L1,L2);v=(v1,v2)
    c=tuple(p/l for p,l in zip(pi,L));V=sum(x*y for x,y in zip(c,v))
    prop=sum(x*y for x,y in zip(c,L))/V
    assert prop==1/V
    # 2 lanes with relative cut fractions 1/3 and 2/3 in component 1;
    # and 1/5 and 4/5 in component 2
    x=((F(w*L1,3),F(w*L2,5)),(F(2*w*L1,3),F(4*w*L2,5)))
    sec=sum(sum(ci*xi for ci,xi in zip(c,row)) for row in x)/2
    tape=sum(sum(p*xi/li for p,xi,li in zip(pi,row,L)) for row in x)/2
    assert sec==tape==F(w,2)
    counts[3]+=1
# integer radix width and graph entry bound (n uses exact rational log2 units here)
for n,xnum,ck,t in product(range(1,10),range(10),range(10),range(1,10)):
    x=F(xnum,3)
    if t<=x+1 or ck>n:continue
    # integer n, base-2 log convention for this toy
    assert n*x+ck<=n*t
    counts[4]+=1
print(counts,sum(counts))
```

Observed (exit 0): [4096, 4096, 1008, 1600, 3672] 14472. Counts: minimax/support, pruning, grid, weighted normalization, trim inequalities; zero numerical rounding error, no Lean run.

## Disposition / next task

Proved finite grid improvement, independent convex feasibility derivation, optimal support ≤m, pruning and normalization bounds; reconstructed conditional common-interval matching, variable letters, scale arithmetic and one-execution trim comparison in BSD §3.7.1–2. Source dependencies located but their legal realization not independently established. No decisive contradiction found. Next §3.7.3 p.90 onward: increasing-path translation/length estimate, path degree upper-envelope penalty, exact attainment and compatibility of the query predicate (Theorem 3.26). All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No spending, publication or other repositories modified.
