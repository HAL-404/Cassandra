# 045 — Global certificate soundness and uniqueness (2026-12-22)

Continuation of 044, not a restart. Candidate-specific material remains separately dated from the pre-2026-12-19 historical baseline. Manuscript identity rechecked: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No Lean or lake executable available.

## Sources and exact scope

Pinned public candidate source: [lsernau/abc-lean, 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16). Paths relative to src; blob hashes:
- Lib/Combinatorics/SurfaceMap/Tour.lean 3064722390501624ec6d4a6d13fc6dc7d1aef322, lines 83–207 (bounds and base), 212–266 (three reductions), 272–318 (soundness), 324–474 (unique certificates).
- Lib/Combinatorics/SurfaceMap/Contraction.lean f9cdd97147c38dc8ace84b5f9634dcb4dcc3ca38, lines 54–123 (loop, contraction, reduced single vertex), 138–141 (rotation).
- Lib/Combinatorics/SurfaceMap/Basic.lean 0d8831bf9e0331824519f2613ef6912c68e57d9d (normal subsets, excess and boundary).
- Lib/Combinatorics/SurfaceMap/Run.lean 8022c07c96f615acae6e12629dba95ff3cd143b1, lines 46–75, 121–151, 156–180.
- Lib/Combinatorics/SurfaceMap/Defs.lean cd76afbb819802ef705cab39a37308a538964e00 (algebraic genus and disc).
- New/Seed/PlaneGraphs/PlanarityCertificate.lean 945143de8dab22efdf7218fa7fc73631979e35b8, lines 90–165 (family interface).

Historical dependency checked separately: O. Bumagin, *Group Theory*, MATH 4106/5106, Winter 2007, p. 4, Proposition 1.3 and Theorem 1.4, [notes](https://www.math.unl.edu/~mbrittenham2/classwk/990s08/public/bumagin.-.free.groups.notes.pdf#page=4): uniqueness of reduced word normal form in a free group. Used below only for equality of two reduced words representing the same group element. No assumptions of commutativity, number theory or topological classification needed.

The results here concern the source's **algebraic** disc: a finite multiset of cyclic vertex words, no repeated dart, exact specified ordered boundary of inner ends of legs, and GenusLE with genus bound zero (for every group and inverse-compatible assignment, the conjugacy class of boundary product is contained in the product of vertex-product conjugacy classes). Not a theorem that all arbitrary planar embedding algorithms have unique labels.

## 1. Elementary group-word reversibility

Write bar(d) for the unique partner of dart d. Consecutive d bar(d) can be removed from a vertex word without changing any group product, since every assignment is inverse-compatible. Both darts are removed from counts, with boundary unaffected; reinsertion is valid exactly if the edge name is absent elsewhere. Similarly two different words L d Z and X bar(d) Y contract to L Y X Z. Forward: given arbitrary evaluation of the contracted graph, assign d the value YX and its partner its inverse. Then the second word evaluates to 1 and the first evaluates to the contracted word. The edge is not a boundary leg (both darts occur), and all other evaluations unchanged. Reverse: for arbitrary evaluation of the uncontracted graph, L Y X Z = L d (bar(d) Y X) Z, and the inserted factor is a cyclic rotation of X bar(d) Y, hence conjugate to that word. For group elements A,B,C, ABC=(AC)(C^{-1}BC), so the conjugacy class of ABC lies in the product of the classes of AC and B (products of normal subsets commute). This gives the required class inclusion; no duplicates or boundary changes on reinsertion iff the removed edge is absent elsewhere. Rotation preserves the conjugacy class and counts. These prove the genus-zero specializations in Contraction.

Single-vertex base: root word r l, rim r x, where r is the root leg and l reduced. In the free group on edge names, assign r the inverse of the group word l and retain the standard signed generators for all other edges. Neither orientation of r occurs in l or x by no repetition and the exact boundary. Then the vertex evaluates to 1 and GenusLE forces the rim also to evaluate to 1. Thus l=x in the free group; x is reduced since boundary contains no partners. Unique reduced-word normal form gives literal list equality, not just equality of counts.

## 2. Global time and freshness lemma

For a state (f,a), time T=f+a. Closing dart d has state (T(bar(d))+1,0). A jump reads at state nu(d) and lands at nu(bar(d)), strictly later; a close at the right face advances time by one (044). Each stack top is closing in its current face, the remaining stack is in its partner's face. This descends strictly and terminates in face zero. Thus each stack dart and its partner have times at most the final face, hence at most final time. Each run's read darts and their partners are bounded by run end time.

A nonroot valid list has a unique entry occurrence with positive age, and its time is greater than the time of every other occurrence as well as every partner time in that list (044). For a certified partial run along w ending at r with stack t and nonroot multiset k, suppose k nonempty. Choose an entry d maximizing entry time over all lists of k. All a in k satisfy T(a)<=T(d) and T(bar(a))<T(d). In particular bar(d) cannot occur in k, because its partner d would violate the strict bound. Entry d has positive age and is not a leg, since fixed leg states have age zero. Its partner is nonclosing (earlier than d); balance supplies an occurrence, and the stack consists only of closing darts. Therefore bar(d) occurs in w, so the latest entry time T(d)<=T(r). Consequence: every occurring edge has both component sums <=T(r). If the partner state of any given dart exceeds T(r), that edge is absent from the whole certified family. No analytic error term: exact natural-number inequalities.

If w is empty, the preceding argument forces k empty and r=(e+1,0). Stack contains no inner edge (its nonclosing partner would have no occurrence); it contains only inner leg darts because outer leg darts are nonclosing. Fixed leg states (e-i+1,0) for inner, (e-i,0) for outer, give exactly the ordered leg stack. This also rules out any nonempty rootless, inner-balanced family of passing nonroot lists by adjoining an empty run with the fixed leg stack.

Auxiliary fact: if a certified w x ends in a face later than the end time of prefix w, the stack top exists and its partner is in x or k: top's time equals current face, too late for any leg or dart/partner of prefix w. Its nonclosing partner must exist by inner balance and cannot lie on the stack.

## 3. Soundness by lexicographic induction

Induct on (number of remaining vertex words in k, length of w), allowing inner induction to reset on contraction. Claim: root word w t and family k form an algebraic disc, and for each stack dart its partner does not occur in k. Base w empty follows above.

For w=u d let last dart d close, open, or enter:
1. If d closes, reverse the last closing step by putting d on top of stack: prefix is certified by the closing rule and the lists do not change. Induction gives both conclusions.
2. If bar(d) closes, d jumps into new face T(d)+1. By the auxiliary fact the new top's partner occurs in {d} or k. It cannot be in k by the strict partner-time bound of section 2 (top has time equal to current end time). Thus top is bar(d). Remove adjacent pair from u d bar(d) s: prefix u is certified with stack s; the new face is later than prefix end, so freshness excludes both darts from smaller family. By induction and the loop lemma, reinsert them; their absence elsewhere also proves the required exclusion from k for the new top.
3. Otherwise neither dart closes. d jumps forward; its nonclosing partner occurs neither on stack nor earlier in w (would jump backwards, as T(d)<T(bar(d))), and cannot be a leg (one leg orientation closes). It belongs to a vertex X bar(d) Y. This partner is its unique entry, since every non-entry occurrence is read in a run and either closes or jumps forwards. Hence replace last d by YX and remove vertex from k: prefix run reads u YX, ends at p with bar(d)'s state p+(0,2), and p.face<=T(d) by entry condition. Stack unchanged. Both certified descriptions have the same balance. The exit time of bar(d) is two later than T(p), hence the edge is absent in smaller family. Induction and contraction give disc. For any stack dart b, T(bar(b))<p.face or <=p.face-1, and p.face<=T(d), so its partner could not be read in YX (nonclosing read must start at time >=T(d)). Nor is it the deleted entry (freshness and no repetition). Induction excludes it from remaining k.

Thus global no-repetition and exact algebraic-disc property follow without assuming them in the local tests.

## 4. Existence, uniqueness, and exact certificate-size count

Assume an algebraic disc with root starting in leg r0: root r0 w t; tail t freely reduced, no partner of t in k, and no nonempty submultiset of k with inner edges paired. Claim: unique certificate on *occurring edges* for run r0 w, stack t; final time = |r0 w| + sum of nonroot word lengths + e+1. Proof by same lexicographic induction, now on disc rather than a supplied certificate. The root leg stays fixed, so the recursion on w ends before removing it.

Base w empty: k is inner-balanced itself since total inner balance and no partner of t in k, and root leg is not inner. Therefore k empty. Section 1 forces r0 t to equal leg list. Initial stack and end time unique; close r0 by its known fixed state, advancing one unit.

For last dart d:
1. If bar(d) in k, contract as section 1 and recurse, preserving reduced stack, partner exclusion and no balanced submultiset of remaining k. Contracted run unique; write o for its state after prefix r0 u and p for final state after YX. Need p.face<=T(o). Otherwise auxiliary fact forces a stack partner in YX or remaining k, contradicting original stack exclusion. Set nu(d)=o, nu(bar(d))=p+(0,2). The jump increases time by >=2, neither dart closes, and all entry and stack tests hold (same face, balance retained). These labels are forced: any certificate of original cannot close d since reverse close would place d on the stack, contrary to soundness partner exclusion; it cannot open a chord since bar(d) would occur twice (on stack and in k), contrary to soundness no repetition. Therefore entry equivalence forces same contracted certificate and same two new states.
2. Else if t starts with bar(d), remove pair and recurse (reduced stack tail; no overlap or balanced subfamily introduced). Unique prefix end o forces nu(d)=o and nu(bar(d))=(T(o)+1,0). Reversing the loop rule proves existence and uniqueness: top is closing, so d must jump to it. Removed edge fresh by original no-repeat.
3. Else move d onto stack. Stack stays freely reduced since its first remaining dart is not bar(d), and partner exclusion persists because bar(d) not in k. Induction gives unique prefix certificate. Its top d is closing; restore d to run by the determined closing step. Any alternative certificate must close d, since opening would require top bar(d) and entering would require bar(d) in k, both impossible.

Restoration adds exactly one unit to end time in cases 2 and 3, exactly two in case 1 relative to contracted end; the quantity |run word|+sum(nonroot lengths) changes by exactly those amounts. This proves the time formula. Section 2 bounds both components of every used state by the count; unused inner labels can be assigned (0,0). Uniqueness is only modulo unused edges, not a literally unique total assignment on an arbitrary ambient edge type.

## 5. Family interface

For source ClosesInside, nonempty family is inner-balanced and root-leg excess <=1. The local test forbids outer root-leg dart. If no root leg occurs, all lists have entries, impossible by section 2. Thus root leg occurs precisely once; rotate its list to start at that leg, run ends at face zero and empty stack. The other lists pass exactly the entry condition. Section 3 implies FormsDiscs even for closed multiset families, not just sets. Conversely a closed family in FormsDiscs is a disc; no nonempty inner-balanced subfamily of remaining nonroot vertices can exist: it would be rootless, hence satisfy ClosesInside but lack required root leg in its disc. Here submultisets of vertex words lift to submultisets of original site occurrences. Section 4 then gives unique used-edge states; full run ends face zero by empty-stack test. This supplies the mathematical interface used in 044: for a strict label-range bound N exceeding count, each inner edge has at most N^4 possible state tuples but exactly one compatible used assignment in each closed family. No multiplicity factor in the weighted sum.

## 6. Executed small exact test (independent Python)

Finite enumeration of local tests, one inner-edge name only. Search range derived from the source time bound (not proof of bound); cases as stated in code. No cryptographic targets or large computations.

```python
from itertools import product
# One inner-edge name a, external legs L0 and L1; Boolean orientation 0/1.
def flip(d): return (d[0],1-d[1])
def tm(s): return sum(s)
def isclose(nu,d):
    return nu[d]==(tm(nu[flip(d)])+1,0)
def step(nu,s,d):
    a,b=nu[d],nu[flip(d)]
    if s==a and tm(a)<tm(b): return b
    if isclose(nu,d) and s[0]==a[0]:
        return (b[0],b[1]+s[1]+2)
    return None
def run(nu,s,word):
    for d in word:
        s=step(nu,s,d)
        if s is None:return None
    return s
def valid(nu,e,L):
    root=('L0',0)
    if flip(root) in L:return False
    if root in L:
        i=L.index(root)
        r=run(nu,(e+1,0),L[i:]+L[:i])
        return r is not None and r[0]==0
    for i,d in enumerate(L):
        p=run(nu,nu[flip(d)],L[i+1:]+L[:i])
        if p is not None and nu[d]==(p[0],p[1]+2) and p[0]<=tm(nu[flip(d)]):
            return True
    return False
def certs(e,lists,has_a):
    # Bounded by the source time inequality, not a proof of that inequality.
    bound=sum(map(len,lists))+e+1
    S=[(i,j) for i in range(bound+1) for j in range(bound+1-i)]
    leg={(f'L{i}',b):(e-i+1-b,0) for i in range(e+1) for b in (0,1)}
    total=good=0
    for A in product(S,repeat=2 if has_a else 0):
        nu=dict(leg)
        if has_a: nu.update({('a',0):A[0],('a',1):A[1]})
        total+=1
        if all(valid(nu,e,L) for L in lists):good+=1
    return total,good
l0=('L0',0);l1=('L1',0);a=('a',0);A=flip(a)
cases=[(0,[[l0]],False,1),
       (0,[[l0,a,A]],True,1),
       (0,[[l0,a],[A]],True,1),
       (0,[[a],[A]],True,0),
       (0,[[l0,a,A,a,A]],True,0),
       (1,[[l0,l1]],False,1),
       (1,[[l0,a,l1,A]],True,0),
       (1,[[l0,a],[A,l1]],True,1)]
count=0
for e,lists,has_a,want in cases:
    n,got=certs(e,lists,has_a)
    assert got==want,(e,lists,n,got,want)
    count+=n
    print(n,got)
print("total",count)
```

Output (candidate assignments, passing assignments):
```
1 1
225 1
225 1
100 0
784 0
1 1
784 0
784 1
total 2904
```

All eight assertions passed. Five positive cases (root alone, loop, tree, two legs, tree with second leg), three rejected cases (rootless, repeated loop, misplaced leg). Exact enumeration, no statistical extrapolation.

## 7. Status and next task

The source's mathematical certificate soundness, unique used-edge assignment and time bound have been reconstructed under its finite algebraic-disc, local run, stack and balance hypotheses. This is an independent written reconstruction of the relevant Tour/Contraction argument, not execution or kernel checking of candidate Lean declarations, not a proof of topological equivalence, nor a proof of seed existence, ERH, or BSD. Historical baseline unmodified. Next: audit noncrossing tree/evaluator constructors used by subsequent reduction, while retaining the pending geometric approximation/first-minima dependency in 041. No decisive global gap established.
