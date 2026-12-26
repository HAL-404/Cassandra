# 096 — p-adic vector criterion, exact interval projection and quantitative tails

Date 2026-12-26 (America/Chicago). Continuation of audit 095. Private pure-mathematics research; historical baseline unchanged.

## Provenance

Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log c90f58f12ff64a572a9d19918cbda9cfa7e87602, audit 095 c212ac2b55f841e091f18d75ca6fe9687ecd498e. Uploaded BSD manuscript SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; PDF pp.49–51 discuss uniformity across cuts and the ultrapower, but no equivalence with this comparator's sorting lattice or p-adic reduction has been established.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/FullNorm/Criterion.lean 0e558477321e860e069db737a55a015d5bcf0c97, 46–111.
- src/Lib/NumberField/Prime/PadicPoint.lean e754a1f0dd670dbc8ff8d0032eadf8fe73761c2a, 31–71, 96–152 (located missing kernel and conjugate CRT).
- src/New/WittVanishing/DigitHeight/DigitUniformTuple.lean b467e60858f1ccc6e1e19d4200c60b7d6879f99a, 50–108, 156–179, 226–250.
- src/New/WittVanishing/DigitHeight/ProjectionsAndTails.lean dac1dc3080393a44ab1db05ae7e53a71731938fb, 37–57, 84–111, 119–175.
- src/Lib/ValuedLattice/RealFiltration/Metric.lean 34e52837104d0bfd6c0a93bb804e746f29e0b44b, 34–76, 217–238.
- src/Lib/ValuedLattice/Basic.lean, located IsSortingLattice by code search (not pinned full file here; definition matches sort used in Metric).
- src/New/Model/Gaussian/Model/OfLogVolume.lean 29738a1c9276df4f76e6efa64536b76b3783807f, 79–100, 119–134, 144–188 (located underlying exponential-tail dependency).

Historical independent references: MIT 18.785 Fall 2019, Lecture 10, 7 Oct 2019, Theorem 10.1 and introductory example of Q(i) completed at 5, [lecture notes](https://ocw.tau.edu.ng/courses/mathematics/18-785-number-theory-i-fall-2019/lecture-notes/MIT18_785F19_full_notes.pdf#page=90); Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2) (2018), 3–49, DOI [10.5802/cml.49](https://numdam.org/articles/10.5802/cml.49/), [PDF](https://numdam.org/item/10.5802/cml.49.pdf), §2.3.7 p.14 (norm and metric via pairing), Prop.2.10 p.16–17 (pairing Lipschitz). These are pre-cutoff references; finite-length modular-lattice metric theory does not automatically supply the candidate infinite adelic model.

## 1. Kernel, uniqueness and simultaneous p-adic residues (proved)

Let R=O_F, f:R→Z_p unital, and P=ker(f mod p). Reduction modulo p^j is surjective since integer residues are in its image. For any x∈P, f(x)∈p Z_p; hence P^j⊂K_j=ker(f mod p^j), including j=0 (both R). From surjectivity, |R/P|=p and |R/K_j|=p^j. Dedekind ideal norms are multiplicative (or use DVR local factors P^h/P^(h+1) of size p), so |R/P^j|=p^j. The surjection R/P^j→R/K_j between equal finite cardinalities is bijective; thus K_j=P^j. This is PadicPoint 39–48 by a cardinality rather than ideal-norm-divisibility argument. It also independently implies e=f=1, as in audit 094 (here e and f mean ramification index/residue degree, not the ring map).

If maps f,g have the same P, then modulo each j their common kernel determines the map uniquely: both induce isomorphisms R/P^j→Z/p^j, and the latter ring has only the identity unital automorphism (every element is an integer multiple of 1). By separation of Z_p by p^j, f=g. Conversely equality implies same P. Also f injective because an element in all P^j must be zero by discrete valuation. For distinct f_i, their P_i are distinct maximal ideals; their powers are pairwise comaximal, including exponent 0. CRT gives a surjection R→∏ R/P_i^j_i→∏ Z/p^j_i. This proves the missing 51–71 dependency, including mixed exponents. If two maps coincide, prescriptions need to agree mod p^min(j,k); arbitrary simultaneous prescriptions need not be possible (one repeated map with j=k=1 cannot yield (0,1)).

For distinct automorphisms σ,τ∈Gal(F/Q), restrictions to R differ (clear denominators); f∘σ≠f∘τ by injectivity of f. Hence the same CRT applies to conjugate residues (145–152); no assumption that F is Galois needed for the set of automorphisms actually used. Surjectivity permits choosing a finite uniform residue variable; does NOT imply every random algebraic integer has uniform residues. The rational-integer case of Criterion uses R=Z instead and need not satisfy e=f=1 at the larger field's fixed prime.

## 2. Vector criterion and its error form (conditional geometry, independent scalar step)

For a finite coordinate set of size m and period counts e_k, set M_k=e_k log p, M=sum M_k. Joint uniformity of residue vector E means uniform on the Cartesian product with cardinality p^(sum e_k); entropy M, and its coordinates are independent (including singleton e_k=0). The marginal period theorem in Criterion 75–78 supplies full norm and identifies each reduced coordinate digit point z_k with its information point, squared norm M_k. The source comparison chain (79–82) gives <x,z_k>>=M_k for x=the fixed-prime reduction of the vector digit point. In particular the chain uses the large-prime comparison and then the fixed-prime comparison, not equality of the two reductions. The source independent-info tuple law gives z=coneSum z_k=red info(E), squared norm M; pairing superadditivity gives <x,z>>=sum <x,z_k>>=M. The profile norm bound gives ||x||²<=M. Polarization now gives d(x,z)²<=0, so equality, and the norm sandwich upgrades full norm (Criterion 97–111).

More generally suppose the coordinate lower bounds lose δ_k>=0, and ||x||²<=M+γ, γ>=0, while the exact tuple identity and ||z||²=M hold. Write D=sum δ_k. Then d(x,z)²<=γ+2D. If γ=0, the stronger inequality d(x,z)²+(M-||x||²)<=2D follows exactly; it bounds both vector error and norm loss. In the case D=0, the vector identification is exact. These estimates require the joint tuple identity and comparison laws; marginal information norms alone cannot replace joint uniformity. Counterexample: E=(B,B) where B is a fair bit. Marginals uniform of entropy log2 each; joint entropy log2 rather than 2log2. Thus the source's sum of squared norms would be invalid. No robustness claim for approximate uniformity in the cone without further continuity laws.

DigitUniformTuple 80–98 obtains independent finite noise by sampling uniformly from (Z/3^(2n))^m, taking least nonnegative integer reps. Its wide window (1/2,9/2] is two disjoint ratio-three periods repeated n times, exact mass 2n log3 per entry; narrow band mass n log3. Conditional on Criterion and full-norm monotonicity under profile restriction, this proves exact full norm for both windows, not merely a limit for arbitrary bounded integers. Independence from a given finite-site Z follows from the fresh uniform sample-space premise. The size 9^n<=L^(32n)=W<=U<=exp U follows L>=1000n. A generic finite probability space need not contain fresh independent randomness; the source construction specifically uses its rich sample space.

Band squared norm int_(1/2)^(3/2) μ² dμ/μ = [(3/2)²-(1/2)²]/2=1. For moderate weights, with coefficients A_ki≤U and m≤U, exact dot-product norm law gives ||point||²=sum A_ki²<=mn U² and ||point||<=U sqrt(m n), sharper than the general sqrt(n)*m*U bound. Because n<=U this implies source U². This is scalar arithmetic conditional on inner_point/norm_point_sq, not a new construction of the cone.

## 3. Interval clamp is exact metric projection in a sorting lattice (independent lemma)

Assume a metric lattice with squared sorting inequality for all w,w',v,v':
 d(w∧v,w'∧v')²+d(w∨v,w'∨v')²<=d(w,w')²+d(v,v')²,
and the Pythagorean identity d(x,x∧z)²+d(x,x∨z)²=d(x,z)² (proved from sorting in source Metric 53–57). Fix a<=b and T(x)=(x∧b)∨a. Then for all y∈[a,b],
  d(x,T(x))²+d(T(x),y)²<=d(x,y)².
Proof: let u=x∧b. Sorting (x,b) with (y,b) gives d(u,y)²+d(x∨b,b)²<=d(x,y)². Sorting (u,a) with (y,a) gives d(u∧a,a)²+d(T(x),y)²<=d(u,y)². Since a<=b, u∧a=x∧a. Meet/join with a fixed element are nonexpansive by sorting, so
  d(x,x∧b)<=d(x∨b,b) (meet with x),
  d(x,x∨a)<=d(x∧a,a) (join with x).
Also x∧T(x)=x∧b: T<=b, and x∧b<=x,T. And x∨T(x)=x∨a by absorption. Pythagorean identity for x,T then gives d(x,T)² as the sum of these two squared displacements. Substitution proves the inequality. No distributivity or ambient linear structure was assumed. Thus T uniquely minimizes distance to the interval, since T∈[a,b] and equality for another y forces d(T,y)=0. In ordinary Euclidean coordinate order the coefficient 1 is sharp (e.g. scalar x>b, y=b).

Source ProjectionsAndTails 37–57 monotonicity has same sorting proof: for u<=v, nearest common fixed points P(u)=p, P(v)=q, meet/join fixed by monotone isometries (an order automorphism or the source equality lemma). Sorting shows total distances for (p∧q,p∨q) no larger; individual optimality forces equality and p=p∧q. This uses existence/uniqueness and that fixed points are a sublattice, not arbitrary retractions.

In 84–111, x=P_Z(u∔f), y=P_Z(u∔f') and P_Z u=0. Since f' between constants -R,R and projection preserves shifts, monotonicity gives y in that interval. Source addition and projection contractions give d(x,y)<=d(f,f'). Instead of its triangle bound 2*d(x,y), the clamp lemma now yields
 d(x,truncate_R x)<=d(f,f').
This halves the transfer constant without any extra assumed geometry beyond the sorting and norm identities already present. The statement for the actual candidate ultralimit remains conditional on those lattice/metric laws.

## 4. Tail integration and strengthened consumer

In Metric 219–238 the squared truncation error is 2∫ (|a|-R)_+ tail(a) da. For tail(a)<=exp(C-|a|), direct integration gives <=4exp(C-R), using ∫_0^∞ s exp(-s) ds=1. No exchange of infinite moments beyond the stated integrability/tail premise. In OfLogVolume 83–100, the one-sided bound uses the exponential moment/Laplace and complement inequality; these are candidate model premises not proved by the scalar integral. At normalized variance 12, source 165–173 has 1/3^5<=5P<=5||F||², so by homogeneity variance<=5*3^5*12 ||F||²=14580||F||²<=2^14||F||². Source uses 2^18; this is conditional extra scalar slack from its exact same inequalities. We retain the actual source 2^18 below, not require a replacement.

For the info point f of a uniform E with |E|=3^(mn), source tail implies
 d(f,truncate_r f)<=exp((2^17 mn log3+5-r)/2).
By its fresh independent noise/full-norm recovery identities (147–166), the digit point equals P_V(u∔ϱ f), with P_V u=0 and weights ≤ϱ times the window. For ϱ>0 choose r=R/ϱ and f'=ϱ truncate_r f (bounded by ±R). Homothety and the sharpened projection give the direct bound
 d(point,truncate_R point)<=ϱ exp((2^17 mn log3+5-R/ϱ)/2).
If ϱ=0 the point is zero. No discrete t needed. This is conditional on the source noise and information-tail laws; the improvement arises from exact metric clamp, not assuming a Gaussian law for arbitrary points.

For moderate DigitUniformTuple, use ϱ=3U/2 since μ≤3/2 on band (source uses 2U); R=U³, m<=U, U=L^(512n), L>=1000n. Thus U>=L³>=2^22 n, and log3<=2 gives 2^17 mn log3<=U²/16. Since U>=9, 5<=U²/16. Total <=U²/8; R/ϱ=2U²/3. The exponent is <=-13U²/48<=-U²/4. Hence
 d(point,truncate_(U³) point)<= (3/2) U exp(-U²/4)
under the source premises, strengthening its 4U exp(-U) for U>=4. All numerical inequalities have explicit slack. This is normalized geometry (dimensionless distance); no new absolute height claim or BSD inference.

## 5. Exact finite tests (executed)

Use non-distributive lattice of subspaces of F_2^3, d²(A,B)=dim A+dim B-2dim(A∩B), not a cryptographic construction. Squared distance and dimension exact. Also enumerate simultaneous split-prime Gaussian residues of both maps i→±root at p=5 with mixed exponents 0..3. Modulus 1 convention is singleton. Earlier run 094 verified individual kernels; this adds joint CRT with unequal depths.

```python
from itertools import product
from collections import Counter
S=[]
for mask in range(1,1<<8,2):
    a=frozenset(i for i in range(8) if mask>>i&1)
    if all(x^y in a for x in a for y in a): S.append(a)
def meet(a,b):return a&b
def join(a,b):return frozenset(x^y for x in a for y in b)
def d2(a,b):
    return len(a).bit_length()+len(b).bit_length()-2*len(a&b).bit_length()
sc=cc=0
for x,xp,y,yp in product(S,repeat=4):
    assert d2(meet(x,y),meet(xp,yp))+d2(join(x,y),join(xp,yp))<=d2(x,xp)+d2(y,yp)
    sc+=1
for a,b in product(S,repeat=2):
    if not a<=b:continue
    for x,y in product(S,repeat=2):
        if not a<=y<=b:continue
        t=join(meet(x,b),a)
        assert a<=t<=b
        assert d2(x,t)+d2(t,y)<=d2(x,y)
        cc+=1
print('sorting',len(S),sc,cc)
roots={0:0,1:2,2:7,3:57}
nc=0
for j,k in product(range(4),repeat=2):
    m=5**max(j,k); c=Counter()
    for a,b in product(range(m),repeat=2):
        c[((a+roots[j]*b)%5**j,(a-roots[k]*b)%5**k)]+=1
    assert len(c)==5**(j+k) and set(c.values())=={m*m//5**(j+k)}
    nc+=m*m
print('CRT',16,nc)
```
Output:
```
sorting 16 65536 2752
CRT 16 112576
```
All integer operations; zero rounding error. Tests support sorting projection in an independent toy lattice and CRT, not the adelic model existence claim.

## Remaining / next

New proofs: p-adic uniqueness/CRT and exact interval-clamp inequality; conditional improved vector stability and exponential tail transfer. No Lean/lake available for kernel testing. Next: locate GaussianLogVolume lower bound and Chernoff pairLogVolume dependencies, audit its variance proof and model construction where not previously verified; then DigitUniformTuple linear-map/heavier-weight rule and consumer FractionHeight. Manuscript-model bridge, non-tree seed, ERH and BSD remain independently unresolved. No decisive global disproof.
