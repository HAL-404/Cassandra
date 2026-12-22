# 029 — Finite-prime transfer and all-sheet recovery
Date: 2026-12-22 (America/Chicago). Continuation of audit 028 and December 21 log. Pure mathematics.

## Sources and scope
Read current charter, latest log (December 21) and audit 028; new December 22 log did not yet exist. [AR], *Arithmetic tensor geometry*, source dated 2026-12-11, pinned [commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Lines 6207–6242 (finite-prime theorem), 6249–6270 (multiplier), 6271–6305 (correction and reduction), 6306–6341 (scalar lifts and trace), 6342–6367 (all-sheet recovery), 6368–6398 (error budget), 6400–6446 (one-cut and line variants). Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged. Classical Chinese remainder theorem cross-checked in [Stacks Project, Lemma 10.15.4, tag 00DT](https://stacks.math.columbia.edu/tag/00DT), requiring pairwise comaximal ideals; after clearing finitely many denominators, distinct prime powers of the ring of integers meet that assumption. Earlier audit 027 gives the nonconstructive covering implication using the historical Banaszczyk theorem; audit 028 proves chart and positive-measure interpolation. No additional source purchases.

## 1. Local power precision and trace isolation
Use the notation and size assumptions of [AR] 6207–6242: field degree r, finite set Sigma over a fixed rational prime p, normalized weights d_v, total Sigma weight rho bounded below by an inverse polynomial; t=ceil(J^B), q=floor(P^(1/10)), m=2^q. Assume P superpolynomial in J, H<=P poly(J), Q/P superpolynomial, log Q<=poly(J). Then Q/H is superpolynomial. For each fixed B, rho (Q/3-log p) dominates tH+q and the poly(J) covering threshold, since t is polynomial and p fixed. All finite places outside Sigma contribute at least -q-tH to the radius sum (audit 027); archimedean radii contribute -4tH. Thus the radius inequality required for the existence of xi follows eventually. At the distinguished archimedean place use target 1/e_iota (e_iota=1 real, 2 complex), and zero at the others. With U=T^t, norm bounds from audit 028 imply that the field trace of xi U differs from X^t by superpolynomially small absolute Frobenius error, even if its rational entries are not integral yet. Complex-conjugate embeddings account for the factor two. This is a nonconstructive implication only.

For local approximants write A=F_v(theta_v). Use the max-entry ultrametric norm at v, so for tensor products the norm is multiplicative and for a sum no larger than the maximal summand. Since ||T-A||_v<=2^(-Q) and ||T||_v<=2^H, also ||A||_v<=2^H. The t-term telescoping identity
    T^t-A^t = sum_(j=0)^(t-1) T^j tensor (T-A) tensor A^(t-1-j)
gives ||T^t-A^t||_v<=2^(-Q+(t-1)H), with no factor of t. Therefore |xi|_v<=2^(Q/3) implies the error after multiplication is <=2^(-2Q/3+(t-1)H)<=2^(-q) eventually. For p=2, |m|_v=2^(-q); for other p, |m|_v=1. In either case the difference is in m O_(K_v) entrywise. This verifies the precision claim at 6271–6280 without assuming integrality of T or A individually.

## 2. Chart reduction and joint coefficient heights
Using the fixed chart from audit 028, express each original coordinate as numerator polynomial in a,b divided by a fixed power of d(a). Set l=deg_b F, which is fixed, and let D=O(Pt) be a common exponent clearing denominators in the products of t polynomials of degree <=P. Before monic reduction, degrees in a,b are O(Pt) because the coordinate polynomials and d are fixed. Multiplication by b in the basis 1,b,...,b^(l-1) over K0[a] is represented by a fixed l-by-l polynomial matrix M(a), by the relation F(a,b)=0. Powers of M through O(Pt) have degree O(Pt). Therefore all b exponents reduce to <l, with a-degree O(Pt), and the number of coefficients is at most l times binom(n+ceil(CPt),n) for a fixed n,C (or one base monomial if n=0). This is (1+Pt)^O(1).

For joint height control, at each finite place use the maximum over all coefficients, bounded below by 1. Polynomial addition costs no growth there beyond taking a maximum (ultrametric); multiplication costs at most the product of the two maxima. At archimedean places use the larger of 1 and coefficient l1 norm per polynomial, which is submultiplicative; the input maximum coefficient bound differs in logarithm by at most O(log(P+1)) because the number of original variables is fixed. For matrices of fixed size l, use the maximum row sum of the entrywise polynomial l1 norms, also submultiplicative. At finite places matrix products require no l factor by ultrametricity. Thus both the archimedean and weighted finite logarithms contributed by fixed chart polynomials and M(a)^j are O(Pt); summing the polynomially many monomials adds only O(log(1+Pt)) archimedean bits, or is accounted for by the original l1 norm. Constants are uniform in K containing K0: normalized weights above each K0-place sum to its K0-weight; the maximum at infinity of fixed K0-coefficients is unchanged.

It follows that the coefficient tuple of
    d(a)^D F_v(a,b)^t = sum_mu c_mu mu(a,b)
has size <=t size(coeff F_v)+O(t log(P+1)+Pt+log(1+Pt)), with fixed chart constants. Tensor products of entries obey the same bounds; one takes the joint maximum over entries, not a cumulative sum of all format sizes. Since size(coeff F_v)<=Q poly(J) and P<=Q eventually, this implies the source budget Q poly(J)(1+t)^O(1) with the exponent independent of B and of accuracy C. The formula uses the coordinate-ring identity, not evaluation at a singular locus. This verifies the arithmetic statement at 6287–6305.

## 3. Abstract correction and trace integrality
Let a_v be the integral joint denominator ideal of all c_mu for a fixed v. At every finite place w it has exactly the valuation needed to make multiplication by any c_mu integral (audit 027). Consider a family of scalar lifts satisfying their stated local congruences modulo the localizations of m a_v: at v the target is xi (mu/d^D)(theta_v); elsewhere zero. The denominator of this target is irrelevant to its coset's radius. After clearing denominators the finite conditions determine a single coset of the ideal m a_v by the classical CRT, where the local target may itself be an element of the completion rather than K. Indeed the residue of a finite-place integral target modulo a finite prime power is represented by a global integer after clearing denominators; this follows from the definition of completion and localization of O_K.

The covering condition depends only on the ideal, with total finite radius contribution -q-log N(a_v)/r. Equal archimedean radii of binary logarithm q+log N(a_v)/r+log(r |disc K|^(1/r)) suffice by audit 027, independently of the coset representative. This fits Q poly(J)(1+t)^O(1) by §2, q<=P, and the discriminant and degree hypotheses. The argument is existence-only.

Now define M_v abstractly as sum_mu u_mu c_mu. At v it is congruent to xi A^t modulo m O_(K_v) by the chart identity and by multiplication of the allowed scalar errors by c_mu. At all other w each summand is in m O_(K_w). By §1 it is congruent to xi U at v. Hence xi U - sum_(v in Sigma) M_v belongs entrywise to m O_(K_w) at every finite place w: at selected w exactly the w correction cancels the residue and all others are zero modulo m; at nonselected w the original and all corrections already satisfy divisibility. An element integral at every finite prime is in O_K by the fractional ideal valuation criterion. Taking field traces gives G in m Z entrywise. Neither individual terms nor their traces are assumed integral before subtraction. As in audit 027, this also verifies the sign of the decomposition: X^t=G+sum_v Tr(M_v)+L. These deductions are pure arithmetic implications under the covering and local-approximation premises.

## 4. All-sheet coefficient recovery
Fix v and a complex embedding sigma. On the fixed compact base polydisc, let the roots b_i(a) of the monic polynomial sigma(F)(a,b) have moduli <=R independent of a, by the elementary Cauchy bound R=1+max |nonleading coefficients| (increase R to at least 1). Its discriminant is continuous and nowhere zero on the compact set, so its modulus has minimum delta_0>0. For l>=2, the identity |disc F|=prod_(i<j)|b_i-b_j|^2 implies any pair distance is >=sqrt(delta_0)/(2R)^(l(l-1)/2-1). For l=1 there is no pairwise separation requirement. The Lagrange polynomials in b at these roots have coefficients bounded by constants depending only on this fixed chart; numerator l1 norms are <=(1+R)^(l-1), denominators are products of l-1 root differences. Thus at a fixed a one recovers each b-power coefficient in the reduced expression by a linear combination of all l evaluations of sigma(F_v)^t multiplied by sigma(d)(a)^D. The latter factor has log^+ size O(Pt) since d is fixed and bounded on the polydisc. No global labeling of roots over a is required, since coefficient recovery is invariant under simultaneous permutation of nodes and values. Using only one sheet in general is insufficient, e.g. at a=4, b^2=a, the polynomial b-2 vanishes at b=2 but has nonzero b-coefficient.

Each resulting b-coefficient is a polynomial in a of degree O(Pt), as established in §2. On the good measurable subset of relative measure >=1/2, the lemma proved in audit 028 recovers its individual coefficients with at most (1+Pt)^O(1) evaluations and weights whose log^+ moduli are O((1+Pt) log(2+Pt)). Composing the two interpolations multiplies weights, so logarithms add; number of weights is still (1+Pt)^O(1). This proves the claimed coefficient recovery at 6342–6367, contingent only on every sheet above the selected points being available, as assumed.

## 5. Final error budget and comparison
The trace sums have at most r embeddings and at most r selected places. Combine with the polynomially many coefficient/evaluation terms: log of the total number is O(log r+log(2+P)+log(1+t))=poly(J)+O(log t). Each multiplier from the scalar lift and interpolation has log^+ modulus <=Q poly(J)(1+t)^O(1). The original F_v evaluations on the compact sets have log^+ Frobenius norm <=Q poly(J) by the degree, joint coefficient and format bounds, using a monomial count polynomial in P and compact coordinate bounds. For every fixed B choose C sufficiently large in (iii). Each certified approximation has error <=2^(-Q J^C) and norm at most the original norm plus one. Tensor-power telescoping through t positions, multiplication by the weights, and sum over terms yield total error at most
    2^(-Q J^C + Q poly(J)(1+t)^O(1)).
All overhead exponents are independent of C and B, by the theorem's uniform size hypothesis. Taking C larger than the fixed polynomial exponent for t=ceil(J^B) makes the total error superpolynomially small. At every retained product the certificate bound is <=t(w-g), so it is stronger than the t(w-g/2) premise of audit 027. The log term count is allowable and the log^+ multiplier bound is allowable since log Q<=poly(J). The quantifiers matter: the approximating assignments may depend on C and the chosen point, but the families' degree and coefficient bounds, parameter size bounds, gap g and original F_v must not grow uncontrolledly with C. This is exactly the uniform assumption in (iii). By choosing C for each B and then using the fixed-B contradiction of audit 027, one obtains the stated obstruction *conditional on* the planar modular bound.

For the one-cut version 6400–6423, the rank lower estimate of audit 011 and argument of audit 028 replace the planar lower bound; the arithmetic and interpolation just checked are independent of that geometry. Thus the implication under explicit one-cut certificate hypotheses does not invoke the modular-flat theorem. The line version still requires existence of a compatible modular spectral line and the shared-label theorem in dimension one; it is not identical to an individual cut. No assumption that the BSD packet law satisfies either variant is justified here.

## 6. Exact finite checks
Synthetic rational example chart b^2=a, d=1+a; both sheets evaluated exactly. Also elementary local-valuation telescoping checks over Q at three small primes. These are finite algebra tests, not a general polynomial-transfer test or a security application.

```python
from fractions import Fraction as F
from itertools import product
from math import comb
# Chart b^2=a, d=1+a. Family f=(u+v*b)/(1+a)+w.
# d^t f^t reduced to A(a)+b B(a).
def mul(A,B):
    out={}
    for (i,j),x in A.items():
        for (k,l),y in B.items():
            e=(i+k+(j+l)//2,(j+l)%2)
            out[e]=out.get(e,0)+x*y
    return out
def val(R,a,b):
    return sum(c*a**i*b**j for (i,j),c in R.items())
checks=0
for u,v,w in product((-1,0,1),repeat=3):
    N={(0,0):u+w,(0,1):v,(1,0):w}
    R={(0,0):1}
    for t in range(1,6):
        R=mul(R,N)
        for b in map(F,(1,2,3,4)):
            a=b*b; d=1+a
            plus=d**t*((u+v*b)/d+w)**t
            minus=d**t*((u-v*b)/d+w)**t
            assert val(R,a,b)==plus and val(R,a,-b)==minus
            assert sum(c*a**i for (i,j),c in R.items() if j==0)==(plus+minus)/2
            assert sum(c*a**i for (i,j),c in R.items() if j==1)==(plus-minus)/(2*b)
            checks+=1
print("powered chart and two-sheet identities",checks)
```

```python
from fractions import Fraction as F
from itertools import product
def vp_int(n,p):
    if n==0:return 10**6
    n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    return v
def vp(x,p):
    if x==0:return 10**6
    return vp_int(x.numerator,p)-vp_int(x.denominator,p)
checks=0
for p in (2,3,5):
    for a,b in product(range(-3,4),repeat=2):
        T=F(a,p); A=T+p**3*b
        for t in range(1,6):
            assert vp(T**t-A**t,p)>=3-(t-1)
            checks+=1
print("ultrametric power bounds",checks)
```

Observed: powered chart and two-sheet identities 540; ultrametric power bounds 735. Zero valuation in the latter toy script is represented by a sentinel greater than all tested finite exponents. All assertions passed.

## 7. Status and next task
Reconstructed the arithmetic, chart coefficient/height, abstract trace correction, all-sheet recovery and final precision implications of [AR] finite-prime transfer (6207–6446) conditional on its explicit certificate hypotheses, the historical covering theorem and the selected geometric lower bound. The one-cut implication avoids the latter modular-flat premise. No evidence yet that the BSD application meets the hypotheses. Next: identify the exact role of [AR] Section B's certificate criterion in the uploaded BSD packet law (4.108), isolate its value/size assumptions, and pursue the remaining general [36] comparison and packet-law dependencies. Do not treat planar modular geometry or the full BSD claim as verified. No decisive global gap established; historical baseline untouched.
