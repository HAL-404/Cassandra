# Audit 051 — explicit finite patch predicate and gate budgets
Date 2026-12-22; continuation of 050. Historical pre-2026-12-19 baseline unchanged. Uploaded BSD manuscript SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No Lean or lake executable; this is a mathematical reconstruction of the abstract circuit existence, not a tactic or kernel check.

## Source pins
Candidate commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`. File paths below relative to [src](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src):
- New/Seed/Diagonalization/PatchEvaluation.lean, blob 0ab160d9e5e656763e34dc05776792649b262b93
- New/Seed/Diagonalization/Listing.lean, blob f93d2c59cf3dad94380dbfa78fbfd6588d1a07e9
- New/Seed/Diagonalization/Defs.lean, blob a4b1ea0784e263d893b8d368a3b033582c187a86
- New/Seed/VertexReduction/Patches.lean, blob 89f49b8a8469fdd779fb78d53e72adbe322fb798
- Lib/Circuit/FirstOrder.lean, blob 5314e989ec59c59548776338ea35293a00ee854a
- Lib/Circuit/Basic.lean, blob d5d543ec28daa5876e6f505d68eda980b7393773
- Lib/Circuit/Code.lean, blob 057544a8becc28078e715c3c7d1344b104299f04
- Lib/Growth/Scale.lean, blob a1e3c2b838944ffd6fbad4eca651081d2baf6f80
PatchEvaluation 39–109, 171–177, 259–352; Listing 60–73, 154–166; Defs 78–158; Patches 102–137; FirstOrder 34–96; Basic 37–49, 81–122, 207ff; Code 155–259, 285–303; Scale 42–132. Division MayJoin and IsNextName semantics already reconstructed in 050.

Historical references checked independently: D. A. M. Barrington, N. Immerman, H. Straubing, *On uniformity within NC¹*, JCSS 41(3), 274–306 (1990), [DOI 10.1016/0022-0000(90)90022-D](https://doi.org/10.1016/0022-0000(90)90022-D); S. Arora and B. Barak, *Computational Complexity: A Modern Approach*, 2009, Ch. 6, pp. 106–122, [publisher chapter](https://doi.org/10.1017/CBO9780511804090.009). These are historical context for circuit models/first-order descriptions, not a proof of the specific source tactics, scale levels, or bounded-degree surface realization.

## 1. Circuit model and primitive exact costs
A gate reads at most ℓ+8 bits (pad unused inputs with constant zero) and offers every Boolean function of those bits as outputs; a gate counts only once even when producing several such bits. Inputs and constants are free. This is the candidate's nonuniform model, not a claim that an arbitrary n-bit truth table is a small *ordinary* bounded-fan-in circuit. A fixed table with 2^n rows is indeed one gate when ℓ=n: feed its n-bit row index, attach one Boolean output function per row-code position. The table function is fixed before evaluation; a variable table would need a different argument. This checks Basic.table and the source's use of rows (PatchEvaluation 309).

For arbitrary codewords, equality and codeOrder comparison of length b take at most b gates each: accumulate equality (one update reads accumulator + two data bits); for binary numerical comparison scan least-significant to most-significant bit, overwrite result by the larger bit whenever they differ. The code's own fixed enumeration specifies bit significance. Conjunction or disjunction of j predicates costs ≤j gates, including empty-list constants. A w-bit adder uses ≤w gates, one per bit with both sum and carry outputs of the same three-bit gate; discard carry for addition modulo 2^w. A conditional choice of two b-bit strings uses ≤b gates, one 3-bit mux per output. All dependencies acyclic. Fan-in ≤3 is allowed for any ℓ; output multiplicity is permitted by source Basic.Computes. Treat every finite array index and stage as compile-time, not as a variable needing an index decoder.

A list array of optional values is represented by presence bit and actual payload code (fixed arbitrary canonical code when absent). Filter gates must produce the fixed absent payload as well as clear presence. Existence over entries ORs presence-guarded predicates; universality ANDs the corresponding implications. Repeated occurrences are retained when counting. Count presence indicators by sequential w-bit additions where 2^w exceeds the maximum possible count; the running partial sum is then its true integer, no residue wrap. Pairwise strict ordering tests all i<j with both present; this is equivalent to the list's Pairwise predicate on well-formed ShortList codes. All these are on valid abstract coded inputs, not on arbitrary invalid bit strings (later realization must enforce code validity). These explicitly implement the FirstOrder array/count mechanisms without requiring an external complexity theorem.

## 2. Restricted quantification and generic division circuit bound
Let S=σ_t≥2, list capacities at most S each for Λ,Q, number of transition stages s≤S, code length of a name ≤S, gain G≤S, and supplied strict order circuit of size ≤S. Array producers are ≤S gates apiece by IsListed. For a fixed stage, name x and proposed next name n, define E(m)=MayJoin(G,Λ,Q,stage,x,m). Its first conjunct requires a far-end label at m staying at m. Thus E(m) implies m occurs as that stage's far name in Q. The maximum rule over the full finite name alphabet is **equivalent** to
(n=x or E(n)) AND not Precedes(n,x) AND for each present q∈Q, E(q.far(stage)) implies not Precedes(n,q.far(stage)).
Forward is immediate; reverse follows since every eligible name is represented among those q. No enumeration of the entire name alphabet is necessary, and no injectivity of the list required. The rule works also when Q is empty. It uses the alternating order as in Division, not independently chosen numeric order for each stage.

Direct E evaluation: compute the three counts a=#members at x, b=#inner darts with near=x and far≠x, d=#inner darts near=x and far=m, along with the existential far-stationary condition. Use flags comparing names, then count by the adder. Compare exact 4a+Gb <48Gd. Because all counts ≤S, all intermediate nonnegative values ≤48S²+4S+S² using naïve repeated addition, choose w=16S bits. For S≥2, 2^(16S)>49S²+4S (at S=2 direct, then induct doubling the exponent by 16 while the RHS increases by factor ≤(3/2)^2). No overflow even at strict comparison boundary.

Conservative explicit gate accounting for a single E call: at most 8S+16 Boolean/equality gates per indexed element (name equalities and flags), ≤4S indexed scans (three counts and existence), ≤3S w-bit count additions and ≤(48S+S+4) w-bit repeated additions to form both sides, plus w comparison gates and OR/AND reductions. This is <4096 S² for S≥2. We deliberately avoid assuming unit-cost multiplication; even computing G times a count by G repeated additions suffices. An E call may evaluate on variable coded names, but stage is fixed; comparisons with supplied order need not be included in this cost.

At most S stages × S member positions × (S+1) E calls per maximum-rule test, ≤2S³. All outer max assertions and order predicates cost fewer than 32S^4 additional gates by direct reduction and one ≤S gate order call per comparison. For closure, for each of ≤S darts and ≤s+1 stages, compare the near and far name and test full far trajectory membership among ≤S members. Each full label has ≤(S+1)S≤2S² bits. Even if membership is recomputed each time, closure costs ≤16S^5 gates including flags. Final-name pair tests ≤4S³. Array producers ≤2S. Total <2^15 S^5≤S^20≤S^32≤σ_(t+5), using five successive squaring inequalities (Scale 82). Thus a direct upper bound is t+5 rather than t+300 under exactly the specified abstract input/list/order assumptions. This is a new nonuniform construction, not proof that the original tactic generates this bound or that the final device uses it. It avoids a costly quantifier over every name, which may have cardinality 2^S despite short code length. Degree and genus are not used in this local circuit-existence lemma.

## 3. Exact patch code sizes
Let U=σ_0≥2, k,n,c,ι=size(Fin ρ)≤U by HasEvaluatorSizes, ρ=σ_40, B=massBound(g), R=σ_52, 4B≤R. From G=2^g≤B≤R≤σ_70≤2^k we get g≤k. Put s=192g. The cluster name is pair (node,row) with length k+n. One trajectory length L=(s+1)(k+n)≤386U². A periodic edge is a sum of (Node k × Fin ρ) and (Node k × Node k), coded by two optional values; size is 2+3k+ι. A dart adds one bit; datum length n+1; two end labels add 2L. Therefore one full letter length W=4+3k+ι+n+2L≤776U². A coded site has length H=L+4(1+W)≤3491U²≤4096U²≤U^14≤σ_4. Exact optional list factor follows Code.size_shortList. A table has B(1+H) bits≤Bσ_5≤Rσ_39 (much weaker than actual σ_5 factor), and W≤σ_4≤σ_36. A term code has (c+1)(4k+2) bits≤8U²≤U^5≤σ_3. These inequalities rely on finite codes (in particular supplied short ι), not binary representations of a non-power-of-two range without respecting HasCode. The capacity excludes any hidden cost from the total number 2^n of fixed tile rows, as the row-lookup gate is as discussed above. No assumption of a small α code is needed for the *boundary function*: for each fixed bit position paddedCode is one fixed input bit or constant.

## 4. Explicit circuit for all IsEasy fields
For input a valid typed PatchTable, use B slots (option presence) and four letter slots per row. Flatten to 4B letter slots. Generate arrays Λ (member trajectory) and Q (inner dart near/far trajectories only) by projection, presence flags, dart orientation mux and fixed absent payload. Each slot has ≤R bits; ≤R slots; even allocating ≤4R^3 gates to this preparation covers all mux/flag/copy costs. No need to materialize full lists of all names. Use §2's inner evaluation with S=R (without charging input producer gates twice); name comparison costs ≤R, s≤R, G≤R, counts exact. Iterations run over original member positions and inner slots; words absent from these arrays do not count.

- Sorted: compare all pairs of present coded sites, H≤R, strict code order. At most R² comparisons plus implications, ≤4R³ gates.
- Coded: for each row's stage-zero name, fixed table lookup one gate, translate node coordinate modulo 2^k by k-bit addition for each of the at most four letters; preserve datum, direction and other edge coordinate. Code comparison of ordered translated letter slots against unlabelled input slots, including canonical absent payload, tests range predicate of PatchEvaluation 82–94. Nonblank is presence of at least one letter slot. Even computing both sum alternatives before muxing active variant, cost <32R² per row (≤32R³ altogether).
- IsPatch: require a member; for every inner letter check selected near label equals member's full trajectory; test the three ObeysClusterRules conjuncts as above. Near/far selection uses dart bit and its flip. No connectivity predicate is added: uniqueness/recognition belongs to the global graph theorem in 050.
- Nodup: every pair of distinct present letter slots unequal, with full record (dart, data and labels). At most R² pairs, equality ≤R bits, guard and reduce ≤4R³ gates. Duplicate *darts* with different records are not rejected here artificially; the relevant source predicate is duplicate full letters.
- Output letters: retain each of the 4B slots iff table passes and no present slot equals its flipped full record, flipping only dart orientation (the record keeps both end labels indexed by end bit). Each such search compares all slots with one another, ≤4R³ gates; set canonical absent payload using mux ≤R² gates. No compression needed: 4B≤R already. When test fails every slot absent. Output multiset exactly patchModel.letters, even for an invalid/disconnected table.
- Precedes for two tables compares their full code of length B(1+H)≤R², cost ≤R² gates, within σ_53 (and hence σ_300).
- Boundary for each fixed leg i=0,...,ρ−1: node j copied from input, i and fixed end labels hardwired, dart orientation false, datum the padded bit of (j,input) repeated n+1 times. All bits are input projections or constants (no count or variable index); exactly ρ≤R places, satisfies level 300.
- Exponent: each present row reads its term vector via one fixed-table gate; absent contributes zero vector via ≤R muxes. Sum coordinatewise modulo 2^(4k+2) using ≤R gates per row for combined residue vector (one gate per bit). At most B(1+2R)≤3R² gates≤R^4≤σ_54, below level 170. Result is exactly the residue sum for all tables, valid or not; no claim of no-wrap for arbitrary residue sums, nor required. The later reading requires the separately audited signed-residue hypotheses.

For entire test and letter circuit, the §2 raw estimate 2^15 R^5 plus preparation and the other explicit estimates (<2^10 R^4) yields <2^16 R^5≤R^21≤R^32≤σ_57. Thus the direct alternative meets all required IsEasy levels 300/600/300/170, with the specific code/slot bounds above. This is not an attempt to reproduce the source first_order tactic's generated Lean witness; mathematical existence of gates in the source model suffices for this bounded research increment. Crucially, only fixed tile tables are allowed here; no conversion of the huge truth-table gate into ordinary Boolean circuits or a planar surface has been proved.

## 5. Executed exact finite checks
Standalone JS below. Bit adder and unsigned comparison simulate primitive arithmetic (w=12 for a,b,d≤6 and G≤8, all products fit). Finite tests include optional holes and duplicate entries. Restricted and unrestricted name quantifiers enumerated independently for three names, two trajectory stages, one dart slot, two members; both order parities. Port filter compares full record, toy data bits and two orientations; x xor 2 flips orientation. Valid flag in this experiment tests only nodup, not all patch predicates.

```javascript
const A=x=>{if(!x)throw Error("assertion")};
const range=n=>Array.from({length:n},(_,i)=>i);
function* words(a,k){if(!k){yield [];return;}for(const x of a)for(const y of words(a,k-1))yield [x,...y]}
function bits(x,w){return range(w).map(i=>Math.floor(x/2**i)%2)}
function add(a,b){let carry=0;return a.map((x,i)=>{const y=b[i],z=x+y+carry;carry=z>=2?1:0;return z%2})}
const num=a=>a.reduce((s,x,i)=>s+x*2**i,0);
function lt(a,b){let less=false;for(let i=0;i<a.length;i++)if(a[i]!==b[i])less=a[i]<b[i];return less}
const mult=(a,k)=>{let b=a.map(()=>0);for(let i=0;i<k;i++)b=add(b,a);return b};
function count(a,w){return a.reduce((acc,b)=>add(acc,bits(+b,w)),bits(0,w))}
let arith=0;
for(let G=1;G<=8;G++)for(let a=0;a<=6;a++)for(let b=0;b<=6;b++)for(let d=0;d<=6;d++){
 const w=12;let lhs=add(mult(bits(a,w),4),mult(bits(b,w),G)),rhs=mult(bits(d,w),48*G);
 A(num(lhs)===4*a+G*b&&num(rhs)===48*G*d&&lt(lhs,rhs)===(4*a+G*b<48*G*d));arith++;
}
let lists=0;
for(const a of words([null,0,1,2],5)){
 const m=a.filter(x=>x!==null);
 for(let v=0;v<3;v++){A(num(count(a.map(x=>x===v),4))===m.filter(x=>x===v).length);lists++}
}
const L=[...words(range(3),2)],Q=[...words(L,2)],entries=[null,...L],pairs=[null,...Q];
function may(V,D,x,m,G){
 const v=V.filter(z=>z!==null),q=D.filter(z=>z!==null);
 const F=q.filter(p=>p[0][0]===x).map(p=>p[1]);
 return q.some(p=>p[1][0]===m&&p[1][1]===m)&&4*v.filter(z=>z[0]===x).length+G*F.filter(z=>z[0]!==x).length<48*G*F.filter(z=>z[0]===m).length
}
let join=0;
for(const V of words(entries,2))for(const D of pairs.map(q=>[q]))for(const G of [1,2])for(let s=0;s<2;s++)for(let x=0;x<3;x++)for(let n=0;n<3;n++){
 const before=(u,v)=>s%2?u>v:u<v;
 const full=[x,...range(3).filter(m=>may(V,D,x,m,G))];
 const exact=full.includes(n)&&full.every(m=>!before(n,m));
 const restricted=(n===x||may(V,D,x,n,G))&&!before(n,x)&&D.every(q=>q===null||!may(V,D,x,q[1][0],G)||!before(n,q[1][0]));
 A(exact===restricted);join++;
}
let ports=0;
const alpha=[null,...range(8)]; // 2 edge ids, 2 orientations, 2 data values (one bit)
for(const t of words(alpha,4)){
 const F=t.filter(x=>x!==null),valid=new Set(F).size===F.length;
 const p=t.map(x=>valid&&x!==null&&!t.includes(x^2)?x:null).filter(x=>x!==null);
 const direct=valid?F.filter(x=>!F.includes(x^2)):[];
 A(JSON.stringify(p)===JSON.stringify(direct));ports++;
}
console.log({arith,lists,join,ports});
```
Observed: 2,744 bit arithmetic inequalities and exact values, 3,072 optional count checks, 295,200 restricted-quantifier comparisons, 6,561 full-record port cases. These are finite illustrative verification, not a kernel check, not evidence for universal graph/surface or BSD results on their own.

## 6. Status and next task
Established an explicit nonuniform finite circuit construction for PatchEvaluation.IsEasy with stated coded-list, scale, fixed-table, capacity and arity hypotheses; reconstructed exact bounded counting and alphabet reduction, strengthened numerical level budgets. This is the circuit-predicate obligation after 050. Next: independently reconstruct NodeSurface/Compile conversion from this abstract gate model into actual bounded-degree weighted surface, including pairwise code validity, arbitrary truth-table gate semantics, cost accounting and topology; then diagonal and analytic interfaces. Retain audit 041 geometric approximation/first-minima dependency. No Lean kernel verification, no independent proof of non-tree seed, ERH, or BSD, and no decisive global gap established. No real targets or cryptographic operations.
