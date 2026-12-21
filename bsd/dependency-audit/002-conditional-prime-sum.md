# Checkpoint 002 — conditional prime-sum identity

Date: December 20, 2026. This reconstructs the analytic part of BSD manuscript Corollary 16.1 without assuming BSD itself. It remains conditional on the elliptic-curve Riemann hypothesis.

## Assumptions and conventions
Let E/Q have conductor N, C=sqrt(N)/(2pi), and L(s) in the classical normalization with center s=1. Assume the standard completed function Lambda(s)=C^s Gamma(s)L(s) is entire of order one, has functional equation Lambda(s)=epsilon Lambda(2-s), and all its zeros lie on Re(s)=1 (the latter is RH, not established here). Set r=ord_(s=1)L(s). Denote positive imaginary parts of noncentral zeros by gamma>0, counted with multiplicity. Order-one entire function theory gives sum gamma^(-2)<infinity; symmetry pairs the zeros.

## Identity
Define S(T)=-sum_(p^j<exp(T)) A(p^j) log(p) (T-j log(p))/p^j, including bad-prime local factors. The zero at the cutoff contributes zero. For T>=0,
S(T) = r T^2/2 + (gamma_Euler-log C)T
       + 2 sum_(gamma>0) (1-cos(gamma T))/gamma^2
       - sum_(n>=1)(1-exp(-nT))/n^2.

### Derivation
Put z=s-1. The paired Hadamard product gives Lambda(1+z)=K z^r prod_(gamma>0)(1+z^2/gamma^2). Explanation: pairing canonical genus-one factors cancels their exponential terms; the residual exponential exp(bz) is constant because Lambda(1+z)/z^r is even. The product converges locally uniformly, since the reciprocal square sum converges. Logarithmic differentiation gives r/z+sum 2z/(z^2+gamma^2).
The digamma identity Gamma'(1+z)/Gamma(1+z)=-gamma_Euler+sum_(n>=1) z/[n(n+z)] then implies
L'/L(1+z)/z^2 = r/z^3+(gamma_Euler-log C)/z^2
               + sum_(gamma>0)2/[z(z^2+gamma^2)]
               - sum_(n>=1)1/[n z(n+z)].
For real z>1/2 the absolutely convergent Euler-product logarithmic derivative identifies the left side as the Laplace transform of S. Indeed the transform of (T-u)_+ is exp(-zu)/z^2; absolute convergence justifies interchange for z>1/2.
The transforms of T^2/2, T, (1-cos gamma T)/gamma^2 and (1-exp(-nT))/n^2 give the four terms above. Both inverse-time series converge absolutely and uniformly on T>=0 by the reciprocal square bounds. S is continuous and of exponential order by the bound |A(p^j)|<=2 p^(j/2) at good primes and <=1 at bad primes; uniqueness of Laplace transforms therefore establishes the identity for all T>=0.

The remainder satisfies the explicit uniform bound
|S(T)-r T^2/2-(gamma_Euler-log C)T| <= 4 sum_(gamma>0)gamma^(-2) + pi^2/6.
Consequently 2S(T)/T^2 tends to r, with error O_E(1/T), and the quadratic-plus-linear approximation has bounded remainder for a fixed E.

## What this establishes
This conditional derivation matches the manuscript's analytic weighted-sum claim with r equal to ANALYTIC rank only. The substitution r=rank E(Q) remains precisely the BSD rank problem. It also shows that the weighted-sum asymptotic itself does not require the novel synthetic intersection machinery once RH and standard completed-function properties are assumed. The difficult dependency is establishing RH, not the conditional transform.

## Baseline sources (pre-2026-12-19)
Bober, Conditionally bounding analytic ranks of elliptic curves, Lemma 2.1, ANTS X (2012): https://antsmath.org/ANTSX/bober/paper.pdf
Watkins et al., rank and explicit formula, section 7 (public pre-2026 manuscript): https://magma.maths.usyd.edu.au/~watkins/papers/RANK7.pdf
These sources independently corroborate the explicit-formula setting. The displayed derivation uses the standard Hadamard factorization and Laplace uniqueness rather than copying their arguments.

## Dependency retrieval
OpenAI's December 19 manuscript on RH for elliptic curves and symmetric powers was located through public search. Direct open of its repository folder failed in this session; full text of its Corollary 1.4 and Theorem 12.3 has not yet been inspected. Do not claim it was reviewed.
Next: retrieve [36] and audit its exact hypotheses and novel RH argument; check whether its analytic estimate can be replaced in each BSD proof step by this conditional identity, noting that other estimates may need much stronger or more uniform results.

## Execution status
Hourly Cassandra BSD research scheduled (minute-based scheduling unavailable). Immediate research result is this bounded conditional derivation. No general rank proof or disproof; no reviewed external validation. No guarantee of continuous computation between runs.
