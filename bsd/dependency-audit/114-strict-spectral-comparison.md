# 114 — uniform strict spectral comparison and a cancellation-free alternative

2026-12-27 Central. Started from HEAD bc0f438871be3b306e9d892f44c11961cdcc1ca0. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log dae66bc32c3095a428831247cf0bf5eb0e81d9bc and audit 113 (eb68679a30ab255197308ac5467b8aea630772fc); compared 010, 112 (weak asymptotic and blocked comparison) and 026 (AR induction dependencies). Current obligation is ordinary *fixed-copy* strict comparison, not another proof of field extension. Uploaded BSD manuscript SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 unchanged; PDF pp.11–12 cite [66,67].

Candidate [ET] *Euclidean geometry in the asymptotic spectrum of tensors*, Nov 24 2026, openai/math pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, prices.tex blob 408773173318cb2dc09b5d288d021c969b7fed76, https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex lines 165–237, Lemma 2.2 (strict spectral comparison). Same revision compressor.tex blob a5368884147dca2dac0442f715ac8727ed60bd29, around lines 64–130 motif conversion, and probing-appendix.tex blob 832e41116d9da31622aa3788fa06e9df96be72c1 around 46–103 failed-test identity. [AR] Dec 11 2026 main.tex blob 0a77d073455e0aad605714aed0fc009598b633a6, Proposition spatial:prop:spectral around 590–650 cites ET. Dated candidate sources not established baseline.

Historical references checked: Wigderson–Zuiddam, *Asymptotic spectra: theory, applications and extensions*, 2025 final, https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf, Definitions 2.4, 3.1 (nonzero semiring convention), Theorem 3.22 p.39 (weak asymptotic duality). Tobias Fritz, *A generalization of Strassen's Positivstellensatz*, Communications in Algebra 49 (2021), pp.482–499, DOI https://doi.org/10.1080/00927872.2020.1803344, preprint https://arxiv.org/abs/1810.08667 (2018); historical context for positive states/extreme-ray methods, not an unverified stronger theorem assumed here. Grothendieck completion is used with its explicit common-addend relation, not an assumption of cancellation. No changes to historical baseline.

## 1. Statement and hypotheses

S = ordinary tensors on fixed finite p>=2 parties over an arbitrary field, up to mutual exact restriction. Write X<=Y for a local linear restriction from Y to X; + is direct sum, product is grouped tensor product, n means n copies of unit. The preorder preserves both operations. Every nonzero X satisfies 1<=X<=R(X), R(X) finite tensor rank. Nonzero sums/products are nonzero, 0<=X, and integer diagonal restriction order is the usual integer order by any nontrivial flattening rank. Spectral points are the unital additive multiplicative real-valued monotone functions, zero at zero, nonempty (flattening rank) and compact in the product of fixed bounds [1,R(T)] on nonzero tensors. Goal: if F(X)<F(Y) for all such F, with X,Y nonzero, some fixed integer K>=1 satisfies X^m<=K Y^m for every m>=1. No rate, precision, characteristic or tensor format other than fixed parties is assumed. This does not assert X<=Y, or arithmetic modular comparison.

## 2. Reconstruct the source's localization and cone

Let G be the Grothendieck ring of S: as additive group it is represented by pairs (a,b), with (a,b)~(c,d) iff some w in S has a+d+w=b+c+w. Distributivity defines ring multiplication. The natural map i:S->G need not be injective. Let U be the multiplicative image of nonzero elements of S and A=U^(-1)G. A is a Q-algebra because positive integers are among the inverted elements. A flattening rank homomorphism to Q extends through G and A (nonzero tensor maps to a positive integer), so A is nonzero; images of nonzero tensors used as denominators are nonzero. Use images implicitly.

Take P=finite sums of (a-b)/s with a>=b in S and nonzero s in S. It is closed under addition and nonnegative rational scaling: integer numerator factors are represented in S and rational denominator factors may be multiplied into s. Multiplication by a tensor fraction t/s preserves P by distributivity and order under products. It contains 1 and excludes -1 by evaluation at a flattening rank. Define v<=_P w iff w-v belongs to P. Every element has integer bounds: write any element as (a-b)/s; since 1<=s and 0<=a,b we have 0<=_P a/s<=_P a and 0<=_P b/s<=_P b. More explicitly a-a/s=(as-a)/s belongs to P. Bound a,b above by finite integer ranks, so their difference lies between fixed negative and positive integers. No antisymmetry or topological closedness of P is needed.

If z not in P, let P'=P+Q_{>=0}(-z). This cone still excludes -1: if -1=p-qz with q=0, contradiction directly, and if q>0 then z=(p+1)/q in P. Thus the identity functional lambda on Q*1 is positive on P' (a negative rational multiple of 1 in P' would give -1). Integer bounds remain. Extend stepwise from a rational subspace V containing 1 to V+Q h for h not in V: prescribe lambda(h) in
  [sup{lambda(v):v in V, v<=_{P'} h}, inf{lambda(v):v in V, h<=_{P'} v}].
Both sets nonempty by integer bounds; for any lower and upper elements positivity on V gives lambda(lower)<=lambda(upper), so the endpoints are finite and ordered. If v+q h belongs to P' and q>0 then h>= -v/q, forcing lambda(v)+q lambda(h)>=0; q<0 uses the upper constraint, q=0 old positivity. Hence the extension preserves positivity. A well-ordering of a basis (or Zorn's lemma on partial extensions) extends to all A; limits of chains are compatible unions. Since -z in P', the resulting normalized P-state has lambda(z)<=0. This is algebraic separation even when P is not topologically closed.

## 3. Extreme states are multiplicative

Let C be the normalized rational-linear P-positive functions A->R. Their values at every h lie in some fixed compact integer interval from §2, and all linearity/positivity/normalization constraints are closed in the product. Hence C is compact convex and nonempty. Given z outside P, minimize evaluation at z; by §2 its minimum is <=0. The minimizing set is a nonempty closed face. Well-order coordinates of A, then minimize each successive coordinate on the previous compact face, using intersections (finite intersection property) at limit ordinals. The final intersection is nonempty and its elements have the same values on every coordinate, hence exactly one extreme state ell of C, with ell(z)<=0. Equivalently one could invoke the extreme-point existence theorem for compact convex subsets of locally convex Hausdorff spaces; the direct construction avoids additional analytic premises.

For nonzero tensor s, set u=s/(1+s), v=1/(1+s); denominators legitimate since 1+s nonzero. Multiplying by either preserves P, and u+v=1. Choose integer r>=1 with s<=r. We have v>=_P 1/(r+1), since difference is (r-s)/((r+1)(1+s)). Also u>=_P 1/(r+1), since difference is (rs-1)/((r+1)(1+s)), with rs>=1. Thus ell(u),ell(v)>0 and sum to one. The states L_u(h)=ell(uh)/ell(u) and L_v(h)=ell(vh)/ell(v) are in C: rational linearity, normalization and cone positivity. Their convex combination with weights ell(u),ell(v) equals ell. Extremality yields L_u=L_v=ell. In particular ell(vs)=ell(v)ell(s)=ell(u). For every h, ell(v)ell(sh)=ell(vsh)=ell(uh)=ell(u)ell(h), whence ell(sh)=ell(s)ell(h). Restricted to tensor images, ell is a unital additive multiplicative monotone function with nonnegative values (and ell(0)=0); hence a spectral point. Since ell(s)>=1, inverses are also respected, so it extends uniquely on all fractions and differences. This proves the source's exact separation implication: if every spectral point is strictly positive on z then z in P. An arbitrary positive state need not be multiplicative (toy example §6).

## 4. Clearing denominators is not cancellation

By compactness on nonzero X,Y, gamma=min_F F(Y)/F(X)-1>0. Choose integer b>1/gamma. Then F(bY-(b+1)X)>0 for all F. From §3, bY-(b+1)X=sum_i (a_i-b_i)/s_i in A with a_i>=b_i in S. Put s=product_i s_i. Clearing denominators gives equality in A between s(bY-(b+1)X) and a-a', where a=sum_i a_i product_{j≠i}s_j and a'=sum_i b_i product_{j≠i}s_j; a>=a'. Equality in a localization need not be equality in G: it implies that multiplying their difference by some further nonzero t in S gives zero in G. Put c=ts and multiply a,a' by t. Then
  cbY-c(b+1)X=a-a' in G, a>=a'.
By the explicit Grothendieck relation, some w0 in S satisfies cbY+a'+w0=c(b+1)X+a+w0 in S. Therefore cbY+w>=c(b+1)X+w with w=a'+w0. We have not canceled an additive summand.

Choose integer q>=max(1,R(w)) (R(0)=0); cY>=1, so qcY>=w. Repeated use of the inequality cbY+w>=c(b+1)X+w while keeping w unchanged yields qcbY+w>=qc(b+1)X+w (induct on q, each step trades one block of cbY). Then
  q(b+1)cY=qbcY+qcY >= qbcY+w >= q(b+1)cX+w >= q(b+1)cX.
Set catalyst c'=q(b+1)c. Multiply c'X<=c'Y by the remaining factors and substitute repeatedly to get c'X^m<=c'Y^m for all m. Since 1<=c'<=K=R(c'), we conclude X^m<=c'X^m<=c'Y^m<=K Y^m. All steps require only monotonicity, not additive/multiplicative cancellation. The copy bound K is finite but not an efficient computable uniform bound over arbitrary varying tensors. This reconstructs ET's source lemma including its implicit localization denominator and final integer majorant.

## 5. Shorter independent derivation from historical weak duality

The stronger comparison is actually derivable from WZ 3.22 by a scaling trick, no ordered cone or separation beyond the historical theorem. Fix the same b>1/gamma. All spectral points order (b+1)X below bY. Apply weak asymptotic duality to that pair on the ordinary tensor semiring (Strassen hypotheses in §1 verified). There exist positive integers l_j with ln(l_j)/j->0 and exact comparison
  (b+1)^j X^j <= l_j b^j Y^j.
Fix one positive j with ln(l_j)/j < ln((b+1)/b). Thus P=l_j b^j <= Q=(b+1)^j and by projection P Y^j<=Q Y^j. We have Q X^j<=Q Y^j, with **the same** integer Q on both sides; do not cancel Q. Repeat this comparison, retaining the Q-copy block: for every t>=0, Q X^(jt)<=Q Y^(jt) by induction using multiplication and transitivity. For m=jt+r, 0<=r<j, let R=R(X)>=1. Since X^r<=R^r and 1<=Y^r,
  X^m<=Q X^(jt) X^r<=Q Y^(jt) X^r<=Q R^r Y^m<=K Y^m,
where K=Q R^(j-1) is independent of m. This is all powers, not only multiples of j. An explicit catalyst for the one-copy comparison is
  C=Q sum_(i=0)^(j-1) X^i Y^(j-1-i).
Indeed CX and CY have the same intermediate summands and the only differing terms are Q X^j and Q Y^j. Thus CX<=CY; C is nonzero. The argument works for any preordered semiring with the same boundedness/nonzero conditions, not just tensors. No quantitative rate for l_j is given by WZ, so the existence of j and K is non-effective absent a supplied witness. If one has ln(l_j)<=a j^alpha, alpha<1, then any j with j^(1-alpha)>a/ln((b+1)/b) suffices; this is a bound conditional on that rate, not a rate of the actual spectrum.

The two proofs are alternative derivations of the same fixed-copy theorem. The shorter argument supplies the conclusion even if one chose not to accept the source's positive-cone proof. It is not a proof of a polynomial-time algorithm to find the local maps.

Downstream use audit. ET compressor.tex around 87 uses a finite grid of demand vectors z, supply Y, and fixed K_z to bound selector overhead s=ceil(log2 max_z K_z+h log2 |W|). It first fixes B large, then h large, then freezes both and base maps. The weaker WZ conclusion l_(z,h)=2^o(h) also suffices directly because the finite maximum log2 l_(z,h)/h tends to zero; selector rate is <=(log2 |W|+o(1))/B+1/(hB). Similarly probing-appendix.tex around 75 freezes b0 then r, with bound C(b0) m^r terms; subexponential l_r also suffices to achieve (log2 m+o(1))/b0. This verifies only selector-rate step under their strict comparisons; it does not certify the motif geometry, fixed layouts, or controller complexity. For ordinary field descent audit 113 already bypassed the strong lemma; AH A5 audit 109 used the weak version explicitly. The strong lemma is now available wherever fixed K is itself required, but does not give the bounded-block arithmetic preorder automatically.

## 6. Exact finite checks and cancellation warning

Illustrative noncancellative bounded semiring: positive elements (n,f) with n positive integer and f in {0,1}, plus zero. Addition and product on positive elements use n+m or n*m and max(f,g); zero neutral for addition and absorbing for product. Unit (1,0), integer n=(n,0), lexicographic order by (n,f). Associative, commutative and distributive; lexicographic order compatible because multiplying by positive integer preserves strict numerical order and max flags monotone; every positive element bounded by integer n+1, >=1. The only spectral point is numerical projection, because (1,1) idempotent nonzero maps to 1 and (n,f)=n*(1,f). Here x=(1,1), y=(1,0), w=(1,1) satisfy x+w=y+w, xw=yw, but not x<=y. Shows dropping common summands/catalysts by cancellation is invalid in these general hypotheses; it is not a counterexample to ET or BSD.

Exact Python tests on this model and rational two-coordinate positive cone. No floating point, no security target, no inference about tensor restriction beyond general proofs.

```python
from fractions import Fraction as Q
from itertools import product
# A noncancellative bounded semiring S: (positive integer, Boolean flag), plus zero.
zero=(0,0);one=(1,0)
def add(a,b):
    if a==zero:return b
    if b==zero:return a
    return (a[0]+b[0],max(a[1],b[1]))
def mul(a,b):
    if a==zero or b==zero:return zero
    return (a[0]*b[0],max(a[1],b[1]))
def le(a,b):return a<=b # lexicographic preorder
def num(n):return (n,0)
def scale(n,x):return mul(num(n),x)
def power(a,n):
    z=one
    for _ in range(n):z=mul(z,a)
    return z
S=[zero]+list(product(range(1,5),range(2)))
axioms=0
for a,b,c in product(S,repeat=3):
    assert add(add(a,b),c)==add(a,add(b,c))
    assert mul(mul(a,b),c)==mul(a,mul(b,c))
    assert mul(a,add(b,c))==add(mul(a,b),mul(a,c))
    if le(a,b):
        assert le(add(a,c),add(b,c)) and le(mul(a,c),mul(b,c))
    axioms+=1
x=(1,1);y=(1,0);w=(1,1)
assert x!=y and not le(x,y) and add(x,w)==add(y,w)
assert mul(x,w)==mul(y,w)
# Test actual trading chain using the common additive summand.
trade=0
for x,y,b,w in product(S[1:],S[1:],range(1,5),S):
    if not le(add(scale(b+1,x),w),add(scale(b,y),w)):continue
    q=max(1,w[0]+1) # q*y dominates w, even if equality of flags matters
    assert le(w,scale(q,y))
    for j in range(q):
        lo=add(add(scale((j+1)*(b+1),x),scale((q-j-1)*b,y)),w)
        hi=add(add(scale(j*(b+1),x),scale((q-j)*b,y)),w)
        assert le(lo,hi)
    assert le(scale(q*(b+1),x),scale(q*(b+1),y))
    trade+=1
# Test alternative power-block argument with finite integral scaling witnesses.
blocks=0
for x,y,b,j,l in product(S[1:],S[1:],range(1,5),range(1,5),range(1,8)):
    q=(b+1)**j;p=l*b**j
    if p>q or not le(scale(q,power(x,j)),scale(p,power(y,j))):continue
    # Constant bound using m mod j and X <= R.
    R=x[0]+1;K=q*R**(j-1)
    for m in range(1,13):
        t,r=divmod(m,j)
        assert le(scale(q,power(x,t*j)),scale(q,power(y,t*j)))
        assert le(power(x,m),scale(K,power(y,m)))
        # Optional catalyst from polynomial telescoping.
        c=zero
        for i in range(j):c=add(c,mul(power(x,i),power(y,j-1-i)))
        c=scale(q,c)
        assert le(mul(c,x),mul(c,y))
        blocks+=1
# Exact state decomposition in A=Q^2, positive coordinate cone.
states=0
for w,a,b,h,k in product(map(lambda i:Q(i,4),range(5)),
                          range(1,5),range(1,5),range(-3,4),range(-3,4)):
    u=(Q(a,a+1),Q(b,b+1));v=tuple(1-i for i in u)
    F=lambda x,y:w*x+(1-w)*y
    fu=F(*u);fv=F(*v)
    U=F(u[0]*h,u[1]*k)/fu
    V=F(v[0]*h,v[1]*k)/fv
    assert fu>0 and fv>0 and fu+fv==1 and F(h,k)==fu*U+fv*V
    if w in (0,1):
        assert F(a*h,b*k)==F(a,b)*F(h,k)
    states+=1
# Nonextreme midpoint state need not multiply.
assert Q(1,2)!=Q(1,2)**2
print(axioms,trade,blocks,states)
```

Output: 729 736 11424 3920. 729 semiring operation/monotonicity instances, 736 legal trading chains, 11,424 fixed-power and catalyst cases, 3,920 normalized positive-state decomposition cases. Explicit noncancellation and nonmultiplicative midpoint state included. No Lean kernel run.

## Status and next obligation

ET Lemma 2.2 fixed-copy strict spectral comparison reconstructed by two independent routes (one uses classical weak spectral duality), removing that ordinary comparator as a missing premise. Ordinary field extension was closed in 113. Rational modular-plane existence and AR uniform structural-width/signed contraction induction obligations (audit 026) remain independently unestablished. Next return to AR 5204–5341, especially 5223–5278 routing pin intervals: prove the linear-size superconcentrator recurrence, interval balancing and common fixed topology/control-count constraints before using the compressed accelerator contraction. Earlier 019 compaction and 026 labeled-fiber identity are separate premises; search for duplication first. No decisive global gap, no independently verified BSD/ERH/SA.
