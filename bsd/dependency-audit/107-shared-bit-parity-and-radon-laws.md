# 107 — Shared-bit parity, exact cut ranks and conditional Radon-law completion

2026-12-26 Central. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, current log a71b8e8ef7608eab0984c83c2c282090e4626ff1 and audit 106 (3ccdaaa0585cbba7f694d06c8ba5a62b92972cac) at HEAD 775f7ff255a429451d09209ee238bbfa64acbad9. Read prior audit 010: local envelope and type grouping for [36], and 106: compact-law selection. This checkpoint reconstructs the distinct archimedean shared-bit improvement in [AH], and local-law completion, not those earlier reductions. Uploaded BSD PDF SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, PDF pp.11–12 read with the p.11 citation route [66,67].

Pinned sources at openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [AH] preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex, blob c9f3e651efefe398c041b98ee0825b394d040f81, Thm A.1 lines 386–423, height estimate lines 846–858, envelope A7 lines 1503–1653, A8 1655–1838, A9 1840–1906. Natural logs throughout.
- [AR] preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex, blob 0a77d073455e0aad605714aed0fc009598b633a6, Theorem A.1 lines 7023–7042 (base-two log, convert by multiplying ln 2): Gaussian integral of log cut ranks of indicators of finite abelian subgroup codes, on an ordinary spectral system on a whole Euclidean flat. The conclusion is not a general cut formula for arbitrary tensors. The theorem's whole-flat spectral hypothesis and proof remain conditional here.
- Official source links: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/ plus paths above. These are pre-Dec-19 **candidate manuscripts**, not independently established baseline merely because of their dates.
- Established baseline: Forney and Trott, *The dynamics of group codes: Dual abelian group codes and systems*, arXiv:cs/0408038 (2004), pp. 12–15, Thms 5.1–5.2 and equation (15), https://arxiv.org/pdf/cs/0408038 . One-sided state-space quotients require closed projections in that version; finite groups automatically satisfy this. MIT 18.785 Fall 2021 Lecture 18 Proposition 18.37, https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf , character orthogonality. Both sources checked; the finite lemmas needed here are proved directly below.

## 1. Envelope-to-product bound (conditional interface)

AH A7 assumes H nonnegative, multiplicative in exponentiated form, additive for log tensor products, and with ordinary sum bound soft_W. Set c_v=H+lambda log F_v, w=W+lambda; envelope p_v from short decompositions of T^m into exp(o(m)) terms of c_v <=m p_v(T)+o(m). The two-sided bounds lambda log F_v<=p_v<=c_v, inheritance under uniform-increase maps and translation, and joint additive maximizer lemma Aenvelope are premises here (prior 010 established a related finite-place [36] envelope; AH's all-place envelope is not thereby certified).

If sum n_v(p_v-H)<0, choose finite Sigma including infinity, dyadic places and all nonintegral places with negative partial sum, since omitted terms are nonpositive. Fix small delta>0 so weighted sum of (p_v(T)-H(T)+3delta)/lambda over Sigma is negative. For each v group the short decomposition of T^m into Z_v from terms with H<m(H(T)-2delta), and E_v from the rest. The H sum overhead W log(number) is o(m), so H(Z_v)<=m(H(T)-delta) eventually. On E_v each term has lambda log F_v<=m(p_v(T)-H(T)+2delta)+o(m), and the norm triangle inequality adds o(m) even at archimedean v. Hence log F_v(E_v)<=m a_v eventually with the specified a_v, all v simultaneously since Sigma finite. This contradicts AH Lemma Aheight 846–858, provided that lemma is true. This proves the stated implication, not Aheight.

## 2. Exact parity-network cut count (new bounded reconstruction)

Use AH lines 1699–1754. Let there be D distinct point locations x_i defining a formal lattice Z^D with real projection e_i->x_i, keeping different formal lattice checks distinct even if physical points coincide. For a single shared binary label supported on a set S of d distinct locations, place copies at B={0,...,R-1}^D, M=R^D. Check set A=union_{i in S}(B+e_i). At a check a, each of the d port kinds is either internal (belongs to the copy at a-e_i in B) or an external bit. Impose even parity on all d ports. Each copy has a single bit shared at its own d internal ports.

For any direction g with distinct projected heights of the d x_i (all except a Gaussian-null finite set of lines), designate the port with maximal g·x_i as output at each check. Each internal shared variable is output at exactly one check, and its other ports are strictly downstream. Process in descending height, computing the output as the sum mod 2 of d-1 inputs. Ties between noninteracting checks are harmless. Thus every incoming external assignment extends uniquely to all internal variables and outgoing external bits. The external configurations form a binary linear code C; its dimension is the number of incoming external bits. Conversely every satisfying configuration comes from this sweep, and the tensor entries after contraction have multiplicity one, in every characteristic. The reverse direction gives a second systematic set of incoming coordinates of equal cardinality.

At a height cut t write high/low for two sets of checks and ports. Rank of an indicator of any binary code C across a partition is 2^(dim pi_hi C + dim pi_lo C - dim C) over every coefficient field: if C_hi,C_lo are its subcodes supported on the two respective sides, quotient the two projections by these subcodes. The quotient pairs correspond by a bijection; the matrix is disjoint all-one rectangular blocks, each of rank one, no dependence on characteristic. This directly verifies the finite state-space calculation rather than assuming a general rank theorem.

Each high-side external incoming set for the descending sweep is free, so dim pi_hi C>= its size, and the same bound on the low side from the ascending sweep. The difference of high-side external input counts between the two sweeps is the number N_cross of copies with lowest port below t and highest at or above t: both sweeps have d-1 inputs per check, and internal high inputs equal all high internal ports minus the number of copies whose respective output is high. Subtract these two counts. Since the total external input counts equal dim C, the cut log-rank in bits is >=N_cross. But the original independent labels have cut rank exactly 2^N_cross, and parity checks are local linear maps at individual points (tensor-product with identity on other legs); cut rank cannot increase. Therefore **equality at every generic cut**, not just a lower bound after integration. This does not require a choice of particular Euclidean spectral functional.

Now conditionally use [AR] Gaussian cut formula and the shared-label rule. Integrating N_cross counts each original copy exactly once over its projected separating interval, so H of the parity output equals M times H of that label. Tensor-product additivity handles k independent labels, including overlapping locations (separate ports), and all other tensor factors are untouched. Thus H(U)=MH(T), conditional on that code formula, additivity and translation invariance. For d=1 the parity simply fixes the bit at zero with no external output; both ranks and H are trivial, consistently with the formula.

## 3. Exact Frobenius contraction factor and finite-size error

At a single check with b internal ports (1<=b<=d), take an arbitrary complex coefficient array f(i,y) where i in F2^b and y carries untouched indices. Apply independent uniform bit flips u and sign character (-1)^(s·i) to the internal legs, then sum over i with parity equal to that of a fixed assignment j in F2^(d-b) of external ports. For each y,j write output sum over those i of (-1)^(s·i) f(i+u,y). Averaging squared absolute value over s kills all cross terms by exact character orthogonality. Averaging over u makes each surviving squared magnitude equal to 2^-b sum_i |f(i,y)|². Summing over j and i satisfying parity counts 2^(d-1) assignments, hence
 E||output||_F² = 2^(d-1-b) ||f||_F².
The identity holds for every array (not just code tensors), so repeated independent checks multiply these factors by conditioning, even when input coordinates are correlated. On the exact shared-label network, flips give affine parity conditions and signs give an affine character of the free external inputs, because the sweep solution is affine-linear in them. Correct to the original output by external bit flips and individual external signs plus a global sign. These are local signed permutations and do not change norm or H. Corrections depend on the random masks, but are linear maps that apply to every term of a decomposition.

Explicit boundary count (new): for S of size d, A has interior box sites with at least one of the d selected coordinates nonzero (M-R^(D-d) sites), plus sites with exactly one selected coordinate equal to R (d R^(D-1) sites). Therefore
 |A|=M+d R^(D-1)-R^(D-d),
 sum_a b_a=dM,
 sum_a(d-1-b_a)=-M+(d-1)(d R^(D-1)-R^(D-d)).
For k labels with sizes d_j, the exact exponent per network is -Mk+B_R where
 B_R=sum_j (d_j-1)(d_j R^(D-1)-R^(D-d_j)) >=0,
 B_R/M<=sum_j d_j(d_j-1)/R.
The factor for n independent copies is 2^[n(-Mk+B_R)].

At archimedean v, take the stipulated short decompositions of T^n before applying checks, at fixed R, combine M copies. There are L_n=exp(o(n)) nonzero product terms and each has c_v<=Mn p_v(T)+o(n). For a term with nonzero norm, the Markov probability that its squared output norm exceeds 2 L_n times its expected squared output norm is <=1/(2 L_n). A union bound shows a single realization works for all terms with probability >=1/2; all zero-expected-norm terms vanish almost surely. Corrections preserve norms, their H cannot increase under local restrictions, and the corrected sum is U^n. Thus every term has c_v<=Mn p_v(T)+(lambda/2)n(-Mk+B_R)ln 2+o(n); the extra log factor (lambda/2)ln(2 L_n)=o(n). The short-decomposition converse gives
 p_v(U)<=M p_v(T)+(lambda/2)(-Mk+B_R)ln2.
At finite v, parity maps integral, so inheritance and subadditivity give p_v(U)<=M p_v(T). Assuming §1's product inequality for U and H(U)=MH(T), division gives
 sum_v n_v(p_v(T)-H(T)) >= (lambda/2)(k-B_R/M)ln 2,
since the archimedean weights sum to one. For rigor take finite partial sums including every nonintegral place of U and T, then the nonpositive omitted tails; bounds hold termwise. Sending R->infinity yields AH Lemma Alabels. Explicit rate in the lower bound is at most lambda ln2 /(2R) times sum_j d_j(d_j-1). First take n->infinity at fixed R. No joint n,R limit assumed.

## 4. Conditional selection and A9 completion

AH 1786–1838: for any finite list of constraints use marked label counts k_i for each T_i, finite place sets containing infinity and all nonintegral places, and their union. Outside each original set, omitted terms are <=0 for every local law. Integer-weighted product U carries sum m_i k_i labels. The envelope maximizing lemma at each place, plus proven conditional Alabels, supplies simultaneous weighted lower bound on the union; the original partial sums are no smaller. Convex separation with nonnegative rational weights (audit 106) gives a family of measures meeting all finite constraints, then compactness gives all. Test a shared binary label alone: upper bounds on P_v-H are zero at finite places and lambda/2 ln2 at infinity (Frobenius norm sqrt2), and their weighted sum equals the required lower bound. Consequently every nonnegative gap has zero expectation and, by continuous evaluation and full support, vanishes throughout that support. Testing all such labels uses closed constraints, not an uncountable intersection of probability-one sets. Arbitrary label q follows by powers sandwiched between adjacent binary powers. Type grouping then supplies the exact direct-sum width W at finite places and W+lambda/2 at infinity by the multinomial theorem, as in audit 010, with ordinary sum overhead O(log n)/n.

A9 1843–1884: on a format of N coordinates, H(A)<=W ln N for nonzero A by summing coordinate elementary tensors of H=0. With w=W+lambda>0, the ordinary sum upper bound implies the exact uniform Holder modulus
 |exp(P(A)/w)-exp(P(B)/w)|<=N^(W/w) F_v(A-B)^(lambda/w),
including zero by exp(-infinity)=0. Coordinate extraction gives exp(P(A)/w)>=max_i |A_i|_v^(lambda/w), so extension from dense K to K_v is nonzero away from zero, and log evaluation extends continuously there. For finite S' ordinary sum is a local restriction of the direct sum with max-norm operator norm 1. For s=|S'| archimedean points the weighted folding maps with entries sqrt(p_i) have operator norm 1 (blocks of identity); probabilities p_i proportional to exp(P(T_i)/(W(S')+(s+1)lambda/2)) give soft sum at width W(S')+(s+1)lambda/2, so the bound no longer depends on ambient S. If some summand is zero omit it. Restriction to each finite placement and finite list of tensors, maps, and expectation tests gives finite intersection in the compact coordinate ranges, using these improved local bounds. Here the relevant local maps are over K until continuous extension; norm approximation over K_v then preserves the rule. Closed support tests correspond to measures supported on closed subsets. All such tests can be imposed on the product of weak-* compact Radon probability sets; this is exactly the conditional compactness step of 106.

Stationarity (AH 1885–1891): translations commute and preserve the compact convex set of admissible families, assuming translation invariance of H and all constraints. For any finite list of translations g_1,...,g_l average a family over powers 0,...,L-1 of each. The pushforward difference for any g_i telescopes to two faces, total variation norm (dual to test functions bounded by one) <=2/L at every place. A cluster family is fixed by each g_i; finite intersection compactness gives simultaneous stationarity for all translations. This needs no countable or uniform translation enumeration. A9's final plurisubharmonicity claim was located, not independently reconstructed in this run.

## 5. Exact finite evidence

The following standard Python 3 code computes systematic external linear forms on binary boxes and checks the exact cut identity with binary ranks (not by relying on the cut-formula manuscript), and separately verifies the norm-averaging identity for small integer arrays. No real cryptographic targets; these are pure finite linear algebra.

```python
from itertools import product, permutations
from fractions import Fraction as Q

def rank(rows):
    piv={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j in piv: x^=piv[j]
            else:
                piv[j]=x
                break
    return len(piv)

cuts=0
for d in range(1,5):
    E=[tuple(int(i==j) for i in range(d)) for j in range(d)]
    for R in range(1,4):
        B=set(product(range(R), repeat=d))
        def add(a,b):return tuple(x+y for x,y in zip(a,b))
        def sub(a,b):return tuple(x-y for x,y in zip(a,b))
        A=set(add(o,e) for o in B for e in E)
        ext={(a,i) for a in A for i,e in enumerate(E) if sub(a,e) not in B}
        assert sum(d-1-sum(sub(a,e) in B for e in E) for a in A)==(d-1)*len(A)-d*len(B)
        for order in permutations(range(d)):
            # distinct heights on sites: positional digits, all < R+2
            weights=[0]*d
            for j,i in enumerate(order):weights[i]=(R+2)**j
            ht=lambda a:sum(w*x for w,x in zip(weights,a))
            k=order[-1]
            inp=sorted((a,i) for a,i in ext if i!=k)
            val={x:1<<j for j,x in enumerate(inp)}
            bits={}
            for a in sorted(A,key=ht,reverse=True):
                b=0
                for i,e in enumerate(E):
                    if i==k:continue
                    o=sub(a,e)
                    b^=bits[o] if o in B else val[a,i]
                o=sub(a,E[k])
                if o in B:bits[o]=b
                else:val[a,k]=b
            assert len(val)==len(ext) and rank(val.values())==len(inp)
            for t in sorted(set(map(ht,A)))+[max(map(ht,A))+1]:
                hi=[v for (a,i),v in val.items() if ht(a)>=t]
                lo=[v for (a,i),v in val.items() if ht(a)<t]
                crosses=sum(min(ht(add(o,e)) for e in E)<t<=max(ht(add(o,e)) for e in E) for o in B)
                assert rank(hi)+rank(lo)-len(inp)==crosses
                cuts+=1

# One local check, b internal ports and d-b external ones.
# Enumerate independent bit flips f and character signs s.
norms=0
for d in range(1,6):
    for b in range(1,d+1):
        I=range(1<<b); J=range(1<<(d-b))
        for seed in range(5):
            v=[((i+1)*(seed+2)%9)-4 for i in I]
            total=0
            for f,s in product(I,repeat=2):
                total+=sum(sum((-1)**((s&i).bit_count()%2)*v[i^f]
                              for i in I if (i.bit_count()+j.bit_count())%2==0)**2 for j in J)
            assert Q(total,len(I)**2)==Q(2**(d-1),2**b)*sum(x*x for x in v)
            norms+=1
print(cuts,norms)
```

Output: 6337 75. All assertions passed: 6,337 cut configurations and 75 exact averaging cases; zero rounding. No Lean kernel run.

## Next proof obligation / status

Conditional reconstruction of the shared-bit improvement, fixed-marginal law selection and continuity/translation averaging does not construct H or independently certify the full comparison theorem. Audit AH Lemma Aheight 846–858 upstream, particularly the common-tile compression from §§A3–A6 and its dependence on the geometric minimal modular extension (A2); first check prior audits for overlap. The AR Gaussian cut formula is a separate candidate premise, not established by the finite rank identity alone. If Aheight and the whole-flat existence can be proved, the conditional reductions now bridge those inputs to the SA common-law interface. ERH and BSD remain independently unestablished; no decisive global gap proved.
