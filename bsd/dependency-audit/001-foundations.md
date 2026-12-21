# BSD proof audit 001 — foundations

Date: 2026-12-20. Source: supplied OpenAI manuscript, 896 pages, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

## Claim and dependency map
- Theorem 1.1: equality of algebraic and analytic ranks (p. 1).
- Theorem 1.2: independent points imply vanishing, hence algebraic rank <= analytic rank (pp. 2, 13–505).
- Theorem 1.3: vanishing implies independent rational points, hence analytic rank <= algebraic rank (pp. 2, 506–888).
- Reference [36], Riemann hypothesis for elliptic curves and symmetric powers (2026-12-19), Corollary 1.4: analytic rank via weighted prime sum. This is a major dependency, not established here.
- References [34] (Tate–Shafarevich groups), [35] (extended RH for Dedekind zeta functions), and [36] supply arithmetic restriction/intersection machinery. The authors state neither rank inequality requires finiteness of Sha, but dependency independence needs auditing.
- References [33] and [37] concern low Selmer corank; not substitutes for the general-rank arguments.
- Earlier arithmetic tensor geometry references [66], [67] must also be tracked.

Public source index: https://github.com/openai/math
Historical baseline and official problem statement: https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/

## Independent reconstruction A: Frobenius recurrence
For a good prime p, let alpha and beta be the roots of X^2 - a_p X + p. Let A_j=alpha^j+beta^j. Multiplying the quadratic identity by powers of each root and adding yields
A_0=2, A_1=a_p, A_j=a_p A_(j-1)-p A_(j-2), j>=2.
In particular A_2=a_p^2-2p. This algebraic identity is proved here; its arithmetic interpretation uses the standard elliptic-curve Frobenius theorem. The supplied paper's Example 16.2 agrees with independently enumerated points (see experiments).

## Independent reconstruction B: triangular weights
For I=[0,T] and u>=0, the intersection of I and I-u has length max(T-u,0). Taking u=j log p gives T-j log p when p^j<exp(T). This explains the exact weight but does not establish any weighted prime-sum asymptotic.

## Independent reconstruction C: required linear coefficient
Write w=s-1 and completed function Lambda(s)=C^s Gamma(s)L(s), C=sqrt(N)/(2pi). If the order of vanishing is r and Lambda is holomorphic with the stated functional equation Lambda(1+w)=epsilon Lambda(1-w), the nonvanishing factor after dividing by w^r is even. Its logarithmic derivative has zero constant term. Hence
L'/L(1+w)=r/w - log C + gamma_Euler + O(w).
This establishes the local Laurent constant conditional on the standard completed-function hypotheses. It matches the linear coefficient of the paper's Corollary 16.1.
It does NOT establish the O(1) global error: the contour or explicit-formula analysis must account for other zeros, convergence and uniformity. In particular the claimed reference [36] is not bypassed by this local calculation.

## Next proof obligation
Audit reference [36], Corollary 1.4 and Theorem 12.3; distinguish established analytic number theory from new synthetic geometry. Independently derive the weighted sum conditionally on the elliptic-curve RH, then assess the new RH proof. Inspect the height-comparison inequalities in Part I and the rational-point recovery in Part II. No mathematical gap has yet been established and no general BSD theorem has been replicated.
