# Audit 053 — certified disc realization, signed prices and tighter size

Date: 2026-12-23 (America/Chicago). Continuation of [052](052-circuit-compilation-grid-and-ribbons.md), not a new BSD proof. Scope: `PatchReplacement.FormsDiscs.exists_discModel` (256–318), including its certificate and price interface. Status: independent paper reconstruction **relative to** the finite disc substitution and certificate soundness/uniqueness established under their stated hypotheses in audits 044–045; no Lean kernel execution here. Exact identities, no asymptotic error. No claim about global non-tree seed, extended RH or BSD.

## 1. Source lock and chronology

Candidate dependency, not historical baseline: public Lean source at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`. Inspected:
- [PatchReplacement.lean 35–193, 216–318](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/PatchReplacement.lean#L35-L318), blob `f04d998efc0171bd87bfc79406a6c75c6cd70f5f`.
- [PlanarityCertificate.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/PlanarityCertificate.lean), blob `945143de8dab22efdf7218fa7fc73631979e35b8`, `formsDiscs_of_passes`, `FormsDiscs.exists_passes_iff`.
- [Labels.lean 35–194](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Labels.lean#L35-L194), blob `7e310127b69e22b7af5f38edb084cce3c65f6120`; [Substitution.lean 144–283](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/Substitution.lean#L144-L283), blob `16a792629b85fbad7d6ba34f39eef787e273cf44`; [Defs.lean 80–147](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Defs.lean#L80-L147), blob `fd15d89ea6a834035d1ddd290141ca0ea0b043e1`.
- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf*, SHA-256 rechecked `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. This is an upstream combinatorial dependency audit; no new implication to the manuscript's final arithmetic conclusion asserted.

Pre-2026-12-19 background only: L. Esperet and B. Lévêque, “Local certification of graphs on surfaces,” *Theoretical Computer Science* 909 (2022), 68–75, [DOI 10.1016/j.tcs.2022.01.023](https://doi.org/10.1016/j.tcs.2022.01.023), [arXiv:2102.04133](https://arxiv.org/abs/2102.04133); L. Feuilloley et al., “Compact distributed certification of planarity,” PODC 2020, [DOI 10.1145/3382734.3404505](https://doi.org/10.1145/3382734.3404505). These establish logarithmic-size local certification in their respective models, not multiplicity-one state assignments, algebraic ribbon-disc predicates or the weighted contraction below. Historical results are not substituted for the candidate-specific theorem. No dated baseline files changed.

## 2. Certificate lift and short names: exact weighted identity

Let the finite original site family have nonempty cyclic dart lists satisfying FormsDiscs, degree at most four, q=e+1>=1 legs, and finite datum alphabet D. A configuration is a finite subset of sites whose full letters pair with flips and prescribed boundary data. Assume every configuration K satisfies 4|K|+q < N. Let L=(Fin N × Fin N)^Bool, so |L|=N^4.

By the finite certificate interface (045 and PlanarityCertificate.exists_passes_iff), each closed original family has a passing certificate, and every passing certificate agrees on both directed states of every used inner edge. Each state has nonnegative coordinates and their sum is <= number of darts + q <= 4|K|+q < N, so it fits. Agreement on both states means agreement on the entire L-record for that edge. Assign an arbitrary fixed label to legs; site labels are Unit. A configuration of this labelled model projects to an old configuration: forgetting L commutes with flip and maps prescribed boundary letters to old boundary letters. The projected multiset is a set because FormsDiscs forbids repeated darts and sites have nonempty lists. Each paired old inner edge has exactly one opposite pair, with equal datum and label by full-letter pairing. Thus every labelled configuration is a lift of its projection, and each old configuration has exactly one *passing* lift (unused edge labels do not affect the finite set). This proves the bijection in Labels.lean 95–194 and PatchReplacement 65–115. The product of original entries is constant on that lift, not merely proportional. Invalid lifts carry zero weight; the finite sum is unchanged over any commutative ring. There is no factor from unused labels.

Rename each inner dart by its certificate, keep legs unchanged, and encode the old inner name (or None for legs), old datum, and label by an injective map write into bit strings of length T^4+1. Such an encoding exists if (|A|+1)|D|N^4 <= 2^(T^4+1). Given a bit embedding Bool -> D and a fixed leg label, the two distinguished triples are distinct. Extend the assignment taking their two encoded strings to the two constant strings to a permutation of the target (the complements are finite sets of equal cardinality); compose with the injection. Hence boundary encoding is exact, including both bit values.

The full-letter map is injective: the new dart tells orientation and whether it is a leg (and if so which leg); the encoded triple recovers old name, data and label. It commutes with flip (flip affects orientation only). For each letter x, the multiplicity difference count(x)-count(flip x) equals the multiplicity difference at its image, because both images are unique. All target letters off the image have zero count and their flips are also off the image. This proves pairing with the encoded boundary is equivalent to pairing before renaming. **Do not assume the certificate is globally injective on names.** Dropping the old name from data would allow different old names with identical data/certificate and opposite orientations to pair spuriously; section 5 tests this local counterexample (not claimed to be a passing global configuration).

By soundness of the local planarity test, all retained renamed lists form discs independently of the weight calculation. Discard invalid sites and sites with coefficient 0, retain coefficient-1 sites with entry term(sigma). The retained sites embed in the labelled sites; every nonzero old product is retained, and deleted products are zero. Thus the finite partition sum is exactly preserved on every prescribed bit boundary. If M is the old number of sites, the labelled site bound is M(N^4+1)^4 (at most four labels, padded with an extra symbol). This accounts for all fields of DiscModel, provided exponent, price and cardinal inequalities hold. It reconstructs PatchReplacement 134–193, including the nontrivial distinction between renaming darts for topology and injectively renaming full letters for weights.

## 3. Signed-price allocation (strengthening)

Let k>=1, h>=0 integers and tau a signed integer vector of dimension c+2. Suppose every |tau_i|<=Y and hk<=tau_0+tau_1, Y>=0. The source gives allocation with max absolute coordinate 2Y (220–230). In fact **the same construction has bound Y**. Choose one root; assign (0,h,0,...) to each of the other k-1 vertices and assign (tau_0, tau_1-(k-1)h,tau_2,...) to the root. Sum is tau; each non-root has price h and the root price is tau_0+tau_1-(k-1)h>=h. For k=1 use tau. For k>=2, h<=2Y/k<=Y, and root coordinate 1 is <=tau_1<=Y and >=h-tau_0>=-Y; all other coordinates already bounded. No assumption of nonnegative tau coordinates.

Alternative balanced derivation: Euclidean divide tau_i=k a_i+r_i, 0<=r_i<k for i=0,1, also when tau_i<0. Give r_i vertices a_i+1 and the rest a_i; shares are floor/ceil of tau_i/k and in [-Y,Y]. If a_0+a_1>=h any assignment works. Otherwise a_0+a_1=h-1 and r_0+r_1>=k because r_0+r_1<2k and total >=kh; choose first r_0 and last r_1 vertices for the increments so every vertex gets at least one. Place all remaining coordinates at one vertex. Both constructions are exact, including signed exponents. This is a limited proved strengthening, not a conjecture.

## 4. Weighted substitution and size: source theorem and optional improvement

Assumptions precisely as 256–262: integer t>=8, |D|<=2^(3t^4), old shapes |H|<=2^(t^4), q+|A|<=2^t, bit embedding, shapes satisfy FormsDiscs. For each shape, tensor is a finite sum of <=2^(120t^4) planar counts times Laurent monomial, each count given by a nonempty connected planar degree<=4 graph with <=2^t vertices and 0/1 site table; its exponent tau satisfies |tau_i|<=2^(15t), price 2(16t)^4 per vertex. These are hypotheses, not consequences of arbitrary tensors.

Take one copy type per (shape,summand), <=2^(121t^4) total. Share tau over vertices as above; each replaced graph's weighted signature is its unweighted count times term(tau) since the product of its monomials has exponents summing to tau. For each old configuration choose one summand per selected shape; the connected template and unique new internal names force a closed substituted family to consist of whole templates. Its old darts form a disc by the old FormsDiscs. Conversely such choices and compatible internal data give exactly the substituted configurations. Exact distributivity of finite sums/products gives the old tensor partition function (044; Substitution 227–283). No positivity assumption on formal monomials. Hence the precise new task is the certificate size rather than an unproved equality.

Selected original shapes have nonempty disjoint dart lists, so <=2^(t+1) of them; substituted m<=2^(2t+1) vertices in each configuration. For N'=2^(2t+4), 4m+q+1<=2^(2t+3)+2^t+1<=N' for t>=8. Source used N=2^(2t+7); this smaller choice also guarantees strict bound. Certificate alphabet N'^4=2^(8t+16).

Set T=15t (source T=16t). Explicit bounds:
- q+N'^4 <=2^(8t+17) <=2^(15t), since 17<=7t.
- Each template has at most 2*2^t inner edges (degree bound, two darts per edge). Total old+new inner names plus the None tag <=2^(121t^4+t+3): each of |A|, total new edges and 1 is bounded by 2^(121t^4+t+1); sum <=2^(121t^4+t+3). Encoded data count <=2^(124t^4+9t+19)<=2^(T^4+1). Last inequality follows from t<=t^4 and 19<=19t^4.
- Before certificates site count <=2^(121t^4+t) |D|^4<=2^(133t^4+t). With certificates <=2^(133t^4+33t+68)<=2^(floor(T^4/4)); since 33t+68<=101t^4 and floor(T^4/4)>=12656t^4. Degree<=4 unchanged.
- Section 3 gives |sigma_i|<=2^(15t)=2^T; price 2(16t)^4>=2T^4. All bounds hold also for source T=16t.

Applying section 2 yields a DiscModel of size 16t with exact equality claimed in source. It also proves a paper-level alternative **size 15t** under the same assumptions, conditional on the previously audited finite substitution and certificate theorems, not a new formal Lean theorem and not automatically a changed constant in any downstream diagonal construction.

Finally for any finite family of V' evaluated sites, sum of prices is >=2T^4 V'. If both total exponent 0 and 1 are capped above by T^4 V, then 2T^4 V'<=2T^4 V, hence V'<=V since T>0. Signed exponents do not affect this implication: price is a bound on their sum, caps give the upper bound on the same sum. This verifies the local site budget identity (Defs 122–147) but not that periodic/glued evaluation obeys the required caps.

## 5. Exact finite checks

Python 3 standard library, no packages/services, no cryptographic data. Run the following verbatim. Proofs above establish general statements; finite checks only corroborate exact signed allocation, injective flip/excess, the collision and size arithmetic.

```python
from itertools import product, combinations_with_replacement
from collections import Counter
checks = Counter()
for k in range(1, 6):
    for a,b in product(range(-7,8), repeat=2):
        for h in range(6):
            if k*h > a+b: continue
            for c in (-7,0,7):
                root = (a,b-(k-1)*h,c)
                shares = [root]+[(0,h,0)]*(k-1)
                q0,r0=divmod(a,k); q1,r1=divmod(b,k)
                balanced=[(q0+int(i<r0),q1+int(i>=k-r1),c if i==0 else 0) for i in range(k)]
                for s in (shares,balanced):
                    assert tuple(map(sum,zip(*s))) == (a,b,c)
                    assert all(abs(x)<=7 for v in s for x in v)
                    assert all(v[0]+v[1]>=h for v in s)
                checks["signed price vectors"]+=1
# Full letter: (kind, old name/leg index, orientation, datum, certificate)
letters=list(product(("inner",),range(2),range(2),range(2),range(2)))
letters+=list(product(("leg",),range(1),range(2),range(2),range(2)))
def enc(x):
    kind,n,b,d,l=x
    return ((kind,l if kind=="inner" else n,b),(n if kind=="inner" else None,d,l))
def flip(x):
    kind,n,b,d,l=x
    return kind,n,1-b,d,l
def fnew(y):
    (kind,n,b),data=y
    return ((kind,n,1-b),data)
assert len(set(map(enc,letters)))==len(letters)
assert all(enc(flip(x))==fnew(enc(x)) for x in letters)
for k in range(5):
    for m in combinations_with_replacement(letters,k):
        old=Counter(m); new=Counter(map(enc,m))
        assert all(old[x]-old[flip(x)]==new[enc(x)]-new[fnew(enc(x))] for x in letters)
        checks["excess multisets"]+=1
x=("inner",0,0,0,0); y=("inner",1,1,0,0)
assert x!=flip(y) and enc(x)!=fnew(enc(y))
assert enc(x)[0]==fnew(enc(y))[0] and enc(x)[1][1:]==enc(y)[1][1:]
checks["omitted-name collision"]+=1
for t in range(8,257):
    N=2**(2*t+4)
    assert 4*2**(2*t+1)+2**t+1<=N
    assert 2**t+N**4<=2**(8*t+17)<=2**(15*t)
    assert 124*t**4+9*t+19<=(15*t)**4+1
    assert 133*t**4+33*t+68<=(15*t)**4//4
    checks["size scales"]+=1
print(dict(checks))
```

Actual output:
```
{'signed price vectors': 4680, 'excess multisets': 20475, 'omitted-name collision': 1, 'size scales': 249}
```
Signed price count tests both methods per vector (9,360 method instances). Exact integers; zero numerical rounding error. Size tests use exponent inequalities, no astronomical model enumeration. Lean/lake not present in this session; no kernel result asserted.

## 6. Dependency status and handoff

- The source disc-drawing size/price, full-letter injection, certificate-lift multiplicity-one and weighted substitution interfaces are reconstructed at paper level, given the earlier finite dependencies. Audit 052's conditional use is now supported at this level. No independent formal recheck.
- Next: `Gluing.formsMaps_glued` and `partitionFunction_glued` (boundary pairing, connectedness, genus and weights), then periodic site/cap and diagonal/analytic interfaces. Check the exact source statements before applying them; the 15t improvement is optional and not needed for the existing source.
- Retain audit 041 geometric approximation/first-minima dependency; non-tree seed, ERH and BSD remain unverified globally. No decisive global mathematical gap found in this increment. No claims about cryptographic targets or attack development.
