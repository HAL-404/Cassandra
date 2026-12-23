# Audit 049 — canonical patch tables, exact port budget and mass margin
Date: 2026-12-22. Scope: new-claim track, continuing 048; not a BSD theorem, not a kernel certificate. Uploaded BSD manuscript SHA-256 independently rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. The pre-2026-12-19 baseline is untouched.

## Pinned sources and dependency boundary

Public candidate commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`:
- [PatchEvaluation.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/PatchEvaluation.lean), blob 0ab160d9e5e656763e34dc05776792649b262b93, lines 39–161, 171–244, 360–398.
- [Patches.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Patches.lean), blob 89f49b8a8469fdd779fb78d53e72adbe322fb798, lines 95–107, 253–286, 339–431, 439–601.
- [Division.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Division.lean), blob b348d5d005dcf808f8ce17f42c92e428e70904831, lines 346–442, 573–624.

Historical comparator, not a substitute for the new proof: J. R. Gilbert, J. P. Hutchinson and R. E. Tarjan, *A separator theorem for graphs of bounded genus*, Journal of Algorithms 5(3), 391–407 (1984), DOI [10.1016/0196-6774(84)90019-1](https://doi.org/10.1016/0196-6774(84)90019-1). The [Cornell 1982 technical report](https://hdl.handle.net/1813/6346) and [Princeton publication record](https://collaborate.princeton.edu/en/publications/a-separator-theorem-for-graphs-of-bounded-genus/) confirm the positive-genus separator order and an algorithm given an embedding (planar case has its own sqrt(n) bound). These do not establish the exact 49/192 constants, local recognizability of canonical labels, or circuit realization. No historical fact promoted to a post-cutoff claim.

## 1. Independent finite encoding lemma

Assume a finite labelled-site alphabet, injective encoding e into a totally ordered code alphabet, an exact decoder on its image, projection to vertices and preservation of each site's **ordered** letter list. Each letter includes an oriented dart, datum and both end labels; flip reverses only dart orientation, with the mutually consistent data/label record. Let B be the table length cap. Define admissible S to be a finite set of labelled sites, |S|≤B, projected multiset passing the patch predicate, and its full letter multiset duplicate-free. A valid table is a strictly sorted list with length ≤B, every entry in the image of e, the same predicate on projected vertices, and no duplicate letters.

For each admissible S, sort the distinct e(s); decoding componentwise recovers S. For a valid table decode each entry uniquely, and strict order implies distinctness, so its decoded set S has exactly the original length; re-encoding gives the original list because two increasing lists of the same finite subset of a total order are equal (induct on minimum). Projection and multiset concatenation commute with this encoding, so all validity tests pass both directions. Consequently valid tables and admissible sets correspond bijectively. In the periodic model the decoder is explicitly (node, row) from label stage zero, remaining labels from the tail and letters from the code; a nonblank row and equality of the *ordered, unlabelled* translated letter list are necessary and sufficient (PatchEvaluation 68–94). Merely comparing the set of darts would lose cyclic order or data. A PatchConfiguration's projected vertex multiset is its Patch's vertices, hence its size is bounded by massBound, and its boundary lemma gives no repeated letters. This proves inclusion of every such configuration in the family without assuming all passing tables are topologically connected in isolation.

For a set S, define L(S) as the multiset of all its letters and P(S) as those z with flip(z) absent from L(S). Each has multiplicity at most one; P(S) is exactly the filter in the source. Sorting does not affect it or any additive exponent sum. If strict sorting is omitted, a set of two distinct sites has two representations, so injectivity fails. If letters can repeat, the filter is no longer an accounting of unmatched multiplicity (two copies of z and one flip(z) would give an empty filter rather than one excess z).

## 2. Global patch grouping and port count — explicitly conditional reconstruction

Assume FormsMaps, max degree four, names determining darts, nonempty leg alphabet, and the canonical division/label recognition results in Division. For a configuration K, names are distinct: equal names force equal dart lists; nonempty site lists share a dart, contradicting global uniqueness if the sites differ. Given the true label at each cluster stage there is exactly one cluster containing each site. Patches 398–431, 472–484 use recognition and connectedness to prove a set inside K passing the predicate is exactly its member's final cluster; conversely the final cluster is a bounded patch configuration. For a putatively paired family, gluing its site lists gives a configuration by additivity of excess and consistent flip records. FormsMaps ensures no repeated darts and rules out a nonempty closed subconfiguration (Patches 279–286); hence the constituent tables partition it, and every constituent has a nonzero number of ports. Without that last assumption a closed component could give a passing zero-port table, which is excluded by the patch model's positive-degree IsSite; treating every passing table as a site would be wrong. For such covered glued configurations local label uniqueness (Division 605–624, Patches 439–468) forces their labels to be the true ones. Thus split and glue are inverse under these hypotheses, with exponent sums preserved exactly. This uses the local division and label-uniqueness hypotheses, not a proof of their whole upstream derivation.

Let C be final cross-cluster **darts** (two per internal cut edge), D be external leg darts (one per leg). In a global valid configuration all opposite darts are present for inner edges, with matching data; an inner dart is counted as a port iff its partner belongs to a different cluster. Leg darts are counted once. Globally unique darts and disjoint clusters give the exact identity sum of patch port counts = |D|+|C|. The source needs only the upper bound (Patches 519–546). The cut estimate is G|C|≤8|K|+γB, with G=2^g and B=4(G+1)49^(192g).

An independent derivation of the final decay from Division 346–349 and 393–405: hold B fixed at its final-stage bound; put A=4|K|+γB, x_i=G C_(2i)-A. The two-stage inequality gives x_(i+1)≤(95/96)x_i. By induction with nonnegative multiplier, x_(96g)≤(95/96)^(96g) x_0≤(95/96)^(96g)4G|K|. No assumption x_0≥0 is needed (first replace x_0 by the positive upper bound). Alternative exact rational proof of the half-life: (96/95)^96=(1+1/95)^96≥1+96/95>2 by binomial expansion. Therefore x_(96g)≤4|K|, giving G C_(192g)≤8|K|+γB, including g=0. No floating point or asymptotic error. Upstream proof of the two-stage inequality, contraction genus control and full local rule uniqueness still need independent reconstruction; source statements inspected, not silently assumed proved.

With N=2^k, |D|=Nρ, genus γ≤Nρ, and capped contributing configurations |K|≤Nv, the total port count P obeys
G P≤8Nv+GNρ+NρB=N(8v+Gρ+ρB)≤NGa,
provided room: 8v+Gρ+ρB≤Ga. Since G>0, P≤Na. The cap condition applies only to contributing configurations; bijectivity and exponent equality apply to all valid configurations. All inequalities exact, zero approximation error. This recovers the relevant abstract Imitates clauses of PatchEvaluation 185–244 conditional on the upstream graph properties.

## 3. Alternative mass-budget derivation (one sharper scale bound)

Write S_i=σ i. Source chooses G a power of two with S_47<G≤S_48 and uses monotone scale growth, S_(i+1)≥S_i², sufficient dimension at 48 for G^1152≤S_49 (PatchEvaluation 362–367). For the following stronger purely numerical claim assume those inequalities and S_48≥32:
49^(192g)≤64^(192g)=G^1152≤S_49.
Also 16(G+1)≤16(S_48+1)≤S_48²≤S_49 (for X≥32, X²≥32X≥16(X+1)). Consequently 4B=16(G+1)49^(192g)≤S_49²≤S_50. This strengthens the numerical mass bound S_52 to S_50 under the stated scale hypotheses. It does **not** prove the evaluator works at S_50; other circuit assumptions still use S_52.

For the actual choice a=S_52, ρ=S_40, v≤a S_45, G≤B≤a, room's LHS ≤a(8S_45+2S_40)≤10a S_45≤a S_46≤a S_47<aG, using monotonicity, S_45≥10 and squaring. This shows room with slack and no division rounding. These are conditional arithmetic lemmas; the candidate verifies its scale premises using GrowthScale lemmas and the level tactic, not an independent Lean run here.

## 4. Reproduction (standalone exact JavaScript, Node or JS console)

Exhaustive set partitions of paths with 1–5 sites, two external legs; intentionally includes disconnected blocks to verify only the finite table/port accounting identities, not local-predicate or genus certification. Distinct integer codes and orientation bits; data/label validation abstracted out. Exact BigInt synthetic scale checks with U=S_47, S=U², T=S^1152; T is a surrogate sufficient for the numerical assumptions, not the actual growth scale.

```javascript
let partitions=0, tables=0, perms=0, counts=0, budgets=0;
function* parts(n,a=[]){if(a.length===n){yield a;return;}for(let j=0;j<=1+Math.max(-1,...a);j++)yield* parts(n,[...a,j]);}
function* permutations(a){if(!a.length){yield [];return;}for(let i=0;i<a.length;i++)for(const p of permutations(a.filter((_,j)=>i!==j)))yield [a[i],...p];}
function check(x){if(!x)throw Error("assertion");}
for(let n=1;n<=5;n++){
  // Path with an outside leg at each end, distinct edge/end identifiers.
  const letters=Array.from({length:n},(_,i)=>[[i,1],[i+1,0]]);
  for(const p of parts(n)){
    partitions++;
    let cut=0,all=[];
    for(let i=0;i<n-1;i++)if(p[i]!==p[i+1])cut+=2;
    for(let j=0;j<=Math.max(...p);j++){
      const s=p.flatMap((v,i)=>v===j?[i]:[]);
      const L=s.flatMap(i=>letters[i]).map(([e,b])=>2*e+b);
      check(new Set(L).size===L.length);
      const ports=L.filter(x=>!L.includes(x^1));all.push(...ports);tables++;
      for(const q of permutations(s)){check(q.slice().sort((x,y)=>x-y).join()===s.join());perms++;}
    }
    check(new Set(all).size===all.length && all.length===cut+2);
    check(all.filter(x=>!all.includes(x^1)).sort((a,b)=>a-b).join()===[1,2*n].join());counts++;
  }
}
check(96n**96n>2n*95n**96n);
for(let U=32n;U<=256n;U++){
  let G=1n,g=0n;while(G<=U){G*=2n;g++;}
  const S=U*U,T=S**1152n,B=4n*(G+1n)*49n**(192n*g);
  check(G<=S&&16n*(G+1n)<=S*S&&49n**(192n*g)<=T&&4n*B<=T*T);
  budgets++;
}
console.log({partitions,tables,perms,counts,budgets});
```

Executed in the JS tool: 75 partitions, 202 table blocks, 650 block permutations, 75 exact port/leg identities, 225 exact synthetic mass-budget checks; binomial half-life checked by integer powers. No probabilistic error, no security targets or cryptographic operations. Finite checks do not establish universal patch-recognition or the upstream separator bound.

## 5. Status / next obligation

Established independently: finite encoding/decoding and port-accounting lemmas, decay from stated recurrence, integer budget and sharper conditional scale inequality. Reviewed graph-level hypotheses and proof interfaces; no discovered contradiction in these steps. Not independently established: local recognition and exact two-stage separator recurrence (Division 90–387 and associated EdgeBound/Contraction); next audit should reconstruct those, then PatchEvaluation's bounded circuit checks (245–352), NodeSurface and diagonal interfaces. Retain 041 geometric approximation/first-minima dependency. Lean/lake unavailable in this executor; no kernel verification performed. Neither non-tree seed existence, ERH nor BSD is independently established; no decisive global mathematical gap proved by this increment.
