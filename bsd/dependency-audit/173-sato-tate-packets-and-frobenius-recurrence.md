# Audit 173 — classical Sato–Tate packets, normalized Frobenius and row-metric limits
2026-12-29 Central. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (9e63cc6394e9eb99ad67bd0432bdf0783ccb7871), audit 172 (f7189c60121f3d4dc64603537580a5784db53c6d). Starting main e8282d645cd67b48ccab22d56e2faba985fd2869. Uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf SHA256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Continue §§6.1.1–2 pp.353–359, Theorem 6.2, Definition 6.3, velocity recurrence (2.1)–(2.2) p.15 (use displayed labels; also pp.355–356), and read ahead to Proposition 6.10 pp.359–360 and four-shift construction pp.366,369. Bounded algebra and classical analytic input, NOT a proof of the existence of translated flags or their joint law.

## 1. Historical sources (pre-Dec19 baseline, not newer candidate premises)
- [1] Barnet-Lamb, Geraghty, Harris and Taylor, A Family of Calabi–Yau Varieties and Potential Automorphy II, Publ. RIMS 47 (2011), 29–98, DOI 10.2977/PRIMS/31, Corollary 8.9 p.96, https://ems.press/content/serial-article-files/41128#page=68 (publisher PDF lines 3466–3477). The theorem applies to non-CM elliptic curves over a totally real field and gives equidistribution of a_v/(2 sqrt(Nv)) against (2/pi)sqrt(1-t²) dt on [-1,1]. F=Q satisfies the base-field assumption. Change t=cos theta to obtain (2/pi)sin² theta dtheta.
- [50] A. V. Sutherland, Sato-Tate distributions, Contemp. Math. 740 (2019), 197–248, Prop. 2.16 and following text, pp.216–217, https://math.mit.edu/~drew/conm14904.pdf#page=20 (author copy lines 671–709). Prop. 2.16 is over the CM field; for E/Q the following passage explicitly gives half the mass on trace zero and half on the U(1) distribution. Push forward normalized trace 2cos theta to theta: dtheta/(2pi)+(1/2)delta_{pi/2}. Do not mistakenly use the purely uniform angle law over the CM field for E/Q.
- [38] A. Panidapu and J. Thorner, Short-interval sector problems for CM elliptic curves, Involve 16 (2023), 1–12, arXiv:2105.11093v2 (May 9 2022), https://arxiv.org/pdf/2105.11093 (lines 38–84). Eq. (2) gives the fixed-angle weighted dyadic sum with log p; Theorem 1.1 gives relative error O(exp(-c(log x/log log x)^(1/3))) for fixed positive delta,theta with delta+theta<5/24, x^(1-delta)<=h<=x and interval width >=x^(-theta). This is a CM-only effective refinement, not needed for the basic non-CM argument. Bad primes contribute only a finite exclusion. The ordinary prime number theorem (Hadamard/de la Vallee Poussin, 1896) in forms pi(x)~x/log x and sum_{p<=x}log p~x: J. Goodman, NYU Spring 2017 notes https://math.nyu.edu/~goodman/teaching/NumberTheory/notes/PrimeNumberTheorem.pdf (lines 14–53).
- [46] Silverman, The Arithmetic of Elliptic Curves, 2nd ed. (2009), Theorem V.2.3.1, p.142, https://www.dma.ens.fr/~benoist/refs/Silverman.pdf#page=159 (lines 9245–9267). For E/F_q the q-power Frobenius satisfies T²-aT+q in the actual endomorphism ring, and complex roots have modulus sqrt(q). This verifies historical algebraic input independent of any newer analytic continuation or RH assertion.

## 2. Strengthened dyadic weight and non-effective packet selection
Fix E/Q, cofinite subset of good rational primes, and a fixed real 0<eps<pi/2. Hasse and irrationality of 2sqrt(p) for prime p imply 0<theta_p<pi. Let mu be the applicable measure above. Exact interval mass m=mu((0,eps)):
  non-CM: (eps-sin(2eps)/2)/pi, with 8 eps³/(3pi³)<=m<=2 eps³/(3pi), from 2theta/pi<=sin theta<=theta for theta in [0,pi/2];
  CM: eps/(2pi), no atom in interval.
The interval has boundary of measure zero for BOTH laws; the CM atom needs separate treatment for an interval ending at pi/2. Sato–Tate and PNT imply A(t)=#selected primes <=t with angles in interval = m t/log t+o(t/log t). Partial summation gives B(t)=sum_{same p<=t}log p=A(t)log t-integral_2^t A(u)/u du = m t+o(t). For the integral, A(u)=O(u/log u), hence O(t/log t) by splitting at sqrt(t); finite exclusions harmless. Now for Y>=X>2, Stieltjes/Abel summation yields
   sum_{X<p<=Y,theta_p in (0,eps)} log p/p
     = B(Y)/Y - B(X)/X + integral_X^Y B(t)/t² dt
     = m log(Y/X) + error.
If sup_{t>=X}|B(t)/t-m|<=e(X), absolute error <=e(X)(2+log(Y/X)). For Y=2X this tends to zero, and changing to [X,2X) costs O(log X/X). Thus the precise dyadic limit is m log 2>0, stronger than the claimed (6.1). For all X beyond a threshold depending on E,eps, take c(eps)=m log 2/2. This is a rigorous qualitative consequence, not an effective explicit threshold for non-CM curves; can also derive the CM case using the cited short-interval theorem. No claim of positive uniform density as eps->0.

Read ahead to p.366 preliminary packet selection. The quantifier order is important: for every positive STANDARD eps the uniform eventual dyadic bound holds before taking any infinitesimal cutoff. For an infinite ell and the actual internal test-prime ranges (membership from §3.3.1 still a manuscript premise), each dyadic interval at sufficiently large X has weight >=c(eps). The small range [lambda^-10,2lambda^-10] therefore exceeds 2/ell. The large range exp(ell^2.1) to exp(ell^2.2) contains floor((ell^2.2-ell^2.1)/log 2) complete disjoint dyadic intervals, up to endpoint convention; for infinite ell this is >=ell^2.19. Their weight is >=c(eps) ell^2.19, exceeding 2ell^2.18. Thus every fixed positive standard eps permits BOTH doubled target weights in the candidate's internal finite lists. Choose alpha_* as least angle threshold on their union that meets both weights (finite ordering of positive angles; if one list alone has smaller threshold take max). It is positive and <=every positive standard eps, hence infinitesimal. For J=floor(min(ell^0.1,alpha_*^-1/2)), J infinite, J alpha_*<=sqrt(alpha_*)=o(1). No effective Sato-Tate on an a priori infinitesimal angle interval has been assumed. In ordinary language this is a diagonal selection: as ell increases, every fixed cutoff eventually works, so the minimal admissible cutoff tends to zero. It requires simultaneous internal representation and legal transfer of eventual bounds, not evaluation of standard asymptotic errors at arbitrary external families. Subsequent pruning of primes by projection errors (Prop. 6.10(2)) not yet proved.

## 3. Ordinary/thin slot shear: exact row metric and derivative
For h,v,s>0, row form M(z)=h x²+v(y+z x/sqrt(s))² has matrix [[h+v z²/s,v z/sqrt(s)],[v z/sqrt(s),v]], determinant hv. For z,z' with same h,v, compute tr(M(z)^-1 M(z'))=2+(v/h)(z'-z)²/s; determinant of relative matrix 1. Eigenvalues positive (similar to SPD whitened matrix), reciprocal pair lambda±. Set r=sqrt(v/h)|z'-z|/(2sqrt(s)). The pair logs are ±2 asinh r since cosh(2 asinh r)=1+2r². At fixed column form and weight as in Def.6.3, squared relative-log row metric is EXACTLY 8 asinh² r. For r>=0, 0<=r-asinh r<=r³/6 (integrate 1-(1+u²)^-1/2<=u²/2), hence 0<=r²-asinh² r<=r⁴/3. Consequently
   0 <= 2(v/h)(z'-z)²/s - distance² <= (v/h)² (z'-z)^4/(6s²).
Uniform on standard compact h,v,s>0. On ordinary band [s0,s0 exp L] with normalized d log s, integrating gives limiting infinitesimal speed squared 2(v/h)(1-exp(-L))/(L s0). On thin band L->0 and s0->s*>0, this tends to 2v/(h s*); direct evaluation is also uniform by the bound. For h=v=1 this agrees with the variance 2/s in p.355, conditional on the candidate's Gaussian law for row logs (1,-1) in 6.10(1) and homogeneity. Ordinary SPD computation does NOT establish actual spectator isomorphisms P_z, degree bounds or convergence of projected score differences; those are the next geometric obligations. The logarithmic average on ordinary slots is distinct from the horizontal measure proportional to ds/s² on crossings (p.357); do not confuse the two.

## 4. Conditional velocity recurrence: stronger uniqueness away from trace zero
At fixed p let T=sqrt(p) exp(i theta), s_j=rho p^-j, and real-linear W:C->R. If the claimed common W exists, set U_j=sqrt(s_j) W(T^j). The exact identity T^(j+1)+pT^(j-1)=aT^j gives U_(j+1)+U_(j-1)=(a/sqrt(p))U_j=2cos(theta) U_j; negative powers are valid since T nonzero. General solution from any two consecutive real values is U_j=A cos(j theta)+D sin(j theta), A=U_0 and D=(U_1-cos(theta)U_0)/sin(theta), since 0<theta<pi and the recurrence is reversible. Cos/sin addition gives (2.2) for both orientations and all integer j. For theta=pi/2, U_(j+2)=-U_j and U_(j+4)=U_j exactly, regardless of joint normality. If marginal law N(0,2) holds for each j for almost every rho, the countable intersections let these hold on one full-measure set. They alone do not supply a common W on projected flags.

New elementary consequence of the stated law and arithmetic: for a nonzero trace at p>3, theta/pi is irrational. Otherwise z=exp(i theta) is a root of unity, z+z^-1=a/sqrt(p) is an algebraic integer and its square a²/p is a rational algebraic integer, hence integer. Thus p divides a. Hasse bound |a|<2sqrt(p)<p for p>4 gives a=0, contradiction. At p=2,3 this argument only restricts nonzero rational-angle traces to ±p; omit these finite primes or treat separately.

If theta/pi irrational, the points (cos jtheta,sin jtheta), j in Z, are dense on the unit circle. Suppose each U_j has N(0,2). On these directions the characteristic function of (A,D) at any radial distance R is exp(-R²) (normal variance two); continuity extends to every vector in R². Uniqueness of characteristic functions gives (A,D) independent N(0,2), hence the entire sequence jointly Gaussian with covariance 2cos((j-k)theta). Historical probability comparator J. Pitman, Berkeley Stat 205a Fall 2002 lecture 14, https://www.stat.berkeley.edu/~pitman/s205f02/lecture14/lecture14.pdf (lines 5–10: uniqueness from linear projections); the above is a direct characteristic-function proof on dense directions. This is not presupposed joint Gaussianity, only a consequence for NONZERO trace p>3 of the fully asserted recurrence with all marginals. Even when theta rational with cos(theta) nonzero, comparing variances at j=1 and j=-1 yields Cov(A,D)=0 and Var D=2, so same covariance formula but not necessarily full Gaussianity. Trace zero is exceptional: A and D may have arbitrary coupling of their N(0,2) marginals; periodic sequence (A,D,-A,-D) obeys recurrence and all marginals. E.g. D=A gives covariance 2 at lag one, D independent gives 0; D=A times independent symmetric sign gives an explicitly non-Gaussian joint law (A+D has an atom at 0). Thus imposing common Gaussianity at trace-zero primes is unjustified; the sign at lag two remains forced. No statement about existence of the common quotient W or coupling across primes.

## 5. Read-ahead exact four-shift integrality and quantitative rounding (p.369)
For algebraic T above, T²=aT-p. Fix integer k0 divisible by p, let m=k0/p, J>=3 and integer kJ. Write T^(J-1)=A+B T with integers A,B, obtained recursively by (A_r,B_r)->(-p B_r,A_r+a B_r), start (1,0). Since T is nonreal, 1,T are linearly independent over Q. Define
   k1=-ma-kJ A, k2=m-kJ B.
Then divide the desired relation by T: k0/T=m(a-T), so k0/T+k1+k2 T+kJ T^(J-1)=0 exactly. Conversely divisibility p|k0 is necessary for integer k1,k2,kJ since in Z[X]/(X²-aX+p) quotient further by X is Z/pZ. For nonzero trace same argument; trace-zero also works with T complex. By monic division the vanishing polynomial is divisible by X²-aX+p in Z[X], hence vanishes on actual Frobenius by Silverman V.2.3.1. This does not yet cancel the theta multipliers in Lemma 6.15.

Let H=B_s sqrt(s0)>0, x_j=k_j p^(j/2)/H, alpha=theta and assume (J-1)alpha<=1/2. Continuous real solution with x2=0: xJ=x0 sin alpha/sin((J-1)alpha), x1=-x0 cos alpha-xJ cos((J-1)alpha). In particular |xJ|<=pi |x0|/(2(J-1)), |x1+x0|<=|x0|alpha²/2+|xJ|. Then round kJ (real) to nearest integer, |delta xJ|<=p^(J/2)/(2H), and solve for corrections delta x2=-delta xJ sin((J-1)alpha)/sin alpha, delta x1=-delta x2 cos alpha-delta xJ cos((J-1)alpha). By |sin(n alpha)|<=n|sin alpha| (induct addition), |delta x2|<=(J-1)|delta xJ| and |delta x1|<=J|delta xJ|. Thus normalized error <=J p^(J/2)/(2H), independent of ill-conditioned 1/sin alpha separately. In a packet with J alpha=o(1), J infinite, x0 bounded and J p^(J/2)/H=o(1), the necessary x1=-x0+o(1), x2,xJ=o(1) follows. Under source range log p<=ell^2.2 and J<=ell^.1, p^(J/2)<=exp(ell^2.3/2); need actual B_s and high-slot lower frequency bound to conclude negligible at f, not merely p-large. With standard compact s0 and B_s=n^(5+o(1)) as stated, their size hierarchy supplies that implication, conditional on actual scales. At three consecutive indices the exact imaginary part gives x2=x0, so the fourth index really avoids a non-small correction. No key-recovery or cryptographic target involved.

## 6. Reproducible exact controls
Executed Python 3 stdlib only: 185 small-curve point counts (49 CM inert zero traces and 131 nonzero traces satisfying irrational-angle criterion are subsets), 52,200 integral four-shift relations, 35,496 recurrence Gram checks, 162 SPD relative trace/determinant checks (88,043 principal cases total), all passed, no rounding error. Tiny curves y²=x³-x and y²=x³-x+1; only primes <=499, omit bad primes and p<=3. In first curve at p≡3 mod4, quadratic character sums cancel in x,-x pairs since -1 nonsquare (direct elementary explanation of observed zero trace). Tests do not certify Sato–Tate convergence, actual flags or BSD. Code:

```python
from math import isqrt
from fractions import Fraction as F
from itertools import product
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def trace(p,A,B):
    # count affine points by residue multiplicity plus infinity
    cnt=[0]*p
    for y in range(p):cnt[y*y%p]+=1
    return p-sum(cnt[(x*x*x+A*x+B)%p] for x in range(p))
# toy curves, no cryptographic inputs
n=cm=irr=0
for p in primes(499):
    for A,B in [(-1,0),(-1,1)]:
        if p<=3 or (4*A**3+27*B**2)%p==0:continue
        a=trace(p,A,B)
        assert a*a<4*p
        if A==-1 and B==0 and p%4==3:
            assert a==0;cm+=1
        if a:
            assert a*a%p!=0;irr+=1
        n+=1
print('point counts',n,'CM inert zero',cm,'nonzero irrational criterion',irr)
# exact algebra in Z[T]/(T^2-aT+p)
def mul(v,w,a,p):
    x,y=v;u,z=w
    return (x*u-p*y*z,x*z+y*u+a*y*z)
def scale(k,v):return tuple(k*x for x in v)
def add(*vecs):return tuple(map(sum,zip(*vecs)))
n=0
for p in primes(47):
    for a in range(-isqrt(4*p),isqrt(4*p)+1):
        if a*a>=4*p:continue
        powers=[(1,0)]
        for J in range(1,13):powers.append(mul(powers[-1],(0,1),a,p))
        for J,m,kJ in product(range(3,13),[-5,-1,0,2,9],[-3,0,1,7]):
            A,B=powers[J-1];k0=p*m;k1=-m*a-kJ*A;k2=m-kJ*B
            assert add(scale(k0,powers[0]),scale(k1,powers[1]),scale(k2,powers[2]),scale(kJ,powers[J]))==(0,0)
            n+=1
print('four-shift exact relations',n)
# Recurrence covariance in scaled coordinates: S_j=p^(j/2) U_j
# satisfies S_(j+1)=a S_j-p S_(j-1); use formal inner product
# of unit normalized seeds: S_0=A, S_1=(a/2) A + sqrt(p-a²/4) D.
# coefficients (c,d) of A, sqrt(p-a²/4)D; var A=var D=2.
n=0
for p in primes(47):
    for a in range(-isqrt(4*p),isqrt(4*p)+1):
        if a*a>=4*p:continue
        k=F(p)-F(a*a,4)
        v=[(F(1),F(0)),(F(a,2),F(1))]
        for j in range(1,15):
            v.append(tuple(a*x-p*y for x,y in zip(v[-1],v[-2])))
        for j,(c,d) in enumerate(v):
            assert c*c+k*d*d==p**j
            for i in range(j+1):
                u,z=v[i];w,r=v[j-i]
                # cos difference identity scaled by p^i
                assert u*c+k*z*d==p**i*w
                n+=1
print('recurrence Gram identities',n)
# exact relative trace of row-form matrices
n=0
for h,v,s,z0,z1 in product([F(1,3),F(1),F(3)],[F(1,2),F(2)], [F(1,4),F(1),F(4)], [F(-2),F(0),F(3,2)], [F(-1),F(0),F(2)]):
    # use t=z/sqrt(s) instead of z (all s perfect squares)
    q=F(isqrt(s.numerator),isqrt(s.denominator))
    t0=z0/q;t1=z1/q
    A=(h+v*t0*t0,v*t0,v);B=(h+v*t1*t1,v*t1,v)
    det=lambda m:m[0]*m[2]-m[1]**2
    assert det(A)==det(B)==h*v
    assert (A[2]*B[0]+A[0]*B[2]-2*A[1]*B[1])/det(A)==2+v*(z1-z0)**2/(h*s)
    n+=1
print('row relative trace',n)
```

## 7. Status and next step
Historical input of Theorem 6.2 verified; dyadic weight and packet threshold rigorously derived conditional on standard-to-internal transfer. Ordinary relative-log shear and normalized recurrence/integrality results proved independently. The recent Dec19 manuscript's §§6.1.1–2 remain conditional on actual existence/transport of flags, joint quotient law, uniform projection, and common W. §6.1.2 definitions and Theorem 6.8 statement read; next audit §6.2.1–2 pp.359–369 Proposition 6.10 and Lemmas 6.12–6.15: distribution after reduction, hinge/height loss, legal uniform pruning, theta/catalyst cancellation. Four-shift arithmetic now available for later use; not repeat as if new. Historical baseline files unchanged; no newer proof claim promoted to established premise. Legal model, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global gap. No Lean run, paid service, public disclosure, external repo modification or cryptographic target testing.
