# 028 — Power truncation, one-cut alternative and positive-measure interpolation
Date: 2026-12-21. Continuation of audit 027; pure mathematics.

## Source and scope
Read current charter, latest research log and audit 027 first, then audit 011 for its existing finite rank theorem. [AR], *Arithmetic tensor geometry*, dated 2026-12-11, pinned [commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Lines 457–518 (rank), 5931–6071 (archimedean transfer), 6073–6114 (one-cut variant), 6116–6206 (finite-prime preparation). Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged. Classical primitive element theorem confirmed in [Stacks Project, Lemma 9.19.1, tag 030N](https://stacks.math.columbia.edu/tag/030N); see also [Section 10.42](https://stacks.math.columbia.edu/tag/030I) for separably generated field extensions. The finite binomial entropy inequality has an elementary proof below, independently of the classical one-coefficient bound in [UIUC CS 573 Fall 2014 handout, slides 15–16](https://courses.grainger.illinois.edu/cs573/fa2014/lec/slides/23_handout.pdf#page=4).

## 1. Power truncation arithmetic
Use the notation of [AR], with P superpolynomial in J, H>=P, g=o(1) bounded below by an inverse polynomial, t=ceil(J^B) for a fixed positive integer B, k=floor(g^2 t). Tensor products multiply Frobenius norms. For arbitrary tensors A,D in one format, the coefficient of z^j in (A+zD)^t is a sum over labeled j-subsets of positions, not an ordinary commutative binomial monomial. Norm triangle inequality yields binom(t,j)||A||^(t-j)||D||^j even without commutativity. The tail j>k has at least k+1>g^2 t occurrences of D.

At the special embedding in the congruence case A=iota(T), D=Y-A, ||Y||<=2^H0, ||D||<=2^(-H0/g^4), hence ||A||<=2^(H0+1). The tail norm is at most 2^(t+t(H0+1)-g^2 t H0/g^4), since there are at most 2^t labeled terms and the small factor has norm <=1. This is <=2^(-tH0) eventually as g tends to zero; hence it is smaller than any inverse polynomial in J. In the noncongruence case use exactly t telescoping terms in A^t-X^t, each bounded by (||X||+1)^(t-1)2^(-P^(1/5)); log ||X||<=poly(J) because X has 0,1 entries and log of its format size is polynomial. This error too is superpolynomially small for any fixed B.

Let D_X be the number of entries of X. At any archimedean embedding, ||sigma(T)||<=sqrt(D_X)2^H by the joint size bound; ||Y||<=2^H for the congruence target and the same bound eventually for X. Thus ||Y-sigma(T)||<=2^(H+1+0.5 log D_X). The sum of at most 2^t terms in U has norm <=2^(t(H+2+0.5 log D_X))<=2^(2tH) eventually, since H>=P superpolynomial. At every finite place, integrality of Y gives ||Y||_v<=1; ultrametric triangle inequality then implies max(1,||U||_v)<=max(1,||T||_v)^t, so the weighted denominator-size contribution is <=tH. This proves the two size premises used in audit 027's covering and trace comparison.

## 2. Selected embeddings and cost of two truncations
At a selected embedding write A=V+E, ||E||<=2^(-Q), where V has a certificate of bound w-g; A and Y have certificates of bound w+1. The first truncation uses at most k factors of D=Y-A, with other positions A. Expand only the latter positions as V+E, keeping terms with at most k E factors. There are at most 3^t labeled words in D,V,E. Their non-small factors have norm <=2^(2H) for large J, since ||V||<=||A||+1 and the sharper estimate in §1 applies. Every discarded word has more than g^2t small E factors. Hence discarded norm <=3^t 2^(2tH-g^2tQ)<=2^(3tH-g^2tQ) eventually. This is an absolute Frobenius estimate, also valid if k=0.

Expanding each retained D=Y-A and E=A-V as its two signed constituent tensors produces at most 2k exceptional positions in each resulting product; the rest have the stronger bound w-g. Under any certificate value satisfying tensor-product subadditivity, the resulting bound is t(w-g)+2k(1+g)<=t(w-g/2) for 0<g<=1/5. This estimate need not assume additive spectral values for a supremum, only subadditivity. The certificate for a conjugate at a complex place is obtained by conjugating its parameters because coefficients are integral and the bound holds at every assignment.

For clarity, the exact word count after expansion is at most
    sum_(a<=k) binom(t,a) sum_(b<=min(k,t-a)) binom(t-a,b) 2^(a+b)
    <= 2^(2k) (sum_(j<=k) binom(t,j))^2.
This deliberately counts labels and does not require commutativity or deduplication. For 0<k<=t/2, p=k/t, the weights p^j(1-p)^(t-j) for j<=k are >=p^k(1-p)^(t-k); multiplying their binomial sum and bounding by the total probability one gives S<=2^(t H_2(p)). For k=0, S=1. As H_2(p)<=p log_2(1/p)+p/ln 2 and it is increasing on [0,1/2], with p<=g^2, log word count <=2g^2t+2t H_2(g^2)=O(t g^2 log(1/g))=o(tg), uniformly in t. The noncongruence case, which has no D positions, is covered by this bound. Summing over r embeddings adds at most log r; for large J the little-oh contribution is <=tg/100 and log r is in the source's uniform poly(J). Multipliers have log^+ modulus <=g^2tQ/3, allowed by Q<=2^poly(J). These complete the arithmetic premises of the modular obstruction, in conjunction with audit 027; the planar spectral comparison is still conditional on earlier candidate results.

## 3. One-cut alternative — no modular-flat premise
Do not re-prove the finite rank theorem (already independently reconstructed in audit 011 from [AR] 457–518). For flattening rank r0=2^w of the target shared-label product, rank of X^t is r0^t by multiplicativity of matrix Kronecker rank; flattening is a permutation of coefficients and preserves Frobenius norm. The two-error theorem in audit 011 gives for the dyadic approximation Z_0
    rank(Z_0)/r0^t >= (1-epsilon^2) [q-log_2(1+epsilon/sqrt(1-epsilon^2))]/(q+b).
Set eta=b/q. For epsilon<=1/2, log_2(1+epsilon/sqrt(1-epsilon^2))<=2epsilon/ln 2. The right-hand side is >=1-epsilon^2-eta-2epsilon/(q ln 2), by multiplying the three nonnegative factors (for sufficiently small epsilon) using 1/(1+eta)>=1-eta. Here epsilon=||L_0||/||X^t||; X is nonzero with integral entries, hence norm>=1. Audit 027 yields epsilon,eta superpolynomially small in J. Thus rank(Z_0)>=r0^t(1-o(1)), and log rank(Z_0)>=tw-o(1), uniformly for each fixed B. This is independent of modular-flat existence.

Log rank of matrices is subadditive under ordinary sums with a log count cost (sum rank inequality), additive under tensor powers, invariant under nonzero scalar multiplication and complex conjugation. Therefore it replaces the spectral value in the certificate/interpolation step of audit 027 with Δ replaced by 1. The upper bound is tw-tg/2+log m+log(4ds+2)<=tw-49tg/100+poly(J)+O(log t). Choose a fixed B exceeding the overhead polynomial exponent plus the inverse-gap exponent, as in audit 027. These upper/lower bounds contradict each other. This reconstructs the one-cut exclusion implication under its explicit uniform polynomial certificate, number-field size, precision and place assumptions (plus the historical covering theorem); it does not establish that the BSD application's tensors meet them. The ordinary cut cannot establish a multipoint spectral statement, and the one-cut theorem is not a substitute for the full planar theorem.

## 4. Finite-prime chart and independent positive-measure interpolation
In [AR] 6138–6171, let A be the finitely generated coordinate domain over K0 of characteristic zero, choose a maximal algebraically independent subset a of its given coordinates. Frac(A)/K0(a) is finite (generated by finitely many algebraic elements) and separable. By primitive element theorem it has a primitive generator, and one can choose a K0-linear combination b0 of the remaining generators: for any distinct field embeddings into an algebraic closure of K0(a), their unequal images of some generator exclude a proper linear condition on the coefficients. Finitely many such conditions cannot cover K0^m, since evaluating each nontrivial linear condition along (1,c,c^2,...,c^(m-1)) gives a nonzero polynomial in c over the algebraic closure and K0 is infinite. Therefore choose b0 outside the excluded sets. Multiplying by a nonzero polynomial D(a) clearing all minimal-polynomial denominators yields b=D(a)b0 in A and a monic polynomial F for b with coefficients in K0[a]. Indeed if f is monic of degree l for b0, F(T)=D^l f(T/D) has polynomial coefficients. Nonzero discriminant follows from separability. Express original generators in the K0(a)-power basis of b; invert a single product d(a) of their finitely many denominators and the discriminant. Then A[1/d]=K0[a,b,1/d] and the latter equals K0[a,1/d][T]/(F), by monic division and independence of powers below l over K0(a). A point at which coordinate evaluation is injective does not annihilate d. After extension to C on the fixed polydisc where d is nonzero, all l roots are distinct. This verifies the chart existence/reduction, not the full finite-place polynomial-transfer argument.

For [AR] lemma 6173–6199, fix a product of n closed complex disks of radii >0, normalized product Lebesgue measure. Given measurable E of relative measure λ>0 and polynomial degree D, in one disk of radius R pick D+1 points separated by δ=Rλ/(2(D+1)). At each selection the union of previously removed open disks of radius δ has relative measure at most Dδ^2/R^2<=λ/4, so a further point in E exists. If B0 bounds absolute values in the fixed original disk, each Lagrange polynomial at these points has coefficient l1 norm <=((1+B0)/δ)^D, or <=1 in degree 0. This follows from the product of D linear numerator factors with l1 norms <=1+B0 and denominators >=δ each. Consequently each multiplier has log^+ modulus O((D+1)log((D+2)/λ)), with fixed disk constants. In n dimensions, Fubini gives a measurable good set of base points of relative measure at least λ/2 whose final-coordinate fibers have measure at least λ/2: if its measure is m, λ<=m+(1-m)λ/2 implies m>=λ/(2-λ). Discard the null set of nonmeasurable exceptional fibers. Apply induction to select <=(D+1)^(n-1) base points from the good set, followed by at most D+1 points in each selected fiber. Recover each last-variable coefficient by univariate interpolation at that fiber's points, then interpolate that coefficient as a polynomial in the remaining variables. Coefficient weights are products of the successive weights along a choice path; log bounds add and each step loses at most a factor 2 in λ. With n fixed this is O_n((D+1)log((D+2)/λ)), exactly the required estimate, and at most (D+1)^n total points. The case n=0 has one value; D=0 needs only one point. Fiber grids need not share nodes. Total degree <=D implies per-variable degree <=D, so this argument applies to the stated class. This proves the assertion directly, without using any spectral premise.

## 5. Exact finite checks
Python standard library, pure scalar expansions and bivariate polynomial interpolation on small sets.

```python
from fractions import Fraction as F
from itertools import product
from math import comb
# Scalars, interpreted as one-coordinate tensors. Distinct positions labeled.
cases=0
for T,Y,V in product((F(-1),F(0),F(1),F(1,2)),repeat=3):
    E=T-V; D=Y-T
    for t in range(1,6):
        for k in range(t+1):
            U=sum(comb(t,j)*T**(t-j)*D**j for j in range(k+1))
            retained=F(0); tail=F(0); n=0
            for w in product(range(3),repeat=t):
                if w.count(2)>k: continue
                val=F(1)
                for i in w: val*=(V,E,D)[i]
                if w.count(1)<=k:
                    retained+=val; n+=2**(w.count(1)+w.count(2))
                else: tail+=val
            assert U==retained+tail
            assert n<=2**(2*k)*sum(comb(t,j) for j in range(k+1))**2
            assert Y**t-U==sum(comb(t,j)*T**(t-j)*D**j for j in range(k+1,t+1))
            cases+=1
entropy=0
# Exact rational version of binomial entropy: S <= 1/(p^k*(1-p)^(t-k)).
for t in range(2,51):
    for k in range(1,t//2+1):
        p=F(k,t); S=sum(comb(t,j) for j in range(k+1))
        assert S*p**k*(1-p)**(t-k)<=1
        entropy+=1
print("two-stage truncations",cases,"binomial tail bounds",entropy)
```

```python
from itertools import product
from fractions import Fraction as F
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def basis(nodes):
    result=[]
    for i,x in enumerate(nodes):
        c=[F(1)]
        for j,y in enumerate(nodes):
            if i!=j:c=mul(c,[-F(y,x-y),F(1,x-y)])
        result.append(c)
    return result
xs=(1,3,5); ys=((2,4,7),(-1,1,6),(0,3,5))
Bx=basis(xs); By=[basis(y) for y in ys]
cnt=0
for a in product((0,1),repeat=9):
    out=[[F(0)]*3 for _ in range(3)]
    for i,x in enumerate(xs):
        for j,y in enumerate(ys[i]):
            val=sum(a[3*u+v]*x**u*y**v for u,v in product(range(3),repeat=2))
            for u,v in product(range(3),repeat=2):
                out[u][v]+=val*Bx[i][u]*By[i][j][v]
    assert tuple(x for row in out for x in row)==a
    cnt+=1
print("two-dimensional interpolation identities",cnt)
```

Observed: two-stage truncations 1280; binomial tail bounds 625; two-dimensional interpolation identities 512. All passed using exact rational arithmetic. The second script uses different fiber nodes on different base points, exercising the non-Cartesian structure rather than assuming a common grid.

## 6. Status and next task
Reconstructed archimedean truncation, size, term-count and one-cut exclusion implications, and the finite-prime chart and positive-measure interpolation lemma. The one-cut alternative is independent of modular geometry under its assumptions; application to BSD remains unverified. Next: [AR] finite-prime transfer theorem from 6207 onward, checking powered chart reductions, coefficient heights, local lift corrections and trace error budgets; then follow the BSD packet law (4.108) and general [36] comparisons. Uniform application certificates, earlier modular premises, full finite-prime comparison and BSD remain unverified. No decisive global gap or established BSD solution.
