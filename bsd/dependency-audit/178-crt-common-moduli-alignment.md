# Audit 178 — polynomial CRT, two-common-modulus factorization, and conditional alignment

Date: 2026-12-29 (America/Chicago). Pure mathematics. Base main 8ec49ffff56170cb502421bfcf9e3c4dc3136b26. Read RESEARCH_CHARTER.md, current research log and audit 177 before continuation.

## Source separation

Newer claim: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Printed pp.384–387, §6.3.4, especially pp.385–386, formula (6.4), Definitions 6.24, 6.31 and (6.9). Read ahead to p.393 but no claims of verifying later sections. Newer [34] Sha candidate pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, checked lines 12298–12369 (truncated leakage, persistence, sums/composition) and 12373–12409 (clipping). These are conditional on legal objects/maps and length laws.

Historical comparator: P. A. Fuhrmann, *A Polynomial Approach to Linear Algebra*, 2nd ed. (Springer 2012), Theorem 5.29, §5.5 p.119, polynomial CRT for pairwise coprime polynomials over a field, ISBN 978-1-4614-0337-1. Independently checked Theorem 2.1 on p.91 of *Application of polynomial interpolation in the Chinese Remainder problem*, academic PDF https://scholars.iwu.edu/ws/portalfiles/portal/39725069/132%20Application%20of%20Polynomialo%20Interpolation.pdf ; Stacks Project Lemma 10.15.4 https://stacks.math.columbia.edu/tag/00DT (live reference, no claim on dated version) verifies comaximal ideal assumption. I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, 2nd ed. (1995), Ch. I §2 complete homogeneous symmetric function generating series (public comparator https://mathworld.wolfram.com/CompleteHomogeneousSymmetricPolynomial.html). The identities below are independently derived, not sourced from the newer claims as axioms. Historical baseline unchanged.

## 1. Exact CRT assembly

Work over Q (or any field in which the given nodes remain mutually distinct). Let C_i be monic degree m polynomials with distinct disjoint root sets. Let C=product_i C_i, B_i=C/C_i. For input h_i of degree<m put q_i=rem_{C_i}((B_i^-1 mod C_i) h_i). Since B_i and C_i coprime, inverse exists by Bezout, or explicitly interpolate inverse values 1/B_i(x) at roots x of C_i. Then F=sum_i B_i q_i has degree < sum_i deg C_i and rem_{C_i} F=h_i for every i (all other terms vanish). Any two such F differ by multiple of product C_i, so are equal at this degree. Output coefficient blocks for any destination lists D_j are rem_{D_j} F. In particular this is the unique long polynomial interpolant evaluated at destination nodes; reversing source and destination is inverse when both node sets are internally distinct and total sizes equal. Source and destination root sets need not be disjoint for this last assertion, but each collection must be pairwise disjoint within itself. This verifies p.385 without category assumptions.

The field/comaximal hypothesis is material: over Z/2, the integer node polynomials X and X-2 coincide after reduction. They cannot take the two inconsistent constant remainders 0 and 1. Even over Z they are not comaximal. Rational interpolation on finite integral modules is therefore not automatic ordinary reduction; the manuscript's allowed scalar inverses in strictification remain a separate premise.

## 2. Two-common-modulus reduction identity: exact finite proof

Let A_1,A_2,C be monic degree m polynomials over a field, gcd(A_1,A_2)=1. No coprimality of C with either A_i is needed. Write [r] for polynomial part of rational r at infinity, obtained by Euclidean division. Let f,h have degree<m (reduce an arbitrary multiplier f before use). Set
    g=[A_1 f/C], q=[f h/C].
Since A_1 f/C=g+r with r proper, (A_1 f/C-g)h/A_1 is proper (product of two proper fractions), so q=[g h/A_1]. Both g and h have degree<m, so q has degree<m (indeed <=m-2 unless zero). Therefore
    q=rem_{A_2}((A_1^-1 mod A_2)(rem_{A_2}(g h)-rem_{A_1}(g h))).
Proof: g h-rem_{A_1}(g h)=A_1 q; reduce modulo A_2, multiply by inverse, then use degree bound to identify q with its remainder. Finally
    rem_C(f h)=rem_{A_2}(f h-C q)
because f h-C q has degree<m. This proves both formulas on p.386 exactly. The two remainder operations are linear over the field; no numerical rounding or asymptotic step.

Necessary conditions: if m=3, C=X^3, f=h=X^2, q=X. Taking A_2 of degree 1, say X-1, means the procedure recovers 1 after reduction, not q. If f has not been reduced and its degree is too high, q might likewise have degree >=m (e.g. f=X^4,h=X,C=X^2). The formula can then give only q mod A_2, not q itself. Thus equal medium block length and reduction of the multiplier are substantive, not cosmetic. Coprimality of A_1,A_2 also cannot be dropped, as the inverse would not exist.

## 3. Uniform factorization of a whole variable-modulus matrix

Let all coefficient blocks be Q[X]_{<m}, and let f_{ji} be matrix entries already reduced modulo respective row modulus C_j. Fix two common degree-m coprime moduli A_1,A_2. Define M_A(f) on all blocks by (M_A(f) h)_j=sum_i rem_A(f_{ji} h_i). Define g_{ji}=[A_1 f_{ji}/C_j], the diagonal common-modulus multiplication D_inv by A_1^-1 mod A_2, and D_C by C_j mod A_2 independently in each row. The variable-modulus matrix V has exact identity
    V=M_{A_2}(f)-D_C D_inv M_{A_2}(g)+D_C D_inv M_{A_1}(g).
This follows rowwise by linearity of the formulas in §2. Every map on RHS uses one of just two common moduli (D_inv and D_C use A_2); negative sign is a scalar unit. Crucially the expression uses three summands and at most three compositions per summand, regardless of the number of blocks or entries. The two CRT maps in §1 are such variable-modulus matrices: first diagonal inverse multiplication mod C_i, second B_i multiplication modulo destination D_j. This is an alternative explicit expansion of the source's finite-sum argument, verifying its block-count feature as rational algebra. It demands actual length and spectator invariance only when applied to flags.

## 4. Explicit common-denominator and polynomial growth estimates

Let all integer nodes lie in an interval of integer span S>=1, max absolute node value at most M>=1, total long length b, and medium length m<=b. For a Lagrange interpolation basis at any distinct integer nodes in the interval, each denominator is product of nonzero signed differences from its one node. Absolute differences are distinct separately on the left and right, each in 1..S. Thus denominator divides J=(S!)^2; importantly this is a common denominator across all basis entries, not a product over them. Inverse value 1/B_i(x) has denominator dividing J by the same difference argument. Interpolating those values gives a single denominator dividing J^2 for every B_i^-1 mod C_i across all blocks. For A_1^-1 mod A_2 same argument if the common moduli arise from disjoint integer chunks. The norm of a product of k linear factors X-u is bounded in coefficient l1 by (1+M)^k. Lagrange numerator coefficients after clearing J are bounded in l1 by J(1+M)^(b-1), with a factor b for summation across b nodes. Inverse interpolation with J^2 adds another J but no exponent proportional to block count. log J<=2S log(max(2,S)).

Monic reduction must also be controlled without naively iterating a coefficient bound of order m at each division step. For monic node polynomial C with roots r_i, |r_i|<=M, reverse C to C*(z)=product_i(1-r_i z). The truncated inverse coefficients are complete homogeneous sums
    [z^k] 1/C*(z)=sum_{a_1+...+a_m=k} product r_i^a_i,
whose absolute value is <= binom(m+k-1,k) M^k <=2^(m+k) M^k. For rational P of degree <=D, D>=m, one denominator J0 and U=||J0 P||_1, the reversed quotient is computed by multiplication with the inverse series through degree D-m. Hence
    ||J0 quotient||_1 <= U K, K=(D+1)2^(m+D)M^D;
    ||J0 remainder||_1 <= U(1+(1+M)^m K).
Monicity ensures J0 still clears quotient and remainder. Log growth is O((D+m)log(2+M)+log(D+1)), not O(D m log M). This independently supplies a uniform version of the source's reversal argument.

With the source's bounds S,M,b,D<=n times f-moderate quantities, log n f-moderate, these log size estimates are n times f-moderate. A product of a standard finite number of the matrices preserves that bound: clear a common denominator per matrix and add row-sum logs, including log(block/coordinate count), not the number of entries times a per-entry denominator. Sums across internal rows have at most a factor equal to the count in the norm; the source assumes its log is moderate. This checks the necessary cost arithmetic given the stated bounds, not the existence/legality of actual spectator matrix actions. Integral coefficients of monic remainders and common denominator explicitly established.

## 5. Conditional global leakage and alignment

For a fixed cap c, [34] §7.3.7 gives additivity bounds L_{gf}<=L_f+L_g and L_{f+g}<=L_f+L_g for truncated one-way leakage with indicated intermediate flags, and two directions for an isomorphism equal d_{1,c}. For a common-modulus map A that preserves every cut of a replica R0, use the identity transports X->R0->X to obtain
    L_A(X,X)<=L_id(X,R0)+L_id(R0,X)=d_{1,c}(X,R0).
This comparison takes place on the whole equal-length array, not entry by entry; it needs that the replicated flags split identically at the nodes, the common-modulus map mixes only blocks at the same node in evaluation coordinates, and spectator invariance allows its coefficients and scalar inverses. Under the manuscript's medium-chunk comparison with uniform error epsilon for each of the two replica choices (same absolute times within O(lambda)), this bounds each common-modulus factor by epsilon. The expansion in §3 bounds leakage of V by 7 epsilon, independent of block count; composition of the two CRT matrices gives at most 14 epsilon. The analogous inverse interpolation estimate gives at most 28 epsilon total capped distance if the same epsilon controls all replicas for both directions. This is a conditional quantitative alternative to summing over exponentially many infinitesimal entries; pointwise o(1) alone would not justify such a sum.

In (6.4), an adjustment of H to make |H|>=nD costs at most 2nD nodes, time <=2anD/B=O(lambda), and Lemma 6.21 would make the change infinitesimal in RMS. Under the established conditional comparison, replacing long E by parallel medium interpolation in coefficient coordinates therefore costs o(1) at fixed cap. After cancelling commuting independent-axis gauges, the transport expression on p.386 uses M(ai)^-1 T0 M(k+a(i+H))Y. The normalized pole cost O(lambda^2/(eta_v s0)) vanishes under the stated scale gap. For a fixed clipping radius r, the graph test and medium approximation (audit 177) give reachable clipped approximants within o(1) in d1 using [34] clipping. Removing clipping costs at most E[(|D|-r)_+]<=E[D^2]/(4r), since (x-r)_+<=x^2/(4r) for x>=0. With uniform bounded second moment from 6.21, take fixed r limit first, then r->infinity. This proves conditional reachable closure with no claim of controlling the degree of the entire long interpolation graph.

Short alignment: for absolute phase z, r0=k mod p in [0,p), h nearest multiple p of Bz, q=h+r0-k is divisible by p and |q/B-(z-k/B)|<=3p/(2B)=o(1) uniformly. Given same return parameters and phase, Lemmas 6.21 and 6.12 identify both transformed lens flags with G(h)VL(Y). With A_i=G(k_i mod p), C_i=A_i^-1 U^{k_i}, T0=U^{-k2} E U^{k1}, exact matrix cancellation yields C_2 T0 C_1^-1=A_2^-1 E A_1. Its deviation from E has equal rank to EA_1-A_2E. The periodic residue-code result in audit 177 bounds the latter conditionally. If E preserves common replica cuts, capped local error <=2c times normalized rank error. Applying both oriented graph tests with discrepancy b<=2t/R gives overall cap error <=4cb+o(1)<=8ct/R+o(1) (source (6.9) states big-O). This reconstruction assumes all actual comparison/transport, stable graph and legal reduction properties. It is not a proof of Lemma 6.21 or Proposition 6.16 in the candidate category.

## 6. Reproducible exact rational controls

Python 3 with existing SymPy 1.14.0, deterministic seed 178. 360 two-common-modulus identities, 240 CRT assemblies and 720 variable-modulus rows, 504 quotient/remainder coefficient norm checks. All passed, exact rationals no floating error. Tests include random negative nodes, arbitrary rational multipliers, and varying sizes; not the actual generalized category.

```python
from random import Random
from math import factorial
from sympy import Poly, QQ, symbols, invert
x=symbols("x")
rng=Random(178)
P=lambda expr:Poly(expr,x,domain=QQ)
one=P(1); zero=P(0)
def monic(xs):
    z=one
    for a in xs:z*=P(x-a)
    return z
def randpoly(m):
    return P(sum(QQ(rng.randint(-5,5),rng.randint(1,5))*x**i for i in range(m)))
def norm(F):
    return sum(abs(c) for c in F.all_coeffs())
def common(F,A):
    return F.rem(A)
count=0
for m in range(1,7):
    for _ in range(60):
        nodes=rng.sample(range(-20,21),3*m)
        A1=monic(nodes[:m]);A2=monic(nodes[m:2*m])
        C=monic(nodes[2*m:])
        f,h=randpoly(m),randpoly(m)
        g=(A1*f).quo(C)
        q=(f*h).quo(C)
        assert q==(g*h).quo(A1)
        q2=(invert(A1,A2)*((g*h).rem(A2)-(g*h).rem(A1))).rem(A2)
        assert q==q2
        assert (f*h).rem(C)==(f*h-C*q2).rem(A2)
        count+=1
print("two modulus identities",count)
crt=rows=0
for m in range(1,5):
    for k in range(2,5):
        for _ in range(20):
            nodes=rng.sample(range(-30,31),2*m*k)
            src=[nodes[i*m:(i+1)*m] for i in range(k)]
            dst=[nodes[(k+i)*m:(k+i+1)*m] for i in range(k)]
            C=[monic(a) for a in src]; T=[monic(a) for a in dst]
            H=[randpoly(m) for _ in range(k)]
            total=one
            for c in C:total*=c
            B=[total.exquo(c) for c in C]
            S=(max(nodes)-min(nodes));dd=factorial(S)**2
            J=[invert(b,c) for b,c in zip(B,C)]
            for j in J:
                assert all((dd**2*z).q==1 for z in j.all_coeffs())
            Q=[(j*h).rem(c) for j,h,c in zip(J,H,C)]
            F=sum((b*q for b,q in zip(B,Q)),zero)
            assert F.is_zero or F.degree()<m*k
            assert all(F.rem(c)==h for c,h in zip(C,H))
            A1,A2=C[0],C[1]
            for t in T:
                g=[(A1*b.rem(t)).quo(t) for b in B]
                ma=lambda a,gs:sum(((z*q).rem(a) for z,q in zip(gs,Q)),zero)
                quot=(invert(A1,A2)*(ma(A2,g)-ma(A1,g))).rem(A2)
                r=(ma(A2,[b.rem(t) for b in B])-t*quot).rem(A2)
                assert r==F.rem(t)
                rows+=1
            crt+=1
print("CRT assemblies",crt,"matrix rows",rows)
growth=0
for m in range(1,7):
    for D in range(m,m+7):
        for _ in range(12):
            nodes=rng.sample(range(-12,13),m)
            M=max(1,*map(abs,nodes))
            C=monic(nodes)
            F=randpoly(D+1)
            bound=(D+1)*2**(m+D)*M**D
            Q,R=F.div(C)
            assert norm(Q)<=norm(F)*bound
            assert norm(R)<=norm(F)*(1+(1+M)**m*bound)
            growth+=1
print("coefficient growth checks",growth)
```

## 7. Status and next

Independently verified the polynomial algebra of pp.385–386, uniform denominator and size bounds, conditional finite-composition leakage and phase alignment estimates. Still need actual common replica spectator invariance, medium-to-long legal transport, graph and degree model, and the staircase pairing passage (6.10) pp.387–388, including order change and radial weighting. Next: (6.10), §6.3.5 pp.388–389 affine gauge for real/integer shifts and its cost; then Lemma 6.33 midpoint/low-band specialization. No independent verification of generalized realization, all-dimensional modular seed, AR/AH/SA, ERH or BSD; no decisive global gap. No public release, no Lean run.
