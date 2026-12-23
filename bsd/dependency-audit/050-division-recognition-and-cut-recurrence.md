# Audit 050 — canonical division recognition and exact two-stage cut recurrence
Date: 2026-12-22. Continuation of 049, later-claim track; no change to dated pre-December-19 baseline. Uploaded BSD PDF SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No Lean/lake in executor.

## Sources and assumptions
Pinned candidate commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, directory [SurfaceMap](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap):
- Basic.lean, blob 0d8831bf9e0331824519f2613ef6912c68e57d9d
- Contraction.lean, blob f9cdd97147c38dc8ace84b5f9634dcb4dcc3ca38
- EdgeBound.lean, blob f5eb5e811c9ab9161609ed3e2cfa7532b38c5c9a
- Division.lean, blob b348d5d005dcf808f8ce17f42c92e428e7090483
Basic 185–197, 260–268, 289–299; Contraction 56–102, 148–205, 234–250; EdgeBound 35–69, 79–157, 168–231; Division 40–75, 103–205, 214–341, 346–442, 468–624. We work on a finite vertex set, finite linearly ordered name alphabet, distinct initial names, unique oriented darts in vertex lists, flip a fixed-point-free involution, legs unpaired, finite inner paired darts, max list length four. Algebraic genus at most γ means for every group and flip-inverse assignment, boundary word belongs to product of vertex conjugacy classes and γ commutators. This is the source's algebraic condition, not an assumption that an arbitrary combinatorial graph is embedded. G=2^g>0; all counts integer.

Historical dependencies checked separately: Danny Calegari, *scl* (MSJ Memoirs 20, 2009), §2.3.2, Def. 2.25 [authoritative academic copy](https://www.maths.ed.ac.uk/~v1ranick/papers/scl.pdf#page=30) describes antisymmetrized reduced-word counting (Brooks); Bernardi and Chapuy, [arXiv:1001.1592](https://arxiv.org/abs/1001.1592), 2010 preprint, orientable maps, planar spanning-tree case. These establish historical context; neither is invoked to assert topological equivalence of the candidate's algebraic genus or its numerical recurrence.

## 1. Algebraic genus under cluster merging
Let two different vertex words be l d z and x d^-1 y, with the edge of d absent elsewhere (global uniqueness and both darts present). For any assignment of the surviving darts to a group, extend it to the deleted edge by d := value(yx), d^-1 its inverse. Then first word evaluates to value(lyxz), second to 1; all other word values and boundary stay unchanged. The original universal algebraic genus condition therefore proves the same condition after contracting. Dart uniqueness and boundary are preserved because only the paired darts were removed. Conversely the fused word L Y X Z equals (L D Z)(Z^-1 D^-1 Y X Z), where the second factor is conjugate to X D^-1 Y by cyclic rotation and conjugation. Thus every conjugate of the fused word belongs to the product of the two original conjugacy classes; this proves reverse genus implication if the inserted edge is fresh. Adjacent inverse pairs may be reinserted without changing group values under the same freshness condition. These arguments reproduce Contraction 56–102 without invoking topology.
 
Within a connected cluster, order the vertices by traversing a spanning tree, adjoining each vertex along an edge to the already merged set. Contract that edge, then immediately reinsert its two darts as adjacent inverse pair in the fused word. This preserves all original darts in the merged word and never raises the algebraic genus. Repeating for each cluster gives a map indexed by cluster names (unused names may be empty words); all adjacency between distinct clusters remains. For actual contraction to ports, delete both darts of all loops by assigning their values 1 in the universal condition, as in Basic 289–299. More generally any flip-invariant filtering has this property. This proof handles internal parallel edges and loops; it does not require that every vertex list is reducible or the whole graph connected.

## 2. Weighted adjacency bound in this algebraic genus model
For a colouring c of individual oriented letters, let D(w) count changes of colour between consecutive letters, and ψ(w)=D(w^-1)-D(w). Inverse reverses and flips. ψ(w^-1)=-ψ(w). Concatenation of arbitrary words contributes a signed junction error of magnitude ≤1 (one new junction in each of the two change counts, each 0 or 1). For reduced words u=yx, v=yz with their longest common prefix y, the reduced word for u^-1 v is x^-1 z. Expand ψ(u^-1), ψ(v), ψ(x^-1 z) using the three junctions; ψ(y^-1)+ψ(y)=0. The resulting error has absolute value ≤3. Since u^-1 ranges over all reduced words, φ(g)=ψ(reduced(g)) is antisymmetric with defect at most 3. No convergence assumption. The constant 3 is attainable for arbitrary colourings: take darts 0..5 paired by xor 1, colours (0,2,0,1,1,2), g=(3,1), h=(0,4). Then gh reduces to (3,4), φ(g)=-1, φ(h)=-1, φ(gh)=1. So the defect is 3; two-generator finite tests alone missed this witness.

For an antisymmetric defect-D function, conjugating costs at most 2D, and a commutator has |φ|≤3D (write aba^-1 times b^-1). For a product of n conjugates of w_i and γ commutators, repeated junctions cost at most (n+γ)D, including the zero-factor case using φ(1)=0, so Σφ(w_i)≤φ(product)+(3n+4γ)D. This is precisely the safe loose bound in EdgeBound 42–69.

Take a subset U of vertices in a map with the assumed genus; filter to darts joining distinct vertices of U. The filtering is flip-invariant, and no boundary dart survives. Each resulting vertex word W_v for v∈U is reduced: no letter's inverse appears at the same vertex. The group assignment to free generators gives 1 in the product of conjugacy classes of these words and γ commutators. Colour darts by their unique vertex. At v, W_v has a single colour, while the inverse word lists colours of its neighbours in reverse order. A list of t distinct colours must have at least t−1 changes (each new colour after the first requires a change). Thus deg_U(v)≤φ(W_v)+1, also true for an isolated vertex. Summing and taking D=3 yields
**ordered distinct-neighbour count ≤10|U|+12γ ≤12(|U|+γ)**.
The 10 coefficient is already implicit in the source's final inequalities (EdgeBound 193–207); retaining it is a sharper usable bound. Ordered pairs, not edges with multiplicity, are essential.

For nonnegative integer weights w_v≤B, apply this bound to U_t={v:w_v>t}, t=0,...,B−1. By finite double counting, each ordered distinct-neighbour pair contributes min(w_v,w_u), and each v contributes w_v. Hence Σ min ≤10Σw+12γB (source uses 12Σw+12γB). After merging connected clusters with all darts retained, light pairs among a designated subset of names have r e_xy≤min(w_x,w_y), because both directions are light and inner dart flip is bijective. Sum over ordered distinct adjacent pairs to obtain
r × (light-pair dart count) ≤10Σw+12γB.
This bounds even arbitrary edge multiplicities. No Euler-formula embedding assumption is used.

## 3. Canonical merging and one-stage estimates
Use the alternating total order (even ascending, odd descending). For a current partition a let m_x=4|a^-1(x)|+G d_x, where d_x is number of darts exiting x; let e_xy=e_yx count oriented darts x→y for x≠y. Heavy means 48G e_xy>m_x. Scan names from last to first. Choose the last among x itself and later heavy neighbours y that stay (f(y)=y). Only already processed names affect the maximum, hence exactly one solution; any mover targets a stationary name and has positive connecting edge count. New clusters are unions of connected old clusters joined to the target cluster, so are connected by induction, starting with distinct vertex names. Old equal names never split. Unused names cannot be heavy targets (no edge).

Mass: if J is the set of names moving to y, Σ_{x∈J}m_x≤48G Σ_{x∈J} e_xy≤48G d_y; the new mass at y is at most m_y+Σm_x since an edge exiting the new cluster formerly exited its old cluster. Therefore m'_y≤49m_y (if y moves, no vertices retain its name). Initially each mass≤4(G+1) by degree bound; hence at time s mass≤4(G+1)49^s.

Let C be current cut dart count and H the number of cut darts incident to at least one moving cluster. For J the moving names, H≤2Σ_{x∈J}d_x≤96Σ_{x∈J}e_{x,f(x)}. Each selected target edge is now uncut, is counted only once in the latter sum because one end moves and the other stays, and accounts for two removed cut darts. Thus C−C'≥2Σ e_{x,f(x)}, implying 48C'+H≤48C. These arguments do not depend on genus.

## 4. Exact two-stage recurrence including sharper alternative
Let C_i be cut darts after i stages from s, H_i count the moving-incident cut darts at each of the first two stages (i=0,1). Let K be count of initial cut darts whose two cluster names stay at both stages. Every initial cut dart either is counted in H_0, or, if both ends stay in the first stage, still crosses the same old names in stage 1 and is counted in H_1 or K. Therefore C_0≤H_0+H_1+K. Add the one-stage inequalities to conclude 96G C_2≤94G C_0+2G K.

For two distinct names x,y staying both times and a given direction x→y, one of the two alternating orders places y later than x. If that is stage 0, heaviness would force x to move (contradiction), so 48G e^0_xy≤m^0_x. If it is stage 1, the same argument gives 48G e^1_xy≤m^1_x, and e^1_xy≥e^0_xy because both names stay, so all old darts x→y are preserved. Hence in both cases r=48G times the initial directional multiplicity is ≤w_x=m^0_x+m^1_x, and also ≤w_y. Suppose the masses at both stages ≤B. Then w_x≤2B and Σw=8|V|+G(C_0+C_1)≤8|V|+2GC_0. Apply §2 with the initial connected partition and stationary-in-both names:
48G K≤12(8|V|+2GC_0+2γB),
so 2G K≤4|V|+GC_0+γB. Substituting proves exactly source Division 346–349:
**96G C_2≤95G C_0+4|V|+γB**.
All counts and constants exact. The result now supplies the previously assumed recurrence in audit 049 (which already derived decay). As an alternative retain the sharper weight inequality from §2:
48G K≤10(8|V|+2GC_0)+24γB,
giving 2G K≤(10/3)|V|+(5/6)GC_0+γB; hence
**576G C_2≤569G C_0+20|V|+6γB**.
This is slightly stronger under the same hypotheses; no change to the candidate's constants or evaluator is needed. No claim of optimality.

## 5. Local recognition of division labels
Let L(v) be the full proposed trajectory with L(v)_0 the distinct initial name. Full labels are injective. For a proposed nonempty patch S, let Λ be multiset of member trajectories and Q be multiset of pairs of near/far labels of inner darts whose near endpoint belongs to S. The tests (Division 468–485) are: closure under any same-stage neighbour, every member's next name is the last of its own name and MayJoin names, and common final name. MayJoin for x→m is heavy computed by counting vertices in Λ at x and outgoing inner darts in Q at x, plus existence in Q of a far-end trajectory staying at m. The existential can be over all of Q because a later heavy neighbour has a positive edge from x and all of x is present when the count is used.

Induct on stage t. Stage zero is true. Once current labels equal canonical names, the true clusters at t are connected. For each v use a passing patch containing v, possible by assumed cover. Closure and uniqueness of full labels imply via connected internal paths that its patch contains the whole current cluster x of v: each adjacent label identified by the test must be the actual neighbour. Thus the local mass and edge counts for x equal the global counts, including neighbour darts with far endpoint outside the patch. Induct in reverse stage order on current names; for later m all their next names already proved true. For any later m, local MayJoin is equivalent to heavy AND stationary globally: forward by the witnessed far-end trajectory, backward via a positive x→m dart observed in Q. Maximum rule therefore forces L(v)_(t+1)=f(x). This holds for every vertex of x simultaneously, regardless of which passing patch was chosen. This is a nested finite induction and not circular; there is no requirement to know earlier names' next labels. Hence every covered family of passing patches yields the true labels.

With true labels, a nonempty passing S is subset of a single final cluster by common final name; closure along paths in that connected cluster gives equality. Conversely an entire final cluster contains all earlier clusters of each of its members because mergers never split; closure, exact local counts and true next-name maximality then imply all tests pass. This establishes the label recognition dependency used in 049. The hypotheses are genuine: if names are not distinct, stage-zero equality cannot identify a neighbour uniquely; if cover is absent, arbitrary labels at uncovered vertices need not be constrained.

## 6. Exact finite tests
Standalone JavaScript (Node or JS console), comparing local tests directly with canonical algorithm. Graphs with at most four vertices, parallel edges multiplicity ≤2, degree ≤4, no loops; planar underlying simple graph, γ=0. Label trials are simple graphs ≤3 vertices and two stages, exhaustive proposed trajectories with fixed stage zero. No arithmetic geometry or cryptographic targets; these tests concern finite dependency lemmas and cannot certify all graphs or the Lean kernel.

```javascript
const assert=x=>{if(!x)throw Error("assertion")};
const range=n=>Array.from({length:n},(_,i)=>i);
function* words(A,k){if(!k){yield [];return}for(const a of A)for(const b of words(A,k-1))yield [a,...b]}
const inv=w=>w.slice().reverse().map(x=>x^1);
function red(w){let a=[];for(const x of w){if(a.length&&a.at(-1)===(x^1))a.pop();else a.push(x)}return a}
const W=[[]];for(let i=1;i<=3;i++)for(const w of words(range(4),i))if(red(w).length===i)W.push(w);
let qm=0,defect=0;
for(const c of words(range(3),4)){
 const change=w=>w.slice(1).filter((x,i)=>c[x]!==c[w[i]]).length;
 const phi=w=>change(inv(w))-change(w);
 for(const u of W){assert(phi(inv(u))===-phi(u));for(const v of W){const d=Math.abs(phi(red([...u,...v]))-phi(u)-phi(v));assert(d<=3);defect=Math.max(defect,d);qm++}}
}
function stats(n,E,a,G){
 let m=range(n).map(i=>4*a.filter(x=>x===i).length),e=range(n).map(()=>range(n).map(()=>0));
 let C=0;for(const [u,v] of E){let x=a[u],y=a[v];e[x][y]++;e[y][x]++;if(x!==y){C+=2;m[x]+=G;m[y]+=G}}
 return {m,e,C};
}
function step(n,E,a,G,s){
 let {m,e,C}=stats(n,E,a,G),order=range(n);if(!(s%2))order.reverse();
 let f=range(n);for(let i=0;i<n;i++){let x=order[i];for(let j=0;j<i;j++){let y=order[j];if(f[y]===y&&48*G*e[x][y]>m[x]){f[x]=y;break}}}
 let b=a.map(x=>f[x]),after=stats(n,E,b,G),H=0;
 for(const [u,v] of E){let x=a[u],y=a[v];if(x!==y&&(f[x]!==x||f[y]!==y))H+=2}
 assert(48*after.C+H<=48*C);assert(after.m.every((z,i)=>z<=49*m[i]));
 return {b,f,H};
}
function* graphs(n,base){const P=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)P.push([i,j]);
 for(const w of words(range(base),P.length)){const E=P.flatMap((p,i)=>Array(w[i]).fill(p));if(range(n).every(x=>E.filter(e=>e.includes(x)).length<=4))yield E}}
// Three generators are needed for this explicit sharp defect witness.
const col=[0,2,0,1,1,2],ch=w=>w.slice(1).filter((x,i)=>col[x]!==col[w[i]]).length;
const ph=w=>ch(inv(w))-ch(w);
let g=inv([0,2]),h=[0,4];assert(Math.abs(ph(red([...g,...h]))-ph(g)-ph(h))===3);
let graphCount=0,one=0,two=0;
for(let n=1;n<=4;n++)for(const E of graphs(n,3)){graphCount++;for(const G of [1,2,4,8]){
 let a=range(n);
 for(let s=0;s<4;s+=2){let p=step(n,E,a,G,s),q=step(n,E,p.b,G,s+1);one+=2;
 let t=stats(n,E,a,G),u=stats(n,E,p.b,G),v=stats(n,E,q.b,G);
 // n<=4 underlying simple graph always planar; use gamma=0.
 assert(96*G*v.C<=95*G*t.C+4*n);assert(576*G*v.C<=569*G*t.C+20*n);two++;a=q.b}
}}
function passes(n,E,G,L,S){
 if(!S.length||!S.every(v=>L[v][2]===L[S[0]][2]))return false;
 const Q=E.flatMap(([u,v])=>[[u,v],[v,u]]).filter(([u])=>S.includes(u));
 for(const [u,v] of Q)for(let s=0;s<=2;s++)if(L[u][s]===L[v][s]&&!S.includes(v))return false;
 for(let s=0;s<2;s++)for(const v of S){const x=L[v][s],F=Q.filter(([u])=>L[u][s]===x);
 const mass=4*S.filter(u=>L[u][s]===x).length+G*F.filter(([,u])=>L[u][s]!==x).length;
 const choices=[x,...range(n).filter(m=>Q.some(([,u])=>L[u][s]===m&&L[u][s+1]===m)&&48*G*F.filter(([,u])=>L[u][s]===m).length>mass)];
 if(L[v][s+1]!== (s%2?Math.min(...choices):Math.max(...choices)))return false}
 return true;
}
let labelTrials=0,accepted=0,recognition=0;
for(let n=1;n<=3;n++)for(const E of graphs(n,2))for(const G of [1,2,4]){
 const a=range(n),b=step(n,E,a,G,0).b,d=step(n,E,b,G,1).b,L=a.map(v=>[v,b[v],d[v]]);
 const subsets=range(1<<n).slice(1).map(k=>a.filter(v=>k>>v&1));
 for(const S of subsets){assert(passes(n,E,G,L,S)===a.every(v=>S.includes(v)===(d[v]===d[S[0]])));recognition++}
 let ok=0;for(const w of words(a,2*n)){let T=a.map(v=>[v,w[2*v],w[2*v+1]]);labelTrials++;
 let cover=new Set(subsets.filter(S=>passes(n,E,G,T,S)).flat());
 if(cover.size===n){assert(JSON.stringify(T)===JSON.stringify(L));ok++;accepted++}}
 assert(ok===1);
}
console.log({qm,defect,graphCount,one,two,labelTrials,accepted,recognition});
```
Executed: 227,529 pair/product cases with two generators and arbitrary three-colour assignments, observed max defect 2; separate explicit three-generator witness attains 3. 462 multigraphs (including smaller orders), 7,392 one-stage and 3,696 two-stage cases (both original and stronger bounds checked), 17,595 candidate label assignments, exactly 33 accepted (one per graph/gain combination), 189 true-label subset recognition checks. Exact integer arithmetic; no numerical approximations or random sampling.

## 7. Status and next task
Independent mathematical reconstruction of the stated finite algebraic-genus contraction, light-edge bound, exact two-stage cut recurrence and canonical label recognition; combined with 049 it supplies the finite patch-grouping dependency under source assumptions. The alternative stronger recurrence is a proved consequence, not used as an unverified premise. No proof yet of all circuit predicates or of actual evaluator/NodeSurface realization; next audit PatchEvaluation lines 245–352 then NodeSurface, diagonal/analytic interfaces. Retain audit 041 geometric approximation/first-minima dependency. No Lean kernel run, no adjudication of non-tree seed existence, ERH or BSD; no decisive global gap established.
