# 031 — Pair-law rounding, grading and quotient error
Date: 2026-12-22 (America/Chicago). Continuation of 030. Pure mathematics.

## Source provenance and targeted obligation
Read RESEARCH_CHARTER.md, December 22 log and audit 030 (commit 88c63c503b405da9d613f36800afc111a50ae93e). Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Target: Assumption 4.98(2), p. 253, proof via Proposition 5.12 and §5.3.1–3, pp. 320–325. Definition 3.89 p. 117 defines the pair law from normalized intersection lengths. §4.9.2 p. 266 uses monotone rounding. §3.7.1 has the power gaps P << s << F << g.

Retrieved [34], *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, December 19 candidate, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Lines 3861–3913: valuation identity and joint law; 4186–4248: contraction of pair laws (squared W2); 11234–11266: legal scalar families and internal supremum proof of uniformity; 11651–11683: coarsening and warning about sum size; 12416–12449: bounded Lipschitz tests via grading and summation by parts; 37460 onward: local degree loss/rebate argument. These are candidate statements; the finite arguments below are independent. For established background verified [Stacks Project, Lemma 10.52.3, tag 00IV](https://stacks.math.columbia.edu/tag/00IV): length is additive for short exact sequences of modules. Historical baseline remains unchanged.

## 1. Finite length module grading and quotient defect (proved)
Let M be a finite-length module of positive length and A,B,K submodules. Write q:M→M/K and ell for composition length. All calculations also hold in an abelian category with finite nonnegative additive length. Define D(A,B)=ell(A+B)-ell(A intersect B). Additivity gives D=ell A+ell B-2ell(A intersect B).

The error from intersecting after a quotient rather than before is exactly
    E=ell((qA intersect qB)/q(A intersect B))
     =ell((A+B) intersect K)-ell((A intersect K)+(B intersect K)).
Indeed q(A+B)=qA+qB and ell(qC)=ell C-ell(C intersect K). Expanding all terms by the valuation identity gives the displayed equality, hence 0<=E<=ell K. This is the missing elementary bound in §5.3.2 p. 323, item (3), when coordinate deletion is quotient by the kernel K in a single finite module. It is sharp: in a two-dimensional vector space take A=span(e1), B=span(e2), K=span(e1+e2). The images coincide, the original intersection is zero, and E=ell K=1. Thus one cannot substitute exact preservation of intersections for the bound.

For a quotient map, D(qA,qB)<=D(A,B): use q(A intersect B) subset qA intersect qB; the map (A+B)/(A intersect B) onto (qA+qB)/(qA intersect qB) is surjective. More strongly, grading into the kernel and quotient is nonexpanding in summed discrepancy:
    D(A intersect K,B intersect K)+D(qA,qB)<=D(A,B).
In fact the difference between the right and left sides equals 2E: expand the symmetric expression for D, using the short exact sequences for A, B and A intersect B. For a chain of nonduplicating grading and isometric tuple gates, telescoping therefore does not amplify the sum of input discrepancies; each additive gate-error bound contributes once to a running ledger. For arbitrary gates still require their separate nonexpansion or explicit error constants. Normalizing by a fixed positive length commutes with these inequalities; normalizing each component by a different length requires consistent weights.

This proves the algebraic part of the quotient/grade estimate; it does NOT bound the normalized kernel sizes in the actual BSD crossings, which depend on Lemma 5.3 and (L), nor the degree gains/separation rebate.

## 2. Finite pair-law and continuity under rounding (proved)
Let X_1=M >= ... >= X_(m+1)=0 and Y_1=M >= ... >= Y_(n+1)=0 with distinct increasing scores x_i,y_j (merge ties before evaluating). Put T_ij=ell(X_i intersect Y_j)/ell M with last row/column zero. Then p_ij=T_ij-T_(i+1,j)-T_(i,j+1)+T_(i+1,j+1). It is nonnegative because the intersection of X_(i+1) intersect Y_j and X_i intersect Y_(j+1) is X_(i+1) intersect Y_(j+1), and their sum lies in X_i intersect Y_j. The mass telescopes to T_11=1. This derives Definition 3.89 without assuming a joint basis for three or more flags.

If two spaces have the same score grid and all normalized upper-tail entries differ by at most epsilon, each cell differs by <=4epsilon. For any test f of absolute bound B_f the error in its expectation is <=4mn B_f epsilon (also <=2B_f by total mass). Total variation is <=min(1,2mn epsilon). This accounts for the number of thresholds rather than assuming that each negligible error can be summed over an unbounded family.

Let r_x,r_y be monotone roundings on these score lists with displacement <=h_x,h_y. The rounded upper-tail cut at a new threshold is the original cut at the first old score mapping above that threshold, or zero. Hence the rounded law is exactly the pushforward of p; rebinning is valid even for noncommuting flags. For coordinatewise Lipschitz constants L_x,L_y on a box containing old and new scores, the test changes by at most L_x h_x+L_y h_y. In particular for scores bounded by B (including rounded scores), the test (x-y)^2 has coordinate Lipschitz constants 4B, xy has constants B, and |x-y| has constants 1. If squared distances differ by <=delta, their nonnegative square roots differ by <=sqrt(delta). For two different roundings of the SAME flag, the upper-cut ordering gives a pair law supported on pairs of scores obtained by applying both maps to the original one-coordinate score law; distance <=h+h'. Equivalently one may use a common refinement and the triangle inequality from each rounding to the original flag. This avoids postulating a four-flag joint law.

An explicit quantitative transfer criterion: for common rounded lists of sizes m,n and uniform normalized tail error epsilon, comparing old and new tests incurs at most 4mn B_f epsilon plus the rounding errors on each side. Assume P << s as in the candidate, with bounds B, B_f and coordinate Lipschitz constants P-moderate (on enlarged representative boxes); choose h=1/s. A bounded common grid requires at most ceil(2Bs)+3 scores, s-moderate, and h is P-negligible. If the underlying normalized intersection errors are uniformly s-negligible, mn B_f is s-moderate, so the expectation errors are s-negligible, hence P-negligible. The metric error remains negligible after square root. Applying this to both choices of rounded Low representatives using joint legal presentations gives rounding independence at P. The lemma is conditional on availability of those Low presentations and the uniform intersection comparisons for all pairs, including cross pairs. It does not establish legality by itself. A tiny numerator error before dividing by a nonmoderate reciprocal need not give a tiny normalized tail error: if numerator and denominator both equal e→0 the ratio is one. Likewise 1/N repeated N times gives one. Therefore normalization and uniform sum bounds must be verified upstream, as emphasized in [34] 11651–11683.

## 3. Exact finite check
Executed Python 3 standard library, exact dimension counts and Fraction probabilities, no tolerance. All 4,096 triples of subspaces of F_2^3 verified quotient excess, quotient contraction and grading contraction; all 441 ordered pairs of full flags verified pair mass, marginals and rounding pushforward. F_2 is only a toy module, not a model of the manuscript's odd-prime arithmetic pool. No computational cryptography.

```python
from itertools import product
from fractions import Fraction as Q
V=frozenset(range(8))
Z=frozenset([0])
def join(A,B): return frozenset(a^b for a in A for b in B)
S=[frozenset(i for i in V if mask>>i&1) for mask in range(256) if mask&1]
S=[A for A in S if join(A,A)==A]
def d(A): return len(A).bit_length()-1
def dis(A,B): return d(join(A,B))-d(A&B)
n=0
for A,B,K in product(S,repeat=3):
    A1,B1=join(A,K),join(B,K)
    excess=d(A1&B1)-d(join(A&B,K))
    assert excess==d(join(A,B)&K)-d(join(A&K,B&K))
    assert 0<=excess<=d(K)
    assert dis(A1,B1)<=dis(A,B)
    assert dis(A&K,B&K)+dis(A1,B1)<=dis(A,B)
    n+=1
flags=[(V,P,L,Z) for P,L in product(S,repeat=2) if d(P)==2 and d(L)==1 and L<=P]
def law(X,Y):
    return [[Q(d(X[i]&Y[j])-d(X[i+1]&Y[j])-d(X[i]&Y[j+1])+d(X[i+1]&Y[j+1]),3) for j in range(len(Y)-1)] for i in range(len(X)-1)]
for X,Y in product(flags,repeat=2):
    p=law(X,Y)
    assert all(v>=0 for row in p for v in row)
    assert all(sum(row)==Q(1,3) for row in p)
    assert all(sum(p[i][j] for i in range(3))==Q(1,3) for j in range(3))
    r=law((X[0],X[2],Z),(Y[0],Y[2],Z))
    push=[[sum(p[i][j] for i in I for j in J) for J in ((0,1),(2,))] for I in ((0,1),(2,))]
    assert r==push
print(len(S),n,len(flags),len(flags)**2)
```
Output: 16 4096 21 441 (number of subspaces, triples, full flags, flag pairs).

## 4. Dependency and remaining obligation
The cited BSD §5.3.3 pp. 324–325 explicitly obtains pair laws by comparing normalized intersections in projected systems, then sums over s-moderate score lists; the estimate in §5.3.2 p. 323 is O(S)[epsilon_cross + (w log(2/r)+c)/mu' + (t log(2/r')+c)/(N mu)], where epsilon_cross=r/r'+w/t+t/(Nw)+N^(-.4)/r. Section 5.3.3 gives sample parameter scaling w~lambda^2, mu~lambda^2.1, mu' bounded below on the order of lambda^1.02, N>=lambda^(-8), c=O(lambda^1.4), r/r'~lambda^.06. Some error terms then vanish by power gaps (e.g. c/mu'=O(lambda^.38)), but the full uniform bridge and degree-gain construction is not yet independently derived. The separation rebate is a genuine additional global degree bound, not a consequence of finite length algebra.

Proved the finite quotient/grade and pair-law rounding/error implications. This narrows Assumption 4.98(2) to the remaining jointly legal normalized intersection comparisons and size/weight estimates, plus compatibility of the nonmetric operations. Next: reconstruct the crossing error bound in §5.3.2 and Lemma 5.3, checking all denominators and the [34] separation-rebate proof/size hypotheses. The overall pool transfer, [36] higher-dimensional functionals and BSD remain open. No decisive global gap or professor decision required.
