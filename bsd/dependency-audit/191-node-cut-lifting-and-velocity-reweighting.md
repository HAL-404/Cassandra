# Audit 191 — Node cut lifting and velocity reweighting

2026-12-30 (Central). Continuation of Audit 190. Target: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, printed pp.412–414, §6.5.3 through the node-law reweighting (before “Two independent layers”), and Lemma 3.87 pp.115–116. SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`, rechecked. Pre-Dec-19 baseline untouched. This is a local reconstruction, not an independent proof that the generalized category exists.

## 1. Independent algebra: node, product and truncation

Let R be commutative, x,y nonzero divisors, each regular modulo the other; assume z_H is a multiplicative truncating family regular modulo x and y, z_{H+H'}=z_H z_{H'}. On the manuscript components x=X, y=X', y−x is a unit times Θ_m (m>0), z_H=Θ_H. Let I=(x^a), J=(y^k), a,k positive integers. Regularity of x modulo y^k follows inductively: if xu=y^k v then modulo y, u=y u1, cancel y, iterate. This also proves regularity of powers, and the symmetric statement. Thus I∩J=IJ: if x^a u∈J, then u∈J. The usual exact sequence is
[
0→R/IJ→R/I⊕R/J→R/(I+J)→0,
]
where the last map is difference. No comaximality assumption: for any lifts agreeing modulo I+J, write their difference as i+j and subtract i from the first, add j to the second.

The binomial expansion of (y−x)^(a+k−1) lies in I+J, so Θ_{(a+k−1)m} kills the node. The weaker exponent a+k in Definition 6.58 is safe. If actual orders round by at most one on either tag, the actual sufficient strict margin is H>(a+k)m, and in the manuscript H=nhρ, m=L_p ρ/smax; a sufficient rounding slack is n(h−(t+t')L_p/smax)>2 L_p/smax pointwise. The right side is bounded on a fixed arc. The cutoff must follow the actual mesh orders, not merely the real labels. Lemma 3.87 uses a coarser bound in terms of the lower station; no conflict. On a long bar the node is unchanged by horizontal truncation.

For H fixed with z_H killing the node, the truncated product R/(IJ,z_H) maps onto the fiber product of R/(I,z_H) and R/(J,z_H) over R/(I+J), since arbitrary lifts still agree there. But this map need not be injective. On a double bar with truncation z_{2H}, its kernel maps to zero on the single prefix R/(IJ,z_H): before truncation the pair of images of a representative has form (z_H² u,z_H² v); the pair (z_H u,z_H v) agrees on the node because z_H kills it. Lift this pair to R/IJ by the untruncated exact sequence. Multiplying the lift by z_H recovers the original representative by injectivity before truncation. Hence it is zero after prefix projection. This establishes the needed ambient kernel vanishing without asserting the truncated Chinese-remainder map is injective. Identical argument works for different prefix/suffix lengths provided the suffix truncation kills the node. Regularity of z_H on individual tag-power quotients extends to the product quotient via its factor filtration and gives horizontal suffix injection.

For any layer [l,l+b] of x-exponents, if x is regular modulo the other fixed ideal K then multiplication by x^l identifies R/(K,x^b) with the kernel of R/(K,x^{l+b})→R/(K,x^l). Proof: surjective onto x^l multiples, injective by cancellation. For K=(z_H), regularity follows since z_H regular modulo x: xa=z_H c implies c divisible by x, then cancel x in R. This shows the isomorphism at all positive b and l≥0. For K=J use regularity above. Modulo x^b, y^k belongs to (Θ_{max(0,k−b+1)m}); conversely Θ_{(k+b−1)m} belongs to (x^b,y^k). Both by the binomial expansions used above. Hence a short prefix of depth H'≤(k−b)m (safe non-sharp bound) receives the node layer by natural quotient; a sufficiently deep bar H≥(k+b)m maps onto the node layer. Integer rounding and strict slack are sufficient to preserve these maps. All are induced by multiplication/quotient on the same scalar component, not an assertion that base cuts are scalar modules.

## 2. Conditional length squeeze on cuts (pp.412–413)

Use the common tall rectangle D of Prop.6.17 (Audit 188), with cut images F_A,F_B,F_* and P_f on the two bars, node and product bar, respectively. Assume nonnegative additive faithful length **in the relevant strictified category**, translation/suffix compatibility, quotient epimorphisms on those cuts and prescribed proportion f∈[0,1] on each digit and individual station bar. Distinguish this from ordinary finite-dimensional linear algebra; these premises are not established solely by the ambient scalar exact sequence in §1.

Lower bound: on a horizontal slice of depth u, raw truncation H'=nuρ, each factor (p−Θ_g)^a is divisible modulo the truncation by p to exponent at least max(0,a−ceil(H'/g)) by expansion. Digit factor has no loss. Thus the product tag maps onto a rectangle of digit thickness at least max(0,t+t'−Cu−O(1/n)), C can be chosen as sup_ρ ρ(1/g_x+1/g_y) with the digit term omitted, and at most four digits of extra loss suffice with independent rounding of a,k (two ceiling and two order errors). The image of the common rectangle cut surjects onto the digit cut by compatibility, of proportion f. On a fixed arc of logarithmic length L, subdivision into slices u_i gives
ℓ(P_f) ≥ f h (t+t') L − f L Σ u_i(Cu_i+4/n)
in the standard-part units, with the additional common length-normalization rounding bounded as in Audit 188 and Lemma 3.87. Here Σ u_i=h; the error term is ≤f h L(C max u_i+4/n). The product cut contains the suffix cut in the prefix kernel and projects onto the prefix cut; only superadditivity is used at this stage. Fix finite partition before the mesh limit, then refine arbitrarily in the relevant residue; no unproved uniform interchange of n and partition. This yields ℓ(P_f)≥f(ℓ(Abar)+ℓ(Bbar)). On the tangent scale the same argument uses u_i=ε times fixed slice depths and inner rounding first.

Upper bound: let K be the kernel of the map P_f→F_A×_{F_*}F_B on a long bar. In the product cut at twice the depth take the inverse image M of K; M→K is epi by prefix compatibility. The two projections of M lie in the translated suffix cuts by horizontal exactness on the individual bars. Their difference gives a map d:M→F_*^{suf}. If d vanishes, the compatible pair lifts in the **ambient** suffix product by §1; no circular assertion of cut lifting is used. Subtract this ambient lift. The remainder belongs to the ambient kernel on the double bar, and hence vanishes on the prefix by §1. The suffix lift also vanishes on the prefix. Therefore ker d⊆ker(M→K), so im d surjects onto K and ℓ(K)≤ℓ(F_*^{suf})=ℓ(F_*). Translation identifies the lengths. This uses the suffix node itself, not the image of its cut on the prefix (which would be zero).

Let C_f=F_* and e=ℓ(F_A×_{C_f}F_B)−ℓ(im P_f)≥0. Since both cut maps to C_f are onto, exactness of the difference map gives fiber-product length ℓ(F_A)+ℓ(F_B)−ℓ(C_f). Thus
ℓ(P_f)=ℓ(K)+ℓ(F_A)+ℓ(F_B)−ℓ(C_f)−e.
Consequently e+[ℓ(C_f)−ℓ(K)]=ℓ(F_A)+ℓ(F_B)−ℓ(P_f). Both terms on the left nonnegative. With the lower bound this forces e=0 and ℓ(K)=ℓ(C_f). Faithfulness gives actual cut lifting in the strict category (or after an epimorphic cover as required by its element language). Quantitative variant: if lower bound misses by E≥0 and upper kernel bound misses by U≥0, then e≤E+U, with no assumption of exactness before taking the correct residue. This identifies where errors must vanish. If lengths are merely equal in standard part without faithful strictification one gets zero limiting defect, not literal raw-module surjectivity.

By the same superadditivity and equality on long bars, the lower bounds for shorter prefix and complement attain equality, provided the subdivision maps are compatible. This is the argument in [34] §16.4.4, not a separate proof of Prop.6.17.

## 3. Kernel sum and lift of layers (independent categorical implication)

For a common presenting cut D and kernels K_A,K_B,K_* of its maps to the two bars and the node, K_A+K_B⊆K_*. If cut matching holds, an element x∈K_* yields (image_A x,0) in the fiber product; lift it to y∈D. Then y∈K_B and x−y∈K_A. Thus K_*=K_A+K_B. Conversely this equality implies cut matching: for lifts of any agreeing pair, their difference is in K_*, split it as a sum of the two kernels and correct the lifts. This proof works in abelian categories using local lifts along epis; equivalently exactness of the relevant morphism to the pullback. Mere common proportion or common images on a node is not enough: take D={(c,a,a):c,a∈F₂} in F₂³, projection to (c,a) and (c,b) and common quotient c. Both single cuts and the node are full, but the compatible pair ((0,1),(0,0)) has no lift in D, and ker(node|D) has dimension one whereas the sum of the restricted bar kernels is zero. This is a counterexample to dropping the product-cut squeeze, not to the manuscript's complete hypotheses.

More generally, for unrestricted ambient kernels J_A,J_B the cut defect is precisely
ℓ(D∩(J_A+J_B))−ℓ((D∩J_A)+(D∩J_B)),
the cokernel length of D→(its two cut images fibered over their node image). Follows from length additivity and the modular rank formula; in particular a pair of onto bar maps does not imply the defect vanishes. This exact formula is tested below.

Lower an A exponent from a1 to a0>0 holding B fixed. To lift a node-layer element, lift it first to the B-bar cut. At order a0 its node image is zero; pair that B lift with zero at A's lower order, then use cut matching at (a0,B) to lift to the tall rectangle. Project to A at a1, obtaining a lift in the A layer. At a0=0 the node lower order is zero, so use the common rectangle directly. Positive fixed fractional exponents remain admissible on a long bar; for both tags lowered repeat using the same common rectangle, or pass through the quotient by the kernels at upper orders. Hence lowering one exponent preserves the other's kernel on the induced cut, **conditional on matching for every pair of retained exponents**. This is the kernel compatibility used later for joint layers; no independence yet.

For an A layer on a short prefix, lift to the long cut at upper order; its lower-order image is in the long bar's horizontal suffix cut by horizontal exactness. Lift this suffix image to upper order using common rectangle surjectivity on suffix cuts, and subtract without altering the short prefix image. This gives surjectivity of the long layer onto the short layer, also on cuts. By §1 its map factors through the node layer when H'≤(k−b)m. Since the first and composite maps carry cuts onto their target cuts, so does the second map. All layer maps commute with motion units if the assumed scalar/matrix realization is valid.

## 4. Conditional node velocity reweighting (pp.413–414)

Lemma 3.87 (pp.115–116): per component, node length before normalization is a k m, by filtering first in x and then y using regularity; the simple node R/(x,y)=A_inf/(p,Θ_m) has valuation length m. After normalizing/integrating dr/(n²r²), with m=(r L_p)/smax (use exact shell r and separately rounded ρ/r=1+O(1/n)), gives t∫ d(r) dlog r, d(r)=t' L_p/smax(r). Same for a digit tag with smax=s. Relative layer thickness b/a gives precisely that fraction of node mass in the inner limit; integer endpoints errors vanish at fixed ε and fixed finite partition. Distinct station shifts are constant on the arc, so dmax/dmin=e^L for L=log-length. All calculations are for one fixed component count, no extra branch multiplicity.

Audit 190's law of W on each positive station bar is dimension-independent conditional on compatibility. On a short layer, additive unnormalized chart laws subtract upper/lower bar laws, so its normalized law is exactly the same (provided the chart restrictions and quotient laws agree). This verifies the claim for all positive fractional layers without assuming independence between labels. Fix a short subarc I and choose rational tangent-scale depth h=(approximately) (1−η)dmin with fixed slack, 0<η<1. More precisely choose h≤(1−η/2)dmin and h≥(1−η)dmin in tangent units. Partition A order into finitely many intervals of size b/n small enough that b/n<η t'/4; if h≤(1−η/2)dmin then hρ<(k−b)m/n after rounding at fixed scale. Thus all node layers project to the corresponding short layer on cuts; maps also preserve the common motion products. Graded chart domination (Audit 182, §6.4.1) on each layer compares **unnormalized** measures. Summing over layers gives ν_node≥(h/avg_I d)ν_short as measures. Consequently sup_B|ν_node(B)−ν_short(B)|≤α=1−h/avg_I d≤1−(1−η)e^(−L). This is a bound on all Borel events, not just moments.

Let ν_short=the log-uniform mixture of the conditional W kernel from Audit 190. Let ν_weighted denote the mixture tilted by d. The Radon–Nikodym derivative of the tilted frequency law relative to uniform is between e^(−L) and e^L; hence sup_B|ν_weighted(B)−ν_short(B)|≤e^L−1, also after integrating the same velocity kernel. By the triangle inequality, per piece error is at most 1−(1−η)e^(−L)+e^L−1. Node masses of the pieces are the exact tilted weights by (6.13), independent of W; radial compatibility of joint charts lets us sum with those weights. Refine a finite radial partition with max L→0 and choose η→0 (at each stage all subsequent layer counts finite and inner limits first). Therefore ν_node equals the d-weighted mixture on the full arc. This proves the reweighting implication using chart dominance and matching, not from length alone. Because reweighting identity holds also on every subarc, the same measurable kernel gives joint frequency and W. Lowering any tag to positive fixed fraction multiplies unnormalized node measure by that fraction without changing the conditional velocity law; the same proof works on each lower pair. Cross-filtration independence still requires the separate chart rule and label preservation.

## 5. Dependency checks (separate historical and newer claims)

- Historical comparator: Stacks Project Algebra, Lemma 10.52.3 [00IV](https://stacks.math.columbia.edu/tag/00IV) (pre-cutoff discussion documented in Audit 188), ordinary module length additivity in exact sequences. Also regular-sequence definition [00LF](https://stacks.math.columbia.edu/tag/00LF); nonzero-divisor condition on successive quotients, not regularity merely on R. These are classical facts; elementary proofs of the precise special-case cancellation and exact sequences given here. The current web snapshots are not used to date newer results.
- Newer claim dependency [34]: *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, pinned [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L37821), SHA commit `25d68c071b4859f800ddbe07a3d51f37830104d2`, blob `3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52`. Freshly read 37750–38150, particularly 37821–37906 (regularity, layer factorization, ambient truncated product kernel), and 38150–38430, particularly 38185–38278 (common rectangle), 38279–38352 (length squeeze), 38353–38392 (node layer bounds), subsequent quotient descent. The cited §16.4.4 does contain the matching argument. Its hypotheses are not discharged by theorem citation alone. Audit 188 covers common images and strictness; Audit 190 covers layout-independent W; both conditional on legal category/cut realization.

## 6. Exact, bounded reproducibility check

Python standard library. Toy polynomial module R=F₂[u,v], x=u, y=u+v, truncation v^H. Product bar admits basis u^a v^b (a<i+k, b<2H) by the monic relation u^i(u+v)^k. Individual bars likewise monic; linear maps represented over F₂ exactly. Rank comparison verifies that adding the prefix map to the pair projection does not increase rank (equivalent to vanishing on its kernel). Pair rank also verifies that the kernel dimension is ik, not zero. Separate universal exponent inclusion tests and exhaustive independent finite-subspace cut-defect tests. Results: 75 long double-bar cases, 2,236 binomial factorization checks, 4,096 cut/kernel triples (588 nonzero defects, max 1), total 6,407 exact checks. No floating-point arithmetic, no Lean run, no external compute service or cryptographic target.

```python
from math import comb

def rank(cols):
    piv={}
    for x in cols:
        while x:
            k=x.bit_length()-1
            if k in piv: x ^= piv[k]
            else: piv[k]=x; break
    return len(piv)

# R=F2[u,v]; x=u, y=u+v. Monic relation in u.
# Quotient by relation and v^H; encode u^a v^b by bit a*H+b.
def rem(a,b,r,H,rel):
    if b>=H: return 0
    if a<r: return 1<<(a*H+b)
    z=0
    for j,k in rel:
        z ^= rem(a-r+j,b+k,r,H,rel)
    return z

n=0
for i in range(1,6):
    for k in range(1,6):
        rel=[(j,k-j) for j in range(k) if comb(k,j)%2]
        for H in (i+k,i+k+1,i+k+3):
            a_cols=[]; both=[]
            for a in range(i+k):
                for b in range(2*H):
                    x=rem(a,b,i,2*H,[])
                    y=rem(a,b,k,2*H,rel)
                    image=x|(y<<(i*2*H))
                    prefix=(1<<(a*H+b)) if b<H else 0
                    a_cols.append(image)
                    both.append(image|(prefix<<((i+k)*2*H)))
            assert rank(a_cols)==(i+k)*2*H-i*k
            # ker(pair projection) is killed by product prefix projection
            assert rank(both)==rank(a_cols)
            n+=1
print("long double-bar kernel cases:",n)

n=0
for b in range(1,13):
    for k in range(1,13):
        for H in range(1,25):
            if H<=k-b+1:
                assert all(a>=b or k-a>=H for a in range(k+1))
                n+=1
            if H>=k+b-1:
                assert all(a>=b or H-a>=k for a in range(H+1))
                n+=1
print("universal binomial factorization cases:",n)

def spaces(n):
    out={frozenset([0])}
    for x in range(1,1<<n):
        out|={v|frozenset(y^x for y in v) for v in out}
    return out
def dim(v): return len(v).bit_length()-1
def plus(v,w): return frozenset(x^y for x in v for y in w)
S=spaces(3)
n=bad=0; mx=0
for D in S:
    for K in S:
        for J in S:
            C=D&plus(K,J)
            S0=plus(D&K,D&J)
            d=dim(C)-dim(S0)
            a=dim(D)-dim(D&K)
            b=dim(D)-dim(D&J)
            c=dim(D)-dim(C)
            pair=dim(D)-dim(D&K&J)
            assert a+b-c-pair==d>=0
            n+=1; bad+=d>0; mx=max(mx,d)
print("cut/kernel triples, nonsurjective, maximum defect:",n,bad,mx)
```

## 7. Disposition

Independently: scalar factorization/cancellation, ambient double-bar kernel vanishing, categorical cut-defect and kernel-sum lemmas, and explicit probability comparison bound. Conditional: actual product cuts have matching/lifting and node velocity law reweights as claimed under the stated length, diagram and chart premises. No local decisive gap found; the cut-matching counterexample explains the necessity of the length squeeze. Next: §6.5.3 pp.414–416, two independent filtration labels, jitter-sector joint law, specialization of suffix step and join, shared-layer matched bands; verify Lemma 6.50 and the §6.4.1 two-filtration rule before asserting independence. Actual generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished.
