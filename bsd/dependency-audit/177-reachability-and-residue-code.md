# Audit 177 — reachable flags, graph tests, and a sharper periodic residue-code bound

Date 2026-12-29 (America/Chicago). Pure mathematics. Base main 2274ebaf9eab906374d03efdd461a47a7f336440. Read RESEARCH_CHARTER.md, latest research log and audit 176 before continuing.

## Source separation

Newer candidate: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Printed pp.379–384, §6.3.4, Definitions 6.24–31, (6.6)–(6.8), read ahead to pp.385–387. [34] newer Sha candidate pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Checked lines 11896–11943 (degree and pairing concavity), 12065–12091 (binary pairing with bounded remainder), 12298–12369 (truncated leakage), 12373–12426 (clipping), 13664–13707 (separation rebate/contraction). These require the candidate legal category and degree axioms, not consequences of classical finite algebra alone.

Historical comparator: Newton forward differences, Abramowitz & Stegun (eds.), *Handbook of Mathematical Functions* (1972 printing), p.887; NIST DLMF §3.3(iv), (3.3.38), https://dlmf.nist.gov/3.3 (historical formula, live reference). Keith Conrad, *Mahler expansions*, pp.1–2, https://kconrad.math.uconn.edu/blurbs/gradnumthy/mahlerexpansions.pdf (live academic copy; no dated historical snapshot claimed). The finite identity below is proved without needing an infinite Mahler convergence theorem. Stacks Project length additivity tag 00IV remains ordinary-module comparator. Historical baseline unchanged.

## 1. Reachability: finite gain budget and exact binary slack

Let T=sum_p d_p log p for large packet, d_p nearest ell^(-.04)/p in 1/n units. Rounding error fraction <=p ell^.04/(2n)=o(1) uniformly since log p<=ell^2.2 whereas log n dominates all fixed powers of ell. T >=(1-o(1))ell^(-.04) sum_p(log p)/p >=(1-o(1))ell^2.14. For ordinary/thin slots with s0 of positive finite standard part and L<=.54, the ratio nu/mu is bounded above and below by positive standard constants, since horizontal weight is 1/s. Thus o(mu T)/(nu T)=o(1).

Conditional budget lemma: take a standard finite number m of operations preserving/accounting for all registers, with gains g_i and total G=sum g_i<=C mu. If g_i>=-epsilon_i mu T, epsilon_i=o(1) each, then
    0 <= max(g_i,0)/(mu T) <= C/T + sum_{j!=i} epsilon_j,
so |g_i|=o(mu T) for each i. The one-sided total estimate is sufficient, but standard finiteness (or explicit summability) is material. Counterexample to unrestricted internal length: for integer T=N, one gain N and N other gains -1, total 0 and all negative gains have size 1=o(T), yet the positive gain has size T. The argument cannot telescope a merely pointwise little-o across such a list.

The manuscript's total upper bound needs actual (i) domination of each final copy by Y+b for bounded b, (ii) Theorem 4.16(1) at supplying width, giving deg(F)-deg(Y)<=mu H+b deg(slot), (iii) bounded normalized transport pole, and (iv) grading gain nonnegative. For (iii), if J is an integral graph identification inducing underlying isomorphism, its degree change on nested subbundles is nondecreasing provided induced quotient map is integral and degree is additive on intervals. If changes of scores lie between -b and b, layer-cake bounds the change of degree-gain under this identification by b times its full-object degree change; summing for both graph projections gives the source's 2b pole bound when each pole is bounded by the same number. These are conditional degree statements, not assumptions verified in the actual category here.

For a flag X and binary subobject Q, c>=0, the new cut at threshold s is
    C=X_s+(X_(s-c) meet Q).
Put U=X_s, V=X_(s-c) meet Q, so U meet V=X_s meet Q. Define slack S_s=deg(U+V)+deg(U meet V)-deg(U)-deg(V)>=0. Then
    deg(C)-deg(X_s)=deg(X_(s-c) meet Q)-deg(X_s meet Q)+S_s.
Integrating over the full score interval with endpoint collars gives gain c deg(Q)+integral S_s: the integral of the difference telescopes by shift, since below all scores the intersection is Q and above all scores zero. Thus the lower bound deg(Q)>=-o(mu T) and conditional gain upper bound o(mu T) imply integral S_s=o(mu T), for each fixed c. This directly supplies the nonnegative slack budget.

Assume legal reductions preserve order and scaled lengths of stable cuts. Let B_p=red(U)+red(V), C_p=red(C), D_p=red(X)_s+(red(X)_(s-c) meet red(Q)). B_p is contained in both C_p and D_p. With local scaling factor d_p log p, sum_p length(C_p/B_p) is bounded by S_s by supermodularity with rebate (join deficit equals meet excess by modularity and length formula). The flags C_p and D_p have equal trace: both raise it by c times length(red(Q)), since traces of sums in two-flag apartments add and reduced cuts preserve lengths. Hence their integrated gaps above B_p agree. Since length(C_p+D_p)-length(C_p meet D_p)<=length(C_p/B_p)+length(D_p/B_p), the integrated local d1 discrepancy is at most twice the integrated slack on summing p. After normalization and packet averaging, the factor is 2/(nu T) (times fixed copy count if applicable); thus the discrepancy tends to zero. This proves abstract conditional addition transfer; no appeal to equality of actual reduction and joins at each threshold. Similarly a projection grading has both integrated image deficit and intersection excess equal by rank-nullity, controlled by its separation rebate, provided the grading diagrams specialize and preserve lengths as stipulated. Shifts/direct sums transfer exactly under the same axioms. Reachable closure at fixed tolerance uses d1 contraction and only standard finite sequences, then lets tolerance tend to zero; not a uniform assertion for unbounded operation counts.

## 2. Graph test and pairing recovery

For a linear isomorphism T0, write G for its graph in V1+V2. Start with (X-c) direct sum Y and add c times its indicator; grade by the second projection. The extra part at s comes from pairs (x,T0 x) with x in X_s, T0 x in Y_(s-c). Hence second cut Y_s+(Y_(s-c) meet T0 X_s), agreeing in a common two-flag apartment with score max(y,min(y+c,x)), x the transported X score. Normalized trace increment is exactly E min(c,(x-y)_+). This does not assume the three flags on the full sum have a common apartment. A graph approximation Q with symmetric discrepancy b in units of one copy costs <=cb before projection, by the binary flag d1 formula and contraction (on two-copy normalization the factor 1/2 is canceled when returning to one copy). Local replacement likewise <=cb if reduction contracts symmetric discrepancy. Therefore mean transfer error at most 2cb+o(1), conditional on reachability/degree premises.

Shifting Y by fixed a gives capped hinge at offset a. Removing the cap has error <=E[(|D|-M)_+] for a suitable M=c-|a|>0, where D=x-y. For squared moment, untruncated hinge H_D(a)=E[(D-a)_+], integral from M to infinity equals (1/2)E[(D-M)_+^2] by layer-cake. Both orientations give the squared-tail control. At a fixed compact offset interval the hinges are 1-Lipschitz, so finite meshes (width delta) bound integration error by interval-length times delta. Under uniform integrability of D^2 and lens hinge contraction, cap removal and tail integration are valid in the order: fixed mesh and cap, limit in scale, cap and tail to infinity, mesh to zero. A mere bounded second moment is not sufficient (D_R=R with probability 1/R^2 and zero otherwise is a counterexample to uniform square integrability). This reconstructs the squared-distance recovery from graph tests only with actual uniform hypotheses.

For [34] binary pairing, if q=length(Q)/ambient and B=beta(Q,X)-beta(Q,Y), then d2(X+c1Q,Y)^2=c^2 q+2cB+e with 0<=e<=d2(X,Y)^2 (checked source lines 12065–12091). The upper bound is expansion in the X,Q apartment plus concavity of pairing with Y; lower via grading on Q and its quotient. The quadratic term cancels between horizontal and lens because q is preserved. Since both remainder terms lie in [0,d_h^2] by contraction, their absolute difference is <=d_h^2, giving the sharper bound
    E_p|B_h-B_p| <= E_p|d_h,new^2-d_p,new^2|/(2c)+d_h^2/(2c).
For fixed c the first term tends to zero if the graph/operation recovery applies to the augmented flags. Indeed their shift by c changes relative score tails by bounded amount under the stipulated metric inequalities, and specialized addition differs in d2^2 by <=c d1 since its cut lies between the same old flag and its c-shift. The new RMS distances are bounded for fixed c by triangle inequality. Then c->infinity with d_h^2 uniformly bounded gives (6.7). Do not exchange c->infinity with the fixed-c legal construction.

## 3. Probe mask graph inclusion and height scales

For two disjoint lists of length m=nR, monic polynomials of degree <m are already determined by their values on the first list; the binomial evaluation there is unit triangular (audit 176). Threshold h(j) is j-m+1 clipped to [0,nt] then rounded downward retaining nt. All first m positions j=0,...,m-1 unrestricted. Coefficients beyond them may have support only at fewer than nt positions; no rounding can create nonzero support where raw threshold is nt. Thus over an ordinary coefficient module, evaluation of the full mask contains the graph of E on the first m coefficients and has at most nt additional coefficient copies. Under manuscript equivariant length identities, normalized symmetric discrepancy from the graph is <=nt/m=t/R in one-copy units (allowing the source's conservative 2t/R). This is only a bound conditional on the actual probe realization; the proof of Theorem 3.38 and permitted U gauges is not redone.

Assuming (6.8), R~ell^.04 for medium, R fixed positive dyadic for short, log W=O(ell^2), t log(2/L)=O(1) (or infinitesimal for thin slots), s0 positive finite, the negative normalized degree is O(ell^2.04) for medium and O(ell^2) short, both o(T) because T>=const ell^2.14. Increasing width integrally must not raise the height. This verifies exponent arithmetic, not the graph/probe degree theorem.

## 4. Independent sharper periodic residue lemma

Let p prime and A:Z->Mat_d(R) an integral p-periodic table over any p-adic coefficient ring R (or R=Z/p^N); translation T1 acts on its argument and Delta=T1-I. Since T1^p=I, binomial expansion as operators gives
    Delta^p = -p sum_{k=1}^{p-1} (binom(p,k)/p) Delta^k = p Delta B(Delta)
for an integral polynomial B. Multiplying by powers and inducting (commutativity of polynomials in Delta),
    Delta^((p-1)N+1) = p^N Delta B(Delta)^N
on periodic tables, for N>=1. All higher differences are divisible by p^N. This improves the manuscript's sufficient pN cutoff to b=(p-1)N+1 <=pN. For p=2 and table (0,1) the N-th difference at zero equals +/-2^(N-1), so the cutoff N+1 is sharp there. For constant table Delta=0, no loss. Newton inversion
    A(i0+j)=sum_{k=0}^j binom(j,k) Delta^k A(i0)  (j>=0)
follows directly from T1^j=(I+Delta)^j. Modulo p^N only degrees k<b remain; this is an integer-valued polynomial in j, not necessarily integral monomial coefficients and not a claim about arbitrary p^N-periodic tables. Matrix entries follow separately. No need to invoke an analytic limit.

Finite code lemma: let L coefficient positions, nested suffixes S_0 superset ... superset S_(L-1) of a fixed finite length coefficient module, preserved by each coefficient matrix from the periodic table. Let evaluation at L consecutive integer nodes use the binomial basis, hence invertible over Z/p^N. A basis column j times this residue polynomial has degree <=j+b-1. Products of binomial polynomials expand integrally in binomial basis by finite differences. For j+b-1<L no output coefficient i>j+b-1, and for the other j this constraint is automatic on the finite index range. In either case coefficient i lies in S_(max(0,i-b+1)). Thus the image under the residue operator lies in the enlarged mask. For nonconsecutive node lists use rational evaluation/inverse, subject to actual allowed denominator and suffix invariance conditions; ordinary finite Z/p^N does NOT automatically admit that inverse.

If suffix fractions are 1-h(j)/nt and h nondecreasing between 0,nt, the additional normalized length of that enlarged mask (ambient units) is
    [sum_{i=0}^{L-1} h(i)-h(max(0,i-b+1))]/(L nt) <= min(b-1,L)/L.
Telescoping leaves at most b-1 terminal terms after subtracting initial ones. If residue maps are units the original and moved masks have equal length. Their symmetric discrepancy is at most twice the added length, since both lie inside the enlargement. With L=2nR and N=nd, b-1=(p-1)nd, so in ambient units symmetric discrepancy <=(p-1)d/R. Here d~ell^(-.04)/p gives pd/R~ell^(-.04)/R, o(1) for medium and fixed positive short R. This is a sharper finite bound underlying p.384. For the graph mask of E, the codimension of intersection with its moved graph in one-copy units equals normalized rank of EA1-A2E; this follows by lifting the intersection to the kernel of the commutator along the first projection. It is <=(b-1)/(nR) in one-copy units under these length assumptions. Again actual suffix preservation, rational action through strictification, and specialization of probes are not consequences of finite algebra alone.

## 5. Exact controls (Python 3 stdlib)

832 periodic tables; 21,943 Newton evaluations; 71,767 scalar finite-code band columns (consecutive nodes); 3,024 graph-cut comparisons over F2^2. All passed; eight sharp p=2 cases checked separately. All arithmetic exact; no numeric rounding. These tests do not realize the actual generalized category.

```python
from itertools import product
from math import comb
def diffs(tab,q,L):
    out=[]; v=list(tab)
    for _ in range(L):
        out.append(v[0])
        v=[(v[(i+1)%len(v)]-v[i])%q for i in range(len(v))]
    return out
cases=checks=0
for p,e in product((2,3,5),(1,2,3)):
    q=p**e; b=(p-1)*e+1
    for tab in product(range(min(q,3)),repeat=p):
        v=diffs(tab,q,b+8)
        assert all(x==0 for x in v[b:])
        for j in range(3*b+1):
            assert sum(v[k]*comb(j,k) for k in range(min(j+1,b)))%q==tab[j%p]
            checks+=1
        cases+=1
print("periodic tables",cases,"Newton evaluations",checks)
for e in range(1,9):
    v=diffs((0,1),2**e,e+3)
    assert v[e]!=0 and v[e+1]==0
# finite scalar code conjugation: column j = Newton coefficients of A(i)*binom(i,j)
band=0
for p,e in product((2,3,5),(1,2,3)):
    q=p**e; b=(p-1)*e+1; L=2*b+5
    for tab in product(tuple(a for a in range(1,min(q,5)) if a%p),repeat=p):
        for j in range(L):
            vals=[(tab[i%p]*comb(i,j))%q for i in range(L)]
            v=[]
            while vals:
                v.append(vals[0]); vals=[(y-x)%q for x,y in zip(vals,vals[1:])]
            assert all(x==0 for x in v[j+b:])
            band+=1
print("code band columns",band)
# Graph tests, two dimensional F2, score pairs in 0..2
sub=[]
for mask in range(1,16,2):
    S=frozenset(i for i in range(4) if mask>>i&1)
    if all(a^b in S for a in S for b in S):sub.append(S)
V=frozenset(range(4)); Z=frozenset((0,))
d=lambda S:len(S).bit_length()-1
join=lambda S,T:frozenset(a^b for a in S for b in T)
flags=[(A,B) for A,B in product(sub,repeat=2) if B<=A]
def cut(F,s):return V if s<=0 else (F[s-1] if s<=2 else Z)
graph=0
for X,Y,c in product(flags,flags,(1,2,3)):
    # identity transport; projection of graph test cut at s
    for s in range(-1,6):
        W=join(cut(Y,s),cut(Y,s-c)&cut(X,s))
        inc=d(W)-d(cut(Y,s))
        exact=d(cut(Y,s-c)&cut(X,s))-d(cut(Y,s)&cut(X,s))
        assert inc==exact
        graph+=1
print("graph-cut comparisons",graph)
```

## 6. Status / next

Bounded advance through pp.379–384: conditional finite-operation gain and graph transfer, pairing recovery with explicit remainder, exact strengthened periodic cutoff and finite code containment. The degree premises, actual probe specialization for nonconsecutive Newton lists, rational spectator action and legal reachable realization remain open. Next: pp.384–387, polynomial CRT assembly and two-common-modulus reduction identities, checking finite-sum leakage versus unbounded block count and then full parallel long-to-medium alignment. Continue to §6.3.5 after that. No decisive global gap, no independent proof of actual all-dimensional modular seed, AR/AH/SA, ERH or BSD. No publication or Lean run.
