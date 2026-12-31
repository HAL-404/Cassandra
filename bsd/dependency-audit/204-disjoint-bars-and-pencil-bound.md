# Audit 204 — disjoint arithmetic bars, quantitative local approximation, and pencil bound

2026-12-30 Central. Continued audit 203 at §7.5.7 pp.463–464 and §7.5.8 pp.464–465 of uploaded BSD candidate. Read charter, current research log and audit 203 first. Rechecked manuscript SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Also checked Def.7.33 pp.453–454, Prop.7.7 p.421, Lemma 3.11 pp.32–34 and cited basis bounds. Ordinary results below proved, generalized arithmetic applications conditional.

## 1. All-place approximation with a precise sufficient margin (ordinary number fields)

Let K be a number field of degree d, signature (r,s) with r+2s=d. Fix an integral basis e_i, use one complex coordinate per conjugate pair, and let C=max(1, (1/2) max over archimedean v of sum_i |σ_v(e_i)|). Every target vector in K_R=R^r×C^s differs from an algebraic integer by at most C in every embedding: express it in the real basis e_i of K_R and round coefficients to nearest integers, each error ≤1/2. Conjugate coordinates must be compatible (otherwise no such approximation is possible).

Given all finite local targets a_p integral almost everywhere and bounds ord_p(x−a_p)≥k_p, with k_p=0 almost everywhere, let I=product p^(k_p), a fractional ideal. The finite conditions define a nonempty coset x0+I in K. Proof: clear a common positive integer denominator making targets and I integral locally at every finite place. Outside finite exceptional set the congruences become mere integrality; at exceptional set the local residue rings O_{K_p}/p^m identify with O_K/p^m, and CRT gives a single integral numerator. Divide back. This is not arbitrary simultaneous exact equality at infinitely many completions.

For archimedean targets a_v with allowed absolute errors A_v>0, choose nonzero b∈I with |σ_v(b)|≤A_v/C. Existence sufficient by Minkowski: in ordinary Lebesgue measure on R^r×C^s the interval/disk product volume is 2^r π^s product(A_v/C)^(m_v), m_v=1 or 2; covolume(I)=2^(−s) sqrt(|disc K|) N(I). Thus strict volume criterion is
product A_v^(m_v) > C^d (2/π)^s sqrt(|disc K|) N(I).
Indeed 2^d 2^(−s)/2^r=2^s. We use the slightly stronger sufficient bound with (4/π)^s below, valid also s=0.
Choose z∈O_K approximating ((a_v−σ_v(x0))/σ_v(b))_v by rounding. Then x=x0+bz is in the same finite coset and satisfies all archimedean errors ≤A_v. Importantly bO_K⊂I, so rounding cannot spoil finite congruences.

Normalize logs by candidate n (not field degree d), take weights m_v/d at infinity and local degree weights at finite places; use ordinary extensions of |p|_p=p^−1. Let E_v bound the normalized log error; finite exponents chosen exactly, so sum finite weighted E_v=−log N(I)/(dn). Put A_v=exp(nE_v). A sufficient condition is
n deg(E) > log C + (1/2) log rd_K + (s/d) log(4/π),
where rd_K=|disc K|^(1/d). This stronger margin leaves explicit room for rounding and holds a fortiori with +1 slack. Thus the candidate's degree-at-least-one condition suffices if n dominates these log costs. Lemma 3.11 claims polynomial log bounds for degree, root discriminant and embedding singular values; its subsequent atlas bound by sub0 and the scale inequalities must be realized uniformly. The ordinary theorem provides exact error budgets; it does not itself prove that the nonstandard field and internal legal choice in [34] have these properties. For normalized error bounds outside value group one must round in the stricter direction and include the total loss in the sufficient margin. Counterexample to removing the margin entirely: K=Q, I=Z, a_infty=1/2, A_infty=1/3, and zero finite target with integral condition at all primes; no integer meets the archimedean bound. Positive divisor slack is substantive.

Historical source: MIT 18.785 Fall 2017 Lecture 14, Thm.14.11 (Minkowski), Prop.14.12 and Cor.14.13 (covolume normalized Haar measure, complex coordinates weighted by factor 2), https://math.mit.edu/classes/18.785/2017fa/LectureNotes14.pdf ; ordinary Lebesgue covolume is normalized Haar covolume divided by 2^s. CRT Stacks Tag 00DT https://stacks.math.columbia.edu/tag/00DT . These are pre-Dec-19 baseline dependencies; no change to baseline data.

## 2. Complementary scalar lifts for disjoint supports (conditional arithmetic application)

Write δ1,δ2≥0 disjoint place divisors and P_q≥0 a divisor supported over prime q=2 or 3. Target a_v=0 on supp δ1, a_v=1 on supp δ2, 0 elsewhere. Choose scalar a approximating target with normalized errors E=P_q−δ1−δ2; choose P_q so deg E≥1 after finite rounding. Put a'=1−a, so complementary exactly, not two independently approximated scalars.

At every place, |a| is bounded by |a−a_v| plus |a_v|; at finite places use max, at archimedean use ≤2 max. If δ1_v>0 then a_v=0 and a's bound E_v≤(P_q−δ1)_v; if δ1_v=0 then max(0,E_v)≤P_q,v when a_v=1, and otherwise E_v≤P_q,v. The same argument with a' and δ2 gives bounds P_q−δ2. Thus finite bounds exact, archimedean common extra log 2/n (weights sum one). If this is negligible at f, allowed by Def.7.33. Both heights are bounded by deg P_q + allowance via positive parts, so lie in k when deg P_q is moderate. Product formula handles scalar zero separately (zero map legal).

By candidate integral map rule (p.462), a and a' define maps from V(D'−P_q) to V(D'−δ1) and V(D'−δ2). Their sum is identity on underlying object and hence the respective inclusion into V(D'). Consequently A1+A2 contains P_q power sublattice in the heart. Repeat for both 2,3; if their sum has negligible colength, so does A1+A2. This is the formal logic of the disjoint support proof; ordinary CRT alone does not imply the 2/3 power assertion in this category.

## 3. Two-prime diagonal cancellation and clipping (conditional)

Let V be the target, A_2,A_3 the two power twists embedded in V, and K=ker(A_2⊕A_3→V) for the difference map. The underlying object K is diagonal. In the ordinary raw local lattice model, a modification only on first coordinate at prime 2 changes the degree on diagonal by exactly its full first-coordinate loss: the projection of the diagonal onto that coordinate is an isomorphism and its image in the corresponding local quotient is the entire quotient. Same at prime 3 on second coordinate. Disjoint prime supports ensure cross terms absent in the sum of local degree changes. This argument requires that the actual diagonal before modification maps onto these same local quotient objects, and that raw perturbations identify subobjects in common coordinates; underlying generic rank alone is not enough. Prop.7.7 and raw windows are precisely the unproved realization inputs.

Let raw change on diagonal be φ_K, on two copies φ_2,φ_3, with φ_K=φ_2+φ_3 at the respective cuts within error ε_loc. From audit 203, for any cut x, error in clipped degree perturbation ≤S/f [M_x+M_0], where S Lipschitz perturbation, M_x=max(U−b(x),U'−b'(x)) and similarly at 0, provided raw perturbations at zero vanish. In candidate these quantities are R-moderate and f must dominate every standard R power for negligible at R. If e_2,e_3,e_K are these error bounds and base diagonal degree equals original V by integral shear (common width) within ε_base, then by exactness in heart
L(V/(A_2+A_3))=d(V)−d(A_2)−d(A_3)+d(K)
≤ε_base+ε_loc+e_2+e_3+e_K.
Here rank zero, and all degrees refer to same normalization; sign bounded by absolute errors. If all bounds R-negligible, coker killed by R-strictification, and audit 203's equal total mass comparison kills kernel too. This makes the cancellation quantitative and does not assume a prior exact disjoint support rule (which would be circular). Pinned newer [34] commit 25d68c071b4859f800ddbe07a3d51f37830104d2 blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, lines 13588–13603 (competitor bounds) checked in audit 203; here applying it with three separate modifications. Actual legal modification windows remain independently unestablished.

For internal R-moderate list of pairwise disjoint δ_i with moderate total mass, apply pair rule successively to prefix sum and next divisor. Error in kernel/coker length of a composite map ≤sum of individual defects by the kernel/cokernel exact sequence of composition, so if uniformly R-negligible even after multiplying by the moderate list size, final map is iso in R-strict quotient. Uniformity must hold for all internal prefix indices, not merely each fixed standard prefix. Images of good cuts contained in sum of their reductions; mass formula and equal lengths make containment equality in faithful length quotient.

## 4. Transport on bars (formal reconstruction conditional on §2–3 and legality)

Write B(D,δ)=V(D)/V(D−δ). For an integral map of twists V(D)→V(D') given by a global multiplier with bound D'−D, it restricts to the smaller twists, hence induces map of quotients by functoriality. If two such maps differ by a multiplier bounded by D'−D−δ, their difference factors into the smaller target twist and their quotient maps are equal. This is a direct categorical argument, not a pointwise congruence assumption.

If positive change Δ supported away from δ, disjoint bar decomposition for δ+Δ identifies B(D,δ) with B(D+Δ,δ): in the total bar B(D+Δ,δ+Δ), the kernel of projection to B(D+Δ,Δ) is exactly B(D,δ) and projects isomorphically to B(D+Δ,δ). It is compatible with cut images by the same zero colength argument. Signed off-support changes reduce to zigzags through common upper twist, canonical maps by functoriality. If δ contains both distinguished primes, split off the part over 2 from the remainder; each part avoids one of the two primes.

For prescribed local multipliers on supp δ with upper log bound L=D'−D, approximate to depth L−δ there, choose target zero off supp δ and add sufficiently large P_q at a prime not meeting support. The finite/archimedean lemma §1 provides lift with common errors. Its total bound L+P_q plus negligible arch allowance: at each place sum target+error, finite nonarchimedean max, arch factor≤2. Maps induce quotient morphisms to B(D'+P_q,δ), which canonically identifies with B(D',δ). For two lifts compare after common enlargement: difference on support bounded by L−δ plus log2/n, elsewhere by global integrality (δ zero). Thus they give same quotient map. For composition local unit bounds L1,L2 and depth δ, if lifts α,β differ from local data α0,β0 by errors E1≤L1−δ and E2≤L2−δ, product error αβ−α0β0=(α−α0)β+α0(β−β0) has bound L1+L2−δ plus sum of allowances and log2/n at infinity. Shift target/source along common enlargement off support, showing product lifts give composition. Inverses for local units give identity by this comparison. For local scalar correction independent of spectral index, preservation of k-invariant cuts requires that the chosen lift belongs to k and unit inverse has admissible bound; containment + equal mass yields equality of reduced cuts in faithful quotient. With many spectral entries, choose same margin/prime depth and legal witnesses (internal maximal heights, bounded arrays) or the argument is only pointwise. No proof of such uniform realization provided by ordinary approximation.

## 5. Pencil upper second difference (conditional §7.5.8)

Ordinary algebra: commuting invertible multipliers u,v on V make column (−v,u)^T injective, row (u,v) surjective, and column image equals row kernel (solve first coordinate using v^−1). For any cut U, I=uU+vU, K_U=v^−1U∩u^−1U. Let a(U)=ℓU−ℓ(U∩(v/u)U). Modular rank and invertibility imply ℓ(I)=ℓU+a(U), ℓ(K_U)=ℓU−a(U). (For latter multiply by v or u and use invariance of intersection lengths.) Both transformations preserve nesting. The column's kernel equality needs commutation; arbitrary noncommuting multipliers may fail row∘column=0.

Now candidate bounds u,v by D'=Arch(t), t=hhat(z)/(2n). The row map V⊕V→V(D') has rank-zero cokernel. Lemma 3.19 claims Bézout coefficients with extra allowances supported over 2 or 3, implying row image contains both power sublattices of depth 2t rounded up. Using §3 gives R-negligible cokernel length e≥0. The induced kernel bundle K of the row has d(K)=2d(V)−d(V(D'))+e. The comparison twist formula gives d(K)−d(V(−D'))=e+ε_tw, with |ε_tw| negligible at R, and column integral hence inverse pole ≤e+|ε_tw| by [34] graph-reversal identity. Applying integral cut inequality to U⊕U under row and inverse column on row kernel gives d_tw(I)+d_tw(K_U)≥2d(U)−e−|ε_tw|. Use twist rule on I and K_U, with further combined error ε_cut. Their opposite twist contributions sum to t(ℓI−ℓK_U)=2ta(U). Thus d(I)+d(K_U)≥2d(U)−2ta(U)−e−|ε_tw|−|ε_cut|.

On cap [−B,B] integrate over score intervals; if uniform total cut error ε, integral error ≤2Bε, plus ≤B times the absolute whole-degree discrepancy from score origin (for signed scores). Whole-degree discrepancy negligible by above row/column calculation. Uniformity at R and B≪R with power gap sufficient. The integrated a(U) equals d1(F,(v/u)F)/2=2η(J_l(F)+o(1)) on simultaneous recovery from audit 202. Need ηt moderate with finite standard part, so multiplying o(1) by ηt remains o(1); not enough merely t R-moderate. On each cut image contains uU and K_U contained in v^−1U, and rank difference equals a(U); hence respective d1 distances to translated flags equal integrated a(U), and d²≤2B d1=o(1). Gate cancellation from §7.5.5 identifies these translates with opposite insertions for the same parameter (conditional on arithmetic gate comparison). Thus standard-part relaxed heights satisfy candidate (7.8):
h_(z l^T)(F)+h_(−z l^T)(F) ≤2h(F)+2|z|² J_l(F).
Factor checked: 2t×2η=2η hhat(z)/n, whose standard part is 2|z|². Upper bound alone is not quadratic equality or lower barycenter inequality. With each height nonnegative it establishes shifted heights finite when all conditions hold; commute with energy test and invariant k cuts, hence regularity. Additive action still requires gate cancellation with legal inverse multipliers. Uniform good-cut property of rounded mesh (all nonzero weights bounded below and degree upper bounds) and arithmetic nonvanishing/Bézout identities remain hypotheses, not independently validated here.

## 6. Exact bounded tests

8,748 ordinary rational CRT+archimedean lattice rounding examples with denominators 1,2,3,6; 6,480 disjoint finite/archimedean complementary scalar examples (including enlargement at 2 or 3 even if it meets finite support); 11,460 finite CRT transport/composition cases; 90 commuting pencil cases on F2². Total 26,778 parameter cases. Exact integers/rationals; no floating error, Lean not run. Ordinary toy models only, no security targets.

```python
from itertools import product
from fractions import Fraction as F
from math import gcd,lcm
# Ordinary Q simultaneous finite congruences and archimedean interval.
def crt(res,mods):
    x,M=0,1
    for r,m in zip(res,mods):
        if m==1:continue
        x+=M*((r-x)*pow(M,-1,m)%m)
        M*=m
    return x,M
approx=0
for den,exps,rs,target in product((1,2,3,6),product(range(1,4),repeat=3),product(range(-1,2),repeat=3),(F(-7,3),F(0),F(5,7))):
    # x = numerator/den, finite coset x-r_i/den at p^e/den
    mods=[p**e for p,e in zip((2,3,5),exps)]
    x0,M=crt(rs,mods)
    j=F(M,den)
    t=F(x0,den)
    z=(target-t)/j
    k=(2*z.numerator+z.denominator)//(2*z.denominator)
    x=t+k*j
    assert abs(x-target)<=j/2
    assert all((x*den-r)%m==0 for r,m in zip(rs,mods))
    approx+=1
# Complementary scalars with disjoint finite supports and possibly one archimedean support.
split=0
for assignment,exps,q,side,depth in product(product((0,1,2),repeat=3),product((1,2),repeat=3),(2,3),(0,1,2),range(5)):
    m1=m2=1
    for p,i,e in zip((2,3,5),assignment,exps):
        if i==1:m1*=p**e
        if i==2:m2*=p**e
    assert gcd(m1,m2)==1
    M=m1*m2
    Q=1
    while Q<M*2**depth:Q*=q
    x0,_=crt((0,Q),(m1,m2))
    x=x0 if side!=2 else Q-((Q-x0)%M)
    a=F(x,Q);b=1-a
    assert a+b==1 and x%m1==0 and (Q-x)%m2==0
    assert 0<=a<=1 and 0<=b<=1
    if side==1:assert a<=F(1,2**depth)
    if side==2:assert b<=F(1,2**depth)
    split+=1
# Coprime enlargement transports a residue: different lifts agree, composition.
transport=0
for q,m,e in product((2,3),range(2,22),range(1,4)):
    if gcd(q,m)!=1:continue
    Q=q**e
    for a,b in product(range(m),repeat=2):
        A,_=crt((a,0),(m,Q));B,_=crt((b,1),(m,Q))
        assert (A*B)%m==a*b%m
        assert ((A+m)*(B-m))%m==a*b%m
        transport+=1
print("approximation",approx,"complement lifts",split,"transport",transport,"total",approx+split+transport)
# Ordinary commuting pencil on F2^2; rank gain equals rank loss.
V=frozenset(range(4))
subs=[frozenset({0}),V]+[frozenset({0,i}) for i in (1,2,3)]
maps=[(0,a,b,a^b) for a,b in product(range(4),repeat=2) if a and b and a!=b]
def im(a,U):return frozenset(a[x] for x in U)
def dim(U):return len(U).bit_length()-1
pencil=0
for u,v,U in product(maps,maps,subs):
    if tuple(u[v[x]] for x in V)!=tuple(v[u[x]] for x in V):continue
    I=frozenset(x^y for x in im(u,U) for y in im(v,U))
    K=frozenset(x for x in V if u[x] in U and v[x] in U)
    gain=dim(I)-dim(U)
    assert gain==dim(U)-dim(K)
    assert all(u[v[x]]^v[u[x]]==0 for x in V)
    assert len(I)*len(K)==len(U)**2
    pencil+=1
print("pencil",pencil,"all",approx+split+transport+pencil)
```

## 7. Disposition

Ordinary simultaneous approximation with explicit sufficient margin, complementary scalar and quotient transport identities, and pencil length balance proved. Reconstructed conditional arithmetic disjoint support and upper second difference (7.8), local rank/degree error budgets identified. Actual generalized-category window realization and legal internal simultaneous lifts remain unestablished. Next §7.5.9 pp.465 onward: lower bound (7.7), division packets Def.7.42, collision masses and overlaps, core evaluation and random interpolation; verify Lemmas 3.21, 3.23 and canonical-height parallelogram before using them. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD still independently unestablished; no decisive global contradiction. Historical baseline unchanged.
