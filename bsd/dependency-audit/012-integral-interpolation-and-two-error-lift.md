# Checkpoint 012 — integral interpolation, copy catalysts, boundary-flux reduction, and two-error lift
Date: 2026-12-21 (America/Chicago). Continuation of audit 011, pure mathematics only.
Status: conditional reconstruction of the finite constructions; not an independent verification of modular-flat existence, generalized RH, or BSD.

## Sources and temporal separation
Read repository charter, current Dec 21 research log, and audit 011 before proceeding. Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
Candidate [AR] Arithmetic tensor geometry (Dec 11, 2026), pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, source blob 0a77d073455e0aad605714aed0fc009598b633a6:
https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex .
Line ranges 1483–1502 high-precision theorem, 1623–1698 two-error lift, 1700–1757 uniform bound and boundary flux, 1789–1865 integral interpolation, 1867–1906 common-label copy, 1910–1998 remote-pole reduction. [ET], Euclidean geometry in the asymptotic spectrum of tensors (Nov 24, 2026), same pin; prices.tex blob 408773173318cb2dc09b5d288d021c969b7fed76 lines 450–585 (one-index and joint-convexity proofs), ew.tex blob d01621a9ee40b50e75f67fb29fc972f6affb6eda lines 47–113 (common-label copy). These pre-cutoff candidate manuscripts are not assumed established. Their border/asymptotic arguments are not automatically integral finite constructions.
Established pre-Dec-19-2026 baseline sources consulted 2026-12-21: UCSD discrete differential geometry notes, §6.4, printed p.101, https://cseweb.ucsd.edu/~alchern/teaching/DDG.pdf#page=101 (contraction is a graded derivation); Ray Wu, University of Toronto, CSC338 Lecture 7 (2023), printed interpolation theorem, https://www.cs.toronto.edu/~rwu/csc338/2301/L07.pdf#page=7 (Vandermonde invertible for distinct nodes over a field); classical angle/spectral duality sources in audits 010–011. The graded identity and Vandermonde calculation are also proved directly below; no dependence on a dating claim about a new proof. Hyperplane-arrangement pole construction is proved algebraically rather than relying on any claimed spectral theorem. All logs base 2.

## 1. Integer exterior operation and block interpolation
[AR] 1789–1865, [ET] prices.tex 450–585. Let p=2^h, 1<=d<p, R_j=C(p,j), exterior algebra on free Z-module with ordered basis e_1,...,e_p. On a wedge monomial S, L_i prefixes e_i, giving zero if already present and sign (-1)^(number of elements of S below i) otherwise; D_j deletes j with sign (-1)^(position of j starting at 0), zero if absent. Directly from the graded deletion rule,
  D_j(e_i wedge u)=delta_ij u-e_i wedge D_j u,
so D_j L_i+L_i D_j=delta_ij I over Z, hence over any field. No division or limit. Write input auxiliary basis index alpha at a, output beta at b, original symbol j and fresh symbol i. The coefficient maps of the two child operations are (D_j L_i)_{beta,alpha} and (L_i D_j)_{beta,alpha}; summing in j against the original tensor and adding the two results gives the same tensor with fresh index i and the independent R_d-dimensional diagonal at a,b. Every entry of an individual child map is 0,+/-1.

Local cost: use the assumed fixed-terminal spectral bound of [AR] 1464–1481, so any wire of dimension R on a,b costs at most |b-a| log R after division by t_f. All subtractions below are of *geometric target catalyst values* (returned independent diagonals), not estimates of actual f-values from below. For either child keeping the original index at either endpoint, evaluate both maps locally there and supply the R_d wire; adjusted cost zero. For first child moving b->a, use intermediate degree d+1 wire between L_i at a and D_j at b; adjusted cost log(R_(d+1)/R_d) in units of |b-a|. For second child moving a->b, D_j is at a and L_i at b, so adjusted cost log(R_(d-1)/R_d). This implements identical algebraic coefficients regardless of which endpoint supplies the parent tensor.

Explicit rounding: for c in [0,h] set u=2^c, d=ceil(p/(1+u)); then 1<=d<p. The ratio R_(d+1)/R_d=(p-d)/(d+1)<=u. If d=1 then R_(d-1)/R_d=1/p<=1/u; if d>=2, d<=2(d-1)<2p/(1+u) and p-d+1>pu/(1+u) give R_(d-1)/R_d<2/u. For c<0 use p-d for -c and interchange ratios. Thus in either case log(R_(d+1)/R_d)<=c+1 and log(R_(d-1)/R_d)<=-c+1. The endpoint c=h is included (d=1), no invalid top/bottom exterior degree.

Maintain a binary branching tree of allowed directional adjusted costs: at a node with interval [l,r] the bound for b->a is r and that for a->b is -l, each with additive inflation from previous splits. Initially direct p-wire yields [-h,h]. Split at c=(l+r)/2. First child allows direct b->a using c+1, and a->b via parent and stay operation; second child allows direct a->b using -c+1, and b->a via parent. Thus intervals become [l,c],[c,r], with inflation at most one extra bit per split (the parent/child stays consume zero adjusted cost). On a path every operation is the same signed coefficient map independent of endpoint choice.
After s bisections the length w=r-l is 2h/2^s. Let z=(1-t)a+tb. Split again at c=r. For first child put L_i at z, D_j at b; use R_d from a to z and R_(d+1) from z to b. Compared with the total R_d catalyst cost the transfer bound is (1-t)(r+1). Starting at a first move parent to b with bound -l+s, so cost at most -tr+w+s+1; starting at b cost <=(1-t)r+s+1. For second child put D_j at a and L_i at z; the analogous transfer has cost t(-r+1). Starting at a gives <=-tr+s+1; starting at b move parent to a with cost r+s, yielding <=(1-t)r+s+1. Both children therefore admit bounds -tr+w+s+1 from a and (1-t)r+s+1 from b (the w on the first is harmless for second). If parent endpoints have marginal probabilities 1-t,t, the r-terms cancel. The expected extra cost per block is <=w+s+1, times the distance |b-a|. The minimum over allowed endpoint choices is at most that expected bound, with no independence needed between original legs; all blocks of one leg may use its same endpoint choice. Different branch implementations on the ideal input give the same algebraic summand.

To formalize catalyst independence, reserve a separate R_d wire for every internal node of the full binary tree, not merely the chosen path. Pass unused wires unchanged. The two child maps on a chosen node sum to delta_ij times that node's independent identity; induction summing from leaves gives the ideal output tensor times *all* reserved wire diagonals, in a common format. With s,h fixed, at most 2^(s+1)-1 nodes per block and log R_d<=p bits per wire. For L padded blocks over J fixed marked legs with total log dimension <=K N, L<=KN/h+J. Thus catalyst bits <=(2^(s+1)-1)p L=O_(s,h)(N). At most 2^((s+1)L) product branches. The sum selector on the fixed terminal set costs at most Delta(S)(s+1)L. If d_max=max leg displacement, total excess before catalyst cancellation is explicitly bounded by
  L [d_max(2h/2^s+s+1)+Delta(S)(s+1)].
Choose s large first and h large second to make coefficient of N less than prescribed epsilon, then take N large (the J blocks of padding cost O_(s,h)(1)). This verifies the stated order O((N/h+1)(2^(-s)h+s+1)), with constants depending on fixed geometry and K. No claim of a bound uniform as s,h themselves diverge.

Exact integer implementation: padding is a basis injection, all children use local exterior maps, unused diagonals are inserted with integer entries. With s,h fixed every individual block map has a finite maximum row-sum norm, say C_(s,h) (in fact can bound by the number of its input words); tensoring L blocks yields <=C_(s,h)^L. The subsequent sum over all branches multiplies this by <=2^((s+1)L). So the discrepancy is an integer linear map of each input discrepancy, with max-entry operator norm <=2^O_(s,h)(N). If exact endpoint input is available on some branches, those discrepancies are zero; for other branches the same B' input at most once with coordinate relabeling. No fractional convex probabilities multiply coefficients. This preserves arbitrary lattice divisibility and clearing denominators, and preserves 2^(-omega(N)) absolute errors, after subtracting an O(N) exponent. This requires common output leg layout for the endpoint preparations; the reserve-and-pad construction provides it in the two endpoint case in [AR] 1933–1944.

## 2. Common readable label — exact copy with rational interpolation
[AR] 1867–1906. At s=|A|>=2 sites each local basis index determines the same h-bit symbol i on the ideal tensor's nonzero support. Let p=2^h, and introduce output symbol g at y and new auxiliary v_j at each A_j, all in [0,p-1]. On possibly inconsistent input use respective read values i_j, or 0 on unused local coordinates. Define integer local sums
  t1=g-i_1-sum_(j>=2) v_j+(s-1)v_1,
  t2=g^2-i_1^2-2 sum_(j>=2)i_j v_j+2(s-1)i_1 v_1,
  t3=sum_(j>=2)v_j^2-(s-1)v_1^2.
For each block impose t1=0; for L blocks impose sum t2=0 and sum t3=0. On consistent input i_j=i, t1 gives g-i=sum v_j-(s-1)v1. Hence t2=(g-i)^2, so the global second equation forces g=i in every block as a sum of nonnegative integer squares. Then sum v_j=(s-1)v1 separately in each block and t3=sum_(j>=2)(v_j-v1)^2; global third equation therefore forces all v_j=v1 in each block. Their common value remains entirely free, yielding exactly p^L auxiliary words, independent of the old label. Conversely these choices satisfy all equations. This is exact and does not use tensor approximation. For inconsistent input the conditions are defined by these same local formulas; coefficient of the operation is exactly 0 or 1, not a claim that inconsistent inputs always reject.

For a sum t of integer local quantities with |t|<=B, choose 2B+1 distinct positive rational r_v. The functions r_v^t, t=-B,...,B, span all functions on that finite set: the determinant is the Vandermonde determinant times product r_v^(-B), nonzero. More explicitly if L_v(X) are Lagrange basis polynomials on the r_v, take a_v=r_v^B [X^B]L_v(X). For each 0<=k<=2B, interpolation of X^k gives sum_v [X^B]L_v(X) r_v^k=delta_(k,B); so sum a_v r_v^t=delta_(t,0) exactly over Q. Because t is a sum of local terms, each r_v^t factors into a product of local functions; one common selector of dimension 2B+1, included as a diagonal on A union {y}, implements the zero test. The rational denominators of this *representation* are immaterial to error propagation: the resulting map is exactly integer zero/one before applying it to any input, even inconsistent. This reasoning requires characteristic zero (working fields R or C supply it); it does not assert the nonnegative-square argument over finite fields.

Explicit bounds, with p-1=m: |t1|<=s m; |t2|<=(2s-1)m^2; |t3|<=(s-1)m^2. Consequently each block needs at most log(2s m+1)<=h+log(2s) first-test bits; the two global tests need at most
  log(2L(2s-1)m^2+1)+log(2L(s-1)m^2+1)
bits, O_(s,h)(log(N+2)) for L=O(N/h+1). Output common v_j contributes exactly h L bits at A. For label size r bits and L=ceil(r/h), the net bound above its target returned diagonal is <=
  r(Delta(A union {y})-Delta(A))
  + h |Delta(A union {y})-Delta(A)|
  + Delta(A union {y}) [L log(2s)+O_(s,h)(log(N+2))].
Choose h large then N large with r<=K N to absorb the extra into epsilon N. This makes the additive error quantitative and shows O(N) returned bits. If A singleton, the ordinary wire transports the index; if y already in A use local copying. For multiple fixed new sites apply the construction finitely many times, adding each new reader to A, so width increments telescope.
The map retains old basis indices, so for each input word it has at most p^((s+1)L) possible added output words, with entries 0 or 1. This bounds its column sums; for an error in max-entry norm use a row-sum bound by the original input coordinate count <=2^(K N) (indeed retaining old indices makes each row have at most one nonzero entry in the simple duplication layout). After any fixed finite compositions and erasure the max-entry operator norm remains 2^O(N). Thus the *completed* copy map preserves the modulus and denominator of an input error, and superlinear absolute precision. It would not suffice to round the separate rational Vandermonde terms before summation; the equality is essential.

## 3. Remote poles and an explicit flux error
[AR] 1910–1998. Let B have 0,+/-1 entries and projection to every determining set I_g a bijection onto its full input alphabet (not just injective). Then the bit count a=log |supp B| equals sum_(j in I_g)r_j, independent of chamber. Group legs by site and chamber-membership pattern so the number of groups is fixed, still with total bits <=K N. Refine arrangement by coordinate hyperplanes with unit normals; take for each nonempty open chamber its pole v equal to the sum of all normals with signs of that chamber. For g in the chamber, v.g=sum |n_i.g| strictly exceeds projection of any other chamber pole: at least one sign differs and each projection is nonzero. Distinct chambers give distinct poles by this strict inequality. The coordinate normals imply v.g>=sum |g_i|>=1 for unit g. One positive common dilation makes v.g>max_j ||x_j|| on every chamber. Define P as the finite pole set, with I(v) the designated incoming groups.

Each label j is duplicated near every pole at Hv+x_j by interpolating halfway between exact preparation at 2Hv (shared support index of dimension |supp B| supplied to all poles at cost 2H Delta(P)a, one pole multiplies by coefficient sign exactly once) and approximate preparation at 2x_j (bound 2M, assuming the uniform-bound comparison to each ordinary terminal spectral point as in source 1700–1720). For each block joint choices may be perfectly correlated: all poles vs all original sites; each marginal is 1/2 and the midpoint displacement as stated. Section 1 gives bound H Delta(P)a+M+epsilon N, after subtracting independent catalysts. Then label j is readable on A_j=HP+x_j, and must be copied to C_j={(H+1)v: j in I(v)}. Section 2 adds at most sum_j r_j[Delta(A_j union C_j)-Delta(A_j)]+epsilon' N. Each support function difference is
  d_H(g)=max(0,(H+1)max_(w in P_j)w.g-H max_(v in P)v.g-x_j.g),
where P_j={w:j in I(w)}; interpret empty subset as zero contribution. For a generic maximizing pole v, if v in P_j this equals (v-x_j).g>0 exactly; otherwise tends to zero as H grows. It is uniformly bounded between 0 and D0=max_{w,j}(||w||+||x_j||). The pointwise desired function is 1_{j in I(v)}(v-x_j).g. Difference is nonnegative.
Quantitative improvement: if v not in P_j and d_H(g)>0, a maximizing selected w obeys 0<(v-w).g<=D0/H. Let d0=min_{v!=w}||v-w||>0, Lp=|P|, and let W be total normalized directional measure sigma. For k>=2 and H>=2D0/d0, the unit-sphere mass of each such band is <=W C_k D0/(H d0), since the projection onto a fixed unit vector has density proportional to (1-t^2)^((k-3)/2), bounded on |t|<=1/2. One may take C_k=4 Gamma(k/2)/(sqrt(pi)Gamma((k-1)/2)); the same bound covers k=2. Union bound over ordered pairs gives
  0<= integral error <= W C_k Lp(Lp-1) D0^2/(H d0).
For k=1 unit sphere consists of two points and the error is zero once H>D0/d0. This gives a uniform O(N/H) flux error (fixed arrangements/terminals) rather than merely dominated convergence: use sum r_j<=K N. Integration of desired function gives exactly Delta(P)a-F_B, since sum r_j=a in each chamber and integral max_v v.g=Delta(P).
At the outer poles every full determining word decodes the unique support point by local lookup, with invalid words rejected; one pole cancels coefficient sign. Erase old replicated indices by all-ones vectors. Ideal output is the independent shared diagonal of dimension |supp B| on (H+1)P, tensored with all returned auxiliary diagonals. Decoding and erasure are integer linear maps with max-entry error amplification <=2^O(N) because the old coordinate count is exponential in O(N), fixed pole set and block sizes. Total catalyst and target bits O(N); correction maps use B' at most once per branch, and sum with integer coefficients. Thus full discrepancy satisfies the same denominator clearing exponent h_N, and a lattice term of D^ceil(lambda_N N) remains divisible by that power, with small error D^(-lambda_N N+O(N)), still superlinear. If M<F_B-delta N along a subsequence, choose H first with the above O(1/H) constant <delta/4 and choose epsilon totals <delta/4, then N large. The adjusted spectral bound obtained is <(H+1)Delta(P)a-delta N/2. Apply the high-precision shared-label theorem to the target including catalysts (whose values cancel) to contradict. This reconstructs the reduction conditional on modular-flat existence and high-precision theorem plus the stipulated uniform-to-terminal bound. It does not prove the curvature/geodesic-extension needed elsewhere for that uniform bound, or the compression step that would produce a modular flat. The singleton S_0 case has F_B=0 by a independent of direction and symmetry.

## 4. Two-error high-precision blocking — bounded digit-history reconstruction
[AR] 1623–1698; absolute-error fixed-block argument in audit 011. Below is a check of the additional bookkeeping conditional on its ordinary spectral-comparison and fixed tensor-coordinate assumptions. Use D even, fixed radix, T integral target, unit-coordinate integral supply X. Choose an accurate n from the sequence after fixing allowed overhead eta>0 and requested lattice rate M and absolute rate C. At this fixed n, T^n=P+Z, Z=A+N integral, P entries divisible by D^ceil(lambda_n n), ||N||<=D^(-lambda_n n), and D^h N integral. Then D^h A integral. By ordinary spectral duality and fixed batch reuse (audit 011), powers A^s, 0<=s<=b, admit at most C_n 2^(eta n s/8) restrictions of X^(ns) with map entries <=D^K_n(s+1). For each group realize these maps numerically by rounding to O_n(b) radix-D digits, then expand each by digit planes. The error per group can be chosen <=D^(-L_n b) for any fixed L_n: fixed leg count, path count, coefficient magnitude and dimensions all exponential in b, so multiplying the rounding precision by a sufficiently large constant suffices. Positive digit exponents can be bounded by K'_n(s+1) independently of L_n; negative exponents bounded below by -O_n(b). Map digits have magnitude <=D, hence unscaled restriction of X^(ns) has norm <=D^(c n s) for c independent of n (bound input coordinate count and maximum coefficient of fixed X, times D^(number of legs)). Each digit choice costs O_n(log b) bits per group because fixed leg count and O_n(b) digit planes.

First expand (P+Z)^b using signed radix digits of P, all its digit exponents >=ceil(lambda_n n). Keep Z integral until total P exponent tested. Any term with exponent >=ceil(Mnb) is exactly in required lattice, regardless of P magnitude. Otherwise p=P-position count <=Mb/lambda_n+1; take n large so p<=delta b/2 for large b. Initial choices encoded by P positions plus weak-composition lists of nonnegative exponents of total <=ceil(Mnb): <=2^b binom(ceil(Mnb)+b,b), whose log is O_M(b log(2+n)) by binom(N,b)<=(eN/b)^b. No bound on full P magnitude needed.

Now expand remaining Z factors as A+N and process each group of A digit restrictions. A current term is D^d U tensor N^l up to permutation, U integral norm <=D^(c'nb) independent of n (fixed X format and P digit norm); p,l count P, unprocessed N positions. Fix delta so coordinate expansion of <=delta b arbitrary factors (each fixed T^n format) costs <=eta nb/8 bits from unit coordinate of X (an additional constant per coefficient can be placed in a local map). If p+l<=delta b retain it. If p+l>delta b and d<=(M+2)nb, then l>delta b/2; discard norm <=D^[(M+2+c'-lambda_n delta/2)nb]. If d>(M+2)nb, expand remaining N factors as (Z-A)^l, set R=ceil(4+4h/n+4/delta), r=ceil(b/R). Terms with fewer than r A factors have denominator dividing D^(h(r-1)), h(r-1)<nb/4 (non-strict 0 if h=0), and so belong exactly to D^ceil(Mnb) lattice; integer U and Z are used here, not the magnitude of N. For surviving terms expand Z as A+N again, digit-process the full new group of A's. At least r previously unprocessed positions are processed on every return. All later returns concern only remaining N positions; at most R+1 groups. R fixed when n fixed, even if huge. Thus each position can be processed as A only once. Each processed position can carry sign depending on whether it came directly from -A or through Z then +A; each unused N followed its unique route through Z. A history, including one stopped at intermediate split before digit approximation, is encoded by the first processing generation and one sign bit per processed non-P position (or "unprocessed"), plus a stopping generation and bit per unfinished position if that split is incomplete. This gives log histories <=b log(2R+3)+b+O_n(log b) <=b log(2+h)+O_delta(b)+O_n(log b); the initial P choices add O_M(b log(2+n)). Unlike charging a new b-bit subset at each return, this only costs logarithmically in h. At fixed n, the sum of all group-restriction selector costs is <=eta nb/8+O_n(log b) by disjoint processed positions. Digit choices add O_n(log b); coordinate expansion of retained P/N contributes at most eta nb/8. If log(2+h)/n<=k0+o(1) along the chosen sequence, choose n large and b subsequently large so all descriptions combined fit k0 nb+eta nb with slack. The k0 nb shared selector bits are provided by the comparison's explicit extra diagonals as in [AR] 1539–1547. All restrictions act on the appropriate powers of X; unit coordinates supply simple expanded factors. For the high-precision theorem k0 is a fixed integer chosen with a margin relative to the normalized limiting denominator penalty.

The total absolute norm of discarded small terms is bounded by their number (at most exponential with rate k0+eta plus vanishing overhead in nb) times the individual small-term estimate; choose n sufficiently large for lambda_n delta/2 to exceed all fixed requested rates and this branch rate. Check roundoff *at introduction*: before expanding a new A group the scalar exponent accumulated is <=Mnb+K'_n(b+R+1)+1, since the initial P digits have exponent below Mnb and the already processed groups are disjoint. All other unprocessed factors are N, norm <=1; no unbounded P or Z factor remains. Thus group approximation error, after multiplication, is bounded by
  D^[Mnb+K'_n(b+R+1)+1+c'nb-L_n b].
Choose L_n after n and K'_n to absorb group/history count and C with slack. Subsequent branches implement only the remaining exact tensor expression, and these errors can be removed at introduction as separate summands, so no need to multiply them by unbounded later coefficients. Lattice discards occurred in expressions with integer digit maps or exact Z and denominators controlled as above; they are exact multiples of the required power. This ordering is the essential safeguard. Retained scalar exponents are O_n(b) in magnitude, all maps have O_n(b) bits/bounded magnitudes. Because D even, required D^ceil(Mnb) lattice is contained in 2^ceil(Mnb) lattice. Final dyadic rounding is done only on retained restrictions, by sufficiently large O_n(b) precision, leaving lattice errors untouched. Bounded remainders between multiples of n use exact coordinate expansions from unit coordinates; fixed multiplicative norm loss and selector overhead are absorbed by slack. This verifies the claimed history/roundoff mechanism under the assumptions used in [AR], not an unconditional statement of spectral duality over all fields.

## 5. Reproducible computations
All exact integer or Fraction arithmetic. Degrees p<=8 for exterior identity; p=2^h up to 256 for rational 2^c samples; finite readable copies, up to two blocks, p<=4; explicit moment interpolation at B=1,...,8. These test the algebraic components, not spectral existence, convergence on growing parameters, or a security system.
```python
from itertools import combinations, product
from fractions import Fraction as F
from math import comb

def wedge(i,S):
    if i in S: return 0,()
    return (-1)**sum(j<i for j in S),tuple(sorted(S+(i,)))
def contract(j,S):
    if j not in S: return 0,()
    return (-1)**S.index(j),tuple(k for k in S if k!=j)
def compose(f,i,g,j,S):
    x,T=g(j,S)
    if not x: return {}
    y,U=f(i,T)
    return {U:x*y} if y else {}
n=0
for p in range(1,9):
    for d in range(p+1):
        for S in combinations(range(p),d):
            for i,j in product(range(p),repeat=2):
                out={}
                for a in (compose(contract,j,wedge,i,S),
                          compose(wedge,i,contract,j,S)):
                    for T,v in a.items(): out[T]=out.get(T,0)+v
                assert {T:v for T,v in out.items() if v}==({S:1} if i==j else {})
                n+=1
print("exterior basis identities",n)

n=0
for h in range(1,9):
    p=2**h
    for u in {F(k,4) for k in range(4,4*p+1)}:
        d=-(-(p*u.denominator)//(u.denominator+u.numerator))
        assert 1<=d<p
        assert F(p-d,d+1)<=u
        assert F(d,p-d+1)<=2/u
        # complementary degree gives the reversed inequalities
        e=p-d
        assert F(p-e,e+1)<=2/u and F(e,p-e+1)<=u
        n+=1
print("degree choices",n)

def local_tests(read,g,v):
    s=len(read)
    return (g-read[0]-sum(v[1:])+(s-1)*v[0],
            g*g-read[0]**2-2*sum(i*x for i,x in zip(read[1:],v[1:]))+2*(s-1)*read[0]*v[0],
            sum(x*x for x in v[1:])-(s-1)*v[0]**2)

n=passed=0
for s,p,m in ((2,2,1),(2,3,1),(3,2,1),(3,3,1),(3,4,1),(3,2,2)):
    for ins in product(range(p),repeat=m):
        count=0
        for raw in product(range(p),repeat=(s+1)*m):
            blocks=[raw[j*(s+1):(j+1)*(s+1)] for j in range(m)]
            vals=[local_tests((i,)*s, b[0], b[1:]) for i,b in zip(ins,blocks)]
            ok=all(a==0 for a,b,c in vals) and sum(b for a,b,c in vals)==0 and sum(c for a,b,c in vals)==0
            expected=all(row[0]==i and len(set(row[1:]))==1 for i,row in zip(ins,blocks))
            assert ok==expected
            n+=1; count+=ok
        assert count==p**m
        passed+=count
print("copy candidates",n,"accepted",passed)

# Explicit moment interpolation from coefficients of Lagrange polynomials.
def mul(P,Q):
    R=[F(0)]*(len(P)+len(Q)-1)
    for i,a in enumerate(P):
        for j,b in enumerate(Q): R[i+j]+=a*b
    return R
n=0
for B in range(1,9):
    nodes=list(range(1,2*B+2))
    coeff=[]
    for r in nodes:
        P=[F(1)]
        for z in nodes:
            if z!=r: P=mul(P,[F(-z,r-z),F(1,r-z)])
        coeff.append(P[B]*r**B)
    for t in range(-B,B+1):
        assert sum(a*F(r)**t for a,r in zip(coeff,nodes))==int(t==0)
        n+=1
print("exact zero-test moments",n)
```
Python 3 output:
```
exterior basis identities 26106
degree choices 2016
copy candidates 2420 accepted 58
exact zero-test moments 80
```

## 6. Remaining obligations and next concrete task
- The integral interpolation and copy/catalyst construction, remote flux reduction and two-error lift are now reconstructed with the stated assumptions. They do not by themselves establish a modular k-flat, a complete CAT(0) ordinary spectral space, or any general theorem for BSD. The terminal spectral comparison and uniform bound on contractions depend on the ordinary spectral-space/geodesic/curvature assertions (audit 011), which remain conditional.
- Next independently audit [ET] curvature.tex 21–169 (shifted crossing and norm rigidity), then [AR] segment insertion 1144–1217 and the first geometric compression consequence of cube exclusion 2867 onward. If an identity fails, isolate its precise hypotheses and seek a counterexample. The induction from a modular line to all dimensions, [36] Theorems 3.10–3.11 and packet law (4.108) remain open.
- No decisive global gap or proof of BSD. No professor decision required.
