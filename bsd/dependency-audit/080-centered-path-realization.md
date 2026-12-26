# 080 — Centered-path realization, orthogonality and a faster full-contact recovery estimate

2026-12-25 Central. Continuation of 079 from private main d98c81c90b5337ae5773642ff3f5c22e3497b07c. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (064a3bf6ac9aa0a96943a797926e1700d10817ce) and audit 079 (0c172ef098004b11ef169bcd7366ddeec5a8da2b). Re-extracted uploaded BSD manuscript, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Theorem 1.1 is rank equality, and text around extracted line 568 identifies [66, Theorem 5.8] and [67, Theorem 1.3]. The candidate studied here is an indirect arithmetic-tensor dependency, not an identification with the BSD manuscript's own filtration. No changes to pre-Dec-19 baseline.

## 1. Pinned sources and hypotheses

Candidate https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Paths relative to src, blob hashes and relevant lines:
- New/ModP/CenteredPoint/SelfSimilar.lean a9dc1d1ad21e764a129c295f4df960ff26f83e87, 66–124, 134–285, 313–399, 408–478.
- New/ModP/CenteredPoint/Main.lean 94b92518a2e47349c06bbdf1e6897a24e9e0339f, inner_copy_zero_copy_one_eq_zero, EntropyCone instance, DependsOnVar.mean_eq_zero, Additivity, CenteredFamily dilation.
- New/ModP/Saturation/HNFamily.lean 1865545bc12c119a3d7bbe7de9bce61073be94ce, fibre_hnFiltration_apply_of_isCentered, fibre_hnFiltration_apply_coneAdd, LeAlong.fibre_hnFiltration.
- Lib/Analysis/TensorPowerTrick.lean fc33ac935ff81ebb5fbb3ba3956659a03fd5f2c1, 112–138.
- New/Model/Gaussian/Model/Rotation.lean ee28c81ffe41503934a8cd1dc597d586e67c108d, 39–120; New/Model/Gaussian/Profile/Copies.lean b915fd3e81d9ad9dcf56780f2ede09c052688762, 206–234.
- New/ModP/Plane/Superadditivity.lean 64b63f9c99978f5d748c4e9b274885a9c00cc7b9, 138–186, 223–286.
- New/ModP/ParabolicBundle/HNFiltration/Frobenius.lean 1e8cc60292b2723f0d7a4cb2e0d52d99543e72cf, 93–110, 144–178, 205–213.
- New/ModP/ParabolicBundle/HNFiltration/FullContact.lean db949ff697e194b0368a953a3c2c6f9861375046, 41–151, 157–205.
- New/ModP/ParabolicBundle/HNFiltration/Basic.lean 5d928805f3ec2ac5f0e7046cea734053bb286289, 189–221, 264, 536–577; New/ModP/ParabolicBundle/LimitBundleFiltration.lean 2f4b47672c1dd35db2d0eaf509b22e2bb83b6825, 184–188.

Historical context checked separately: Imperial College M3P8 lecture notes 6, Finite Fields, §§2–3, Proposition 2.1, Corollary 3.3, https://www.ma.imperial.ac.uk/~dhelm/M3P8/notes6.pdf; Stanford finite fields handout p.3, https://web.stanford.edu/class/cs259c/lectures/finitefields.pdf. The Frobenius fixed-field statements here are elementary; those notes do not establish HN naturality. Fekete-type comparison is proved below without invoking a general continuity theorem.

Assume characteristic p prime, K algebraic closure of F_p, complete metric filtration cone with continuous scalar multiplication, sum, polarization and metric as in source, symmetry actions by isometries respecting sums and HN fibres, ray laws and base-copy orthogonality (Rotation), all-depth HN continuity and gradient inequalities, norm independence of fibre, and Frobenius pullback naturality. In particular the following is a reconstruction conditional on the plane superadditivity *and its equality clause*, not a new proof of that plane geometry. Do not assume the desired centered orthogonality or dilation theorem as premises. No Lean binary available.

## 2. Finite Frobenius and a strengthened scalar comparison lemma

Every finite set of projective points of K lies in P¹(F_{p^D}) for some D: each affine coordinate belongs to a finite extension, and D can be the lcm of their degrees. Infinity is fixed. Thus q=p^D fixes all points and every power q^j does too; at a finite fixed point b, X^q-b=(X-b)^q (unique preimage, full multiplicity), and the same statement in reciprocal coordinate holds at infinity. For the finite set of ALL nodes and evaluation points in one generated expression use the common D, independent of the continuous parameter c. The candidate uses p^(n!) to avoid naming D. Given HN pullback naturality, scaling the weights by q scales the fibre by q at these fixed points. A finite induction through rays, fixed nonnegative multiples, and HN fibres therefore gives x(q^j c)=q^j x(c) for every j≥1 and c≥0. This does not imply ordinary real scalar homogeneity of x.

Scalar lemma (direct, also allows errors): let g:[0,∞)→[0,∞) be finite and superadditive. Suppose for each fixed v>0 there is an unbounded sequence R, possibly depending on v, with g(Rv)≤R g(v)+E_R(v) and E_R(v)/R→0. Then g(v)=v g(1) for all v. Indeed g(0)=0 since g(0)+g(0)≤g(0). For d,v>0 put n=floor(Rv/d). Superadditivity and g(remainder)≥0 imply n g(d)≤g(Rv). As n≥Rv/d−1,
 (v/d)g(d)−g(v) ≤ [g(d)+E_R(v)]/R.
Let R→∞, obtaining g(d)/d≤g(v)/v. Swap d,v (using the separate scale sequence at d) to conclude equality. The displayed finite estimate quantifies the error, and requires no continuity or uniformity in v. In the original exact case, a single dilation q>1 with g(qv)≤qg(v) for every v suffices by iteration. If there are only checks at the anchor v=1, the conclusion is false: g(v)=floor(v) is nonnegative and superadditive with g(n)=n g(1) at all positive integers, but not linear. Superadditivity alone also admits g(v)=v². No extrapolation from finite samples of scaling.

## 3. No circularity in the conditional self-similarity induction

Let I_0,I_1 be copies and R_a the rotation for a=(a0,a1), a0²+a1²=1, nonnegative coordinates. Generated paths start with c F(profile), are closed under fixed multiples and HN fibres at unmarked points. Their cone sum is generated by the two-node HN identity (0,∞, evaluation at 1).

First establish cross-copy nonnegativity for ALL generated paths, without norm scaling: for a fixed test point u, if every symmetric ray has nonnegative inner product with u, an HN fibre does too by sum_inner_le_inner_fibre_hnFiltration. Fixed nonnegative scalar multiples preserve the sign. Applying this induction successively in each argument from base-copy orthogonality gives ⟨I_0 x(c),I_1 y(d)⟩≥0. This sign is a weaker claim than orthogonality and does not invoke the entropy cone instance.

Next use structural induction for self-similarity. Rays satisfy the rotation law, multiples preserve it. For y(c)=h(z_i(c)) at an unmarked point (h denotes fixed HN fibre), define w_{ji}=I_j z_i(a_j c). By naturality h(w_j)=I_j y(a_j c); by inductive rotation h(w_0∔w_1)=R_a y(c). The plane theorem 254–258 gives
 ‖y(c)‖²≥‖y(a0 c)‖²+‖y(a1 c)‖²+2Σ_{i,l}⟨w_{0i},w_{1l}⟩.
The last sum is nonnegative by the first induction. For s,t≥0 take c=sqrt(s+t), a=(sqrt(s/(s+t)),sqrt(t/(s+t))) when s+t>0 (zero case separately by any unit pair). Hence g(v)=‖y(sqrt(v))‖² is superadditive and nonnegative. The Frobenius argument gives exact scaling g(q² v)=q²g(v). Section 2 yields g(v)=v g(1). Thus both sides of the norm comparison excluding cross terms coincide, forcing all nonnegative cross terms to vanish. The plane equality clause (NOT merely the inequality) gives R_a y(c)=I_0 y(a0 c)∔I_1 y(a1 c). This establishes self-similarity for generated paths conditionally on the stated geometric input.

## 4. Polarization, closed paths and uniqueness

For generated paths x,y, their sum is generated, so polarizing the three squared-norm scaling identities yields
 ⟨x(c),y(c)⟩=c²⟨x(1),y(1)⟩,
 d(x(c),y(c))=c d(x(1),y(1)).
No bilinearity in a general cone was assumed: use the exact norm-of-sum identity and the metric identity. Pointwise closure preserves these equalities because evaluation, sum and metric are continuous; finite products of the generating sets are dense in products of their closures. For any u in the closure of generated values at 1, select x_n with d(x_n(1),u)≤2^(−n), possible by metric closure. Then for each c the values form a Cauchy sequence, by the distance identity. Completeness gives x(c), pointwise convergence gives centered path, x(1)=u. Explicitly d(x_n(c),x(c))≤c 2^(−n), uniformly on compact parameter intervals. Uniqueness follows by distance zero at 1. Conversely evaluation at 1 maps a closed-path limit into the closed value set. Completeness is necessary for this passage; bounded or Cauchy values alone are not a limit in an incomplete target. No claim that x(c)=c x(1); dilation changes the construction parameter, not simply the final filtration.

For u=x(1), v=y(1) generated, rotate at a=(1/sqrt(2),1/sqrt(2)) and c=sqrt(2). Inner product preservation and scaling give ⟨I_0u∔I_1u,I_0v∔I_1v⟩=2⟨u,v⟩. Cone inner-product superadditivity in each argument gives lower bound 2⟨u,v⟩+⟨I_0u,I_1v⟩+⟨I_0v,I_1u⟩. Each cross term is nonnegative by §3; hence each is zero. Continuous closure yields orthogonal copies for every centered point. Importantly no equality between a cone pairing and a Hilbert bilinear form is presumed.

## 5. From copies to independent variables and families

Any pair of finite-site variables satisfying the source Independent hypothesis (factors of a jointly uniform pair) has product joint law. On the finite common product of sites supporting the variables AND the copied variables, patterns have equal mass. The copied pair on disjoint sites has exactly the original joint law. For each joint label, the sets of patterns attaining it have equal cardinality, so choose a bijection cellwise and unite the bijections. It extends by identity on all other sites to a local permutation g moving the pair to their respective copies, in the action convention (inverse pullback if needed). This is a direct finite proof of the conjugacy underlying Copies 226–234.

To transfer this to a centered point u depending on Z: choose generated approximants w_n. A finite relabeling g_n agreeing with copy j on the union of the finite supports of Z and the expression for w_n satisfies g_n w_n=I_j w_n and g_n Z=g Z. Thus the stabilizer property gives g_n u=g u. By isometry,
 d(g u,I_j u) ≤ d(g_n u,g_n w_n)+d(I_j w_n,I_j u)=2 d(u,w_n)→0.
So the SAME g that moves the variables moves every centered dependent point to its copy. Copy orthogonality transfers by invariance; the family entropy-cone orthogonality is conditional on the remaining ray normalization and large-block splitting interface. The latter follows for finite generated expressions by opposite block pairs: their pairing with each ray cancels for a large support, same for fixed multiples, and sum-inner bound on the HN fibre implies nonnegative combined pairing, hence zero by oppositeness. Closure gives precisely closure of eventual splitting, not necessarily eventual exact splitting of every limit.

For families (values at uniform variables extended equivariantly), uniqueness of the centered path extends stabilizer invariance from c=1 to all c. It then defines equivariant dilation D_c, with D_1 identity, D_b D_c=D_{bc}, scaling all distances by c; multiplication of a fixed family by a nonnegative scalar commutes with D_c. The absorption equality at c=1 is an equality of two centered sums of paths, so uniqueness propagates it to each c. No assumption of reflexivity of LeAlong for arbitrary families.

## 6. New faster uniform recovery estimate and marked closure

In FullContact, let h be the HN of finitely many weights, N the number of finite marked points, r=‖h‖, Δ=h.degree (finite and nonnegative under source gradient premises). For an unmarked site s, the local contact theorem holds for any t≥0 with tN≤1+t, not only t=1/n. Set fixed t=1/max(1,N−1)>0. This satisfies the exact inequality for N=0,1 as well as N≥2. For integer jumps the source argument is: a section with value in H.step(a) has k-th jet in H.step(a−k(N−1)) by transversality, so after scaling by t its jet lies in (tH).step(ta−k) because t(N−1)≤1. It meets the new marked condition. Values then lie in the new fibre step at (1+t)a. Inclusion at the integer source breakpoints and equality of means imply the scaled fibre identity; Frobenius and continuity extend to real jumps. The second-order norm bound rearranges to t r²≤localParabolicDegree_s(t h(s),h). This reconstruction assumes the source transversality and section-to-step theorem, not just a generic filtration dimension count.

Pick m≥1 distinct unmarked points s_i (possible over K, excluding any prescribed finite set), weights v_i=h(s_i). Put η_m=(mt)^(-1) HN of t v_i at s_i. Then ‖v_i‖=r and the local contact bounds sum to parabolicDegree(h)≥mt r²−Δ for the new weights. The near-maximizer theorem Basic 572–577 gives
 d(h,η_m)² ≤ 2Δ/(mt) = 2Δ max(1,N−1)/m.
It follows directly from the gradient upper bound by pairing with the HN, norm of normalized mean ≤r, and the distance formula. This replaces the source's choice of n² nodes and weight 1/n giving 2Δ/n by fixed admissible weight with m=n² giving 2Δ max(1,N−1)/n². With a fixed N relative to n this is an asymptotically sharper squared-error bound, no uniform claim when N grows. Alternatively use m independent of n, giving O(m^(-1/2)) distance. The fibre map is 1-Lipschitz (LimitBundleFiltration 184); hence the same bound holds at EVERY evaluation point simultaneously, marked or unmarked. For Δ=0 the mean recovers h exactly (under these premises).

Robustness: if approximate inputs v_i' satisfy d(v_i',v_i)≤δ_i, the HN Lipschitz bound Basic 189–199, followed by scaling by 1/(mt), gives
 d(h,η_m') ≤ sqrt(2Δ max(1,N−1)/m) + (Σ δ_i)/m.
The same holds fibrewise. No dependence on the particular interpolation nodes. This quantitative statement is new in the audit; it is not an algorithm for supplying the exact input fibres, and does not establish Δ bounds for varying bundles.

Marked centered closure follows: if all original weights are centered, each unmarked v_i is centered by the definition and continuity. Choose s_i avoiding an arbitrary evaluation point s as well as the marked set. η_m(s) is then centered for every m by closure under unmarked HN and scalar multiplication; the estimate gives convergence to h(s). Thus h(s) is centered, including at marked points. Copies commute with h, so every pair of copied fibres is orthogonal by §4. The plane orthogonal-additivity theorem 266–286 then applies: at one unmarked point equality follows by the zero cross condition, all fibre norms coincide, and the source gradient test lower bounds the inner products of the combined fibre with the two constituent fibres by their squared norms. Together with Pythagoras and inner-product superadditivity this forces distance to their cone sum zero at each point. This argument uses the gradient test and cannot be inferred from pointwise norm equality alone. It transports to independent variables by §5, and to families by the equivariant definition (HNFamily). Thus the absorption-preservation identity for HN families is conditionally recovered.

## 7. Reproducible exact tests (non-security mathematics only)

```python
from itertools import product
from fractions import Fraction as F
from math import factorial, lcm
# Floor counterexample to scaling on the anchor alone, and comparison remainder.
nr=0
for a,b,c,d in product(range(1,11),repeat=4):
    x,y=F(a,b),F(c,d)
    g=lambda v:v.numerator//v.denominator
    assert g(x)+g(y)<=g(x+y)
    for R in (2,3,11):
        assert int(R*x/y)*g(y)<=g(R*x)
        nr+=1
assert g(F(1,2))!=F(1,2)*g(F(1))
print("floor/superadditivity comparisons",nr)
# Polynomial quotient arithmetic in F4, F8, F9.
def mul(x,y,p,f):
    d=len(f)
    c=[0]*(2*d-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):c[i+j]=(c[i+j]+a*b)%p
    for i in range(2*d-2,d-1,-1):
        k=c[i]
        for j,a in enumerate(f):c[i-d+j]=(c[i-d+j]-k*a)%p
    return tuple(c[:d])
def pw(x,n,p,f):
    r=(1,)+(0,)*(len(f)-1)
    while n:
        if n&1:r=mul(r,x,p,f)
        x=mul(x,x,p,f);n//=2
    return r
nf=0
for p,f in ((2,(1,1)),(2,(1,1,0)),(3,(1,0))):
    # x^2+x+1, x^3+x+1, x^2+1 irreducible by no roots.
    assert all((a**len(f)+sum(b*a**i for i,b in enumerate(f)))%p for a in range(p))
    d=len(f)
    for x in product(range(p),repeat=d):
        m=next(i for i in range(1,d+1) if pw(x,p**i,p,f)==x)
        for j in range(1,13):
            assert (pw(x,p**j,p,f)==x)==(j%m==0)
            nf+=1
        for n in range(d,5):
            assert pw(x,p**factorial(n),p,f)==x
            nf+=1
print("finite-field Frobenius cases",nf)
# Pair-law conjugacy on a finite common product space.
bits=list(product(range(2),repeat=2)); big=list(product(range(2),repeat=4))
funcs=list(product(range(2),repeat=4))
np=0
for f,g in product(funcs,repeat=2):
    old=[(f[bits.index(w[:2])],g[bits.index(w[:2])]) for w in big]
    if any(old.count((i,j))*len(big)!=sum(a==i for a,b in old)*sum(b==j for a,b in old) for i,j in bits):continue
    new=[(f[bits.index(w[::2])],g[bits.index(w[1::2])]) for w in big]
    perm={}
    for label in bits:
        A=[i for i,t in enumerate(old) if t==label]
        B=[i for i,t in enumerate(new) if t==label]
        assert len(A)==len(B)
        perm.update(zip(B,A))
    assert len(perm)==len(set(perm.values()))==len(big)
    assert all(old[perm[i]]==new[i] for i in range(len(big)))
    np+=1
print("independent Boolean pair conjugacies",np)
# Fixed contact weight and near-maximizer estimate in a Euclidean toy cone.
nc=0
for N in range(20):
    t=F(1,max(1,N-1))
    assert t*N<=1+t
    for m in range(1,21):
        for i,j in product(range(-4,5),repeat=2):
            x=(F(i,4),F(j,4)); y=(F(j,4),F(i,4))
            r2=max(sum(a*a for a in x),sum(b*b for b in y))
            e=m*t*(r2-sum(a*b for a,b in zip(x,y)))
            assert sum((a-b)**2 for a,b in zip(x,y))<=2*e/(m*t)
            nc+=1
print("contact-weight and near-maximizer examples",nc)
```

Observed stdout:
- floor/superadditivity comparisons 30000
- finite-field Frobenius cases 307
- independent Boolean pair conjugacies 84
- contact-weight and near-maximizer examples 32400

62,791 checked cases in total. The finite field examples verify elementary fixing properties, the conjugacy test checks all independent pairs of binary functions on two fair bits, the near-maximizer test uses rational Euclidean vectors only. These checks do not certify arbitrary rank-module HN inequalities or prove the geometric premises.

## 8. Status and next bounded obligation

Conditional PASS for the centered-path realization, uniqueness, copy orthogonality and centered closure argument, with an independent scalar stability lemma and a sharper fixed-contact recovery estimate. No kernel run. Remaining dependencies include plane inequality/equality and source transversality/naturality proofs if not already discharged at the requisite generality, and subsequent actual absorption/saturation and digit/spectral comparison. Next read Saturation.Basic, Family.Order and SpectralMeasure.Main; prioritize quantitative saturation bounds, digit decomposition and their compatibility without assuming self-absorption of arbitrary centered families. Non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap found. Historical baseline and manuscript unchanged.
