# 104 — Minimal uniform witnesses for independent cylinder variables

2026-12-26 | Continuation of 103 | Pure mathematics. Read charter, latest log and audit 103 first (main 899d8c98b617900e634c75e45bb9eac09e74cc01). Audits 035 and 069 already reconstruct the common invariant mean and conditional stage-limit construction respectively; 080 treats relocation assuming the source independence predicate. This run fills a different explicitly unproved converse in the sample model, with a stronger minimality result. No external repo modification.

## Sources and scope
Candidate (separate from historical baseline): [lsernau/abc-lean pinned revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16).
- src/Lib/Probability/SampleSpace.lean, blob 9c3ca406d04b75f238b5d213692e441935a5f248, 30–55, 75–103, 145–163: product of site alphabets of every positive integer size, cylinder variables, pattern permutations.
- src/Lib/Probability/Independent.lean, blob c97211b21d140e1ab25482633c3fb76e1ed9d44d, 43, 103–115, 165–179: definition requires factoring through a jointly uniform pair. The comment explicitly states the converse from ordinary product law is not proved there, and proposes adding a site of size N to the original N patterns.
- src/New/Model/Gaussian/Profile/Copies.lean, blob b915fd3e81d9ad9dcf56780f2ede09c052688762, 130–161, 218–234, 269–279, 443–485: independent copies, variance preservation, finite-profile rotation.
- Profile/Basic.lean, blob 4c7e7eaa634b7f19aeed531db268aec4746541e7, 159–171: finite support normal form, including agreement outside support at nonpositive levels.
- Rank/Existence.lean, blob a7fe8e5af7de5c0dde8d286b046c689c3ae77fdc (conditional stage model); ProductFormula/InvariantMean.lean, blob 3aee84be22aa585c272a8729a32e1ea34704a9c0, 131ff (commuting rotations, joint slack). Not independently re-proved in full here; see 035/069.

Historical baseline comparator: Jeremy Orloff and Jonathan Bloom, MIT 18.05, Spring 2017, Class 7 *Joint Distributions, Independence*, §4 p.9, [notes](https://math.mit.edu/~dav/05.dir/class7-prep-a.pdf#page=9), discrete product-PMF equivalence. Bézout identity: G. A. Jones and J. M. Jones, *Elementary Number Theory*, Springer 1998, §1.2 pp.7–11 (bibliographic locator corroborated by [MathWorld](https://mathworld.wolfram.com/BezoutsIdentity.html)); proof below also uses the equivalent prime divisibility formulation directly. Neither source establishes a candidate arithmetic Gaussian rank.

Uploaded BSD manuscript, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (unchanged, 896 pages). Read Example 4.56 and adjacent appending-independent-bits paragraph, printed p.183, plus grid refinement §4.6.2.4 p.185. Its equality-of-fibre-sizes recoding is compatible with finite counting below; its perpendicularity/barycentric/height claims and negligible-bit bounds are separate geometric/scale premises. No identification with the candidate's profiles established.

## 1. Exact converse with no fresh sites (proved)
Let Ω be a nonempty finite uniform pattern space of cardinality N. Let X_1,...,X_r (r positive finite) be functions on Ω with finite images A_i. Let n_{i,a}=#{ω:X_i(ω)=a}; let g_i=gcd over a of n_{i,a}>0, d_i=N/g_i, u_{i,a}=n_{i,a}/g_i. Then Σ_a u_{i,a}=d_i, gcd_a u_{i,a}=1, and d_i is the least positive common denominator of the marginal probabilities. This uses gcd(g_i,N)=g_i since g_i divides the sum N. Zero-count labels may be included without affecting the result.

Write M=∏_i d_i and w_a=∏_i u_{i,a_i} for tuple a∈∏ A_i. Then gcd over tuples of w_a is 1: for any prime p, choose for each i a value with p not dividing u_{i,a}, which exists by the marginal gcd=1; their product is not divisible by p. Thus the least common denominator of the product law is exactly M (also M=1 is immediate).

Assume **joint** ordinary independence, meaning each joint cell has count c_a=N w_a/M. Each c_a is an integer; hence M divides Nw_a for every tuple. As the w_a have gcd 1, M divides N. This can also be seen by multiplying the marginal Bézout identities and summing the integer multiples of w_a. Put h=N/M, a positive integer.

For each i choose a surjection f_i:[d_i]→A_i with fibre sizes u_{i,a}; take contiguous blocks of these sizes in any enumeration. The grid ∏[d_i] has M elements and the preimage of tuple a under ∏f_i has exactly w_a elements. In Ω the corresponding joint fibre has h w_a points. Partition it into w_a blocks of size h; assign one distinct grid point to each block, independently for each joint fibre. Their union is a function E=(E_1,...,E_r):Ω→∏[d_i] with precisely h preimages per grid point and X_i=f_i∘E_i. Empty cells need no assignment, and singleton dimensions or N=1 are allowed.

Conversely any such jointly uniform tuple witness has product law for its coordinate images by counting. Thus for cylinder variables on the candidate infinite product, ordinary independence is equivalent to the candidate definition (r=2) using the original common finite pattern support. Uniformity follows from its balanced-function definition. No measure extension, new sites or limiting argument is needed for this finite statement. For every witness of this form with size m_i in coordinate i, each probability has denominator dividing m_i, hence d_i|m_i. Therefore this construction realizes the simultaneous smallest possible marginal witness sizes and the smallest joint witness grid M. The source's suggested extra site of size N is sufficient but unnecessary.

Pairwise independence is not enough for r≥3. For two independent fair bits A,B the triple (A,B,A xor B) has all pairwise joint counts uniform, but only four of eight triples occur. Each marginal d_i=2, M=8, N=4; no jointly independent witness on the original values, even with an added independent site leaving the values unchanged. This is a counterexample to a weakened premise, not to the source pair definition.

## 2. Exact repair of a nonproduct joint count table (proved)
Even without independence, retain the original marginal distributions and construct a target product-law tuple Y on a finite uniform extension. Allow enlargement by a fresh site of cardinality k (k=1 requires no site), replicating each original pattern point k times. Necessarily M | kN, by the same primitive numerator argument. The least positive k is M/gcd(M,N). Such a site is available in the candidate because every alphabet size occurs infinitely often; in a dyadic-only pattern of size 2^m, each d_i and M are powers of two, so k is also a power of two, realizable with log₂ k fresh bits. In general no moderate resource bound is implied for growing r or N.

On enlarged Ω' define target counts t_a=kN w_a/M and original replicated counts k c_a. Keep min(kc_a,t_a) points in each cell with their original tuple, and distribute the excess to deficit cells. Total excess equals total deficit, namely 1/2 Σ_a |kc_a−t_a|. The product-law tuple Y is therefore attainable with exactly
 Pr[X≠Y] = (1/2) Σ_a |c_a/N − w_a/M| = TV(P_X,∏P_{X_i}).
This is optimal on any enlarged uniform sample: any coupling preserving both laws agrees on each tuple with mass at most the minimum of its two probabilities. The same fibre construction produces minimal-size jointly uniform witnesses for Y. The probability of any coordinate change is bounded by this joint mismatch; no uniform bound on entropy, metric distance, or all Gaussian rank values follows by itself. Expansion cannot make X independent without editing readings when TV>0. This is a finite recoding lemma, not a substitute for manuscript metric estimates.

## 3. Rotation dependency and quantifiers
Copy maps on site indices l→2l+a preserve alphabet size; the images partition the sites, so finite patterns on the copies factor exactly. A profile has a finite normal form: relation on its support plus agreement on the complement at levels t≤0. For any finite family choose a common support D. A permutation of all indices of each alphabet has the same action on this family as a finite permutation on D∪image(D), extending its bijection from D to image(D) by pairing the remaining equally sized sets. Complement agreement is preserved by the extended permutation, including t=0. Thus exchanging the last two binary digits of indices l=4j+2b+a exchanges the two orders of double rotation: coefficients c_a d_b multiply on each quarter; scalar multiplication commutes, including zero weights. This requires just finitely many profiles at a time, not one local permutation acting on every profile simultaneously. On a finite labelled matrix use one common permutation of rows AND columns; the rank's local-permutation invariance then gives exact commutation of the induced maps on ranks. Separate entrywise permutations could change the rank and are not a valid replacement. This checks a structural hypothesis in 035, conditional on the rank axioms. It does not construct F or its GaussianRank.

## 4. Exact bounded tests
All count arithmetic integer, zero rounding; table cases include zero marginal counts. For each case construct the repaired tuple, check the exact optimum mismatch count and construct the minimally sized uniform witness grid. Test all binary pair count tables with cells 0..5 and binary triple count tables with cells 0..2, excluding empty domains. Output below. No security-related example or external computation.

```python
from itertools import product
from collections import Counter
from math import gcd, prod
from functools import reduce
def check(shape, counts):
    cells=list(product(*(range(s) for s in shape)))
    N=sum(counts)
    if not N: return None
    margins=[[sum(c for a,c in zip(cells,counts) if a[i]==v)
              for v in range(s)] for i,s in enumerate(shape)]
    g=[reduce(gcd,m) for m in margins]
    nums=[[v//d for v in m] for d,m in zip(g,margins)]
    ds=[N//d for d in g]; M=prod(ds)
    w=[prod(nums[i][a[i]] for i in range(len(shape))) for a in cells]
    assert reduce(gcd,w)==1 and sum(w)==M
    k=M//gcd(M,N)
    goal=[k*N*u//M for u in w]
    assert all(z*M==k*N*u for z,u in zip(goal,w))
    assert k*N%M==0
    # All smaller enlargement factors are impossible.
    assert all(j*N%M for j in range(1,k))
    old=[a for a,c in zip(cells,counts) for _ in range(k*c)]
    new=old.copy(); spare=[]; deficit=[]
    for a,c,t in zip(cells,counts,goal):
        idx=[i for i,x in enumerate(old) if x==a]
        spare.extend(idx[t:])
        deficit.extend([a]*max(0,t-k*c))
    for idx,a in zip(spare,deficit): new[idx]=a
    assert len(spare)==len(deficit)==sum(abs(k*c-t) for c,t in zip(counts,goal))//2
    assert Counter(new)==Counter(dict(zip(cells,goal)))
    # Refine each product-law cell into uniform witness labels of minimal sizes.
    labels=[ [v for v,n in enumerate(u) for _ in range(n)] for u in nums]
    grid=list(product(*(range(d) for d in ds)))
    fibers={a:[] for a in cells}
    for e in grid:
        fibers[tuple(labels[i][v] for i,v in enumerate(e))].append(e)
    used=Counter(); witness=Counter()
    for a in new:
        e=fibers[a][used[a]//(k*N//M)]
        used[a]+=1; witness[e]+=1
        assert tuple(labels[i][v] for i,v in enumerate(e))==a
    assert len(witness)==M and set(witness.values())=={k*N//M}
    independent=all(N*u==c*M for u,c in zip(w,counts))
    if independent: assert k==1 and old==new
    return independent,k>1
for shape,cap in [((2,2),5),((2,2,2),2)]:
    cases=ind=extra=0
    for counts in product(range(cap+1),repeat=prod(shape)):
        a=check(shape,counts)
        if a is None: continue
        cases+=1;ind+=a[0];extra+=a[1]
    print(shape, 'tables',cases,'independent',ind,'need expansion',extra)
# pairwise independent but not jointly independent: XOR on four equiprobable outcomes
pts=[(a,b,a^b) for a,b in product(range(2),repeat=2)]
for i,j in ((0,1),(0,2),(1,2)):
    assert len({(x[i],x[j]) for x in pts})==4
assert len(set(pts))==4!=8
print('pairwise-only counterexample verified')
```
Output:
```
(2, 2) tables 1295 independent 169 need expansion 1034
(2, 2, 2) tables 6560 independent 108 need expansion 6396
pairwise-only counterexample verified
```

## Status / next
This is an independent proof of the source's explicit finite independence-converse omission, strengthened to no fresh sites and optimal product-law repair. It is not a kernel check (Lean/lake unavailable). Earlier invariant-mean and GaussianRank stage limits remain conditional on upstream geodesic functional and size bounds. Next trace the residual existence of the actual non-tree geometric seed and the bridge from the candidate profiles to the manuscript's coupled channel states: identify precisely which joint count, geometry, and asymptotic predicates are required in the first nontrivial transport. ERH and BSD remain unestablished; no decisive global gap proved.
