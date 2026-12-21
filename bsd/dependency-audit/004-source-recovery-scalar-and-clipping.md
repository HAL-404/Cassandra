# Checkpoint 004 — recovered [36]; scalar rectangles and Gaussian clipping

Date: 2026-12-20. Continues audit 003. No unconditional BSD or RH result is established.

## 1. Source dependency successfully recovered

The uploaded BSD PDF (same SHA-256 as audit 001) was re-read in §2.1–2.5, particularly Definition 2.14, Example 2.15 and (2.9), pp. 19–21. The missing companion [36] is now accessible as the author's full LaTeX source, despite the failed raw-PDF request. The GitHub directory API at revision 25d68c071b4859f800ddbe07a3d51f37830104d2 revealed build/main.tex. Retrieved its full 47,908-line text with GitHub file access; blob SHA 12fe1d7513ec9d97d2b1977f44b4a49fa674d521.

Pinned source: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex

Relevant line ranges (1-based in fetched source, labels internal to LaTeX):
- 47117–47207: Lemma 11.13 (st:11.4), equations (11.7)–(11.10), scalar and elliptic rectangle estimates; scalar uses the claimed ERH for Dedekind zeta functions for Q, elliptic uses elliptic RH as an explicit hypothesis.
- 47221–47258: Lemma 11.15 (st:11.5), the short-interval cancellation bound (11.11), derived from geometric cost inequality (11.4), regular-profile estimate (11.5), and the scalar rectangle estimate.
- 47313–47338: critical-line proof via Laplace transform of short triangles and Lemma 11.15; elliptic RH is NOT assumed in this step.
- 47438–47510: Theorem 12.3 (st:11.7), equations (12.3)/(12.4), uniform Gaussian clipping.
- 47515–47570: Corollaries 12.4 (positive lags) and 12.5 (long intervals).
- 10226–10238: internal lemma B:dedekind states ERH for number fields and cites external ERH Theorem 1.1 and an alternate formalized project. Thus the scalar premise is not an independent proof of classical RH.

Actual full source recovered and the specified sections examined. This is materially more evidence than the earlier PDF metadata. It does not certify that the LaTeX proof is valid in all its upstream constructions.

## 2. Conditional scalar rectangle estimate — independent reconstruction

Assume **classical Riemann hypothesis for zeta**, not elliptic RH or BSD. Use the standard entire order-one completed xi function, xi(s)=1/2 s(s-1) pi^(-s/2) Gamma(s/2) zeta(s), reflection xi(s)=xi(1-s), and the usual Euler product. The center is 1/2. The alternating-series identity proves zeta(1/2) is nonzero: the alternating numerator is positive (each grouped pair positive), and 1-sqrt(2) is negative. Denote positive imaginary parts of xi zeros by gamma, counted with multiplicity. Then sum gamma^(-2)<infinity by order-one factorization.

Define for t>=0

G(t)=sum_(p,j) log(p) p^(-j/2) (t-j log p)_+,

U(t)=8(cosh(t/2)-1),

q_n=2n+1/2 (n>=0), c_*=(psi(1/4)-log pi)/2,

where psi is the digamma function. Then
G(t)-U(t)=c_* t -2 sum_(gamma>0)(1-cos(gamma t))/gamma^2
                     +sum_(n>=0)(1-exp(-q_n t))/q_n^2.

Proof: for real z>1/2 the Laplace transform of G is -zeta'/zeta(1/2+z)/z^2 by absolute Euler-product convergence. Pairing the xi zeros symmetrically about the center in the Hadamard product yields xi'/xi(1/2+z)=sum_(gamma>0)2z/(z^2+gamma^2); the residual linear exponential has zero coefficient by reflection. Logarithmically differentiating xi gives

-zeta'/zeta(1/2+z) = -xi'/xi(1/2+z) + 1/(z+1/2)+1/(z-1/2)
                     - (log pi)/2 + psi(1/4+z/2)/2.

The rational pair divided by z^2 is the transform of U(t). The digamma difference is sum_(n>=0) z/[q_n(q_n+z)]. Its divided transform inverts to the positive exponential series displayed above. The zero terms invert to the negative cosine series, as in 002. Both series converge uniformly for t>=0 since their summands are absolutely dominated by constants times reciprocal squares. Both sides are continuous and of exponential order (G(t) is bounded by summing log(n)/sqrt(n) times t over n<=exp(t)), so equality follows by Laplace uniqueness. This explicitly accounts for both scalar poles; no central quadratic term remains.

For the manuscript's even measure

K0 = cosh(t/2)dt - (1/2)sum_(p,j) log(p)p^(-j/2)(delta_(j log p)+delta_(-j log p)),

the even second primitive is H0(x)=(U(|x|)-G(|x|))/2. It has H0(0)=H0'(0)=0 and H0''=K0 distributionally. Consequently

H0(x)=c0 |x|+e0(x),
c0=(log pi-psi(1/4))/4,
|e0(x)|<=B0=2 sum_(gamma>0) gamma^(-2)+(1/2)sum_(n>=0)q_n^(-2).

For intervals I=(u,v), J=(s,t), the rectangle integral of K0 equals
H0(t-u)-H0(s-u)-H0(t-v)+H0(s-v).
This follows by integrating the second derivative in the two endpoint variables, or directly for a point mass using its triangular primitive; all sums in a finite rectangle are finite on the prime side. The signed corner combination of |x| is twice |I intersect J|. Thus

|K0[I,J]| <= 2|c0| min(|I|,|J|)+4B0,

uniform in positions, including overlapping intervals and arbitrarily distant intervals.

Changing prime weights within 1-1/p<=omega_p<=1 has bounded total variation D_w<=sum_p log(p)/(p(sqrt(p)-1))<infinity (comparison to sum_n log(n)/n^(3/2)). Removing a prime q contributes variation <=log(q)/(sqrt(q)-1)<=2, by exp(u)-1>=u with u=log(q)/2. Therefore a fixed omitted set S plus one arbitrary additional prime gives total perturbation at most D=D_w+2(|S|+1), multiplying min(|I|,|J|) in the rectangle bound. For the BSD profile J=(1_I+a 1_I')/L with a=1/P and |I|=|I'|=L, Definition 2.14's scalar sum S(J) is minus the modified K0[J,J]; hence

|S(J)| <= (1+a)^2 [(2|c0|+D)/L+4B0/L^2].

This reproduces the scalar bound used in (2.9)'s preceding argument, conditionally on classical RH, and verifies the uniformity in auxiliary prime and separation. This is not an independent proof of the classical RH assumption used in [36].

## 3. Audit and reconstruction of Theorem 12.3's clipping step

Source lines 47445–47510 define Gaussian correlations using two independent N(0,2) variables. The proof uses no explicit expansion into infinitely many symmetric powers. The crucial *upstream* hypothesis is Lemma 11.15/(11.11): for two ordered disjoint intervals of length at most fixed h<log(2), the signed angular prime sum for bounded, Haar-mean-zero clipped linear functions on the phase group G is uniformly bounded by a constant C_h independent of clipping radii, interval positions, allowed weights, and (after the finite-prime adjustment) one extra omitted prime. The group is a subgroup of unit quaternions containing -1; for fixed rotations the inner product of two unit-quaternion vectors gamma and gamma h_p^j is Re(h_p^j)=cos(j theta_p). Here we take these properties and the short-interval bound as hypotheses, not as verified geometry.

Reconstruction: Take g distributed as N(0,2I_4) and fix two clipping radii c,c'>=R. For fixed g, the angular functions gamma -> clip_c(<g,gamma>), and likewise c', are odd, hence Haar mean zero. If g is nonzero, divide by |g| to normalize: they are bounded by one and the clip radii are c/|g| and c'/|g|. Lemma 11.15 gives an absolute bound C_h |g|^2 for the signed sum on each pair of short intervals. The same holds at c=c'=infinity (identity). The omitted prime correction is bounded independently of its identity because for short pieces overlap<=h and sum_j w_(q,j)<=2, so its contribution is <=2h |g|^2.

For |g|<=R the clipped and identity functions coincide pointwise, as |<g,gamma>|<=|g|. The difference of their signed short-interval sums is therefore bounded by 2C_h |g|^2 1_(|g|>R). Averaging over g recovers exactly the bivariate Gaussian covariance in Definition 12.1: projections have variances two and correlation cos(j theta_p), including the degenerate correlations +/-1. Since |g|^2/4 has the Gamma(2,1) law, directly integrating its density x exp(-x) proves

E[|g|^2 1_(|g|>R)] = 4 (u^2+2u+2) exp(-u), u=R^2/4.

This gives an explicit 8 C_h (u^2+2u+2) exp(-u) bound on the difference for a pair of short intervals. In particular the bound is O(C_h exp(-R^2/8)) because a degree-two polynomial times exp(-u/2) is bounded on u>=0.

Subdivide any I,J using one common fixed grid of length h. No lag j log p fits into a single grid cell, since h<log 2. Only ordered pairs from distinct cells contribute, and the number of pairs is <= (|I|/h+2)(|J|/h+2). Summing their bounds gives exactly the required dependence (1+|I|)(1+|J|), with h fixed. The prime sums are finite for fixed I,J, so expectations and clipping-radius probability mixtures commute with those finite sums and are dominated by |g|^2 (finite expectation). The same constant works for differing radii, mixtures, and changing interval locations. For BSD's normalized two-interval J, the bilinear weights sum in absolute value to (1+a)^2/L^2, so this yields a uniform O(C_h(1+a)^2 exp(-R^2/8)) bound for L>=1.

Combining this implication with the conditional unclipped estimate of audit 003 establishes equation (2.9) **conditional on elliptic RH and the short-interval cancellation lemma**. This validates the Gaussian integration, tail, subdivision and normalization portions of Theorem 12.3 as implications. It does NOT establish its unconditional hypotheses. In the actual manuscript, Lemma 11.15 is also upstream of the symmetric-power RH proof itself; treating RH as a justification for that lemma without a separate argument would risk circularity.

## 4. Next upstream obligation

The geometric Lemma 11.15 proof uses (11.4) with P=0, a nonnegative energy, and the uniform short-band cost bound (11.5) to compare 2+u and 2+/-v profiles. The common scalar term is controlled by Lemma 11.13; no elliptic RH is used in this stage. The sign comparison cancels internal angular terms since h<log 2. Exact source for the two upstream cost lemmas is lines 47025–47107, especially (11.4), (11.5), and their references back to (9.42). Next audit: reconstruct the regular-profile cost estimate, including the nonnegative homogeneous submodular functional, its harmonic sorting/subadditivity proof, the positive convolution construction and the positional scaling; then trace the increment-of-cost inequality (9.42). The separate classical RH input [35] remains a candidate dependency; retrieve its source and trace its proof or clearly keep it conditional.

## 5. Historical baseline and sources

- A. Voros, *Zeta functions for the Riemann zeros*, Annales de l'Institut Fourier 53 (2003), pp. 665–699, §3.1, (28)–(29): https://www.numdam.org/article/AIF_2003__53_3_665_0.pdf . Public indexed text verifies the paired order-one xi product and zero counting discussion. No use of the post-cutoff manuscript is required for standard factorization.
- NIST DLMF 25.2.3 (alternating series, Apostol 1976), 25.4 (reflection), 5.7.6 (digamma series; Olver 1997 and Temme 1996), https://dlmf.nist.gov/25.2.E3 , https://dlmf.nist.gov/25.4 , https://dlmf.nist.gov/5.7.E6 . Classical formulas, not confirmation of RH.
- Candidate claim after baseline: OpenAI Dec. 19, 2026 [36], pinned source cited in §1. The scalar RH premise arises from the earlier claimed ERH manuscript [35] (December 2026) and is not treated as established merely because it predates this release. The mathematical derivations in this checkpoint are newly reconstructed, conditional on their stated premises; no general proof or decisive gap has been established.
