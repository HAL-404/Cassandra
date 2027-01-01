# Audit 224 — quaternionic profile moments and CM normalizer

Date: 2026-12-31. Continuation of audit 223. Candidate source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, December 19, 2026, PDF pp.506–508, §8. The uploaded PDF SHA-256 remains `3f159abc3488649cae83cd96397c596d8ed66684a8a8a33dc85411d2880c05e465` (the local recomputation used by audit 223 is the authoritative recorded hash; this audit does not alter the PDF).

## Bounded increment

The Chapter-8 profile is

`e^(x/2) P(x,gamma) = (b + 4 <gamma,q>) 1_I(x) / L`,

where `gamma` is a unit quaternion, `I` has length `L`, and `b >= 8 |q|`.
For any probability law on unit quaternions with

`E[gamma] = 0` and `E[gamma_i gamma_j] = delta_ij / 4`,

the profile has mixed degree exactly `q`:

`integral gamma (b + 4 <gamma,q>) dHaar(gamma) = 4 (I_4/4) q = q`.

The scalar term vanishes by the first-moment identity. The same covariance gives

`E <gamma,q>^2 = |q|^2 / 4`.

Pointwise positivity is independent of the law: by Cauchy–Schwarz,

`b + 4 <gamma,q> >= b - 4 |q| >= 4 |q| >= 0`.

Thus `b >= 8 |q|` supplies a factor-of-two slack over the minimal nonnegativity condition `b >= 4 |q|`. Since `I` is bounded and open, the profile is lower semicontinuous when its indicator is interpreted with the stated open-set convention, and its support closure is compact.

## Full unit-quaternion versus CM normalizer

Identify the unit quaternions with `S^3` in `R^4`. The normalized Haar law on the unit-quaternion group has zero first moment and covariance `I_4/4` by invariance under the coordinate sign changes and permutation symmetries of the sphere (equivalently, all coordinates have equal second moment and their squared sum is one).

For the CM Sato–Tate normalizer `N(T)=T union jT`, the normalized Haar law is the half-and-half mixture of Haar measure on the two circle components. Each component is a great circle in one of the orthogonal planes `(1,i)` or `(j,k)`. The first moment is zero on each component. The component covariances are respectively

`diag(1/2,1/2,0,0)` and `diag(0,0,1/2,1/2)`,

so their equal mixture is again `I_4/4`. Therefore the first and second moments used by the profile are the same for the full unit-quaternion group and for the CM normalizer.

This agreement is only a second-moment statement. A fixed circle `T` alone has covariance `diag(1/2,1/2,0,0)`, not `I_4/4`; replacing the normalizer by one connected component would invalidate the mixed-degree calculation for general quaternionic `q`. Higher moments also differ between the two groups, so any later step using fourth or higher moments needs a separate audit.

## Exact finite checks

`224_quaternion_profile.py` uses rational arithmetic. It checks:

1. signed coordinate-axis cubature for zero first moment and covariance `I_4/4`;
2. an eight-point symmetric cubature on the two normalizer planes with the same first two moments;
3. the fixed-circle covariance counterexample;
4. positivity for representative `(b,q)` pairs;
5. `E <gamma,q>^2 = |q|^2/4` for both cubatures.

Observed output:

```
axis first/second moments: PASS
normalizer first/second moments: PASS
fixed-circle covariance distinction: PASS
profile positivity and quadratic mixed moment: PASS
```

These are exact finite algebra checks, not Haar sampling and not evidence that the manuscript's arithmetic-category label law exists. In particular, the source's assertion that Frobenius labels have the required Haar law remains an external dependency.

## Source and historical boundary

Public mathematical references consulted for the group identification:

- Andrew Sutherland, *Sato–Tate distributions*, MIT notes (2014), which describes the `SU(2)` and CM normalizer cases: https://scripts.mit.edu/~kedlaya/wiki/images/8/8c/Sutherland-ST.pdf
- Pierre Deligne course notes, *The Sato–Tate group of an elliptic curve*, which identifies the CM group as the normalizer of the circle in `SU(2)`: https://www.college-de-france.fr/media/professeurs-honoraires/UPL47720_cours_Taiwan_avril__10juin_2011_.pdf

These are pre-2026-12-19 public references and are retained as historical baseline. They support the abstract group/moment calculation, not the candidate manuscript's [36] Theorems 9.1 or 11.4, nor the generalized arithmetic-category realization.

## Status

Proved in this increment: the profile's positivity and mixed-degree/mixed-second-moment algebra under the stated first/second Haar-moment hypotheses; the full-group and CM-normalizer moment agreement; and the fixed-circle counterexample.

Still open: the candidate source's actual Haar-label distribution, Theorem 11.4's quantitative determinant/degree estimate, the rank/dimension formula (8.0), compatibility of cuts and tensor products, and the subsequent rational-point construction. No contradiction to BSD or unconditional proof was obtained.

Next obligation: audit the determinant coefficient formula in (8.0) for `n=2`, then test the claimed quaternionic `ran`-power coefficient extraction against explicit Hermitian matrices before accepting the general rank formula.
