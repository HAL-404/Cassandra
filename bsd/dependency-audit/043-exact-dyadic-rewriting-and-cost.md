# 043 — Exact dyadic rewriting, per-vertex payment, and labelled-fibre counts

Date: 2026-12-22 (America/Chicago). Read the charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-22.md (8e48669e974a733d08e6b4a7c299f2738ace1b51), audit 042 (8d16170f35686d80e70db79beb65b0a0be61fca1) first. Uploaded rank-equality manuscript SHA-256 unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is a new conditional finite-algebra increment, not proof of BSD or kernel validation.

## Sources

Candidate revision lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16; links at pin, paths relative to src/New/Seed:
- [Uncrossing/PatchLemma.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/PatchLemma.lean), 9d36181f52121ea0fa8a613a853bb879f1481ff3, lines 35–46, 179–210, 244–293.
- [VertexReduction/PatchReplacement.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/PatchReplacement.lean), f04d998efc0171bd87bfc79406a6c75c6cd70f5f, lines 118–193, 220–318, 341–384, 455–519.
- [VertexReduction/Weight.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Weight.lean), e4cb8733c8bc72bbeb2161292597123db9e2fb42, lines 35–121, 140–181.
- [VertexModels/Labels.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Labels.lean), 7e310127b69e22b7af5f38edb084cce3c65f6120, lines 49–70.
- [VertexModels/Grouping.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Grouping.lean), 0b3cf1fc06d430d7c09f1f13debdcb003fe991c0, lines 35–60.
- [VertexReduction/Patches.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Patches.lean), 89f49b8a8469fdd779fb78d53e72adbe322fb798, lines 102–112, 165–188.

Pre-cutoff historical reference: Gilbert and Green, *Negative Based Number Systems*, Mathematics Magazine 52(4), September 1979, pp. 240ff., [author-hosted reprint](https://www.math.uwaterloo.ca/~wgilbert/Research/GilbertNegBases.pdf), p. 240 confirms the basic representation of integers using negative bases. It does NOT establish the candidate planar-count lifting. Historical baseline files unchanged.

## 1. Signed digits: exact lifting rather than congruence

For any integer a, division by 2 gives a=2q+d, d in {0,1}, q integer. Rewrite a=d+(-2)(-q). Repeating b times gives a sum of b binary digits modulo 2^b. It is unique in residues: equality modulo 2^b forces first digits equal by reduction modulo 2, division by -2 then invokes induction. For b=0 there is exactly one empty residue class. This independently proves PatchLemma:35–46, but does not bound planar counts for exact digits.

Let D denote a finite coordinate domain and f an integer-valued planar count with at most M vertices and l ports. Assume b>0 and, for every integer mu, table mu f admits the source congruence decomposition modulo 2^b with at most 2^N planar summands, each of main kind (<=l vertices and exponent e<b) or error kind (<=M vertices and 0<=e<=1). This is a conditional input from 041, not an independently established geometric theorem. Set y_0=f and y_b=0. For each 0<j<b, apply that hypothesis to -(-2)^(b-j) f; write its represented table as E_j. Pointwise divisibility by 2^b implies the existence of an integer table y_j such that

    E_j = (-2)^b y_j - (-2)^(b-j) f.

The same formula gives E_0=0, E_b=-f. The former is represented by an empty sum; the latter by f+(-2)f, both allowed error terms. Set z_j=y_j+2y_{j+1}. Then for 0<=j<b,

    (-2)^b z_j = E_j + 2 E_{j+1},
    sum_{j=0}^{b-1} (-2)^j z_j = y_0-(-2)^b y_b = f.

The first identity follows by cancellation of the two f coefficients, the second by telescoping. No size bound on y_j or z_j is required and they need not be ordinary binary digits. It is essential that y_b=0, and that the congruence holds for arbitrary signed multiples (not just multiplier 1). For example with b=1, f=3, a congruence representative 1 alone cannot replace f in the exact product even before further factors: 3/4 and 1/4 differ by 1/2, not an integer.

This proves the conditional mathematical content of PatchLemma:261–293, with a small *new improvement* to its term bound. For N>=1, each E_j has at most 2^N summands including endpoints (zero or two). Concatenating lists for E_j, E_{j+1}, E_{j+1} costs at most 3*2^N<=2^(N+2). For arbitrary N>=0, each E_j has at most 2^(N+1), and thus <=2^(N+3) per digit. The source's 2^(N+4) suffices without needing this improvement; this is only a bound on number of terms, not an efficient search or an approximation magnitude bound.

## 2. Exact Laurent-polynomial rewrite

Write a term with integer exponent vector tau as X^tau times (-2)^(-q), q=tau_0. Use absolute bound |tau_i|<=X (here X is a scalar bound, not a polynomial variable). Price h>=0, number of ports l, pi=h*l. For each exact summand (-2)^e g in (-2)^b z_j, add two new counters

    Q=q-j+b-e, Chi=pi-q+j.

Then Q+Chi=pi+b-e. For a main summand e<b, its vertices are paid by pi=h*l. For an error summand e<=1 and h*M<b with integer b, b-e>=b-1>=h*M, so that summand's vertices are paid. Because 0<=j<b and 0<=e<=b, the combination b-j-e lies in [-b,b]; hence |Q|<=X+b and |Chi|<=X+b+pi. The latter also bounds pi and all old counters. There are b digit groups and the old source bound per group is 2^(N+4). The allowed graph has <=max(M,l)<=M+l vertices. This proves all numeric bounds in PatchReplacement:341–377.

In the group indexed j, drop the Q variable while preserving coefficients. Its new common exponent vector is (Chi,pi,tau). Sum of coefficients is exactly
    (-2)^(-q+j-b) sum_e (-2)^e g = z_j (-2)^(j-q).
This uses the exact integer digit equality, not merely a congruence. Since Chi-pi=j-q, the resulting coefficient is an integer multiple of the generator coefficient at (Chi,pi,tau). Dropping Chi subsequently and summing over j gives f*(-2)^(-q) times the monomial with counters (pi,tau). This verifies both forget identities at 378–384.

More generally the source subring twoAdic in Weight:156 is precisely the finite Laurent polynomials for which the coefficient at exponent (Chi,pi,tau) lies in (-2)^(Chi-pi) Z. Indeed the corresponding monomials are all its generators; a product is again a generator with summed exponents, and finite integer sums remain coefficientwise integer multiples. Conversely a finite polynomial satisfying the coefficient condition is such an integer sum. This directly proves closure under patch products and sums. It also proves Weight:163–181: on dropping Chi's cap equal to the cap of pi, the only newly admitted monomials have Chi>cap(pi)>=pi, hence integer coefficients. Each is zero in R/Z; additivity yields equality. If caps differ, the assertion need not hold: Chi=0, pi=1 and cap(Chi) smaller than 0 is outside the source's natural caps, so instead take Chi=1, pi=2, cap(Chi)=0 and cap(pi)=2. The allowed coefficient is -1/2, which is nonintegral and was dropped; unequal caps therefore fail. This argument fully accounts for signs and negative exponents. It discharges the weight-reading identity in 042 subject to the exact finite-polynomial model.

## 3. Per-vertex credit and size budgets

For m>=1 vertices and |tau_i|<=Y, tau_0+tau_1>=hm, choose one vertex as anchor. Give other vertices exponent (0,h,0,...,0), anchor exponent (tau_0,tau_1-(m-1)h,tau_2,...). The vector sum is tau, every first-two sum is at least h. Since h<=tau_0+tau_1<=2Y, other vertices satisfy the bound. Also h-tau_0<=tau_1-(m-1)h<=tau_1, so the anchor second exponent has absolute value <=Y. Thus all entries <=2Y as in PatchReplacement:220–230; nonemptiness m>=1 essential (otherwise nonzero tau cannot sum over no vertices). For Y=2^(15t), 2Y<=2^(16t) for t>=1. This proves the numerical payment needed for the sharpened truncation estimate in 042 after drawing. It does not prove that the resulting drawing is a disc.

Check the explicit size inequalities at PatchReplacement:275–310 and 469–519. Let t>=32, n=t^4, B+1<=t/32, M=(2(B+B^2)+1)^2, price h=2^17 n and b=h(M+1). Since M<=4(B+1)^4<=n/2^18 and n>=32^4, M+1<=n, b<=2^17 n^2. By induction for t>=32, 2t^4<=2^t (base 32, ratio ((t+1)/t)^4<2). Thus M+B<=n+t<=2n<=2^t. Also b*2^(100n+4)<=2^(100n+21+2t)<=2^(120n); B*2^t+b+h*l<=2^(2t+19)<=2^(15t) for l<=B. The source hypothesis b>hM is automatic as h>0. The initial large-t constraint in the source implies B+1<=t/32.

For the drawing, assume the stated structural bounds: number of shape terms <=2^(121n), each term has <=2^t vertices, <=2^(t+1) internal edges, and each vertex has <=4 letters. Let certificate name count N_c^4=2^(8t+28) with N_c=2^(2t+7). Then e+1+N_c^4<=2^(8t+29)<=2^(16t) for t>=8. Total new internal-edge alphabet plus old names plus one <=2^(121n+t+3). Data alphabet cardinality <=2^(3n); after adjoining old name and certificate the count is <=2^(124n+9t+31)<=2^((16t)^4+1). Before certificates, at most 2^(121n+t+12n) sites (choose term, vertex, <=4 data). Multiplying by (N_c^4+1)^4<=2^(32t+116) gives <=2^(133n+33t+116)<=2^((16t)^4/4). These numerical bounds thus suffice for the DiscModel size and per-site cost/cardinality conditions from 042, conditional on planarity certificate/substitution/partition-function correspondence and actual graph realization. The proof does not imply an effective onset for the separate eventually-thin hypothesis.

## 4. Two finite labelled-fibre obligations from 042

For a labelled site, its underlying ordered letter list supplies the dart and datum at each position. Its ordered edge-label list supplies the third component at each position. Equal underlying site, equal site-label, equal ordered edge-label list therefore imply equal labelled site, including proof fields (proof irrelevance in the formal model). Patches:171–172 defines its labelled vertex as the vector with underlying name prepended to its site label together with the ordered list of darts and edge labels, ignoring data. Thus if two labelled sites above a fixed labelled vertex have the same original site, taking the tail of the label vector and projecting edge labels from the ordered list yields the same remaining labels. The previous injection proves they are equal. This establishes the injection behind PatchNetwork:157–163 without requiring the name map itself to be injective globally. Also with trivial site-label and at most four edge labels, the number of labelled sites above a given original site is <=(L+1)^4 where L is the label alphabet size: choose ordered labels and pad to length four with a distinguished extra symbol; padding is injective. This is the precise bound used in 3.

For Grouping:35–60, let pi:S→T on finite sets and K a subset of T. Choices of one s_r∈pi^(-1)(r) for each r∈K correspond bijectively to subsets L⊆S whose image *multiset* under pi equals K's multiplicity-one multiset: different r give different s_r, each L has exactly one preimage element per r, and the inverses are immediate. Summing arbitrary commutative-monoid weights of L over this bijection proves sum_sections. For empty K, exactly one empty section and empty L; if a required fibre is empty both indexing sets are empty. Set-image equality alone would not suffice: if two distinct elements map to the same single point then the two-element L has the correct set image but is not the image of one section. Therefore PatchNetwork:178–184's multiplicity-sensitive section sum is justified, together with 042's existence criterion for common edge data. The patch-owner and mass hypotheses and global grouping of planar configurations must still be checked. This is not an assertion of the full partition-function substitution theorem.

## 5. Bounded reproducible tests

Executed exact integer/rational checks on enumerated small synthetic tables and price parameters; no external dependencies, no cryptographic targets. The first program uses arbitrary integer intermediate y_j, not a planar solver; it tests algebra independent of the unknown congruence premise.

```python
from fractions import Fraction
from itertools import product
res=0
for b in range(9):
    seen=set()
    for digits in product((0,1),repeat=b):
        v=sum((-2)**j*d for j,d in enumerate(digits))%(2**b)
        assert v not in seen
        seen.add(v); res+=1
    assert len(seen)==2**b
p=lambda q: Fraction(-2)**q
telescope=weights=0
for b in range(1,9):
    for f in range(-9,10):
        for offset in (-3,0,2):
            y=[f]+[offset+(-1)**j*(f+j) for j in range(1,b)]+[0]
            z=[y[j]+2*y[j+1] for j in range(b)]
            E=[(-2)**b*y[j]-(-2)**(b-j)*f for j in range(b+1)]
            assert sum((-2)**j*z[j] for j in range(b))==f
            for j in range(b):
                assert E[j]+2*E[j+1]==(-2)**b*z[j]
            telescope+=1
            for q in range(-5,6):
                for pi in (0,3,10):
                    C=0
                    for j in range(b):
                        chi=pi-q+j
                        coeff=z[j]*p(j-q)
                        assert coeff/p(chi-pi)==z[j]
                        C+=coeff
                    assert C==f*p(-q)
                    weights+=1
sharing=0
for h,m,Y in product(range(7),range(1,6),range(7)):
    for a,c in product(range(-Y,Y+1),repeat=2):
        if h*m>a+c: continue
        shares=[(a,c-(m-1)*h)]+[(0,h)]*(m-1)
        assert sum(x for x,y in shares)==a and sum(y for x,y in shares)==c
        assert all(x+y>=h and max(abs(x),abs(y))<=2*Y for x,y in shares)
        sharing+=1
print(res,telescope,weights,sharing)
```

Output: 511 456 15048 2684 (distinct residue representations including empty; telescoping cases; rational weight identities; cost splits). All assertions passed.

```python
budgets=0
for t in (32,33,48,64,96,128,256,1024):
    n=t**4
    for B in range(t//32):
        M=(2*(B+B*B)+1)**2
        h=2**17*n
        b=h*(M+1)
        assert M+1<=n and b<=2**17*n*n
        assert b.bit_length()+4<=20*n
        assert M+B<=2**t
        assert B*2**t+b+h*B<=2**(15*t)
        assert 8*t+29<=16*t
        assert 124*n+9*t+31<=65536*n+1
        assert 133*n+33*t+116<=16384*n
        budgets+=1
print(budgets)
```

Output: 52 parameter cases, all assertions passed; note bit_length is a stronger sufficient inequality here, avoiding floating point. These examples are checks, not proof of the universal bounds.

## 6. Remaining obligations

New finite algebra and numeric budgets are proved within the explicit models, including a sharper conditional digit-count bound. Label fibre injection and section sum discharged independently, narrowing 042. Pending: structural realization and substitution, planarity certification and labelled grouping of full configurations, noncrossing tree construction, evaluator/squared-distance/polar convexity/spreading/rank and analytic bridge. Retain 041's geometric dependency unverified; all conditional claims remain conditional. Lean/lake absent; no independent kernel certification, ERH proof, seed existence or BSD rank equality established. No decisive global gap found. No historical baseline modification, other repository modification, public disclosure, paid service or spending change.
