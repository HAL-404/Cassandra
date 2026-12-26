# Audit 085 — Saturation along the terminal digit and a direct Witt defect-ideal argument

Date: 2026-12-25 (Central). Read charter, current research log and complete audit 084 first. Starting main d3273bdb30464629830d9a21fa6649505b00c742; verified private visibility. **Conditional reconstruction in the candidate's geometry, new algebraic implications, exact finite tests.** No Lean kernel run (lean/lake not installed).

## Provenance

Uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf SHA-256 unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is an audit of a digit dependency of the candidate universal rank claim, not a proof of Theorem 1.1.

Historical baseline (pre-2026-12-19), distinct from candidate and not modified:
- J. Cuntz and C. Deninger, *An alternative to Witt vectors*, arXiv:1311.2774v2, 18 Dec 2013, §2 p. 2 (monoid algebra and additive generators of I), Proposition 5 p. 5 (p-ring lift, perfect residue algebra), **Corollary 7 p. 6** (for a perfect F_p-algebra K, ZK/I^n ≅ W_n(K), preserving Teichmüller representatives). Checked the original PDF https://arxiv.org/pdf/1311.2774 . The corollary, not an unrestricted strict-p-ring lifting principle for arbitrary noncommutative rings, gives the alternative below.
- C. Davis and K. S. Kedlaya, *On the Witt vector Frobenius*, §1 Definition 1.1, p. 2, https://pure.mpg.de/rest/items/item_3120809_1/component/file_3120811/content ; and K. S. Kedlaya, Math 201A Winter 2010 notes Theorem 6.6, p. 16, https://kskedlaya.org/math201a-win10/math201a.pdf . Checked functoriality and ghost polynomial formula (ring homomorphisms), Teichmüller multiplicativity and V/F identities. The finite tests use the length-two formulas also given in Cuntz–Deninger Proposition 8, p. 7.

New-claim source pinned lsernau/abc-lean commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- src/New/ModP/SpectralMeasure/Laws.lean blob 1685cddcb6af7be048cf78162816147749bc1d7a lines 150–185.
- src/New/ModP/Saturation/Least.lean blob f3e610e7e78b552259c163c4084d1e211dca61f5 lines 117–168; PencilFibre.lean blob 5535232e4bca78b8a9e83700b3a97c9ddf0ee4a5 lines 230–237.
- src/New/ModP/SpectralMeasure/Orbit/Characters.lean blob 5b7b2e49c628a60be7b243d2637e3a99a8c52a62 lines 47–166; Orbit/Subspaces.lean blob 92f9cc5725485375e51219751e33a9e5593f51e6 lines 305–451; Orbit/Lines.lean blob df1dcc0b2f661bf5eb78f4d7fea551e698eeee42 lines 64–246.
- src/New/Foundations/RankModule/Points.lean blob 448db7abb501f35e34049f32a81e04b009414784 lines 226–end; RankModule/Dimension.lean blob afc3c13ec12271e1ab06e1e26d5e99e3e915fda0.
- src/New/ModP/SpectralMeasure/Orbit/Diagonal.lean blob 7e0a9e851ded0b14f454ca927f9a595398e0ee59 lines 41–176; Orbit/Scalars.lean blob 5f1b22d6ae2daa18555ebad7aa3920e9d0fc3386 lines 57–185.
- src/Lib/WittVector/UniversalProperty.lean blob 7cfa8c9f7cd57e7a6ee4541a051a31e4bbfb2bb7 lines 23–117.

## 1. Saturated terminal profile: exact projected saturation

Assume earlier candidate cone/arc/step interfaces, least saturation C monotone along homomorphisms (Least 135), f≤Cf≤pf, C(p^j f)=p^j Cf (Least 149), and C(CY)=CY if p⋆Y=0 (PencilFibre 230). Fix n≥1, p prime, h>0 and spectral measure of audit 084. Let R=Z/p^n and π=p^(n−1), ζ(a) digit family; restrictions act contravariantly on finite-group maps. Let γ be bounded nonnegative measurable with γ(μ)=0 or hμ on the period (a.e. suffices by 084; the source requests pointwise everywhere). Take U={γ>0}, Y=E_n(U)∧T_1. The positive steps of CY have form E_n({hμ≥θ})∧Y. On U the weight is hμ; outside U it is zero, so these agree with the steps of c=ζ(γ,0,0,...). Uniqueness by positive steps gives CY=c, hence Cc=c. For a.e. hypothesis use measurable bounded representative γ(μ)=hμ on U∩period where equality holds and 0 elsewhere, giving the same digit family.

By p-power covariance the same fixedness holds with γ replaced by p^jγ for every integer j (negative j by applying the nonnegative identity to p^jγ). This only proves fixedness of the *one-digit* family, not Cζ(γ,γ,...) = ζ(γ,γ,...) for n>1.

**Projection sandwich:** for any self-absorbing f and homomorphism g with restrict R_g f self-absorbing, f≤Cf gives R_g f≤R_g Cf. The defining absorption f≤_g R_g f and Least 135 give Cf≤_g C(R_g f), i.e. R_g Cf≤C(R_g f). If R_g f is fixed by C then both inequalities are equalities. Apply to g=π and an arbitrary antitone profile a whose final relevant digit a_(n−1) is γ as above (including a common p-power scale). Audit 084's exact shift gives R_π ζ(a)=c. Therefore R_π Cζ(a)=c exactly. This generalizes Laws 159–185, where all digit weights equal γ; its LeAlong conclusion follows since c≤ζ(a). The extension to mixed earlier digits does not assert that their saturation is known. The case n=1 yields actual fixedness; n=0 excluded here and from the later scalar proof.

## 2. Candidate module and line interfaces

Characters 91–107 packages self-absorbing families below the uniform tuple weight T into a valued module: hom matrices M act by the transpose-direction finite-group map d↦d M; closure under addition/negation comes from absorption, composition reverses the finite-group directions, relative join and meet have their universal properties, and v is mass against 1. Source strict valuation uses eq_of_le_of_inner_one_le, not ordinary cardinality. The representation in RankModule.Points is an additional structural dependency: compatible rows over chains of covers, quotient by rows belonging to every unary object, with exact pointwise image/meet preservation. Points 237–253 proves matrix-map detection via witnesses extended to covers, 294–307 checks that null representatives do not change membership, 318–323 gives injectivity and 358–end exact hom/meet/join interpretations. This run uses those theorems conditionally; it does not independently establish the cover-extension machinery. In particular not every submodule of the resulting carrier is represented, and the carrier is not the finite group of ordinary characters.

For X the represented carrier and c∈R, graph L_c={(u,cu):u∈X} has family V(E_0+cE_1) with V=ζ(δ,δ,...); the dual map is onto because its first coefficient is 1. Lines 138–158 matches orbit map N_t L_c to the HN fibre at t of the triple (L_0,L_c,L_infty) after adding/canceling a uniform weight ρ≥δ. This uses splitting of T and the complementary profile and the HN additivity of a split common summand, not linearity of arbitrary cone sums. Lines 165–178 yields the reflection (u,v)↦(u,cu−v) sending N_t L_c into N_s L_c for s+t=1, both nonzero. Reflection in both directions gives equality since the transformation is involutive.

Lines 190–218: if CV≤_c V, saturation of the p+1 marked lines with slopes a c and infinity follows by monotonicity in the absorbing term. The three-point fibre at 1 lies below the full marked fibre p V(E_0+c E_1) ∔ V(E_1), by HN marked-point monotonicity. Translating E by (−cD,D) fixes the first term and the second is absorbed by V(D). Thus the HN fibre is absorbed along this translation by V. The identity at t=1, after adding complementary profile and canceling ρ1, gives that J(u,v)=v−cu kills N_1 L_c; hence N_1 L_c≤L_c. Dimension preservation of N and strict valuation give equality. This reconstructs hasOrbit_line conditional on the HN, splitting, representation and cancellation interfaces. Combining §1 for c=π supplies the starting orbit, including uniformly scaled profiles as in Scalars 159.

## 3. Diagonal orbit: exact algebra and degree

Use notation Λ_d={(a,a):p^d a=0}. By audit 084 and exact representation, X[p^k]=p^(n−k)X for 0≤k≤n: image of p^(n−k) on all-digit family equals first-k-digit kernel. This is a torsion equality on elements, not a proof of a chosen basis. The graded image diag(π,1) of L_π equals Λ_1. Candidate HasOrbit.ker (Diagonal 53–67) follows by writing every row of a matrix equation in two sides with degrees 0 and q: on its kernel the common value must be killed by p^d, so that kernel is the intersection of graded preimages of Λ_d. This uses graded preimage and finite-meet preservation in Subspaces.

To pass from Λ_(d+1) with degrees (0,q) to Λ_(d+2) with (0,pq), take the kernel in coordinates (s;a_0,...,a_p) of the three types of rows:
p^(d+2)s=0; (p+1)s−Σ a_i=0; p(s−a_i)=0 (all i).
For each i, assign degree zero to s,a_i and q to the others. On the kernel, p^(d+1)a_i=p^(d+1)s. The coefficient sum on s,a_i is divisible by p in each row: p^(d+2), p, and either 0 or p. Thus the degree-zero partial row is killed by p^(d+1). HasOrbit.ker applies. Add the p+1 gradings: s has degree 0 and each a_i occurs p times with degree q, giving pq. On the graded diagonal preimage where all a_i=a, the last two equations imply (p+1)(s−a)=p(s−a)=0 and hence s=a; the remaining condition is p^(d+2)s=0. This proves the induction exactly over R, including p=2; no division by p.

Starting at Λ_1, after n−1 steps Λ_n is the diagonal with degrees (0,p^(n−1)), one more step gives degree p^n as used in Scalars. The source does not imply that *all* subspaces have an orbit under (0,1); at this stage only specified graded operations and relevant diagonals. Full orbit group composition on fixed points uses Subspaces 434–451 (conditional).

## 4. Relation-to-graph and uniform mixed defect nilpotence

For the diagonal at degrees (0,p^n), Scalars 74–94 expresses other subspace orbits via coordinate relations Γ_t=N_t Δ. These are R-submodules of X² by representation; graded inverse images, intersections and projections give the coordinate relation description. Composition from the orbit law gives Γ_s∘Γ_t=Γ_(st), Γ_1=Δ. A relation with two-sided inverse is a graph of an invertible map: Γ_(t^-1)∘Γ_t=Δ gives existence of an output b for each a and inverse relatedness; if b' is another output, compose from b back to a then to b' to conclude b=b' by the opposite diagonal identity. A subgroup graph gives additivity, hence R-linearity over Z/p^n. Thus obtain a unital multiplicative f:K^×→End_R(X), K=algebraic closure of F_p.

Reflection of the L_π orbit at parameters t^(p^n), s^(p^n) gives f(s)πa=πa−f(t)πa for nonzero s,t with s+t=1 (Frobenius preserves the sum). Therefore normalized defects G_(s,t)=f(s)+f(t)−1 annihilate πX=X[p]. This is stronger than the individual nilpotence statement G^n=0 in Scalars 129–153.

**New mixed-defect lemma:** write X_j=X[p^j] (X_0=0, X_n=X). If R-linear g annihilates X_1, then g(X_j)⊆X_(j−1) for every 1≤j≤n, since p^(j−1)g(x)=g(p^(j−1)x)=0. The set J of such endomorphisms is a two-sided ideal of End_R(X), as all R-linear endomorphisms preserve X_1. Any product of n elements of J is zero by lowering the filtration, even if they do not commute. Thus J^n=0 and p·id∈J. This proof uses only annihilation and p^n torsion, not module freeness once annihilation has been established. It bounds mixed products, not just powers of one defect.

## 5. Alternative Witt extension directly from the defect ideal

Extend f by f(0)=0, still multiplicative and unital. For a,b∈K write D(a,b)=f(a)+f(b)−f(a+b). If one is zero then D=0. If both nonzero and a+b≠0, D(a,b)=f(a+b)G_(a/(a+b),b/(a+b)), hence belongs to J. For a+b=0 choose c outside {0,−a} (K infinite). The identity
D(a,b)=D(c,a)+D(c+a,b)−D(c,a+b)
reduces to nonzero-sum cases; the last term is zero. Thus every additive defect lies in J.

Let A⊆End_R(X) be the unital subring generated by f(K^×); it is commutative because the group K^× is abelian and f multiplicative. In the ordinary monoid ring ZK (including basis element [0], not identified with zero), let I=ker(ZK→K). The generators [a]+[b]−[a+b] generate I as an additive group: imposing these relations makes a↦[a] additive (and [0]=0 from a=b=0), and multiplicative by the monoid ring, so the resulting quotient is exactly K. The map ZK→A given [a]↦f(a) is a unital ring map; its I-image lies in J∩A and hence I^n maps to zero. Cuntz–Deninger Corollary 7, checked for perfect K, identifies ZK/I^n with W_n(K), preserving [a]. Therefore f extends uniquely to W_n(K)→A⊆End_R(X), and composing with W(K)→W_n(K) gives the desired full Witt ring action. Uniqueness among unital maps from W(K) with those Teichmüller values follows because p^n=0 in target, W(K)/p^n=W_n(K) for perfect K, and the monoid-ring images generate. This alternative is stronger in hypothesis on mixed defects than the generic UniversalProperty theorem, but precisely available from the candidate reflection and freeness. It avoids the two Frobenius-root adjustments in that source. No assumption of commutativity of the whole endomorphism ring is made.

Independent check of original ghost proof: in a commutative ring A with p^n=0, w_(n−1)(a)=Σ_{i=0}^{n−1}p^i a_i^(p^(n−1−i)) depends only on a_i mod p. Indeed a≡b mod p^m, m≥1, implies a^p≡b^p mod p^(m+1) by binomial expansion (including p=2). Iteration gives a_i^(p^(n−1−i))≡b_i^(p^(n−1−i)) mod p^(n−i). Multiplication by p^i gives equality mod p^n. Thus the ghost ring homomorphism descends through the surjective coordinatewise W(A)→W(A/p), carrying [a mod p] to a^(p^(n−1)). Source uses the n-th ghost, also valid but one index larger. If merely individual normalized defects are n-nilpotent, choose r least nonnegative with p^r≥n; the mod-p multiplicative map f(t)^(p^r) is additive on normalized sums by Frobenius; scaling and auxiliary c extends additivity to all K. Compose Witt functor of this map with the (n−1)-st ghost and precompose with inverse Frobenius^(r+n−1) on perfect K. Output on [t] is f(t). This verifies a more economical independent generic construction, and does not need uniform mixed ideal nilpotence. Do not infer the latter from individual nilpotence alone in an infinitely generated commutative ring. Both arguments require classical Witt vectors and perfectness, not injectivity of the ghost map on a torsion ring.

## 6. Exact finite checks

Ordinary arithmetic toy models only. Exhaustively test diagonal partial rows of §3 for p=2,n≤4; p=3,n≤3; p=5,n≤2; enumerate all allowed offsets in p-torsion (last forced). Verify graded-diagonal pullback independently for all pairs. Test coordinate ghost congruences mod p^n in the same toy rings. Check length-two Witt addition and multiplication via W_2(F_{p²}) and an unramified quadratic quotient of (Z/p²)[x] for p=2,3; Teichmüller representative is a lift raised to p², inverse Frobenius on F_{p²} is p-th power. Results: 8,308,872 partial-row checks (repeated row evaluations, not independent models), 4,885 diagonal preimage checks, 1,667 ghost congruence checks, and 6,817 ordered Witt pair checks (each addition and multiplication); all passed. No testing of security targets or cryptographic keys.

```python
from itertools import product
from math import comb

rows=diag=ghost=0
for p,N in ((2,4),(3,3),(5,2)):
    for n in range(1,N+1):
        q=p**n
        for d in range(n):
            for s in range(q):
                if pow(p,d+2)*s%q: continue
                # Enumerate the first p of p+1 torsion offsets; last is forced.
                for b in product(range(p),repeat=p):
                    offsets=b+((-sum(b))%p,)
                    a=[(s+p**(n-1)*t)%q for t in offsets]
                    assert ((p+1)*s-sum(a))%q==0
                    assert all(p*(s-t)%q==0 for t in a)
                    # Each row of C restricted to s and one a_i is p^(d+1)-killed.
                    for i in range(p+1):
                        partial=[p**(d+2)*s,(p+1)*s-a[i]]
                        partial += [p*s-(p*a[i] if j==i else 0) for j in range(p+1)]
                        assert all(p**(d+1)*z%q==0 for z in partial)
                        rows+=len(partial)
            for s,a in product(range(q),repeat=2):
                lhs=(p**(d+2)*s%q==0 and (p+1)*(s-a)%q==0 and p*(s-a)%q==0)
                rhs=(s==a and p**(d+2)*s%q==0)
                assert lhs==rhs
                diag+=1
        # w_{n-1} depends only on coordinates mod p, tested one coordinate at a time.
        for i in range(n):
            for a,b in product(range(q),repeat=2):
                if (a-b)%p==0:
                    assert p**i*(pow(a,p**(n-1-i),q)-pow(b,p**(n-1-i),q))%q==0
                    ghost+=1

# Ordinary W_2(F_{p^2}) via an unramified quadratic ring, p=2 (x²+x+1), p=3 (x²+1).
witt=0
for p,B in ((2,1),(3,0)):
    P=p*p
    def add(a,b,m): return tuple((x+y)%m for x,y in zip(a,b))
    def sc(k,a,m): return tuple(k*x%m for x in a)
    def mul(a,b,m):
        u,v=a; x,y=b
        return ((u*x-v*y)%m,(u*y+v*x-B*v*y)%m)
    def pw(a,k,m):
        z=(1,0)
        while k:
            if k%2:z=mul(z,a,m)
            a=mul(a,a,m);k//=2
        return z
    F=list(product(range(p),repeat=2))
    def lift(a):return pw(a,P,P)
    def image(w):
        # W_2 coordinates (a,b) mean [a]+V[b]=[a]+p[b^(1/p)].
        return add(lift(w[0]),sc(p,lift(pw(w[1],p,p)),P),P)
    def ws(w,z):
        a,b=w;c,d=z
        carry=(0,0)
        for j in range(1,p):
            carry=add(carry,sc(comb(p,j)//p,mul(pw(a,j,p),pw(c,p-j,p),p),p),p)
        return add(a,c,p),add(add(b,d,p),sc(-1,carry,p),p)
    def wm(w,z):
        a,b=w;c,d=z
        return mul(a,c,p),add(mul(pw(a,p,p),d,p),mul(pw(c,p,p),b,p),p)
    W=list(product(F,repeat=2))
    assert len({image(w) for w in W})==P*P
    for w,z in product(W,repeat=2):
        assert image(ws(w,z))==add(image(w),image(z),P)
        assert image(wm(w,z))==mul(image(w),image(z),P)
        witt+=1
print('diagonal partial rows, diagonal preimages, ghost congruences, Witt pair checks:',rows,diag,ghost,witt)
```

## Disposition and next task

The terminal-digit saturation projection, diagonal induction, relation-to-graph deduction and Witt extension are reconstructed conditional on the listed geometry and representation interfaces. The stronger mixed defect ideal and its direct monoid ring factorization provide a genuinely separate algebraic route; the classical finite-ring test is not a verification of the candidate Gaussian carrier. No Lean kernel build, no proof of non-tree seed, ERH or BSD rank equality, and no decisive global gap found. Next audit: Subspaces/Splitting and the exact HN orbit composition required in Scalars, especially the passage from pointwise filtration orbits back into the centered family and graded transport; then OsculatingCurve Taylor profiles/degree. Historical baseline unchanged.
