# Checkpoint 003 — converse and translated-interval estimate

Date: 2026-12-20. Continuation of 002, not a new claim of BSD or RH. Source manuscript independently re-read from the uploaded PDF (SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465): Definition 2.12, Lemma 2.13 (p. 18), Definition 2.14 and Example 2.15 (p. 19), equation (2.9) and its use in the proof of Theorem 1.2 (pp. 20–21), Corollary 16.1 (p. 889), reference [36] (bibliography).

## A. Converse of the conditional weighted-sum estimate

Retain the conventions of 002: the classical elliptic-curve normalization, Lambda(s) = C^s Gamma(s)L(s), C = sqrt(N)/(2pi), entire completed function with functional equation Lambda(s) = epsilon Lambda(2-s), and the ordinary absolutely convergent Euler product for Re(s)>3/2. Do NOT assume RH in this paragraph. Let

F(T) = -sum_(p^j<exp(T)) A(p^j) log(p) p^(-j) (T-j log p).

**Lemma.** If F grows subexponentially, meaning that for every real a>0 there is M_a with |F(T)| <= M_a exp(aT) for T>=0, then all zeros of Lambda lie on Re(s)=1. In particular a polynomial bound, or the claimed quadratic asymptotic in Corollary 16.1, would imply elliptic RH even without knowing the quadratic coefficient.

Proof. The function F is continuous (each newly appearing summand begins at zero). Its Laplace transform H(z)=integral_0^infty exp(-zT) F(T) dT is holomorphic on Re(z)>0: on a compact subset with Re(z)>=delta>0 take a=delta/2; the bound M_a exp(-delta T/2) dominates the integrand, and multiplication by any fixed power of T remains integrable for differentiation. For Re(z)>1/2 the absolute Euler-product derivative and the transform of (T-u)_+ give z^2 H(z)=L'(1+z)/L(1+z). Absolute interchange follows from the Hasse bound at good primes and |A(p^j)|<=1 at bad primes. Meromorphic identity on the connected right half-plane extends this equality to Re(z)>0. If L had a zero at 1+z_0 there, its logarithmic derivative would have a simple pole of positive integer residue, impossible for the holomorphic z^2 H(z). Gamma and C^s are holomorphic and nonvanishing in Re(s)>1, so Lambda cannot vanish there; the functional equation excludes the reflected half-plane Re(s)<1. QED.

Together with 002 (using order-one entire function theory there), this gives the equivalence for each fixed E between RH, the subexponential bound for F, and the stated quadratic-plus-linear estimate with the analytic central order as coefficient and bounded remainder. This is a conditional analytic equivalence, not a proof of RH. A finite-range calculation provides no such global growth bound.

## B. Conditional alternative derivation of the *unclipped* part of (2.9)

Assume elliptic RH and all the hypotheses in 002 from now on. Let r=ord_(s=1)L(s), c=gamma_Euler-log C, and B=4 sum_(gamma>0) gamma^(-2)+pi^2/6, finite for fixed E. By 002,

F(t)=r t^2/2+c t+e(t), |e(t)|<=B for t>=0.

For L>0, d>=L and t>=0, put D(t)= (d+L-t)_+ -2(d-t)_+ +(d-L-t)_+. Directly considering t<=d-L, d-L<t<=d, d<t<=d+L and t>d+L gives D(t)=(L-|d-t|)_+. Hence

-sum_(p,j) A(p^j) log(p) p^(-j) (L-|d-j log p|)_+
 = F(d+L)-2F(d)+F(d-L)
 = r L^2 + e(d+L)-2e(d)+e(d-L).

The linear term cancels exactly; absolute remainder <=4B, uniformly in d, even if d tends to infinity much faster than L. This is the rectangular cross-term estimate obtained solely from the single-interval formula of 002.

Apply to the paper's profile J = (1_[0,L) + a 1_[-d,L-d))/L with a=P^(-1), d=2 log P>L. The overlap for positive lag t is [(1+a^2)(L-t)_+ + a(L-|d-t|)_+]/L^2, as in Example 2.15. In Definition 2.14 take the linear test function psi(v)=v. The covariance of the centered Gaussian variables of variance two at angle j theta_p is 2 cos(j theta_p) = A(p^j)/p^(j/2). Thus its positive-lag coefficient is A(p^j) log(p)/p^j at good primes. Temporarily extend these coefficients to all primes with A(p^j)=a_p^j at bad primes; the all-prime sum U is

U = -[(1+a^2)F(L) + a(F(d+L)-2F(d)+F(d-L))]/L^2
  = -(r/2)(1+a)^2 -(1+a^2)c/L + error,
|error| <= (1+a^2+4a)B/L^2.

For any omitted prime q, |A(q^j)|<=2 q^(j/2) including bad primes. The overlap is at most (1+a^2+a)/L, so the absolute removal error is at most
2 (1+a^2+a) log(q)/(L(sqrt(q)-1)) <= 4(1+a^2+a)/L,
by exp(u)-1>=u with u=log(q)/2. This is independent of q and d. Taking M=S union {P} (S contains all bad primes, as specified p. 14/15 in section 2.1), with m=|M|<=|S|+1, proves

|T_linear(J)+(r/2)(1+a)^2|
<= [(1+a^2)|c| + 4m(1+a^2+a)]/L + (1+a^2+4a)B/L^2.

So the unclipped leading term and O_(E,S)(1/L) error in (2.9) have a conditional derivation uniform in the auxiliary prime and interval separation. It does not prove the Gaussian clipping estimate for psi_k. In particular the pointwise small error from clipping cannot simply be multiplied by the absolute prime weights and presented as an L-uniform error: the number and weight of primes grow with the allowed lag. The scalar correction S(J) is also a separate dependency.

## C. Source audit and historical separation

Pre-2026-12-19 baseline (not treating newer claims as established): Jonathan W. Bober, *Conditionally bounding analytic ranks of elliptic curves*, ANTS X (2012), section 2.1, Lemma 2.1 and equation (3), https://mathweb.ucsd.edu/~kedlaya/ants10/bober/paper.pdf . Rechecked the publicly indexed text: it uses unitary normalization (center 1/2), identifies prime-power logarithmic-derivative coefficients and supplies a triangular Fourier weight through a squared sinc test function. Its limit statement is conditional on RH. It is consistent with the classical-normalization derivation in 002; the converse and cross-term above were derived directly, not attributed to Bober.

New proof claim: OpenAI, *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, Dec. 19, 2026, [36]. Identified the exact 5 MB PDF and a revision recorded in the GitHub PDF viewer: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf . The public abstract describes comparing global height lower and local intersection upper bounds. Browser-index access exposed the PDF metadata only; raw PDF retrieval failed and the GitHub PDF viewer returned a loading page. No independent inspection of [36] Corollary 1.4 or Theorem 12.3 has occurred; its exact hypotheses remain unverified.

The BSD manuscript's section 2.5 explicitly uses [36] Lemma 11.13/(11.8) for the scalar term and Theorem 12.3 together with Corollary 12.5/(12.5) for (2.9), including uniformity in interval separation and one omitted prime. The conditional argument above replaces the ordinary un-clipped long-interval part only. The author's scope note https://github.com/openai/math/blob/main/lean/docs/386.md says the formalization includes elliptic RH for m=1 but not all higher symmetric powers; the linked comparator https://github.com/openai/math/blob/main/lean/ComparatorChallenges/BSD.lean is a statement with a sorry placeholder, not a proof artifact. This does not establish that the actual solution is absent or incorrect. Need full dependency and actual formalization audit, not merely comparator inspection.

## Next obligation and status

Retrieve [36] full paper or actual proof artifacts. Audit Theorem 12.3 (clipping, especially higher angular modes and summation uniformity) and scalar Lemma 11.13; reconstruct the clipping argument under explicitly stated stronger hypotheses if source access remains blocked. Then audit the geometric lower bound of Theorem 2.8. No cryptographic inference, general BSD proof, unconditional RH proof, counterexample, or decisive manuscript gap is established. The missing PDF is a retrieval blocker, not a mathematical disproof.
