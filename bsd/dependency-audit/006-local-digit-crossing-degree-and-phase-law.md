# Checkpoint 006 — local digit crossing, degree loss and phase-law prerequisites

Date: 2026-12-21 (local research date). Continues audit 005. No unconditional BSD, elliptic RH, or ERH proof is established.

## 1. Source audit

Rechecked the SHA-256 of the uploaded BSD manuscript: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Its proof uses [36] (uniform clipping, as traced in audits 004–005). The upstream [36] source was fetched again at revision 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521, 47,908 lines:
https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex

Exact locations in fetched source:
- 26889–26908: rectangle category and valuation lengths (4.25), untilt kernel generator; 26912–26933: step data and length normalization (4.26); 26990–27021: local digit quotient, precision, cutting and length (4.30)–(4.32).
- 31445–31523: interval objects, specialization, coprime places, and degree-loss Lemma 5.5/(5.7)–(5.8).
- 33776–33842: restriction family rules, especially crossing (6.4) and generic rank and fullness.
- 34537–34546: Theorem 6.1 asserts existence of the full system with its packet estimates; proof deferred to §6.40.
- 37748–37767: Proposition 6.17, restriction families over a fixed number field; 37783–37826: local quotient, branch filtration, cutting, radix and crossing calculation (6.68)–(6.69).
- 37830–37852: global realization begins, including saturated evaluation quotient and ramified contact losses (6.70).
- 44080–44117: Theorem 9.1 adds phase projections, common rotations, generic/local length law and uniform degree estimates to prior systems.
- 45206–45212: passage from phase equality at infinitesimal duration to positive-duration phase transport.
- 45221–45337: variable thickness, regular profiles, continuous separation and excess-vanishing Lemma 9.16.
- 45420–45508: Proposition 9.18 (9.37)–(9.39); Haar law and exact generic rank.

**Pre-cutoff literature, distinguished from new proof claims.** B. Bhatt, M. Morrow, P. Scholze, *Integral p-adic Hodge theory*, Publ. Math. IHÉS 128 (2018), pp. 219–397, cited numbering arXiv:1602.03148v3 §3.2 Lemma 3.10, Remark 3.11. https://arxiv.org/abs/1602.03148v3 and https://www.math.uni-bonn.de/people/scholze/integralpadicHodge.pdf . Rechecked indexed text: for a perfectoid ring the theta kernel is principal with regular generator; distinguished elements in the kernel generate it. This supports the classical local algebra, not the author's global realization functor.

The ordinary snake lemma, length additivity and Chinese remainder theorem are classical; see Stacks Project, Lemma 10.4.1 and Lemma 10.15.4, https://stacks.math.columbia.edu/tag/00DT (checked indexed statement). For Sato–Tate, T. Barnet-Lamb, D. Geraghty, M. Harris, R. Taylor, *A family of Calabi–Yau varieties and potential automorphy II*, Publ. RIMS 47 (2011) 29–98, https://doi.org/10.2977/PRIMS/31 (author source cites Corollary 8.9; checked publisher abstract establishing the Sato–Tate conclusion for non-CM modular forms). A. V. Sutherland, *Sato–Tate distributions*, Contemp. Math. 740 (2019) 197–248, https://arxiv.org/abs/1604.01256v6 . These concern conjugacy/trace distributions, not arbitrary choices of full phase labels.

## 2. Local untilt factor and exact finite-product filtration

Work first in the ordinary Witt ring A=W(O_(C_p^flat)) with the standard perfectoid construction and Fontaine map theta. Let p^flat be a compatible system of p-power roots of p; write Theta_P=[p^flat], P=log p. The element z_0=p-Theta_P maps to zero. Its mod-p reduction has tilt valuation P, and the mod-p theta map from the tilt integers to O_(C_p)/p has kernel the elements of valuation >=P. Thus subtracting a multiple of z_0 from any x in ker theta leaves p x_1. Since the target is p-torsion-free, x_1 is also in the kernel. Iterating and taking the p-adically convergent series proves ker theta=(z_0). The reduction of z_0 is nonzero in the tilt domain; if z_0 x=0, reducing mod p forces x divisible by p, and iteration plus p-adic separatedness gives x=0. Applying the Witt Frobenius automorphism gives z_j=p-Theta_(P p^-j) generating ker(theta phi^j) when the Teichmüller factors are chosen compatibly. This is a reconstruction of the generator claim in (4.25) using standard tilt properties, consistent with BMS; it does not derive the rectangle realization functor from those properties.

Now take a commutative ring T and elements beta_1,...,beta_s such that all beta_i are regular (nonzero divisors); additionally beta_j acts injectively on T/(beta_i) whenever i!=j. These are precisely the regularity hypotheses invoked in source 37785–37794 for the separated coefficient branches. They imply:

(a) beta_j acts injectively on T/(beta_i^q) for every q>=1: filter the quotient by beta_i powers; each grade is T/(beta_i) by regularity of beta_i. An injective action on the grades is injective on the whole finite filtration.

(b) For any finite list of powers of distinct beta_i, their ideals intersect in their product. Indeed for a product B of previously used powers, T/(B) has successive grades T/(beta_i) over the list of factors, by the exact sequence for partial products (proved below). Multiplication by the next beta_j is injective on every such grade, so if beta_j^q x is divisible by B then x is divisible by B. Hence (B) intersect (beta_j^q)=(B beta_j^q). Induct. This does not require comaximality, which would be false for branches meeting at a ramified prime.

(c) Given a list of factors b_1,...,b_k (repetition allowed) that are regular, set B_i=prod_(j<=i) b_j, B_0=1. The sequence

0 -> T/(b_i) --(multiplication by B_(i-1))--> T/(B_i) -> T/(B_(i-1)) -> 0

is exact, by cancellation of the regular B_(i-1). These sequences give the finite-product filtration. If a truncation element delta acts injectively on every T/(b_i), it acts injectively on every T/(B_i) by induction, and reducing the sequences modulo delta stays exact by the snake lemma (or direct lifting and cancellation). Thus a truncated product quotient has additive length equal to the sum of its truncated single-branch lengths in any category where those lengths exist and are additive. Repeated powers and shrinking the thickness are handled by splitting the factor list: multiplication by the removed power identifies the remaining thickness grade, before and after the truncation.

This confirms the algebraic filtration/cancellation argument underlying (6.68) and lines 37804–37816. The source's assertion that the branch generators and truncators satisfy these regularity hypotheses is supported locally by its identification of each branch quotient with the untilt integer ring; the individual regular element is specified in (4.30). The global coherent/metric category, realization of all branch quotients and exactness of the realization on every duration are still hypotheses.

## 3. Local crossing ideal inclusion and endpoint bound

General binomial crossing lemma: if a,b are elements of a commutative ring T, m>=n>=1, and (a-b)^(m-n+1) belongs to an ideal I, then

(a^m,I) subseteq (b^n,I).

Proof: expand a^m=(b+(a-b))^m. Terms with b exponent at least n are zero mod (b^n,I), while all others have at least m-n+1 factors of a-b and are zero mod I. Hence the canonical quotient from T/(a^m,I) onto T/(b^n,I) is well-defined. The source uses the slightly stronger sufficient exponent m-n (when positive), which is valid as well. Canonical quotient maps commute with other compatible projections by the universal property of a quotient. This is a local statement, not an existence proof for a global tape.

Apply to the source's full-color quotient, with a=z_j, b=z_(j-i), q=ceil(Nh), q'=ceil(Nh'), h>h', and I=(delta_D), where N denotes the internal scale (source n). The difference of the two z's is divisible by Theta_u for u=min(P p^-j, P p^-(j-i)). Since e^-x=p^j r on each active cell, p^-j=r exp(x), likewise for the translated frequency. Thus u=P r min(exp(x),exp(x+iP))>=P r nu_0. The truncation parameter in (4.26) is delta_D=Theta_(N r^* Dtilde), with r^*->r and Dtilde->D. For a duration strictly below P nu_0(h-h'), the fixed slack and q-q'=N(h-h')+O(1) imply (q-q')u>=N r^* Dtilde for sufficiently large N (uniform in active step cells at this fixed p and fixed bands). Consequently (a-b)^(q-q') is divisible by delta_D and the binomial lemma yields the crossing map in (6.4) on the digit quotient. Uniform rounding follows from the strict slack, not from an equality at the endpoint.

Endpoint estimate in an exact additive interval category: fix D and let J(D) be the joint image of a common sufficient-precision digit source inside the thicker and thinner targets M(D) direct-sum N(D), projecting surjectively to each. Assume cutting commutes with each digit map, and len M(D)=r_M D, len N(D)=r_N D. For D'<D where crossing is already known, J(D') is the graph of a map out of M(D'), so len J(D')=r_M D'. The map from J(D) to J(D') is surjective by common-source compatibility. Its kernel is contained in the kernel of the ambient target cut, of length (r_M+r_N)(D-D'). Subtract len M(D) to obtain

0 <= len ker(J(D)->M(D)) <= r_N (D-D').

Let D' approach D through strict durations. The kernel has length zero at the endpoint, so projection is an isomorphism **in the realized category if zero-length objects have been eliminated and exact cutting holds**. This supplies an explicit endpoint bound for the continuity argument at lines 37822–37824. It identifies precisely the required hypotheses rather than assuming the binomial divisibility remains true at equality in the internal models.

Length normalization check: on each active cell the local branch length of delta_D is N r^* Dtilde by (4.25). The q times number-of-colors layers on each of m_N coordinates give l_A=q #A m_N N r^* Dtilde. Divide by N^2 M_N and integrate dr/r^2 as in (4.26). Taking q/N->h, m_N/M_N->rho and r^*->r, and changing variables e^-x=p^j r, gives integral_active dr/r=band length ell, hence normalized length rho #A h ell D, the value claimed in 37804. Assumes the defined limit, finite additivity and the digit-category realization, not an independent construction of them.

For the marked phase crossing (9.2) there is an additional issue absent here: compatibility of branch color sets with the quaternionic rotation and specialization of phase projectors on *all* intervals. The scalar ideal inclusion cannot prove this. The source's argument at 45206–45212 requires an idempotent applied twice, with strict thickness inclusion and grade estimates o(b) uniform enough to sum D/b grades. Next audit Lemma 9.10 and the prior phase recovery/projection arguments to justify these inputs.

## 4. Global degree-loss bound (5.7): verified abstract length argument and classical comparison

Assume the abelian arithmetic category in Section 5.3 has nonnegative additive degree on torsion, exact saturated bundle sequences and exact interval functors, and that the Serre subcategories of local torsion for distinct coprime places intersect in zero. These last assumptions are substantive in its proposed generalized category.

In the generically invertible case an integral map A->B of bundles has torsion cokernel C and d(C)=d(B)-d(A). For each place v with weight n_v and interval length D_v, its interval cokernel is a shift of C's quotient killed by D_v. Call this quotient C_v. It has nonnegative degree n_v ell_v(C_v); shifts preserve torsion degree. For any finite set of coprime places the natural map C->direct-sum C_v is surjective. To see the induction rigorously, suppose the projection to A0=direct-sum of earlier C_v is onto, and the projection to C_w is onto. If the joint image is a proper subobject, its cokernel is a common quotient of A0 and C_w (both factors map onto it because the other projection is surjective). It belongs to the Serre subcategory at w; its filtration induced by the direct-sum factors of A0 has graded pieces each subquotients of some C_v, v!=w. Each lies in both disjoint local subcategories, so each is zero. The common quotient is zero, contradiction. Thus degree additivity yields sum n_v ell_v(C_v)<=d(C), even over an infinite set by supremum over finite subsets.

For a general integral u, replace its source by its quotient by the saturated generic kernel and its target by the saturated generic image. Exactness of interval functors identifies the image in the target saturation, and the new map is generically invertible. The degree difference is d_A(ker u_eta)+d_B(im u_eta)-d(A). This proves the abstract (5.7), conditional on these category hypotheses. For the addition map of rational cuts X,Y of the same bundle, exact interval lengths give the excess intersection length
ell_v(X[I] intersect Y[I]) - |I| rank(X intersect Y).
Indeed the kernel of interval addition is the signed diagonal in the sum, and the target saturated interval has length |I|rank(X+Y); the generic rank formula subtracts exactly |I|rank(X intersect Y) from the interval intersection length. This proves (5.8) under the same conditions. A local intersection can be strictly larger than the specialization of the generic intersection; exact sequence of individual bundles does not imply preservation of arbitrary intersections.

Concrete classical check: for an injective integer square matrix M of nonzero determinant, Smith diagonal d_i gives C=direct-sum Z/d_i. Mod p^e its cokernel has cardinality p^(sum min(e,v_p(d_i))), hence weighted length <=log |det M| when summed over all primes. For M=[[6,2],[0,10]], Smith invariants are 2,30 (gcd of entries 2, determinant 60). At p=2,3,5,7, e=1 or 2, respective cokernel indices 4,3,5,1, by direct enumeration. Product 60 and sum of log indices log 60, exactly matching the ordinary determinant bound. This is a finite check, not a construction of generalized bundles.

The (9.42) proof combines this abstract loss bound with generic surjectivity from (9.37) and packet-defect inequalities from audit 005; the unverified part is that the particular maps constructed in [36] possess the required exactness, finite degree and saturated image, and the claimed joint phase masks/dual factorizations. We have not established that fact by studying ordinary integer matrices.

## 5. Pure phase-law lemma and limitation of trace data

In Proposition 9.18 the source first needs more than Sato–Tate. Ordinary Sato–Tate for a non-CM curve over Q gives the real-part marginal, namely the semicircle law on [-1,1]; it does *not* show that chosen rotations h_p are individually Haar-distributed in SU(2).

Indeed put x distributed with semicircle density (2/pi)sqrt(1-x^2) on [-1,1], and sample h=x+i sqrt(1-x^2) (always in the upper semicircle of one fixed quaternionic plane). This measure has exactly the Haar SU(2) real-part law but is supported on a proper closed subset, so is not Haar on SU(2). Its integral of the i-coordinate is positive, whereas Haar's is zero by inversion. This counterexample is to an inference from marginal data alone, NOT to [36] (the author explicitly attempts to prove the missing group distribution).

The following claim in source lines 45496–45501 is valid. Let G be a closed subgroup of unit quaternions, H a closed subgroup of G, sigma and omega their respective Haar probability measures. Suppose sigma and omega have the same real-part distribution. For l>=0 let T_l=integral q^(tensor l) d(sigma-omega)(q). For q,r unit quaternions <q,r>=Re(q r^-1). Under sigma×sigma the ratio has law sigma by Haar invariance on H; under sigma×omega, omega×sigma or omega×omega it has law omega by invariance on G. Thus
||T_l||^2=double integral <q,r>^l d(sigma-omega)(q)d(sigma-omega)(r)=0.
All monomial integrals agree, and coordinate polynomials are dense among continuous functions on compact G (Stone–Weierstrass). The probabilities agree, so H=G since Haar has full support on its group. This proves the subgroup-rigidity step without any RH assumption.

Moreover, assuming source (9.39) and the crucial consequence (45480)–(45482) of geometric excess-vanishing, the averaging argument forces the limiting sigma to be Haar on its generated subgroup H. Fix continuous b on G; let b'(g)=integral b(g h^-1) d sigma(h), M(g)=max_(r in gH) b'(r), both continuous by compactness and uniform continuity. For w>0, epsilon>0, choose c>0 small enough and a nonnegative density phi(t) with compact support, integral one; P(t,g)=phi(t)[w+epsilon+c(b(g)-M(g))]. At a maximizer in each right coset gH, the limiting average of D_P under (9.39) equals w+epsilon because M is constant on that coset. Hence that coset meets O_P. The geometric implication gives integral P>=w, i.e. epsilon+c(integral b-integral M)>=0. Let epsilon descend to zero. Haar invariance gives integral b'=integral b, and b'<=M pointwise. Therefore equality holds everywhere by continuity and full support. b' is constant on every right coset. For k in H, b'(k)=b'(1) for every continuous b, giving left-invariance of the law of h^-1 and hence its identity with Haar on H. Apply the preceding rigidity lemma.

Thus the group-theoretic and convolution portions of Proposition 9.18 are verified as implications. The real-part marginal is classical; the premise that O_P H=G forces integral P>=w relies on the proposed arithmetic excess-vanishing Lemma 9.16 and propagation rank-loss estimate in 45456–45482, not on Sato–Tate. The subsequent (9.37) rank identity requires also identification of the slot measure and the rank-distance approximation argument. Need audit those geometric prerequisites, and do not substitute a trace distribution for them.

## 6. Reproducible bounded arithmetic experiment

Ran Python 3 standard library only, using small ordinary integer polynomial rings and finite abelian groups. Independent repeated multiplication of x=y+p^v in (Z/p^d Z)[y]/(y^n) checks the exact divisibility criterion
D_exact=min_(0<=k<n)(v_p(binomial(m,k))+v(m-k)).
This criterion follows simply from the unique remainder in the monic quotient y^n. The sufficient D<=v(m-n+1) is the abstract binomial bound. Code:

```python
from math import comb
from itertools import product
def vp(n,p):
    k=0
    while n%p==0:
        k+=1; n//=p
    return k
total=sufficient=beyond=0
for p in (2,3,5,7):
    for v in (1,2,3):
        for m in range(2,9):
            for n in range(1,m):
                exact=min(vp(comb(m,k),p)+v*(m-k) for k in range(n))
                for d in range(1,15):
                    mod=p**d
                    a=[1]+[0]*(n-1)
                    for _ in range(m):
                        a=[(p**v*a[k]+(a[k-1] if k else 0))%mod
                           for k in range(n)]
                    vanishes=not any(a)
                    assert vanishes==(d<=exact)
                    total+=1
                    if d<=v*(m-n+1):
                        assert vanishes
                        sufficient+=1
                    if d>exact and not vanishes:
                        beyond+=1
print(total,sufficient,beyond)
for p in (2,3,5,7):
    for e in (1,2):
        q=p**e
        im={((6*x+2*y)%q,10*y%q) for x,y in product(range(q),repeat=2)}
        idx=q*q//len(im)
        assert idx==p**(min(e,vp(2,p))+min(e,vp(30,p)))
        print(p,e,idx)
```

Actual result: 4704 crossing tests, 2520 within the sufficient bound, 2063 failures of vanishing beyond the exact bound (expected, not counterexamples to the lemma); no failed assertions. The eight degree examples gave indices 4,4,3,3,5,5,1,1 respectively. All examples are toy arithmetic, never cryptographic targets.

## Next proof obligations

1. Audit [36] Theorem 4.1's realization of exact interval categories, and how it feeds Proposition 6.17 global restriction realization, specifically width-uniformity and the transition from local digit quotients to global saturation. Local ideal arithmetic and the abstract degree-loss inequality alone do not justify this transition.
2. Trace Lemma 9.10 and the passage to positive-duration phase projectors; then Lemmas 9.15–9.16 underlying the excess-vanishing implication needed for the Haar law and rank (9.37).
3. Continue separate audit of (10.15)'s energy and [35]'s classical RH premise. No decisive gap or verified full theorem. The new proofs here cover identifiable elementary or conditional pieces; they do not establish the proposed arithmetic system.
