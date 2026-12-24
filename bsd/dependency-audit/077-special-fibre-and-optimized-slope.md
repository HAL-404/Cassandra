# 077 — Special fibre, local degree supermodularity and optimized row slope

2026-12-23 Central. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log dadd0ebc9f94c2b3f3743ffbf8a24c9bd48b877d and audit 076 blob 355837abd73a9924dd50196ab56ba965ad64de7f. Main HEAD ab517acee8fcbf55a358968ca996be31dbe32bad. Uploaded BSD manuscript SHA-256 checked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; text re-extracted (e.g. p.148 discusses a slope inequality in the separate repair argument). Do not identify that manuscript inequality with this candidate code lemma without a later explicit bridge. Historical baseline unchanged. Conditional downstream reconstruction, no new BSD proof.

## 1. Sources and hypotheses

Pinned public candidate https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16; inspected:
- src/New/Model/Adelic/Reduction.lean cc70c5afb7e63ad1251ed31181dbacd126f49fee; Degree/SlopeInequality.lean 0146037b5fe51351c84eeefef6e9c36d11175cd8; LocalPairing.lean 926b05635d2c5bfcea4954957f8795eab00a00fb; Lattices/Defs.lean 4cce0e493af1e9004fef92f9004345e356a9a402 (latter three also under Adelic).
- src/Lib/Field/MonicRoots.lean 0124dd0a5b36015ca8cfd563ee1cfda417f82814; src/New/Foundations/Place/Reduction.lean 52d0236bdfd28d5ec0933afeed08416ef0c2c2bb; IntegralStructure.lean 01852092d3d420edf1ebf0bbe476b5e9d9862cdf; Pairing.lean a8c1e6e6702cdf6beac4515db7f42cd6152d02f8.
- src/New/Foundations/Filtration/FiltrationPairing.lean 2e5808483c4507cc50483df6fed788901572bc9e; src/New/Foundations/RankModule/Subquotient.lean 13b9cdc3e51dd3730e02055f11cdd00aa7b7d130; src/Lib/ValuedLattice/RealFiltration/Sum.lean 462f2b5ef459bfad7d18ba2b06b109db27e71cb0.

Historical sources, separate from new candidate: A. Sutherland, MIT 18.782, Fall 2013 Lecture 3 §3.2, https://math.mit.edu/classes/18.782/2013fa/LectureNotes3.pdf (unique finite fields and inclusion iff degree divides); C. Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2), 2018, 3–49, §§5.2.1, 5.2.12–14, https://doi.org/10.5802/cml.49 and https://www.numdam.org/item/10.5802/cml.49.pdf (finite-dimensional splittable norms, Henselian valuation ring, Busemann/degree connection and concavity). Cornut is a corroborating finite-rank analogue, not a theorem for this abstract complete rank module.

Assume the earlier rank-module, ray, positive log-volume-family and height premises from 070–076; all complete metric lattice, CAT(0) filtration and reduction axioms used below are conditional on these foundations. Let O be integers of K, p a nonzero prime ideal, w_p=log(Np)/[K:Q], R the ring of all algebraic integers. The ball interval at n has dimension normalized by n; write red_n for the depth-n reduction. Distinguish the local index I_p(t,A) (length, not normalized) from its finite-depth i_n; audit 076 already shows nonnegative weighted indices summable for definable A, bounded by the height price. We do not presume local pairings summable over infinitely many primes.

## 2. Residue scalars and special fibre

MonicRoots: any monic polynomial of positive degree over R/I lifts coefficientwise to a monic polynomial over R of equal degree, taking leading coefficient 1 exactly. It has a root in the algebraically closed ambient field, which is integral over R, hence over Z by transitivity. That root lies in R and maps to a root in R/I. This works even if I is not prime; for I=R the claimed root in the zero ring is trivial. For a homomorphism from a subring of k into R/I apply this to the coefficient images.

The source Zorn argument extends f:O→R/I along sigma:O→k if ker sigma⊆ker f, with k algebraic over a finite field. Factor through sigma(O). In the actual case sigma(O) is a finite field O/p. Alternative countable construction, avoiding the maximal graph step: k is the union of the nested finite fields of sizes q^(j!) where q=|O/p|, starting with j=1. Given a unital map on one member, adjoin a generator of the next, use a root of its monic minimal polynomial in R/I, then factor polynomial evaluation by that polynomial. The result is unital and extends the earlier map; if R/I≠0 it is injective because the domain is a field. Coherent union gives the desired extension. Root choice need not be unique. This is a construction of a scalar action, not a claim R/I itself is a field. More generally every subring of k containing 1 is a field since each nonzero element lies in a finite field and its inverse is a positive power. Thus the graph proof also works for a general sigma as stated.

For I the annihilator of the depth-one ball interval, p is contained in the preimage of I by the local ideal-annihilation axiom (076). Hence the two maps agree on residue scalars after extending. The quotient rank module is the ball interval, with dimension difference rescaled by n, restricting the scalar action through the chosen field map. For a ray S, val L(S,n)=n(dim S-card(ambient)), so red_n preserves dimensions and order, and is lax for integral matrices. In particular
red_n(tS) contains t red_n(S),
n dist(red_n(tS), t red_n(S))=i_n(t,S).
The equality follows immediately from nested lattice differences and the definition of i_n. No assertion of equality of either images or arbitrary meets. Concrete example S=Q^1, t=p: depth one red(tS) is full but t red(S)=0, index 1. Distinct primitive lines with the same reduction also show red is not an isometry. It is a dimension-preserving contraction.

Special fibre F_p(x): map each step of F(x) by red_1. Symmetries and nonnegative scaling commute by the integral ray action and step reindexing. Norm preservation follows because the distribution of step dimensions is unchanged (not because all distances are preserved). Crucial: the adelic interval law supplied in Defs is already a statement in the local ball lattice about the three given reduced steps. It implies meet≤F_p(x+y)_(a+b)≤join for every a,b, so the sum-characterization in RealFiltration.Sum gives equality to coneAdd. This does NOT follow merely by applying a lax reduction to a global inclusion. The source uniqueness uses both inequalities: all lower step bounds imply coneAdd≤candidate by the mean comparison and strictness of dimension, while all upper step bounds imply the reverse by the infimum of sup steps. With the already audited norm and action laws this gives the conditional Gaussian model of the special fibre. It does not normalize the entropy constants for all alphabets.

## 3. Adic tower pairing and the index residual

At depth n, the adic flag Xi has jumps j−n on layers j=0,...,n−1. For a reduction of S the layers all have the same dimension dim S/n; therefore <1_red S,Xi>=c_n dim S where c_n=−(n+1)/2. The reduced image X_n=t red_n(A) has a missing normalized layer dimension determined by i_k. By counting the lost layers (Reduction.inner_indicator_map_reduction) its adic weight satisfies
 W(X_n)−c_n dim(tA)= (1/n) sum_(k=1)^n i_k(t,A).
Since 0≤i_k↑I, this converges to I in the ordinary sense. Explicit residual for n≥m≥1:
 0≤ I−mean(i_1,...,i_n) ≤ ((m−1)/n) I + ((n−m+1)/n)(I−i_m).
The slightly weaker bound m I/n+(I−i_m) is also valid; no effective m(ε) follows solely from bounded monotonicity. For a scalar p^e on a primitive rank-one free module i_k=min(k,e), giving exact residual e(e−1)/(2n) when n≥e. 

Write E_n=Xi∔red_n(x), W_E(X)=<1_X,E_n>, and B_n(X)=W_E(X)−W(X). The local pairing b(1_S,x) is defined as a chosen nonprincipal ultrafilter limit of B_n(red_n S). The pointwise pairing values are bounded by ||x|| ||1_S||; existence is by boundedness and compactness, not an ordinary convergence theorem. FiltrationPairing.tendsto_ofTower_indicator uses the Busemann estimate
 |B_n(X)−B_n(red_n S)| ≤ ||x|| sqrt(dist(X,red_n S)).
For images the distance is i_n/n≤I/n, so there is an explicit perturbation bound ||x||sqrt(I/n). Thus W_E(X_n)−c_n dim S tends along the same ultrafilter to b(1_S,x)+I. This controls the replacement error, not the convergence rate of the unperturbed ultrafilter sequence.

The graded comparison: red_n(y) and red_n(x) both become n repeated red_1 flags, and Xi becomes the constant j−n on its j-th graded factor. The graded map preserves individual norms, increases inner products and preserves Xi's inner product with red_n(x) (compute with repeated layers). Equality in this latter comparison ensures it preserves their coneAdd by the norm identity. Expand the inner product of repeated factors; the terms (j−n) mean(y) cancel exactly. Consequently B_n(red_n y)≤<red_1 y,red_1 x> (for general y use the corresponding inner product rather than indicator notation). The ultralimit retains this bound, and the pairing axiom supplies the lower bound <y,x>. No equality in general.

## 4. Local supermodularity with an index correction

Let S=pA,T=qB be presentations (p,q here matrices), let t integral, D=A⊕B, r=[tp,q], Z=D∩ker r, u=[p,0]. Then U=uZ=S∩t^(-1)T, V=rD=tS+T; dim U+dim V=dim S+dim T. Sign in the equation r=0 is harmless since B is closed under negation. All four indices are finite by 076.

At depth n let X=p red A, Y=q red B, N=red D∩ker r, C=uN; C=X∩t^(-1)Y and J=r red D=tX+Y because reduction preserves direct sums. Assume the actual Rees-hom hypothesis: for all n,a, t maps red_n(S) intersected with E_n step a into F_n step a, where E,F are Rees flags for x,z. At each a, the kernel and image of t restricted to X∩E_a against Y∩F_a are contained respectively in C∩E_a and J∩F_a, so the modular dimension formula gives
 dim(X∩E_a)+dim(Y∩F_a)≤dim(C∩E_a)+dim(J∩F_a).
Integrate over a, subtracting the constant rank term for negative levels. The base dimensions cancel by rank–nullity at depth n; thus W_E(X)+W_F(Y)≤W_E(C)+W_F(J). This holds for integrable flag weights by truncation then passage to the limit, not just for nonnegative jumps.

Laxness gives u red Z⊆C. Xi has nonpositive jumps, so W(C)≤W(u red Z). Kernel distance equals image distance by rank–nullity, and u contracts, giving
 n dist(C,u red Z)≤n dist(N,red Z)=i_n(r,D)≤I(r,D).
Triangle inequality now bounds n dist(C,red U) by I(u,Z)+I(r,D). Therefore B_n(C) has the same ultralimit as B_n(red U), with perturbation ≤||x^pow||sqrt((I(u,Z)+I(r,D))/n), where the norm is on the relevant coordinate power. Subtract c_n times the rank identity from the weight inequality and replace W(C) by the larger W(u red Z). Taking a single common ultrafilter limit and using §3 yields
 b_p(1_S,x)+I(p,A)+b_p(1_T,z)+I(q,B)
 ≤ b_p(1_U,x)+I(u,Z)+b_p(1_V,z)+I(r,D).
This is the main local dependency. The index correction cannot simply be dropped: for distinct plane lines S=(1,0) and T=(1,c), c≠0 divisible by the residue prime, reductions agree at depth one but the original intersection vanishes; their sum image has index ord_p(c). The exact finite tests below quantify this obstruction. No use of local pairings without the Rees-hom premise.

## 5. Presentations, box degrees and slope

For P=(A,p,q), q a positive integer, P has image S irrespective of denominator. Define deg P=η(A∩ker p)−η(A)+sum w_p I_p(p,A)−log(q)dim S. The finite-index bound 076 gives deg P≤h(p)−log(q)dim S. A presentation of zero has zero index, full kernel and dimension zero, so degree zero. Local degree corrections involve a finite prime set only; extend the filtration by zero off it. The all-prime sum of index terms is absolutely convergent, so multiplying §4 by positive w_p and summing is legitimate. Height terms cancel because source of V is A⊕B, source of U is its kernel Z, and the kernel of u on Z is ker(p|A)⊕ker(q|B). Additivity of η then yields the presentation inequality with correction (log q_Q−log q_P)(dim V−dim T).

If q_Q=m q_P, replace t by m t. At primes dividing m, Rees inclusion holds into the shift by −ord_p(m) of the zero flag, by the adic-annihilation/scalar-shift law. The local contributions are −ord_p(m)dim of the target subspace and sum to −log(m)dim using the normalized norm of the positive integer m (nonzero). This cancels the denominator mismatch exactly. Consequently expanding P by m (using the auxiliary zero presentation with denominator mq) preserves or increases degree and preserves fit since numerator row masses scale by m. No claim of equality for arbitrary presentations required.

For box log-radii l, fit means mass(row j of p)≤q exp(l_j). If S definable it has a self-presentation I/q for sufficiently large q. Upper bound independent of q or S: use whole space T presented by I/1, map q I, with P the second presentation. Supermodularity gives deg T+deg P≤deg Z+deg V; Z row mass 1, V row mass q+mass(p_j) and image whole. Apply deg≤h−log(q)dim and full dimension = coordinate count. Thus deg P≤sum_j[log 2+log(2+exp(l_j))]−deg T. Supremum is a genuine finite real for definable S, not assumed attained. For a nondefinable S the source's empty-supremum convention is not a theorem of bounded geometric degree.

Scaling: enlarge denominator by expansion k, then replace k by m=ceil(exp(c) k)>0. This fits in the smaller box if the original fit was in log radius a+c. Holding expanded numerator/source fixed changes the degree by exactly −dim S log(m/k). For all k,
0≤log(m/k)−c≤log(1+exp(−c)/k)≤exp(−c)/k.
Taking k→∞ yields one scaling inequality, applying it with −c gives the reverse: boxDeg(a+c,S)=boxDeg(a,S)+c dim S for uniform radii (same argument allows an arbitrary base row vector a plus uniform shift c). The explicit error is multiplied by dim S; expansion does not lower degree. Invariance under local permutations transports source, kernel, index and fit with inverse symmetry proving equality.

For box degrees, expand any two presentations to a common denominator (product of positive denominators). Fit of U inherits first row masses, fit of V uses mass(tp)_j≤sum_i house(t_ji) mass(p_i), so under row bound sum_i house(t_ji) exp(l_i)+exp(u_j)≤exp(v_j) both new presentations fit. The denominator correction vanishes. Take suprema over the two independent nonempty bounded sets; prove inequality for every pair, so no maximizers needed. AdelicDeg is boxDeg plus the finite weighted local correction; the preceding argument yields the full conditional slope inequality of source.

## 6. New sharper row bound (not in source)

Let a=dim T, d=dim V with 0≤a≤d≤1 for a row, and let b be log of an upper bound on the row norm as in LocalPairing.slope_inequality_row. Write D(W) for the target adelic degree at log radius zero, D_l for the source one; local data unchanged. Choose any real c, give T log radius b+c, V radius b+log(1+exp c). The radii hypothesis follows from the norm bound exp b, with no strict interior condition. Scaling, then slope, gives
 D_l(S)−D_l(U) ≤ D(V)−D(T)+b(d−a)+d log(1+exp c)−a c.
For d>0 and 0<a<d, derivative of last two terms is d exp(c)/(1+exp(c))−a, increasing, zero at exp(c)=a/(d−a). Hence exact best correction d H(a/d), with H(s)=−s log s−(1−s)log(1−s). For a=0 take c→−∞; for a=d take c→+∞; d=0 makes correction identically zero. These limiting choices are legitimate since the displayed bound holds for every finite real c. Thus
 D_l(S)−D_l(U) ≤ D(V)−D(T)+b(d−a)+d H(a/d),
with the last term defined as zero when d=0. H≤log 2; source's +1 may be replaced by d log 2≤log 2, and by zero at the endpoints a=0 or a=d. This is an optimization of an already conditional inequality, not an entropy identification of the Gaussian model. In the interior, the nonnegative extra correction is the optimal value *from this radii family*, not necessarily sharp for all modules. Exact error in scaling limit above is independent of the prime correction. 

## 7. Reproducible finite checks

The following toy tests use integer or rational arithmetic, no cryptographic target. They test the elementary identities, not the full abstract filtration axioms.

```python
from fractions import Fraction as F
from math import gcd
from itertools import product

def vp(a,p):
    assert a
    n=0
    while a%p==0:
        a//=p;n+=1
    return n

def length(a,p):
    n=vp(a,p);assert p**n==a;return n

# Rank 1: normalized adic weight of image p^e inside Z/p^n
ct=0
for p,n,e in product((2,3,5), range(1,9), range(0,10)):
    # adic jump on p^j layer is j-n for j=0,...,n-1
    w=F(sum(j-n for j in range(min(e,n),n)), n)
    baseline=-F(n+1,2)
    cesaro=F(sum(min(e,k) for k in range(1,n+1)),n)
    assert w-baseline==cesaro
    assert 0<=e-cesaro<=e
    if n>=e: assert e-cesaro==F(e*(e-1),2*n)
    ct+=1
print("rank-one exact adic Cesaro checks:",ct)

# Two primitive lines S=(1,0), U=(1,c) in (Z/p^n)^2.
# Rank-normalization 1 per line; sum V misses min(n,ord_p c) layers.
ct=0
for p,n,c in product((2,3), range(1,5), range(-12,13)):
    if not c: continue
    q=p**n
    S={(a,0) for a in range(q)}
    U={(a,c*a%q) for a in range(q)}
    V={((a+b)%q,c*b%q) for a,b in product(range(q),repeat=2)}
    d=min(n,vp(c,p))
    assert length(len(S&U),p)==d
    assert 2*n-length(len(V),p)==d
    assert len(S)*len(U)==len(S&U)*len(V)
    ct+=1
print("two-line exact index and meet checks:",ct)

# For u=a/N,v=b/N, minimize v log(1+z)-u log z.
# Raise exp(N*cost) to integer degree; verify min at z=a/(b-a)
ct=0
for b in range(2,13):
    for a in range(1,b):
        z0=F(a,b-a)
        target=(1+z0)**b/z0**a
        assert target==F(b**b,a**a*(b-a)**(b-a))
        assert target<=2**b
        for i,j in product(range(1,10),repeat=2):
            z=F(i,j)
            assert (1+z)**b/z**a>=target
            ct+=1
print("optimized row-radius exact checks:",ct)
```

Observed stdout:
- rank-one exact adic Cesaro checks: 240
- two-line exact index and meet checks: 192
- optimized row-radius exact checks: 5346

## 8. Status and next bounded obligation

Conditional PASS on residue scalar extension, special fibre, adic index/perturbation and supermodularity/slope dependency. New independent deductions: elementary nested-finite-field scalar extension; explicit Cesaro and image replacement errors; scaling ceiling error; optimized row inequality with correction d H(a/d) instead of +1. These follow from the indicated preceding premises. No ordinary convergence asserted for local ultrafilter pairings. No Lean executable present, no kernel run. Continue with entropy normalization for arbitrary alphabets and pencil capacity/height interfaces (LocalPairing.sum_adelicDeg_step, Pencil/Capacity, Law, FarPoint and relevant entropy files); preserve separation from the prior historical baseline. Non-tree seed, ERH and BSD independently unestablished; no decisive global gap proved.
