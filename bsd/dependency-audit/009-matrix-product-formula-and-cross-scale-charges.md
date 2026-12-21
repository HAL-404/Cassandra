# Checkpoint 009 — arithmetic product comparison on matrices and conditional cross-scale charges
Research date 2026-12-21. Continues audit 008. No independent global BSD or RH proof.

## 1. Sources, chronology and recovered dependencies

Read the charter, Dec 21 log and audit 008 before proceeding. Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-fetched [36] at commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521:
https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex

Pinned line ranges: 9633–9677 Theorem 3.2 (B:gp); 9699–9730 proof roadmap and examples; 10482–10598 Euclidean tensor formula (Theorem 3.10); 13164–13214 extension to products of stars (Theorem 3.11); 13232–13342 height condition and reduction to local envelopes; 28178–28237 Lemma 4.15 orthogonal invariance and product inequality (4.79); 28838–28855 matrix charge (4.104)–(4.105); 28883–28934 angular mass, branch conditions and Proposition 4.20 (4.107)–(4.108); 29414–29498 Proposition 4.21 and proof (4.132)–(4.136); 29500–29511 intermediate comparison; 29851–29893 sample construction and Proposition 4.24 (4.154); 29912–29974 deduction of (4.154) from (4.133).

Theorem 3.2 is not merely the ordinary scalar product formula. It asserts a single geometric H and families of local functionals with a mean fixed independently of the tensor, multiplicativity, Gaussian-width direct sum formula, convexity, monotonicity and comparison over every finite set containing nonintegral places. Its proofs in Theorems 3.10–3.11 rely on Euclidean modular flats and compatibility across star apartments. Recovered referenced public LaTeX sources at the same commit:
- [AR] Arithmetic tensor geometry, Dec 11 2026, preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex, blob 0a77d073455e0aad605714aed0fc009598b633a6. Theorem 5.8 (source label modular:thm:flat, lines 1279–1281) asserts modular spectral flats for every positive integer dimension; following lines 1283–1293 identify the dimension-induction and related corollary. Fetched source and statement, not independently verified.
- [AH] Adelic comparison for tensors and Hodge filtrations, Dec 11 2026, preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex, blob c9f3e651efefe398c041b98ee0825b394d040f81. Lines 386–411, label thm:Aprices, asserts comparison with distributions at every place (including separately normalized archimedean rule) and all tensors over K. Fetched statement.
- [SA] Simultaneous adelic comparison and arithmetic tensor geometry, Dec 14 2026, preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81. Lines 215–237, Theorem 1.3, label thm:A3, asserts a law at scale one on places and local functionals over Qbar, with P_lambda(T;x)=lambda P_1(T;x/lambda), pointwise domination for integral tensors and simultaneous averaged product inequality. The source contrasts this common law with per-tensor suprema in ERH §4.3.
- [ET] Euclidean geometry in the asymptotic spectrum of tensors, Nov 24 2026, preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/; directory checked, main.tex blob 724e7c8cb2e5fa6f7045d4698225bab7dc5f214b plus component files (e.g. width.tex 9284d3abd9a8e50a835e7fa9d5e5a363fd119dd1). Not yet audited.
All paths are relative to https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/ . These are pre-Dec-19 *candidate* manuscripts, not established baseline theorems merely because of their dates. No external dependency is being substituted as an established premise.

Classical baseline independently dated before the cutoff:
- V. Strassen, The asymptotic spectrum of tensors, J. Reine Angew. Math. 384 (1988), 102–152, DOI 10.1515/crll.1988.384.102, https://eudml.org/doc/153001 (bibliographic record confirmed via author's publication list https://www.math.uni-konstanz.de/~strassen/publ.html). Does not itself state the new adelic law.
- A. Sutherland, MIT 18.782 Arithmetic Geometry, lecture 7 (2013), §7.3, Theorem 7.6, https://ocw.mit.edu/courses/18-782-introduction-to-arithmetic-geometry-fall-2013/809d3d3d9f68d4d6eff3c4f064eee30d_MIT18_782F13_lec7.pdf . Actual statement of the usual product formula was retrieved, including normalization by ideal norm and squared complex absolute value; in [36] those powers are instead in the weights n_v.
- Classical Smith normal form over a PID; determinantal divisor identity checked in X. Wu (2020), UChicago REU, p.10, Definitions 3.8–3.9 and discussion, https://math.uchicago.edu/~may/REU2020/REUPapers/Wu%2CXinkai.pdf . Independently follows from invertible row/column operations and Cauchy–Binet.

## 2. Proved restricted arithmetic product formula for arbitrary two-point matrices

Let T be a nonzero rectangular matrix over a number field K, of rank r>=1, with its two indices placed at points of positive distance s. Use natural logs and lambda=1/t>0. This verifies Theorem 3.2's product inequality for the entire two-point case without postulating existence of the general tensor functionals. Any functionals satisfying the source's restriction and direct-sum rules MUST take the values derived below; these formulas also define them on this class.

Over K, reversible row and column maps take T to a diagonal of r units and zero blocks. Thus H(T)=s log r. At a finite place v, over the local DVR, integral and reversibly integral row/column maps diagonalize T (if necessary first multiply by a scalar to clear denominators, then undo that scalar using the scalar rule). Write nonzero local elementary divisors d_(v,i), and nu_(v,i)=-log|d_(v,i)|_v. Their signs need not be nonnegative for nonintegral matrices. Zero rows/columns may be removed and restored by integral maps without changing the value. Since the width of two points is s, the forced local value is
P_(v,t)(T)=s log sum_(i=1)^r exp(-lambda nu_(v,i)/s).
The law on functionals is immaterial for these values, which are fixed by the matrix alone. Jensen's inequality (or AM-GM) gives
H(T)-P_(v,t)(T)<= (lambda/r) sum_i nu_(v,i).
If T is integral at v then every nu_(v,i)>=0, so also H-P>=0. At almost every place all nonzero elementary divisors are units, giving zero deficit. For rank r the product of the r nonzero elementary divisors generates the ideal of all r-by-r minors over the local DVR. Choose one nonzero r-by-r minor delta of T over K, fixed at all places. Then sum_i nu_(v,i)<=-log|delta|_v. Indeed the norm of any individual minor is at most the maximum norm of the minors, which is the norm of their ideal generator. Summing this signed inequality over ALL finite places and using the classical product formula,
sum_(v finite) n_v(H-P_v)<= (lambda/r) sum_(sigma infinite) n_sigma log|sigma(delta)|.
The product formula here uses weights n_v=[K_v:Q_p]/[K:Q] at v|p with |p|_v=p^-1, and 1/[K:Q] or 2/[K:Q] for real or complex places with the ordinary absolute value. This is the same normalization as Theorem 3.2.

Each embedded submatrix has Frobenius norm <=||sigma T||_F. Hadamard's inequality and AM-GM on the squared norms of its r columns imply
|sigma(delta)| <= (||sigma T||_F/sqrt(r))^r.
Hence the strengthened bound
sum_(v finite) n_v(H-P_v)<=lambda (sum_(sigma infinite) n_sigma log||sigma T||_F - (log r)/2).
Any finite set containing all nonintegral places has no larger signed sum: omitted terms are nonnegative. This proves (B:product) for every two-point matrix, with an explicit improvement at rank >1. At coincident points the width is zero: H=0, P_v=lambda log max_i,j |T_ij|_v, by extracting a largest entry and reversibly recovering the tensor by integral restrictions. Pick a fixed nonzero entry delta; then -log max|T_ij|<=-log|delta|, and use the same product formula and norm bound without the rank term. This covers the zero-width edge case.

In this restricted setting the rules are consistent under independent row and column maps, block sums and products of matrices at the same pair of points by the local normal form. It does not show compatibility across different placements with three or more points, especially when regrouping changes the tensor flattening. Thus Theorems 3.10–3.11, [AR] and [ET] remain substantial.

### Exact bounded numerical check

For all nonzero 2-by-2 integer matrices with entries in {-2,-1,0,1,2}, use integer determinantal divisors (gcd of entries g, determinant D if nonzero); diagonal factors are (g,|D|/g) or (g,) if D=0. At width s=1 and lambda in {1,2,3}, exp(total deficit)=product_p r/sum_i p^(-lambda v_p(d_i)). Its square is rational and should be <=(||T||_F^2/r)^lambda. Test without logs or floating-point rounding:

```python
from fractions import Fraction as F
from itertools import product
from math import gcd

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0: n//=p
        p+=1
    if n>1: yield n

def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e

counts=[0,0,0]; tight=0; tests=0
for a,b,c,d in product(range(-2,3),repeat=4):
    g=gcd(gcd(abs(a),abs(b)),gcd(abs(c),abs(d)))
    if not g: continue
    det=a*d-b*c
    diag=[g,abs(det)//g] if det else [g]
    r=len(diag); counts[r]+=1
    disc=abs(det) if det else g
    for t in [1,2,3]:
        P=F(1)
        for p in factors(disc):
            P*=r/sum(F(1,p**(t*vp(x,p))) for x in diag)
        bound=F(a*a+b*b+c*c+d*d,r)**t
        assert P*P<=bound
        tight+=P*P==bound
        tests+=1
print(counts[1:],tests,tight)
```

Actual output [128,496] 1872 96. All 1,872 assertions passed; 96 achieved equality in the strengthened bound. Only small ordinary matrices, not cryptographic targets.

## 3. Proposition 4.21: cone mass and threshold bounds

The source defines angular mass (4.106) by sqrt(2pi) E[r 1_B] for a standard Gaussian projected onto orthonormal coordinates r,z, with B in r>=0. Let h=D z, theta=T/D>0, 0<epsilon<=1/4, theta<=1/10, kappa=epsilon^2/2. In the cone B used at 29447–29451, -a r<=z<=b r with a=2 epsilon theta and b=(1+epsilon)theta. Condition on r and use independent normal density bounded by 1/sqrt(2pi); then
omega <= (a+b) E[r^2 1_(r>=0)] = (1+3epsilon)T/(2D).
This verifies the claimed mass bound. In fact by differentiating the integral over r with respect to b, its contribution from 0<=z<=b r has derivative
sqrt(2pi) integral_0^infty r^2 phi(r)phi(br) dr = 1/[2(1+b^2)^(3/2)],
since the r^2 integral on a half-normal is half its second moment. Integration from zero gives b/(2 sqrt(1+b^2)); reflection gives the a-side. Thus
omega=(a/sqrt(1+a^2)+b/sqrt(1+b^2))/2.
Convexity of (1+x)^(-1/2) gives 0<=(a+b)/2-omega<=(a^3+b^3)/4. This supplies precise additional slack independent of the band and choices of means.

Next take f=(1-epsilon)h+epsilon T psi(r) on the band, 0<=psi(r)<=r (original psi=r). The elementary inequalities used in 29473 and 29479 hold:
- If r>=0, h<-2epsilon Tr, then f <= epsilon(2epsilon-1)Tr<=0.
- If h>(1+epsilon)Tr, then f/h <=1-epsilon+epsilon/(1+epsilon)=1-epsilon^2/(1+epsilon)<=1-kappa.
- On B, f<=((1-epsilon)(1+epsilon)+epsilon)Tr=(1+epsilon-epsilon^2)Tr<=2Tr, so 0<=f_+<=2Tr.
Off the positive band no branch test is imposed. With psi=r and r<0 the displayed linear form always satisfies f<=(1-kappa)h_+, directly from epsilon>=kappa. These estimates support the claimed second-holding argument; the implication from coordinate/branch depths to actual pressure bounds requires the manuscript's spectral conditions and row/colength realization and has not been verified simply by this geometry.

For the supports in 29506–29511, put H1=-h, J1=H1+T psi(r), and H2=max(H1,kappa H1), J2=max(H2,epsilon J1). Then H2 lies between H1 and kappa H1. If J1>=0, H2<=J1 (when H1>=0, H2=H1; otherwise H2<=0), and epsilon J1>=kappa J1, so kappa J1<=J2<=J1. If J1<0 then H1<=J1<0, H2=kappa H1<=kappa J1 while J1<=epsilon J1<=kappa J1, hence J1<=J2<=kappa J1. Thus each support moves toward zero between configurations 1 and 3, exactly as required by the conditional comparison after (4.100).

The convexity step 29481–29483 also has a short rigorous numerical implication. For a convex pressure-increment function F(u) finite on [0,1+delta], if F(1)=F(1+delta)=C, then increasing secant slopes give C-F(0)<=0, hence F(0)>=C. The extra holding at displacement -delta f must have vanishing cost uniformly as delta decreases through the chosen ordered limits; that assumption is necessary to remove it. Similarly a convex, bounded-above function on (0,infty) is nonincreasing, since a positive secant slope would force unbounded growth. This establishes the final interpolation implication in 29936 conditional on the stated pressure identities.

## 4. Error bookkeeping from (4.133) to (4.154)

Assume Proposition 4.20's common angular packet list with (4.107), and crucially (4.108) for EACH choice, repetitions, interleavings, and finite splitting. The expected height and entropy alone cannot yield (4.108); correlations between repeated operations are exactly the obstacle. Let C_v be the adjusted local means called L_v in source 29491, G the adjusted global mean, and E the sum of nonnegative entropy errors. If G>=C_v, C_v<=P_v, P_*<=G+E, then P_*-P_v<=G-C_v+E and the RHS nonnegative, giving (P_*-P_v)_+<=G-C_v+E. The entropy contribution per test E<=3T omega exp(-2 L_n), L_n=(log n)^2, is <=(3/2)(1+3epsilon)(T^2/D) exp(-2 L_n). Profile cutoff contribution T m omega exp(-3 L_n) <=(1+3epsilon)m T^2/(2D) exp(-3 L_n). With m/n in a fixed compact set and fixed total place weight W, any fixed multiple of these is o((T^2/D) exp(-L_n)), uniformly in T,D,epsilon within their ranges. Thus the error absorption in 29489–29497 is valid if the preceding pointwise pressure and cone packet assumptions hold with constants depending solely on each fixed parameter range, not list length.

For (4.105), let l_i be the weighted archimedean log Gram–Schmidt residuals of a square integral unimodular matrix g, divided by the source scale t, ordered by decreasing scores. The sum of the first k is the normalized log product of the residual norms = log Euclidean norm of the wedge of the first k columns, averaged over embeddings. Pick a nonzero integral k-minor; the global product formula gives the average log absolute value of this minor >=0. Wedge norm dominates the minor, so S_k=sum_(i<=k) l_i>=0. S_n=0 because det g is a unit. For probabilities pi_i proportional to exp(a_i/A0), sorted nonincreasing, summation by parts yields sum pi_i l_i=sum_(k<n)(pi_k-pi_(k+1)) S_k>=0 independent of tie-breaking (coefficients within ties vanish). Furthermore residual length at every embedding between 1/||g^-1|| and ||g|| follows from its being minimum ||g(e_i+sum_(j<i)c_j e_j)|| over coefficients. For real random variable X in [a,b], the log MGF derivative of order two is the variance under the tilted law, <=(b-a)^2/4 by comparison with the midpoint. Integrating twice gives log E exp(z X) <= z E X + z^2(b-a)^2/8 for all real z; thus sigma0=(b-a)/2 suffices in (4.104). This verifies sign and variance-proxy assertions of (4.105), not the nontrivial charge bound on general placed tensors.

At 29968 the matrix term reduces to a tilted expectation E[e^(f/J)g]/E[e^(f/J)] with bounded real f,g and E g=0. If |f|<=F, |g|<=G_0 and J>=1, put u=1/J. The numerator differs from u E(fg) by <=G_0 F^2 e^F u^2/2, denominator differs from 1 by <=F e^F u and is >=e^-F. It follows by subtracting u E(fg) times the denominator and dividing that
|E[e^(f/J)g]/E[e^(f/J)] - E(fg)/J| <= (3/2) G_0 F^2 e^(2F)/J^2.
Thus (4.150) identifying F0=lim E(fg) indeed gives the first-order matrix cost at lines 29965–29971 with uniform bound depending only on this factor. For each box at scale lambda2 the algebra in 29958 uses 2 s^2=n^3 M_n N/lambda2^2. Substitution gives (1+3epsilon)lambda2 xi (m/M_n)(omega R_w+o(1))/J, as asserted. With T=(n/lambda2)L xi, the exponential remainder after division by s is at most Nm T^2 exp(-L_n)/(s^2 J L)=2 (m/M_n)(L xi^2/(nJ)) exp(-L_n), tending to zero for each fixed J. With epsilon=1/(8J), kappa=1/(128J^2), L=J^5, one has L'=kappa L=J^3/128 and (J L)^(-1/2)=J^-3. The resulting box error is O(lambda2/J^2) plus the ordered-limit o(1), and the matrix term has error O(lambda2/J^2)+O(lambda2/J^3), conditional on the bounds at 29971 and the exact recovery of the original average at 29950.

Finally, for a list of finite length, if (4.133) holds for the intermediate systems including arbitrary splits with the stated additive per-factor charges, and the scale comparisons D^(1)<=D^(2)<=D^(3) are valid (conditional on (4.100), normalization and local pressure identities), sum the scalar inequalities as in 29944–29948. Divide by W and take the ordered t,N,n limits with each J fixed. Then the explicit charge estimates yield (4.154) with each error O(J^-2) in the normalized value at fixed factor parameters. This gives a rigorous conditional reconstruction of the bookkeeping, not verification that the packets of (4.108) or the common tensor laws exist.

## 5. Next obligations

The central unresolved dependencies are now localized before the formal rescaling: Theorem 3.10's modular comparison over Qbar (in particular [AR] Theorem 5.8 and compatible Hilbert functionals) and the height condition / branching proof of Theorem 3.11; separately the per-outcome, repetition- and splitting-stable (4.108) of Proposition 4.20. An ordinary matrix product inequality, proved fully here, is not a substitute for these multi-point laws. Next trace the proof of Theorem 3.10 through its local envelope and modular-comparison lemma and inspect Theorem 5.8's dimension-induction premise; try to reconstruct one bounded portion of the multi-point height condition, or find explicit mathematical obstruction. Then audit packet creation/interleaving in (4.108). Continue to distinguish older novel manuscripts from classical results. No overall proof or decisive gap yet.
