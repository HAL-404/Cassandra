# 027 — Laurent denominators and number-field trace
Date: 2026-12-21. Continuation of audit 026; pure mathematical comparison.

## Sources and scope
Read current charter, latest research log and audit 026. [AR], *Arithmetic tensor geometry*, source dated 2026-12-11, pinned [commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Part IV: 5594–5675 (ordinary sum and coefficient bounds), 5676–5824 (certificates and modular obstruction), 5826–5918 (size and covering), 5931–6071 (archimedean transfer), 6073–6114 (one-cut variant). Uploaded BSD manuscript hash freshly checked: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Candidate claims remain separate from the historical pre-Dec-19 baseline.

Historical dependency: W. Banaszczyk, *New bounds in some transference theorems in the geometry of numbers*, Math. Ann. 296 (1993), 625–635, [DOI 10.1007/BF01445125](https://link.springer.com/article/10.1007/BF01445125); [AR] cites (2.2), p.632. Publisher record is accessible but full text is subscription-only; the EUDML route failed. Independent scholarly verification of the precise inequality in J.-B. Bost and K. Kühnemann, *Hermitian vector bundles and extension groups on arithmetic schemes. I. Geometry of numbers*, Regensburg preprint 02/2007, [Theorem 3.7.2, equation (3.54), p.46](https://epub.uni-regensburg.de/13828/1/MP77.pdf#page=47). It states for a rank-r Euclidean lattice L that its covering radius times the shortest nonzero length in its Euclidean dual is at most r/2. This is used only as a classical nonconstructive existence theorem in the field approximation argument. No paid access or operational lattice experiment.

## 1. Laurent extraction, interpolation, and denominators
Here all logs are base two. Let W(z)=sum_(j=-D)^D A_j z^j, with integer coefficient tensors of identical format, and C=max_j||A_j||_F. For integer b>=0, set Z_b=sum_(j>=-b) A_j 2^j. By geometric summation,
    Z_b belongs entrywise to 2^(-b) Z,
    ||W(2)-Z_b||_F <= C sum_(j<-b)2^j = C 2^(-b)
(the sum is over a smaller finite set, or empty). This is an absolute error bound, not relative to a possibly enormous W(2). The coefficient integrality is essential; replacing signed binary digits with arbitrary rational coefficients need not give the stated denominator.

To recover Z_b from evaluations, let p(z)=z^D W(z), a tensor polynomial of degree <=2D. Choose any 2D+1 distinct nonzero rational nodes x_i and scalar Lagrange polynomials L_i(z)=prod_(j!=i)(z-x_j)/(x_i-x_j). Entrywise p(z)=sum_i x_i^D W(x_i)L_i(z). Applying the scalar linear functional sum_(j>=D-b) 2^(j-D)[z^j] to both sides yields Z_b as a linear combination of these evaluations. The scalars can be arbitrarily large; their size has no role in the ordinary spectral value because a nonzero scalar is an invertible restriction on one factor (audit 025). The coefficient integrality of Z_b is derived from W, not from the interpolation weights.

For a uniform certificate bound H(W(x_i))<=M in the ordinary axioms and fixed support scale Δ, the resulting bound is H(Z_b)<=M+Δ log(2D+1), uniformly across H. If each W(x_i) has at most 2m terms of bound t(w-g/2), use M=t(w-g/2)+Δ log(2m). This verifies the algebra of [AR] 5777–5824.

Here is the parameter estimate in that lemma. Round complex parameters with error at most 2^(1-s) in modulus. If their moduli before rounding are <=2^M with M>=1, the rounded moduli are <=2^(M+1); for a monomial of degree d, telescoping across its d factors gives error <=d 2^(1-s)2^(d(M+1)). A polynomial entry with coefficient l1 norm <=2^h has total error at most 2^(h+1-s)d 2^(d(M+1)). There are D_Y entries, so multiply by sqrt(D_Y) for the Frobenius bound. Taking real parts first and adding conjugate pairs keeps real integral coefficients after replacing each rounded signed binary expansion by a Laurent polynomial with Gaussian integer digits; include real scalar halves as separately rounded parameters. This uses conjugate-pair rounding. With d,h,log D_Y polynomial in (J,t) and M<=(1+t)^O(1)2^poly(J), s=ceil(2^(J^C0)) for a sufficiently large fixed C0 dominates the displayed terms for every fixed t=ceil(J^B), provided the source's exponents in poly(J) are independent of B. Each digit polynomial has l1 norm O(s) and exponents in [-s,s] eventually; hence log C <= (log D_Y)/2+h+d log O(s), polynomial in (J,t). With b=ceil(P^(1/20)), q=floor(P^(1/10)), P superpolynomial, b/q and 2^(-b) C are both superpolynomially small in J for each fixed B. Also log(2ds+1)=poly(J)+O(log t) with the polynomial exponent independent of B. In [AR] the resulting spectral upper bound is at most tw-(47/100)tg+poly(J)+O(log t) because Δ<=3 and log m<=tg/100+poly(J)+O(log t). If the planar modular lower bound applies, alpha,beta are superpolynomially small, so lower bound tw-O(1) follows as log D_Y=t log D_X and diameter <=Δ<=3. Choose B larger than the uniform polynomial overhead exponent plus the inverse-gap exponent; contradiction. This is conditional on the stated uniform certificate hypotheses and the earlier planar theorem, not an independent existence proof of modular flats.

## 2. Denominator-ideal normalization and trace divisibility
For a nonzero joint tuple A in a number field K of degree r, at a finite place v over a rational prime p let ord_v take integer values on K_v^*, let e_v and f_v be its ramification index and residue degree. Normalize |a|_v=p^(-ord_v(a)/e_v), d_v=e_v f_v/r. Put m_v=max(0,max_(a in A, a!=0)(-ord_v(a))). The integral denominator ideal b_A={x in O_K : xA subset O_K} has local exponent m_v, so
    log N(b_A)/r = sum_v (f_v/r)m_v log p = sum_v d_v h_v(A).
For the zero tuple b_A=O_K and the equality is trivial. The explicit restriction to O_K matters: if instead one allowed arbitrary x in K, a tuple of integral nonunits could yield a *fractional* ideal with negative valuations, whereas h_v is nonnegative. For any q>=0, xi in 2^q b_A implies xi a in 2^q O_K for every entry, because ideal multiplication is entrywise. The field trace of each algebraic integer is a rational algebraic integer, hence in Z. It follows that Tr_(K/Q)(xi A) is entrywise in 2^q Z. This proof is independent of the size of the trace.

Under the [AR] covering hypothesis, closed local finite balls with value-group radii give a coset of a fractional ideal b after clearing finitely many denominators and using CRT. At a prime v, its exponent is -e_v r_v/log_2 p, an integer by the radius hypothesis. Thus N(b)=2^(-r sum_finite d_v r_v). In the usual Minkowski embedding with sqrt(2) weighting of each complex pair, the real inner product equals the trace pairing with complex conjugation in the complex coordinates. Consequently the trace-dual of b is b^(-1) D_K^(-1) (where D_K is the different), using invertibility of nonzero fractional ideals in O_K; its Euclidean realization is conjugated on complex pairs. For a nonzero x in this dual ideal, the principal ideal (x) is contained in it and |N(x)|>=1/(N(b)|disc K|). AM-GM on the squared archimedean moduli, repeated twice at complex places, now gives
    lambda_1(L*) >= sqrt(r) * 2^(sum_all d_v r_v) / |disc K|^(1/r)
for the scaled Euclidean lattice in [AR] 5859–5918. At their stated radius threshold the lower bound is r^(3/2). The cited transference theorem makes the covering radius at most 1/(2 sqrt(r))<=1, so the required balls contain a common element. Undoing the scale is valid: each real coordinate error is <= its radius, and each complex pair has norm <=1 in the scaled sqrt(2) coordinates, which is stronger than the desired complex disk bound. This establishes the existence implication conditional only on the historical ideal and transference facts; it gives no procedure for finding that element.

## 3. Trace precision comparison in the archimedean-transfer proof
Use [AR] 5931–6071 with P<=H, g=o(1) and g bounded below by an inverse polynomial, rho Q>=H/g^4, t=ceil(J^B), q=floor(P^(1/10)). Once the stated size of U is verified, the prescribed finite conditions contribute >=-q-tH to the weighted radius sum, suppressed archimedean balls contribute >=-4tH, and selected places contribute rho g^2tQ/3. Thus total >=-q-5tH+tH/(3g^2). Since q<=H, this dominates the covering threshold log(r |disc K|^(1/r))=poly(J) for large J: P dominates every fixed polynomial and 1/g^2 tends to infinity. The occurrence of e_iota=1 at real places and 2 at complex places is necessary. For real Y and approximation iota(U)=Y^t+e, a multiplier iota(xi)=1/e_iota+delta with |delta|<=2^(-4tH) yields the special trace contribution Y^t plus an error bounded by e_iota(|delta| ||Y^t||+|iota(xi)| ||e||); at complex places take real parts. The assumed norm bound ||Y^t||<=2^(tH) makes the first term exponentially small. Nonselected embeddings contribute <=r 2^(-2tH). At selected embeddings the quoted tail 2^(3tH-g^2tQ) is multiplied by at most 2^(g^2tQ/3), so the total is <=r 2^(3tH-2g^2tQ/3), negligible since g^2Q>=H/g^2 and log r=poly(J). The latter inequality uses rho<=1. Trace conjugation does not change the Frobenius norm; signed coefficients can be absorbed in the sum.

If Y-X has coefficients in 2^q Z then Y^t-X^t has coefficients in 2^q Z by a finite telescoping product identity or reduction modulo 2^q; thus the adjusted trace remains divisible. These are the trace and error implications specifically, conditional on certificate, power truncation and uniform-size premises. In particular the special multiplier normalization is not 1 at a complex place. No claim of the full archimedean-transfer theorem without those premises.

## 4. Exact finite checks
Synthetic rational Laurent polynomials and the elementary number field Q(i) only. They test algebraic identities, not general covering, approximation, spectral geometry or cryptography.

```python
from fractions import Fraction as F
from itertools import product
# Pure rational Laurent interpolation, range [-2,2].
def evalpoly(c,x): return sum((F(a)*x**i for i,a in enumerate(c)),F(0))
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
nodes=list(map(F,(1,2,3,4,5)))
lag=[]
for i,x in enumerate(nodes):
    c=[F(1)]
    for j,y in enumerate(nodes):
        if i!=j:c=mul(c,[-y/(x-y),1/(x-y)])
    lag.append(c)
cnt=0
for c in product((-1,0,1),repeat=5):
    for b in range(3):
        direct=sum((F(a)*F(2)**(i-2) for i,a in enumerate(c) if i-2>=-b),F(0))
        weights=[sum((a*F(2)**(j-2) for j,a in enumerate(L) if j-2>=-b),F(0)) for L in lag]
        assert direct==sum((w*evalpoly(c,x) for w,x in zip(weights,nodes)),F(0))
        cnt+=1
# Trace of Gaussian rational entries with a common principal ideal denominator.
def times(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
trace=0
for a,b in product(range(-3,4),repeat=2):
    if a==b==0:continue
    z=(a,b); norm=a*a+b*b
    inv=(F(a,norm),F(-b,norm))
    for x,y in product(range(-2,3),repeat=2):
        U=times((x,y),inv)
        for q in range(5):
            xi=times((2**q,2**q),z)
            val=times(xi,U)
            assert all(v.denominator==1 and v%(2**q)==0 for v in val)
            tr=2*val[0]
            assert tr.denominator==1 and tr%(2**q)==0
            trace+=1
print("Laurent truncations",cnt,"Gaussian trace divisibilities",trace)
```

Observed: Laurent truncations 729; Gaussian trace divisibilities 6000. All assertions passed, exact rational arithmetic.

## 5. Status and next task
The Laurent denominator and interpolation argument, finite-place normalization, abstract existence estimate with historical transference theorem, and trace divisibility/error comparison have been reconstructed. Original Banaszczyk full text unavailable; exact statement cross-checked via Bost–Kühnemann. Full planar modular comparison, uniform certificate construction and upstream local modular premises remain unverified. Next: complete [AR] archimedean power truncation/term-count and one-cut variant checks at 5961–6114, then finite-prime chart and positive-measure interpolation from 6116. Reconnect to BSD packet law (4.108) and general [36] comparisons thereafter. No decisive global gap or BSD solution established.
