# 130 — Intrinsic widths, completion, and plurisubharmonicity of the adelic laws

2026-12-27 Central. Continued 129 from main 79697124f6b14318711c82dddcaea7a62413d0c1. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, research log f465053aefde5a3b9f9bb1a5f78b893e9946cd9a, audit 129 (5ad35d56ba775eb2a6513678ba3829f91113e6da), and comparators 106, 107 §4, 127, 128. Prior 107 already gave the qualitative selection argument, coefficient continuity and stationarity; this increment establishes the previously unaudited plurisubharmonicity, makes intrinsic-width and all-placement support/extension precise, and gives new finite-power error and singleton checks. Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, pp.11–12 reference [66,67]. No historical baseline edits.

## Sources and assumptions

Public candidate [AH], *Adelic comparison for tensors and Hodge filtrations*, directory dated December 11 2026, title date December 9, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex), blob c9f3e651efefe398c041b98ee0825b394d040f81. Theorem A.1 (386–411), A8 simultaneous selection 1786–1838, A9 1840–1906. Verified the actual two cross-citations:
- [AR] *Arithmetic tensor geometry*, same revision, [main.tex 2420–2446](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2420), blob 0a77d073455e0aad605714aed0fc009598b633a6, Corollary 8.4 (averaged ordinary spectral system, explicitly assumes modular k-flat and uses correlation theorem). Its statement is not the all-place law; only the selection method is relevant.
- [MM] *The matrix multiplication exponent is nine fourths*, November 24 2026, [prices.tex 24–56](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L24), blob 873481c9be8c257b89848f75da4e7546427e65a8, ordinary sum plus diagonal calibration via multinomial types. Directly reconstructed below with differing ambient and intrinsic widths; do not rely on MM main theorem. These dated manuscripts are candidate evidence, not established historical baseline.

Historical mathematical references separately checked: D.-V. Vu, *An introduction to pluripotential theory* (June 24, 2021), [§§1.3,2.1 Definitions 1.3.1 and 2.1.1](https://www.mi.uni-koeln.de/~vuviet/Vu_lectures.chapter1-3.pdf) (upper semicontinuity and line-submean characterizations); S. Talbut, *A Short Tour of Harmonic Analysis* (2013), [discussion after Thm. 2.12](https://math.uchicago.edu/~may/REU2013/REUPapers/Talbut.pdf) (Fejer means of continuous boundary functions converge uniformly); [Functional Analysis lecture notes, Lent 2023, Theorem 2.8](https://math.berkeley.edu/~ltomczak/notes/Lent2023/FuncAna_Notes.pdf#page=20) (Riesz representation of positive functionals on C(X) for compact Hausdorff X). Compactness and separation in 106,127 remain available. All new deductions are conditional on the actual ordinary homogeneous planar tensor system H over a totally imaginary number field K, with precise axioms from AH A.1(1) and previous 128, and the height inequality Aheight enabling the strengthened product inequality (Alabels) in 107. A7 finite-site additive envelope was reconstructed in 129. No construction of modular H assumed as an established fact.

Fix lambda>0. Norms: F_v coefficient max for finite v and usual Frobenius for complex v; n_v positive normalized local degree weights, sum over infinite v equals one, absolute values extend those of Q without incorporating n_v. Each finite ambient S has admissible local P by 129, with product/scalar rule, all K-linear inheritance inequalities under arbitrary spectators, P<=H+lambda log F_v, and ordinary sum bound soft_(W(S)+lambda). Write b_v(S')=W(S') at finite v and W(S')+lambda/2 at infinity. All log units natural. Direct sums have independent tags at *every* site of specified nonempty S', including any trivial factor site.

## 1. Selection recap, strict boundary and calibration

Use 107 §4's finite selection reduction: for each tensor with k specified shared-bit factors, each finite place set F including every infinite and all nonintegral places, impose the lower bound
    sum_(v in F) n_v (E P_v(T)-H(T)) >= k lambda log 2 / 2.
For finitely many tests enlarge to their common place union, with all extra terms nonpositive for the relevant T, so the enlarged inequality suffices. For nonnegative integers m_i form product U=prod_i T_i^m_i, retaining the sum of marked labels. The union contains all nonintegral places of U; Alabels and Aenvelope give one maximizing P per place for this product. Additivity for products gives a nonnegative weighted slack, with no need to maximize separate tests by the same P. The same for real nonnegative weights by rational approximation using bounded evaluations. Separation of compact convex attainable expectation vectors from nonnegative orthant would give a nonnegative weight vector with strictly negative maximal slack, contradiction. Thus any finite constraints feasible; compactness gives common measures. This is not a pointwise simultaneous maximizer for every tensor (129 only gives target-specific maximizers). Also no independence across places needs assuming: separate marginal laws suffice.

For each binary shared label D_(S')(2), H=W(S') log2 and log F_v is 0 at finite v or (log2)/2 at infinity. The upper cap defect g_v=H+lambda log F_v-P_v is nonnegative for every sample. Applying selected inequality with k=1 to this tensor at any finite F including all infinite yields sum_F n_v E g_v<=0, since sum_F n_v lambda log F_v=lambda log2/2. Thus every E g_v=0 individually, since n_v>0. Taking F to include any specified finite v, the conclusion holds at that v. By continuity of evaluation, the support lies in g_v=0 (a positive point of a nonnegative continuous g has a positive-measure neighborhood if in support). Repeat for arbitrary S', without intersecting uncountably many merely full-measure events: each closed equality contains the whole same support. Therefore every supported P has P(D_(S')(2))=b_v(S') log2.

For arbitrary q>=1, choose floor and ceiling of n log_2 q so the binary label powers bracket q^n under norm-one block inclusion/projection at *each* site. Product additivity gives |P(D(q))-b_v log q|<=b_v log2/n, send n->infinity. For b_v=0 both bounds equal zero immediately. If q=1 this is the unit. No choice of new law for varying q or S'.

## 2. Intrinsic direct sum from finite ambient upper bound: exact finite-power error

Let U=direct sum_i T_i on S' subset S, with k nonzero summands after deleting zero blocks via norm-one coordinate inclusions and projections. If all zero, value -infinity; otherwise set a_i=P(T_i), ambient w0=W(S)+lambda, calibrated b=b_v(S'). For U^n group summands of the full block direct sum by multiplicities m=(m_i), sum m_i=n. Their type block is locally permutation-equivalent up to zero padding to D_(S')(M_m) tensor prod T_i^m_i with M_m=n!/prod m_i!, retaining independent tags even at sites where some original T_i are trivial. Indeed all words in a type have the same local factor dimensions up to permutation, so reorder the factors conditional on their tag at every site; each original summand block gives one copy with label identifying its word. Projection/inclusion between a type and whole U^n and the ordinary sum bound (with width w0) thus give
    max_m V_m <= n P(U) <= max_m V_m + w0 log L_n,
    V_m=sum_i m_i a_i + b log M_m,
    L_n=binom(n+k-1,k-1) <=(n+1)^k.
For b>0, the **exact** multinomial expansion gives sum_m exp(V_m/b)=(sum_i exp(a_i/b))^n. Therefore
    n soft_b(a)-b log L_n <= max_m V_m <= n soft_b(a).
For b=0, V_m linear, and max_m V_m=n max_i a_i, with no lower error. In both cases
    soft_b(a)-b log L_n/n <= P(U) <= soft_b(a)+w0 log L_n/n.
Let n->infinity at fixed S, S', k; deduce **exact** intrinsic direct sum rule P(U)=soft_b(a). This reconciles source A8's entropy proof without requiring any width uniformity in growing ambient sets, any asymptotic entropy approximation, or a common maximizer. The error bound is new finite-power quantification of the two different widths. No inference that the ambient ordinary sum bound alone already implies the exact smaller direct sum. For nonarch singleton b=0 the maximum is forced, not a logarithm divided by zero.

## 3. Intrinsic ordinary sum and a uniform completion modulus

For common-format tensors on S' with s=|S'|>=1, at finite v the block-fold map of all summands has max-norm operator norm one at each site, so P(sum_i T_i)<=soft_(W(S'))(a). At infinity let b=W(S')+lambda/2, beta=b+s lambda/2. Use a probability vector pi_i>0. To each direct sum summand attach global coefficient pi_i^(-s/2); fold at each of the s sites by local block weights sqrt(pi_i) times identity. Every local map has operator norm (sum pi_i)^1/2=1 since a row-block map times its adjoint gives identity. Output is the original sum, and input value on the direct sum is soft_b(a_i-(s lambda/2)log pi_i). Choose pi_i=exp(a_i/beta)/Z, Z=sum exp(a_i/beta). Direct substitution shows each exponentiated term is Z^(s lambda/(2b))* exp(a_i/beta), hence output bound beta log Z. It is also the best bound of this specific probability-folding construction by minimizing sum e^(a_i/b) pi_i^(-s lambda/(2b)) on the simplex (positive Hessian, stationary choice, divergence at boundary). No claim that this is the sharpest ordinary sum estimate by every possible construction. Zero summands omitted.

Important domain detail: pi_i and sqrt(pi_i) may not belong to K. First use the fixed ambient w0 continuity from 107 to extend each finite-site sample to K_v, where at complex v these real constants are available. Then establish intrinsic bound there, restrict it back to K for all-placement compactness. This does not assume H on arbitrary complex coefficients. Only the evaluated local P extends; its domination cap uses H on K.

For final intrinsic coefficient modulus define u=max(lambda,W(S')) at finite v (including singleton) and u=beta at infinity. A soft sum bound at a smaller nonnegative width implies the one at any larger positive width: for 0<b<=u this follows from (sum x_i^(u/b))^(b/u)<=sum x_i, and b=0 from max<=sum. Thus exp(P/u) is subadditive on ordinary same-format sums. H(T)<=W(S')log N for a format of N coordinates, by decomposing into at most N simple coordinate tensors and the geometric sum rule; also P(T)>=lambda log M(T), M=max magnitude entry, by norm-one projections. Consequently for A,B over K,
    |exp(P(A)/u)-exp(P(B)/u)| <= exp(P(A-B)/u)
                                    <= N^(W(S')/u) F_v(A-B)^(lambda/u).
In particular exponent lambda/u lies in (0,1], uniformly independent of all ambient sites. This is an improvement over carrying ambient W(S)+lambda into the completion; no universal placement-independent modulus asserted. The compact family of supported P has this same modulus for every sample. Initially the same argument holds at ambient u=w0 with W(S') in the numerator (H depends only on actual placement), providing the finite-space extension required above.

K dense in K_v by definition of completion (at a complex place, K contains a nonreal element and Q so Q+Q alpha is dense in C). For every format exp(P/u) therefore extends uniquely and continuously; lower bound M(T)^(lambda/u) remains, so only the zero tensor takes value -infinity. For a fixed T in K_v, choose approximating arrays in K; evaluations of exp(P/u) converge uniformly in the compact family by the modulus, and if T nonzero the lower bound is uniformly positive. Thus P(T) itself is continuous as a function on that compact family. The extended P has the original scalar, product, inclusion, projection, direct sum and intrinsic sum rules by continuity of their operations; at zero use the exponent without taking a finite log. For K-defined L with spectator-stable uniform H budget as in AH A.1(4) the norm rule extends by approximating tensors. For arbitrary K_v-local maps approximate their finite matrices over K; operator norms are continuous, all nonzero outputs give ordinary finite inequalities, zero outputs trivial. At norm-one L approximation need not be exactly norm-one because the inherited inequality with explicit lambda log||L|| passes to the limit. This establishes contraction for K_v maps of norm<=1. No claim of arbitrary K_v nonlocal maps with unspecified H bound.

Explicit log modulus away from zero: if F_v(A),F_v(B)>=rho>0, then M>=rho/gamma with gamma=sqrt N at infinity and gamma=1 at finite v. Using |log x-log y|<=|x-y|/min(x,y) gives
    |P(A)-P(B)| <= u N^(W(S')/u) (gamma/rho)^(lambda/u)
                     F_v(A-B)^(lambda/u).
This is uniform over the supported law, fixed format and rho, and handles sequences near a nonzero target. On one site (W=0), all legs group into one vector; over K_v it can be made from a scalar F_v(T) by a norm-one column and recovered by a norm-one functional (in the finite case use a maximal entry as scalar and projection; at complex place use Euclidean unit vector and adjoint). Hence P(T)=lambda log F_v(T) exactly, with F_v(0)=0. Direct sum at a singleton is soft_0 at finite v and soft_(lambda/2) at infinity, confirming distinct normalizations; ordinary sum is bounded by max or lambda-soft sum respectively. No additional rank gain at W=0 inferred for finite places.

## 4. Full-plane compactness and stationarity: honest support rather than countable intersections

Over K use a product X_v of intervals [lambda log M(T), H(T)+lambda log F_v(T)] over all nonzero tensors with finite placements (choose set-sized coordinate representatives, grouping/trivial factor identities imposed as constraints). Each interval compact, nonempty by H>=0 and F>=M. Zero fixed separately. Tychonoff gives compact Hausdorff, not assumed metrizable. At this stage all places use their own coordinates; there is no assumption functionals from a larger ambient restrict to an admissible maximizer for a smaller ambient w0. Instead impose only the **intrinsic** ordinary sum constraints of §3, exact direct sums of §2, local and other inheritance, product/scalar/compatibility rules on support, and selected finite partial product constraints on expectations. Every fixed algebraic rule is closed in X_v (fixed nonzero evaluations, zero cases deterministically handled); expectation tests affine continuous. Moving leg constraints, if included, have fixed real displacement budget in H and inheritance or fixed projections and thus involve finitely many sites.

The space RadonProb(X_v) is compact convex in the weak-star topology: identify probabilities with positive normalized functionals on C(X_v) by Riesz representation; such functionals form a closed subset of the dual unit ball, compact by Banach–Alaoglu. For closed test C subset X_v the condition mu(C)=1 is weak-star closed: equivalently integral f=0 for all nonnegative continuous f vanishing on C. The reverse implication uses regularity (positive mass outside C yields a compact positive-mass subset of its open complement, separated from C by a continuous f=1 there). Every such closed full-measure C contains support; in a compact Hausdorff space under a Radon law the complement of support has zero mass by inner regularity and finite subcover of compact subsets by zero-mass open neighborhoods. This avoids using sequential compactness or assuming countable intersection of events where placements are arbitrary real points.

Any finite collection of global constraints involves a finite union S of sites and finitely many tested tensors, maps and place sets. Use the finite-site choice from §§1–3 for every place; embed each sample into full X_v by assigning arbitrary fixed interval values to the unrelated coordinates (continuous padding). For constraints involving across-site maps use S containing both input and output sites. The finite constraints hold after embedding because their evaluations coincide. Hence finite intersection property in prod_v RadonProb(X_v) gives a common family meeting all global constraints; support contains only functions obeying every individual closed rule, including the intrinsic bounds. The continuous completion map from each supported compact family into the full pointwise evaluations over K_v is justified by §3 for each coordinate; push forward the Radon laws, with continuous evaluation on supports. The new family does not need a simultaneous countable dense subset of the plane. Product inequality at each T over K follows from all finite partial sums: beyond a finite set including nonintegral places, terms <=0, so partial sums decrease with additional primes and stay >=0 (or marked-label bound). Thus the negative tail sum converges with no rearrangement; the sum is meaningful even though no uniform tail rate claimed.

For stationarity on K-defined arrays, a fixed translation acts by relabeling all coordinate intervals (norm and H invariant) and therefore is a homeomorphism of X_v. The global solution family is convex compact and invariant: all constraints range over all placements and translates preserve each premise. Prior 107's commuting average applies. For g_1,...,g_k translate by all integer exponent vectors in [0,L-1]^k and average the whole solution family. For each g_i its shifted pushforward differs by only the two boundary faces, total variation dual to supnorm-one tests <=2/L, even if the action identifies group elements. A subnet cluster is fixed by these finitely many translations; fixed-point conditions closed, hence compact finite intersection gives one family invariant under all translations. Extension to K_v commutes with translations by uniqueness/density. No claim all supported P individually translation invariant; only their distributions are. Uniform shift bound is on law, not pointwise P difference.

## 5. New missing proof: plurisubharmonicity with finite interpolation error and zeros

Fix any supported completed P at an archimedean (complex) place, fixed format and intrinsic u from §3, and a polynomial tensor T(z) of degree at most d. For n>=1 choose m=dn+1 and all m-th roots of unity zeta. Every coefficient of tensor power T(z)^n is a scalar polynomial of degree <=dn. Orthogonality of roots of unity, or finite geometric series, gives the exact identity
    T(0)^n = (1/m) sum_(zeta^m=1) T(zeta)^n.
When T(0)=0 the desired maximum principle is automatic. Otherwise use product/scalar rule (scalar 1/m contributes -lambda log m) and ordinary sum at intrinsic u:
    P(T(0)) <= max_(zeta^m=1) P(T(zeta)) + (u-lambda)log(dn+1)/n.
Here u>=lambda, giving nonnegative remainder. This is sharper than the unspecified O(log(n+1)/n) in AH A9, and holds for every n and fixed format. At d=0 equality. Degree d*n, not d, is the bound for the amplified polynomial. If m=dn>0 one leading term may alias into the constant coefficient: T(z)=1+z^d gives average T(z)^n=2, not 1. This is a counterexample to an undersampled shortcut, not to the manuscript.

Let n->infinity to obtain P(T(0))<=sup_(|z|=1)P(T(z)). In fact apply the same argument after any disk recentering/radius scaling to polynomial maps. For T holomorphic on a neighborhood of the closed disk, approximate uniformly by Taylor polynomials (a disk of slightly larger radius is contained in the neighborhood); by §3, exp(P(T(z))/u) is continuous and converges uniformly under this approximation. The max inequality passes in exponentiated form, and hence for P including its -infinity values. This proves a disk maximum principle on any disk with holomorphic extension to a neighborhood, not merely for polynomial coefficients.

Need submean, not just bare maximum. Write phi(z)=P(T(z)), an upper-semicontinuous function on the disk with finite values off zero arrays. For any holomorphic scalar g(z), the tensor e^(-g(z)/lambda)T(z) is holomorphic and its P equals phi(z)-Re g(z), including zeros; this is precisely the scalar rule in the complex completion. Hence for any harmonic polynomial h=Re g,
    phi(0)-h(0) <= max_boundary(phi-h).
Use boundary truncations f_M(theta)=max(phi(e^(i theta)),-M). These are continuous even at array zeros because exp(P/u) is continuous and vanishes exactly there; elsewhere logarithms continuous. For each M and epsilon>0 real trigonometric polynomials approximate f_M uniformly by Fejer means (historical Talbut). Pick one p within epsilon, and harmonic polynomial h on the disk with boundary p+epsilon; its real part form uses complex coefficients and it majorizes phi on the boundary. Its mean value h(0)=average(p)+epsilon<=average(f_M)+2epsilon. The max principle for phi-h gives phi(0)<=average(f_M)+2epsilon. Send epsilon->0 then M->infinity. The bounded-above phi and monotone convergence of C-f_M prove
    phi(0)<= (1/(2pi)) integral phi(e^(i theta)) dtheta.
This holds also if the integral is -infinity (then inequality forces center -infinity). For holomorphic T not identically zero one coefficient not identically zero supplies lower bound lambda log|coefficient|, locally integrable even at isolated zeros by holomorphic factorization, so no undefined signed integrals. If T identically zero, allow phi=-infinity on the line, as in the psh definition. Recenter/radius scale for any closed disk. Thus P on each complex coefficient format is psh by the line criterion (Vu Definitions 1.3.1,2.1.1); restrictions to arbitrary holomorphic disks also have submean. This proves A9's final assertion for each support sample, not only its expectation. No differentiability in coefficient coordinates is needed. The scalar subtraction step matters: a smooth example f(z)=-exp(-Re z) has disk maximum on boundary since f strictly increasing in Re z, yet its Laplacian equals -exp(-Re z)<0, ruling out subharmonicity. Bare maximum principle alone is insufficient; this toy function is not a tensor price and does not satisfy scalar covariance.

## 6. Exact reproductions and next task

Executed Python below with exact integers/rationals. First type test uses the direct-sum max-to-multinomial inequality of §2, not the envelope bound tested in 129, although domain of sample tuples is the same. Folding test uses lambda=2, b=2 and even s to avoid fractional powers; W(S')=1 can be realized by distinct collinear sites. It verifies numerical optimization identity, not existence of actual spectral systems. Polynomial check computes cyclic coefficient average exactly with integer convolution; alias examples deliberately use too few roots. Boundary-face check for translated boxes models the law averaging estimate, not a tensor experiment. No cryptographic targets, no Lean kernel run.

```python
from itertools import product
from math import factorial,prod
from fractions import Fraction as Q
def types(n,k):
    if k==1:
        yield (n,); return
    for j in range(n+1):
        for tail in types(n-j,k-1): yield (j,)+tail
powers=groups=folds=0
for k in (2,3):
    for a in product(range(1,5),repeat=k):
        for n in range(1,9):
            terms=[]
            for m in types(n,k):
                M=factorial(n)//prod(factorial(j) for j in m)
                terms.append(M*prod(x**j for x,j in zip(a,m)))
                groups+=1
            assert sum(terms)==sum(a)**n
            assert max(terms)<=sum(a)**n<=len(terms)*max(terms)
            powers+=1
        # lambda=2, w'=2, s even. Check exact optimal probability folding.
        for s in (2,4,6):
            p=[Q(x,sum(a)) for x in a]
            assert sum(p)==1
            assert sum(Q(x)**(1+s//2)*y**(-s//2) for x,y in zip(a,p))==sum(a)**(1+s//2)
            folds+=1
# Polynomial roots-of-unity average is constant coefficient modulo z^M-1.
# Integer convolution validates the no-alias assertion exactly.
def mul(a,b,M):
    out=[0]*M
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[(i+j)%M]+=x*y
    return out
polys=alias=0
for d in (1,2,3):
    for a in product(range(-2,3),repeat=d+1):
        if a[-1]==0: continue
        for n in range(1,6):
            M=d*n+1; cur=[1]
            for _ in range(n): cur=mul(cur,a,M)
            assert cur[0]==a[0]**n
            polys+=1
            # At M=dn the leading term folds into degree zero.
            M=d*n; cur=[1]
            for _ in range(n): cur=mul(cur,a,M)
            assert cur[0]==a[0]**n+a[-1]**n and cur[0]!=a[0]**n
            alias+=1
# Integer interval check for TV boundary loss of a translated box:
# exact rational weights on free Z^k, avoid metric-specific assumptions.
boxes=0
for k in (1,2,3):
    for L in range(1,9):
        B=set(product(range(L),repeat=k))
        for i in range(k):
            C={tuple(x+(j==i) for j,x in enumerate(b)) for b in B}
            assert Q(len(B^C),len(B))==Q(2,L)
            boxes+=1
print('powers',powers,'types',groups,'folds',folds,'polynomial checks',polys,
      'alias counterexamples',alias,'box TV checks',boxes)

```
Output: powers 640; types 11200; folds 240; polynomial checks 3100; alias counterexamples 3100; box TV checks 48. All assertions passed, zero rounding. Counts are checks of algebraic identities and a family of explicit undersampling counterexamples, not independent geometric examples.

Conditional AH A8/A9 law selection, normalization, full placement/coefficients extension, stationarity and plurisubharmonicity reconstructed with exact hypotheses. Together with 127–129 this closes the topological/analytic steps of the AH->SA bridge relative to the actual H and Aheight/Alabels. Aheight and underlying AR uniform modular-plane/accelerator existence remain unresolved independently (108–112,126–129). Neither general ERH nor BSD is verified, and no decisive global proof gap or refutation is claimed.

Next: return to [36] Theorems 3.10 and 3.11 (pinned preprint *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, Dec 19 2026, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521, lines 10482–10598 and 13164–13214); compare audit 009 and 030 and subsequent restrictions/star audits first. Specifically determine if common planar law already reconstructed suffices for the asserted restriction families on products of stars, or an additional all-dimensional gluing/compatibility implication is needed. Keep [34,36] and analytic packet (4.108) distinct from AH/SA. No professor decision needed.
