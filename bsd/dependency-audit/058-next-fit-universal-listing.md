# Audit 058 — unique next-fit listing and universal record evaluator
2026-12-23 | continuation of 057 | independent paper-level reconstruction, not kernel certification.

## Sources and scope

Candidate dependency repository lsernau/abc-lean at pinned commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [NextFit.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/NextFit.lean), blob 3415ed8b455c9612fcf358aafefe87a9b54cc6ee, lines 34–45, 48–65, 72–126, 130–147, 155–197.
- [Listing.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/Listing.lean), blob f93d2c59cf3dad94380dbfa78fbfd6588d1a07e9, lines 96–145, 154–191, 202–239, 248–295.
- [Evaluator.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/Evaluator.lean), blob 30dc51a1127744bebf6f13f71587cdf90e993bbd, lines 62–95, 100–119, 127–206, 211–234.
- PatchEvaluation.lean blob 0ab160d9e5e656763e34dc05776792649b262b93, lines 381–398: read, deferred pending full patch-evaluator interface.
- Historical baseline literature: D. S. Johnson, *Near-optimal bin packing algorithms*, MIT PhD thesis, Dept. of Mathematics, 1973, §1.2 cited by NextFit. MIT primary catalog https://dspace.mit.edu/entities/publication/b6bde6a7-fedf-4f2a-9184-24318ff54c85 (persistent handle https://hdl.handle.net/1721.1/57819) confirms author/title/year; section text not independently inspected. No reliance on external packing theorem: elementary proof below. Baseline remains unchanged.
- Uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf SHA256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This audit checks an intermediate candidate combinatorial dependency, not BSD.

## 1. Exact listing lemma

Let T be finite, r a strict partial order (irreflexive and transitive), w:T→N with w≤a, a≥1. A finite chain M of positive-weight sites has exactly one increasing enumeration: the restriction of r to M is a strict total order. Use capacity 2a and n blocks. The source block condition is: positive entries, strictly increasing, all precede the first later entry v if present, weight at most 2a, and weight plus w(v) strictly exceeds 2a. A cut uses the first entry of the concatenation of **all** later blocks. Each accepted block is necessarily the maximal fitting prefix of its remaining list, by positivity: a shorter prefix could fit its next item, a longer one would exceed capacity. Consequently the concatenated list is increasing (transitivity across block boundaries), has no repeats, and the cut is unique at fixed n, including trailing empty blocks. The greedy cut always exists into some finite number of nonempty blocks since w≤a≤2a; each nonfinal block has weight ≥a+1. If W≤na, more than n nonempty blocks is impossible. Pad trailing empties to n. The empty chain has the all-empty cut, including n=0. For a=0 only the empty chain is eligible.

Neighbour test equivalence: on a genuine cut, an empty block cannot precede a later nonempty block since its mass is 0 and every later entry weighs ≤2a. Conversely adjacent tests exclude any empty block followed immediately by a nonempty one; hence empties form a suffix and the first element of the next block is exactly the first later entry, if any. Compare the last block with no successor, not a cyclic wrap. Thus the local test and global cut condition are identical on bounded weights. No total-weight assumption is needed for this equivalence.

For any additive commutative monoid A and multiset function f:T-multisets→A, assume f(M)=0 for positive chains with W>na. The map from cuts to their underlying chain is injective by uniqueness above and surjective on every chain for which f≠0 by the mass bound. Zero terms can be discarded on either side; hence sums agree exactly. This is the source sum_isCut with no division, probability, or numerical error. It is NOT asserting all cuts have W≤na: e.g. n=1,a=2 and two weight-2 sites give one valid block, W=4>2. Support restriction, not an extra cut filter, handles these terms.

### Sharper paper-level bound (new)

If n≥1 and a≥1, the exact uniform threshold guaranteeing at most n nonempty blocks is W≤n(a+1)+a−1. Proof: with at least n+1 blocks, each of the first n−1 has mass ≥a+1, and block n plus the first item of block n+1 has mass ≥2a+1. Thus W≥(n−1)(a+1)+2a+1=n(a+1)+a. Equality is attained by the ordered weights (a,1) repeated n times, then a: each pair fits, adding a further a fails; the final a occupies another block. This holds even for a=1. Thus the largest guaranteed W is exactly the displayed threshold. The source uses the weaker na; no source constants changed. Positive weight gives length≤2a. Zero-weight sites could violate that length conclusion and the configuration correspondence; they are explicitly excluded.

## 2. Listing and local pairing

For fixed data x, assume Imitates (Listing 110–113): configuration bijection with equal total exponent code, and cap-nonzero periodic configurations map to chains of mass≤2^k a. Define f on a multiset as the decoded total exponent if its letters pair to the boundary, else zero. The support condition for sum_isCut follows from surjectivity of the imitation and equality of codes. Transfer the finite weighted sum along the bijection, then via the exact cut lemma, proving Listing 122–145 under these assumptions. Do not read individual blocks modulo caps before summing their codes.

For full letters (dart including orientation AND datum), flip is a fixed-point-free involution. Pairing is excess equality, equivalently O+flip(B)=B+flip(O) as multisets for own O and boundary B. Sum these expressions across nodes; each side at a node has at most 2a+a=3a entries when its block fits. Sorted multisets are equal iff all corresponding positions match, including explicit blank padding (not an ordinary letter). Two tables cost 6a(1+letter-code-size) bits exactly in the stated coding scheme. This verifies the algebraic pairing reduction; the distributed-sort circuit and its 12k²+1 word locality bound from exists_isLocal_sum_eq are hypotheses here, not proved from this argument.

Given IsEasy and HasEvaluatorSizes, Listing 248–295 adds one transmitted local verdict and first site, then reads own/next word and returns conjunction plus block exponent. Word count 12k²+1+1+2+2k+1 includes exponent sharing (057). Assuming the circuit and scale rules yield the stated 1000 level, the all-node acceptance condition is exactly cut AND pairing, and the empty block has zero exponent. Applying 057's conditional shift construction gives ONE Φ fixed by I, caps and sizes, for all Q,x satisfying Imitates. Quantifier order important: Φ is not chosen separately for each Q or x. This paper-level logical composition is exact; circuit synthesis/locality and scale tactics have not been kernel-replayed.

## 3. Universal record configuration bijection

Put N=2^k. For each row number τ and possible row content r, use record (τ,r). Head site has one letter on its own extra tagged edge, and zero exponent. A placed nonblank tile at j uses only ordinary embedded letters, exponent of r. Boundary at node τ includes its actual head letter (τ,ατ) exactly once, plus the ordinary bits. Extra edges do not occur at placed tiles and their flipped orientations occur nowhere among heads.

In a paired finite set, coefficient equality O+flip(B)=B+flip(O) at head letter h forces multiplicity one for every actual head, zero for any different record head. A placed tile with a false row guess at τ cannot share a chain with the mandated actual head: lex order compares distinct row numbers, and within a number compares placements only if the entire record agrees. Thus all sites use actual records. Conversely all actual heads and any set of placed tiles with actual records form a chain, with all sites nonblank by construction. (Blank tiles are excluded, but blank-row heads remain.) Cancel the same heads in the two multiset expressions; ordinary embedding is injective and commutes with flip, so paired iff the original periodic configuration was paired. Inverse drops heads and decodes placement and row number. This proves bijection and preserves exponent sum exactly, with no spurious multiplicities even for identical row contents at different indices. It needs the extra-edge tag, chain condition, full letter injection, and set rather than arbitrary multiset semantics. Without chain condition, a false placed record whose letters balance could occur despite correct heads.

If surface cap support gives #K≤Nv, per-tile degree≤4, each lift has mass N+∑degree≤N(1+4v)≤Na by integer fits 4v<a. This checks universal_imitates (211–220). No genus premise used in this step except as encapsulated in surface. IsEasy universal is source 100–119, requiring code size and first-order circuit constructions; not independently kernel-checked. Given those, Listing's ONE Φ works with the universal model fixed while α varies both as row table and as data x=α. This is the conditional logical interface of exists_isLocalValue_add_quarter (229–234); exact equality, not an approximation. Separate from the fixed-surface patch evaluation needed for the diagonal.

## 4. Reproducible exact checks (Python 3, standard library)

```python
from itertools import product, combinations_with_replacement
from fractions import Fraction
from collections import Counter
seqs=cuts=sharp=0
for a in range(1,4):
 for m in range(7):
  for w in product(range(1,a+1),repeat=m):
   greedy=[]
   for i,z in enumerate(w):
    if not greedy or sum(w[t] for t in greedy[-1])+z>2*a: greedy.append([])
    greedy[-1].append(i)
   seqs+=1
   for n in range(1,5):
    accepted=0
    for ends in combinations_with_replacement(range(m+1),n-1):
     bounds=(0,)+ends+(m,)
     blocks=[list(range(i,j)) for i,j in zip(bounds,bounds[1:])]
     def check(local):
      for j,b in enumerate(blocks):
       rest=(blocks[j+1] if j+1<n else []) if local else [v for c in blocks[j+1:] for v in c]
       s=sum(w[t] for t in b)
       if s>2*a or (rest and s+w[rest[0]]<=2*a): return False
      return True
     g=check(False); l=check(True)
     assert g==l
     accepted+=g
     cuts+=1
    assert accepted==int(len(greedy)<=n)
    if sum(w)<=n*a: assert accepted==1
    if sum(w)<=n*(a+1)+a-1: assert accepted==1
for a,n in product(range(1,11),range(1,11)):
 w=[a,1]*n+[a]
 masses=[]
 for z in w:
  if not masses or masses[-1]+z>2*a: masses.append(0)
  masses[-1]+=z
 assert len(masses)==n+1 and sum(w)==n*(a+1)+a
 sharp+=1
print(seqs,cuts,sharp)

def subsets(xs):
 for mask in range(1<<len(xs)):
  yield tuple(x for j,x in enumerate(xs) if mask>>j&1)
def paired(own,given):
 def flip(ms): return Counter({(e,1-b):v for (e,b),v in ms.items()})
 return own+flip(given)==given+flip(own)
def letters(t,r,p):
 if p is None:return [(('head',t,r),0)]
 return [(('tile',p),t)] if r else []
def exponent(t,r,p):return (t+1)*r if p is not None else 0
def weight(s): return Fraction(1,2)**s
checks=authentic=0
for alpha in product(range(2),repeat=2):
 for boundary_case in range(3):
  ordinary=Counter() if boundary_case==0 else Counter({(('tile',boundary_case-1),0):1})
  given=ordinary+Counter((('head',t,alpha[t]),0) for t in range(2))
  base=[(t,alpha[t],p) for t in range(2) for p in range(2) if alpha[t]]
  lift={}
  for K in subsets(base):
   own=Counter(e for t,r,p in K for e in letters(t,r,p))
   if paired(own,ordinary):
    M=frozenset(K+tuple((t,alpha[t],None) for t in range(2)))
    lift[M]=weight(sum(exponent(*u) for u in K))
  candidates=[(t,r,p) for t in range(2) for r in range(2) for p in (None,0,1) if letters(t,r,p)]
  got={}
  for M in subsets(candidates):
   checks+=1
   chain=all(len({r for t0,r,p in M if t0==t})<=1 for t in range(2))
   if chain and paired(Counter(e for u in M for e in letters(*u)),given):
    got[frozenset(M)]=weight(sum(exponent(*u) for u in M))
  assert got==lift
  authentic+=len(got)
print(checks,authentic)
```

Observed outputs: `1227 125564 100` and `3072 13`. First: ordered weight sequences, candidate cuts with neighbour/global comparisons, sharpness witnesses. Second: universal candidate subsets and authentic configurations across 12 toy inputs/boundaries; includes blank rows and checks exact weights via Fraction. This is a finite abstract model, not a claim about a full surface or actual circuit implementation. Error bound for arithmetic and combinatorial identities: zero, exact integer/rational computations.

## 5. Status and next

Next audit: PatchEvaluation.lean 117–244 and 298–398, specifically ensure the patch-family bijection (earlier cluster audits), positivity of ports, coded labels, scale bound and the single fixed-model Φ for all x; then NoVertexReduction.not_reducesVertices_twice. Retain 041 geometric approximation/first-minima dependency and distributed sorting/circuit certification limitations. Lean/lake executable unavailable here; no kernel check. No decisive global gap identified by this run; BSD, ERH and non-tree seed are not independently established. No crypto target, service, or other repository touched.
