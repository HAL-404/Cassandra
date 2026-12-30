# Audit 176 — integer translation interpolation and finite Cauchy compression

Date: 2026-12-29 (America/Chicago). Pure mathematics. Base main 3b98c9e1e88077809e5f061bad31d5a78ab5f942. Read charter, latest log and audit 175 before work.

## Sources separated by date

Newer proof claims: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Printed pp.372–378, §§6.3.1–3, Definition 6.18, Example 6.19, (6.4), Lemma 6.21, (6.5), Definitions 6.22–23. Read ahead through p.380. [34] newer Sha candidate pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, checked lines 13640–13690: legal reduction, length formula and separation with integrated rebate are imposed conditions of that framework, not historical results for actual manuscript objects.

Historical sources: Paul-Jean Cahen and Jean-Luc Chabert (2016), *What You Should Know About Integer-Valued Polynomials*, American Mathematical Monthly 123(4), 311–337, especially p.311 (integer-valued binomial basis), DOI 10.4169/amer.math.monthly.123.4.311, public academic copy https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Cahen-Chabert.pdf. NIST Handbook of Mathematical Functions (2010), §3.3(i), (3.3.1–2) and §3.3(ii), https://dlmf.nist.gov/3.3 (live edition; Lagrange formulas already classical). Neither implies the newer category transfer. The algebra below is independently reconstructed. Historical baseline unchanged.

## 1. Integral unimodular translation and explicit cost

Fix b>=1 and base nodes 0,...,b-1. For any integer H define E_b(H) mapping a vector of polynomial evaluations at H,...,H+b-1 to those at 0,...,b-1 for degree<b. In the basis f_j(X)=binom(X,j) (0<=j<b), evaluation at base nodes is a unit lower triangular integer matrix V. At any integer x, binom(x,j) is integer (for x<0 use (-1)^j binom(j-x-1,j)). The shifted evaluation matrix V_H is also unimodular: using basis binom(X-H,j) gives the same unit triangular evaluation, and integer transition both directions follows from Vandermonde's binomial convolution. Equivalently the translation operator on polynomials in the binomial basis is triangular with diagonal 1, since binom(X+H,j)=sum_{k=0}^j binom(H,j-k)binom(X,k), valid as a polynomial identity also for negative H. Thus E_b(H)=V V_H^-1 is integer with determinant +1. Translation on polynomial functions yields E_b(H)E_b(K)=E_b(H+K), inverse E_b(-H) and E_b(0)=I. For arbitrary consecutive base nodes relabel by translation. b=1 gives I. b=2 recovers the exact two rows (1+H,-H), (H,1-H).

Let S be the span (max minus min) of the union of input/output lists. For b>=2 each absolute Lagrange coefficient in row i is <= S^(b-1)/(j!(b-1-j)!) for input index j=0,...,b-1, including any common node by the polynomial Lagrange expression. Hence absolute row sum <=(2S)^(b-1)/(b-1)!, and using (b-1)!>=[(b-1)/exp(1)]^(b-1) (integral lower bound on log factorial) the log norm divided by n is <= (b-1)/n log(2 exp(1) S/(b-1)). Since S>=b-1, this is O((b/n)log(2+S/b)), for both matrices E(H) and E(-H), as claimed in 6.18. For b=nR, bounded times give S=O(B/a)=O(nD/lambda); R>=D lambda gives S/b=O(lambda^-2), so cost O(R ell^2).

Conditional operator observation: write A=diag G(ai), T_H=G(aH) independent of i. If T_H commutes with A, E_b(K) and the corresponding T_K, then P(H)=A^-1 E_b(H) A T_H is an actual automorphism whenever each factor is. Product P(H)P(K) differs from P(H+K) only by the right factor T_(H+K)^-1 T_H T_K; thus an approximate action on Y follows if that right correction has vanishing displacement and the other factors preserve the metric. Integer interpolation alone does not establish these gate or cut-property hypotheses. On independent axes the same argument uses commuting factors and shifts independent of both axes.

## 2. Packet and precision arithmetic

Use lambda=exp(-ell^2), D dyadic within a factor of two of lambda^-20, B=n^(5+o(1)), w~lambda^2. Choose a nearest positive integer to B lambda/(nD); this quantity tends to infinity because log n dominates ell^2. Relative rounding error <= nD/(2B lambda)=o(1); anD/B~lambda. Nearest H to Bz/a gives |aH/B-z|<=a/(2B)=O(lambda/(nD)). Nearest multiple of p to aH has normalized error <=p/(2B)=o(1) uniformly for log p<=ell^2.2.

For small packet p<=2lambda^-10, pw=O(lambda^-8)=o(D), hence pw<=D/5 eventually. For the large packet p>=exp(ell^2.1), R in [D lambda,D], choose d nearest to R/(6p) on 1/n mesh. Relative rounding error <=3p/(nR)=o(1) uniformly. In particular pd<=R/5, and d/w=O(exp(22ell^2-ell^2.1))=o(1). Packet mass T=sum d log p >=(R/7)sum log p/p >=(R/7)ell^2.18 eventually. At b=nR even, N=nd>=1, the condition pd<=R/5 gives b/(2p)>=2.5N, so any half list contains at least floor(b/(2p))>=N nodes per residue. No equidistribution theorem beyond elementary consecutive-node counting is needed here.

## 3. Exact arithmetic lemma behind Cauchy compression (p.377)

Let A and B be long consecutive integer lists of length b=2h. Let A_s and B_s be disjoint consecutive short lists of length h (not necessarily subsets of the corresponding long lists), each with at least N nodes per residue modulo a prime p, N>=1. All nodes lie in a finite span S. Denote the interpolation matrix from A to B by E, and from A_s to B_s by E_s. For F_A(X)=product_{j in A}(X-j), outside common nodes i in A intersect B the Lagrange formula is
    E_ij = L_A(i) (i-j)^-1 R_A(j),
    L_A(i)=F_A(i)/b!, R_A(j)=b!/F_A'(j).
At a common node the row is the corresponding identity row. The short interpolation has the same scalar-factor formula with h and A_s and no common nodes.

All nonzero L_A(i) are binomial integers (signed for negative offsets); R_A(j)=(-1)^(b-1-k) b binom(b-1,k) for k=j-min(A). Both have nonnegative p-adic valuation. Bound v_p(L_A(i)) <= floor(log_p(S+b+1)): for positive binomial top, the difference of counts of multiples of each p^r in factorials is 0 or 1 and vanishes for p^r above the top. For negative top use binomial reflection. Similarly v_p(R_A(j)) <= floor(log_p b)+floor(log_p(b-1)) for b>=2 (b=1 is a unit). Same for short lists. Hence inverses of nonzero diagonal factors have denominator p-exponent O(log_p(S+b+1)), and under polynomial-in-n node bound this is O(log n). This is a valuation bound, not an archimedean norm bound on arbitrary rational spectator matrices.

Fix unequal residues u,v chosen in {0,...,p-1}, write i=u+x,j=v+y. Then in Z_p, x-y divisible by p and
    1/(i-j) = sum_{q=0}^{N-1} (-1)^q (x-y)^q/(u-v)^(q+1) + remainder in p^N Z_p.
The remainder follows by the exact finite geometric identity. The truncated polynomial is of degree <N separately in x and y. For every long row i, let weights l_{i,r} interpolate its residue from B_s nodes r of the same residue (choose all, or the first N); for each long column j use weights m_{j,s} from A_s nodes s of its residue. After dividing each residue's grid by p, the nodes are consecutive integers, so each weight is integral by section 1. These weights are independent of the OTHER residue. The truncated polynomial interpolates exactly, so for unequal residues
    1/(i-j) - sum_{r,s} l_{i,r} (r-s)^-1 m_{j,s} belongs to p^N Z_p.
The integer weights preserve the remainder modulus. This remains true even when the long lists overlap: for a row at a common node the required off-residue entry is zero, so set the row weights to zero for the factorization.

Define D2_{i,r}=L_A(i) l_{i,r}/L_As(r) for noncommon rows, zero for common rows; D1_{s,j}=R_A(j) m_{j,s}/R_As(s); entries of both zero between distinct residues. They are rational with p-denominator exponent O(log n) subject to the size bound above. For off-residue entries, diagonal factors cancel exactly in D2 E_s D1, and the original integral factors L_A(i),R_A(j) preserve the p^N error. Set D0 on same-residue blocks equal to E-D2 E_s D1 there, and zero elsewhere; it too has p-denominator exponent O(log n). Thus the exact rational equation is
    E = D2 E_s D1 + D0 + M, where M belongs entrywise to p^N Z_p,
with M zero on same-residue blocks. Rectangular D2,D1 are equivalent to padded square maps on a single copy of the short list. This provides the finite coefficient congruence of the manuscript, with explicit error term, no approximation of rational entries in real norm. The error must not be identified with an exact rational equality. For example at p=3,N=2 a one-node-per-residue constant approximation to 1/(i-j) using (0,1) gives -1, while long (3,1) gives 1/2; difference 3/2 has valuation 1<2. Sufficient short-grid depth is material.

## 4. What the rank and recurrence steps require

The manuscript p.374 permits p^c denominators in strictification for f-moderate c: on a local digit quotient of thickness d, length of kernel/cokernel of multiplication by p^c must be negligible, using c/n negligible, and p^N with N=nd must act as zero. Both assertions are plausible given the cited digit-length identities but are not ordinary finite-module algebra. In fact Q_p cannot act on a nonzero finite Z/p^N-module, as p is nilpotent there. Our finite congruence therefore cannot alone be promoted to an action; use only if the actual allowed internal matrices specialize in that quotient as claimed. The denominator exponent bound O(log n) is f-moderate under the stated hierarchy. Lifts, legal arrays and spectator invariance remain obligations.

If residue-preserving maps send each source cut of a replica into the corresponding target cut, then with source threshold >= target threshold D0 contributes zero leakage. Modulo target cut, the rank of D2 E_s D1 from the source cut is at most the short-map leakage, by factoring through the short source cut and short target quotient. The long ambient length is twice short length under equal length per node, so normalized leakage is at most half. Apply the argument separately to inverse interpolation for the opposite orientation; integrate nonnegative hinge thresholds to obtain conditional squared-RMS contraction 1/2 (RMS factor 1/sqrt(2)). This uses length and leakage preservation, not just algebraic rank of real matrices. No same-residue p-adic kernel expansion was assumed.

For (6.5), using the source's conditional separation rebate and degree-bound O(x l)+B_g with g-moderate B_g, x=O(R ell^2), total packet digit weight T>=R ell^2.18/7 and horizontal length nu with g-moderate reciprocal, divide by nu T. The relative error is O(ell^(-.18)) l/nu and additive B_g/(nu T) is g-negligible since R>=D lambda~exp(19ell^2) dwarfs every power of g. To integrate hinges and squared scores need uniformity in cuts, including the O(x l) term for nested lattice modification rather than an O(x nu) bound independent of threshold. Actual verification of that modification and the graph/shear degree estimates is separate.

Finally, suppose uniform replica replacement error epsilon=o(1), reverse comparison errors delta=o(1), eta=o(1) and recurrence
    (1-delta)rho_i^2 <= (rho_(i+1)/sqrt(2)+epsilon)^2+eta.
For eta>=0, taking square roots and using sqrt(x^2+eta)<=x+sqrt(eta) gives rho_i <= 3/4 rho_(i+1)+O(epsilon+sqrt(eta)) eventually (since (1/sqrt(2))/sqrt(1-delta)<3/4). After M=ell^2/log 2+O(1) steps with terminal rho_M<=2A and log A=O(ell^1.05), the terminal contribution 2A (3/4)^M tends to zero exponentially in ell^2. Summed errors bounded by four times the uniform maximum; no accumulation by M needed. This proves the scalar recurrence conclusion conditionally, not Lemma 6.21 as a whole. For replica replacement the congruence p|a(j-j_c) and norm bound <=anD/B~lambda are elementary; using Proposition 6.10 on actual flags remains a premise.

## 5. Exact reproducible controls

Python 3 stdlib. Ran 968 translation/composition/inverse/norm-bound cases (b=1..8, H,K=-5..5), and 27 short/long compression layouts with 4,704 off-residue entries, including overlapping and disjoint long lists. Each checked the rational Lagrange formula, diagonal rescaling, precision >=N for the error. All passed; no arithmetic rounding. These are finite integer and rational controls, not generalized-category realizations.

```python
from fractions import Fraction as Q
from math import factorial, prod
from itertools import product
def lag(nodes,x):
    return [prod((Q(x-k,j-k) for k in nodes if k!=j),start=Q(1)) for j in nodes]
def E(b,h): return [lag(range(h,h+b),i) for i in range(b)]
def mul(A,B):
    return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*B)] for row in A]
def I(b):return [[int(i==j) for j in range(b)] for i in range(b)]
a=0
for b,h,k in product(range(1,9),range(-5,6),range(-5,6)):
    A,B=E(b,h),E(b,k)
    assert all(x.denominator==1 for row in A for x in row)
    assert mul(A,B)==E(b,h+k)
    assert mul(A,E(b,-h))==I(b)
    S=b-1+abs(h)
    if b>1:
        assert all(sum(map(abs,row))<=Q((2*S)**(b-1),factorial(b-1)) for row in A)
    a+=1
print("integer interpolation",a)
def vp(x,p):
    x=Q(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0: a//=p;e+=1
    while b%p==0: b//=p;e-=1
    return e
def left(A,i): return Q(prod(i-j for j in A),factorial(len(A)))
def right(A,j): return Q(factorial(len(A)),prod(j-k for k in A if k!=j))
cases=entries=0
for p,N,mode in product((2,3,5),(1,2,3),(0,1,2)):
    b=2*p*N
    A=list(range(-b,0))
    B=list(range(-b+1 if mode==0 else (0 if mode==1 else -2*b),(-b+1 if mode==0 else (0 if mode==1 else -2*b))+b))
    As=A[:b//2];Bs=A[b//2:] # disjoint short source/target
    for i,j in product(B,A):
        if i%p==j%p: continue
        original=lag(A,i)[A.index(j)]
        if i in A:
            assert original==0
            entries+=1;continue
        U=[u for u in Bs if (u-i)%p==0]
        V=[v for v in As if (v-j)%p==0]
        assert len(U)>=N and len(V)>=N
        L,R=lag(U,i),lag(V,j)
        assert all(x.denominator==1 for x in L+R)
        short=sum((l*r/(u-v) for l,u in zip(L,U) for r,v in zip(R,V)),Q(0))
        predicted=left(A,i)*short*right(A,j)
        assert vp(original-predicted,p)>=N
        # independently test the actual diagonal-rescaled short E formula
        actual=sum((l*left(A,i)/left(As,u)*lag(As,u)[As.index(v)]*
                    r*right(A,j)/right(As,v)
                    for l,u in zip(L,U) for r,v in zip(R,V)),Q(0))
        assert actual==predicted
        entries+=1
    cases+=1
print("compression layouts",cases,"off-residue entries",entries)
```

## 6. Status and next

Definition 6.18 exact integral interpolation and the finite coefficient part of Lemma 6.21 compression reconstructed, with explicit denominator and norm bounds, packet rounding and conditional scalar recurrence. Still open: actual rational spectator action through strictification, stable replica cut preservation, legal height rebate of (6.5), uniform application of 6.10 and degree control. Next bounded step §§6.3.4–5 pp.379 onward: reachable flags, standard-finite gain/rebate, short/medium list graph-height bounds and alignment, explicitly checking under what hypotheses the gain telescopes and transfer error vanishes. No conclusion about actual all-dimensional modular seed, AR/AH/SA, ERH or BSD; no decisive global gap, no Lean run, no publication.
