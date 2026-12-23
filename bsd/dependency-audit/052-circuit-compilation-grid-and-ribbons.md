# Audit 052 — pairwise circuit compilation, planar grid, ribbon genus and wire budget
Date: 2026-12-22. Continuation of 051. Historical pre-December-19 baseline unchanged. Uploaded BSD PDF SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No Lean/lake executable; independent mathematical reconstruction, not a checked formalization.

## Source pins and historical comparator
Public candidate commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, paths relative to [src](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src):
- Lib/Circuit/Compile.lean, blob b04e9f2f70f12408f51d738d24d7f80bdd090868
- New/Seed/Uncrossing/Grid.lean, blob 17f84383985f56b826daacd4291c2c5657ff8e29
- New/Seed/Uncrossing/PlanarContraction.lean, blob 5eedac542214805e567b0d9f5734ecf911aea102
- New/Seed/Diagonalization/NodeSurface.lean, blob 6a7b9b8987b8afe34f98cb0d86a1689b0e2f371e
- New/Seed/VertexModels/Gluing.lean, blob 96fa132debe5d65f7c44597c0d1668ef4e31e08a
- New/Seed/VertexReduction/PatchReplacement.lean, blob f04d998efc0171bd87bfc79406a6c75c6cd70f5f
Compile 28–51; Grid 43–51, 77–139, 149–227; PlanarContraction 67–85, 115ff; NodeSurface 45–110, 225–287, 298–350, 367–410; Gluing 37–61; PatchReplacement 240–318.

Historical dependencies separately checked: Rina Dechter and Judea Pearl, *Tree clustering for constraint networks*, Artificial Intelligence 38(3), 353–366 (1989), [DOI 10.1016/0004-3702(89)90037-4](https://doi.org/10.1016/0004-3702(89)90037-4), p. 355 dual constraint graph uses a constraint's satisfying tuples as values and agreement on shared variables; [academic reprint](https://cse.unl.edu/~choueiry/Documents/TreeClusteringDechter1989.pdf#page=4). David Lichtenstein, *Planar Formulae and Their Uses*, SIAM J. Comput. 11(2), 329–343 (1982), [DOI 10.1137/0211025](https://doi.org/10.1137/0211025), primary publisher abstract verifies planar satisfiability results but does not certify the candidate's precise counting gadgets. No historical theorem treated as a later proof premise. The exact constructions follow below.

## 1. Compile: simultaneous pairwise compatibility is sufficient
Let α be a finite nonempty coded type with injective code c:α→{0,1}^b, whose image is exactly those strings consistent on every pair of positions (including repetitions). Let D={0,1}^d, d=ℓ+8≥1. A finite G consists of read-string maps w:α→D, with inductively computed bits as in Basic.Computes (051). Assume each variable v:α→D has computed bits; each input bit is held somewhere; each w∈G with computed read bits has its own variable holding w. An admissible assignment η supplies a D value at each variable, such that for every pair v,u including v=u, some y∈α has v(y)=η(v), u(y)=η(u). The witness y may vary per pair.

Choose a holder and position for each input bit, and copy its η bit into a string b'. Pair compatibility at the two holders implies that each pair of positions of b' occurs together in a valid input. Therefore by the code hypothesis b'=c(y*) for some y*; by injectivity this is unique. For any universal dependency v(z)_i=F(u(z)) (one-bit output of arbitrary F:D→{0,1}), pair compatibility forces η(v)_i=F(η(u)), because the two values occur at a common witness. Now induct on the finite Computes derivation for each held bit. Constant bits are fixed by the self-pair; input bits equal the chosen holder bits by pair compatibility; if a bit is F(w(z)), every read bit of w is computed earlier in the derivation, and w has a holder variable. The induction hypothesis gives η(holder w)=w(y*), hence dependency gives the desired output F(w(y*)). Thus every assigned bit in every variable equals its value at the same y*. This is a proof by derivation height, not an assumption of global simultaneous witness. Converse immediate, and unique y* by input-bit coverage. Empty input code case also works because nonempty injective code with zero bits has one element.

This proves Compile's IsCheckedOnPairs condition exactly. No exponential expansion in the *number of variables* for an arbitrary d-bit truth table; however D itself has 2^d values, and constraints may require arbitrary tables on D². This is abstract algebraic counting, not an efficient ordinary Boolean implementation. The computed-read-string filter is essential: it excludes uncomputed maps lacking inductive derivations. Self-pair restrictions are needed (particularly for a single variable). Counterexample if code is not pair-closed: the even-parity 3-bit code {000,011,101,110} permits 111 on each pair separately but not simultaneously. Pair consistency alone on arbitrary codes is not sufficient.

For circuit outputs shown:α→{0,1}^q and predicate p, use b input bits + q shown bits + 1 verdict, held as constant d-bit strings, plus at most |G| read-string variables. The joint map is injective since input bits are present. For each external leg i, constrain shown-variable i to match the full external string x_i, so nonconstant strings have zero count, and verdict variable must be constant one. q≥1 ensures at least one leg enforces verdict. All other external-to-variable pairs are unconstrained. Internal pairs require exact joint realizability as above. Satisfying assignments biject with accepted inputs with shown_i constant-string equal to x_i. In particular no overcount from unconstrained auxiliary variables; q=0 would need a separate verdict constraint. This recovers Grid 190–227 with hidden variable bound b+q+1+|G|.

## 2. Exact connected planar pair-grid with a sharper vertex bound
Use finite datum set D, m=q+h named strands, q≥1 external and h hidden. For every ordered pair i,j a relation r_ij:D²→{0,1}. Include diagonal conditions. Start with one vertex of degree one testing r_(m-1,m-1) on the last strand. Insert a new strand u immediately left of the rightmost existing strand v using a degree-three vertex: old leg value must equal new v value, and impose r_uu(a,a) r_uv(a,b) r_vu(b,a). Move u left across every earlier strand v with one degree-four vertex each, old adjacent legs ordered (v,u), new (u,v); tensor imposes old data exactly (b,a) and the same three relation tests. At each step the lower contracted entries are summed over old leg values; exactly one old assignment can survive for fixed new values, so the resulting indicator is multiplied by the three required factors (zero if relation fails). Duplicate repeated diagonal factors are harmless because Boolean. This works for arbitrary directed/asymmetric relations, not only equality.

One step attaches a new vertex to one or two *consecutive* boundary legs and replaces them by two new legs. This preserves connectedness and genus-zero rotation structure: old boundary word X W Y, new X M Y, and new vertex word W^-1 M (old legs reversed, then new legs). In any group X M Y = (X W Y)(Y^-1 W^-1 M Y), so its conjugacy class belongs to product of old boundary class and new vertex class. Renaming preserves flip and uses fresh internal edges, so the candidate algebraic planarity predicate holds, and degree ≤4. This reconstructs the PlanarContraction.addVertex rule without an assumption that a crossing of curves is an allowed crossing of graph edges: they meet at a genuine tensor vertex. Every vertex is attached to previous graph, so no disconnected or zero-degree component. The starting degree-one vertex is planar; final q≥1 keeps legs. This is the connected algebraic PlaneGraph used in the source, not a claim about planar circuits preserving ordinary Boolean fanout under a restricted gate set.

Inductively, with l existing strands, insertion costs l vertices: one degree-three attachment and l−1 degree-four crossings. Thus m strands need exactly 1+Σ_(l=1)^(m−1)l=1+m(m−1)/2 vertices. The original source uses m²; the stronger count follows directly from its recurrence. Terminate each hidden strand at a degree-one tensor accepting every D value, thereby summing over precisely that hidden variable, adding h vertices, preserving connectivity/planarity. Therefore the planar 0/1-tensor contraction counts solutions exactly with
**1 + (q+h)(q+h−1)/2 + h vertices**, ≤(q+h+1)².
Under §1 the count of accepted circuit inputs has h≤b+q+1+|G|; replacing h by this upper bound is monotone. Internal degree and all tensor entries remain as claimed; no statistical or floating-point error. This is a numerical strengthening of the candidate grid theorem, not a new full vertex reduction result.

## 3. NodeSurface count and weight interface (conditional on certified disc construction)
Let S=σ_s, q=e+1≤S, b=size T≤S, 2^n≤S; circuit for each shown bit costs ≤S, and joint p,a circuit ≤S. For fixed i<2^n union the q shown-bit circuits, include joint p,a, compare a with i and intersect p. The total ≤qS+S+n+1≤S²+2S+1≤S^4≤σ_(s+2) for S≥2. This also covers n=0; no need to materialize 2^n lookup variants within each test circuit. Candidate uses s+30. With R=σ_(s+2), its loose grid bound (q+h+1)²≤(4R+2)²≤25R²≤R^7≤σ_(s+5), below the source m=σ_(s+39). Grid signature G_i(x) is exact count of accepted r with shown r=x (bit strings constant across d positions) and a(r)=i. Thus grouping by the exponent i partitions all accepted inputs without double counting.

To check the numerical drawing interface, let M=σ_(s+40)≤2^t, t≥8, m=σ_(s+39), χ=(16t)^4 M. Since 2m≤M, 2(16t)^4 m≤χ; i≤S≤M≤χ; χ≤2^(7t)≤2^(15t) because log2 χ≤16+4log2 t+t≤2t+4t+t. Data |D|=2^(t^4+8)≤2^(3t^4), grid vertices ≤m≤2^t, q≤2^t, number of terms 2^n≤2^(120t^4). Thus NodeSurface 225–275 meets the stated IsSumOfPlanarTerms hypotheses of PatchReplacement 240–263, via τ_i=(i,χ). The price inequality is τ_0+τ_1≥2(16t)^4 × #vertices; each exponent magnitude within required cap. This part does not prove the full PatchReplacement certification and size accounting lemma (256–318), which remains the next independent obligation; earlier audits cover portions of planarity certification and exponent sharing.

Conditional on that lemma and read_prod_term (the capped modular read from prior audits), disc value for one boundary is the sum of term(τ_i) over accepted inputs. For I≤V copies, expand finite product and sum; every summand has total second exponent Iχ≤(16t)^4 M V and first exponent Σi≤Iχ. It is therefore within the two cap conditions used by source 285–287 and reads as the rational weight ∏_j(-2)^(-i_j) modulo 1. No approximation in this count/weight step. Modular read depends on the appropriate cap and signed-residue hypotheses; no unconditional assertion about the new disc's vertex certificates.

## 4. Ribbon genus: exact algebraic argument and wire count improvement
Use N=2^k nodes (additive cyclic group), ρ>0 own bits and ρ channels, each with w≥0 bits. Node bit set size q=ρ+2ρw. Order own bits first (leg 0 is own), and for each channel put send block in increasing bit order and receive block in reverse. The choice of order is independent of channel displacement and edge naming. For any assignment to a group with inverse on flipped darts, source Gluing.nodeDart sends at j with name (j,wire(c,l)) and receives at j from j+δ_c; both ends are opposite orientation. Let A_j be ordered product of own bits' values, H_(j,c) product of outgoing block, and R_(j,c) product of incoming block. Then R_(j,c)=H_(j+δ_c,c)^-1, exactly because receive order is reversed. This remains true for displacement zero and w=0 (empty product 1). Let Z_j be full ordered node word. It is A_j followed by channel blocks, so A_j=Z_j times the inverse blocks in reverse order.

Conjugacy classes are normal subsets, and products of normal subsets commute: ab=b(b^-1ab) gives inclusion AB⊆BA, converse likewise. Conjugacy class of a product lies in product of classes. Hence class(A_j)⊆class(Z_j)·product of inverse send and inverse receive classes. Multiply over nodes: translation j↦j+δ_c is a permutation, so the inverse receive classes pair with send inverse classes. For any g, class(g)·class(g^-1) lies in the set of commutators (if x=a g a^-1 and y=b g^-1 b^-1 then xy=[x,ba^-1]). Thus the class of the boundary word ∏ A_j is contained in product_j class(Z_j) · Comm^(Nρ). This is exactly the universal GenusLE conclusion of NodeSurface 60–110. It bounds algebraic genus by one per word, irrespective of w, not necessarily the optimal topological genus. To construct actual maps with distinct darts one uses injective naming of (channel,bit) and disjoint numbering of local edges; the genus proof alone did not require wire injectivity.

For fixed external bits, AgreesOnWires is a bijection with independently assigned send bits: any assignment of Nρw send bits determines every receive bit by the translation relation and all own bits are fixed. Distinct sends occupy distinct locations; even self-loop channels cause no extra constraint (send and receive are separate positions). Conversely any consistent u restricts to exactly one such send table. Consequently |{u: AgreesOnWires}|=2^(Nρw), not merely ≤2^E where E=N(ρ+2ρw). This is a sharpened multiplicity bound in the final conditional error argument. If the uniform disc reduction assumption gives per-boundary error ≤2^-V in the quotient norm, triangle inequality yields total error ≤2^(Nρw−V), using only finite additivity and norm subadditivity. The original 2^(E−V)≤1/8 follows from E+3≤V (the source has 4E<V and E≥1). The stronger wire count is exact but depends on all external bits fixed; it does not validate the assumed uniform ReducesVertices estimate or the gluing partition bijection.

## 5. Reproducible finite tests
Exact JS below, executed in the tool. Arbitrary two-input Boolean truth tables f and h (second depends on a and first output), three pair-closed input-code examples, full transcript pair projections. Separate parity counterexample. Explicit grid builds independent edge variables and enumerates internal edge assignments; compares contraction with brute-force hidden-value enumeration for up to four strands, various asymmetric relation tables, all external assignments. Wires checked for one channel, 1–3 nodes and 0–2 bits including zero displacements. Tests finite only; ordinary small symbolic examples, no cryptographic targets.

```javascript
const A=x=>{if(!x)throw Error("assertion")};
const range=n=>Array.from({length:n},(_,i)=>i);
function* words(D,n){if(!n){yield [];return}for(const d of D)for(const w of words(D,n-1))yield [d,...w]}
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const B=[0,1],D=range(4),bit=(t,x)=>t>>x&1;
let pairTrials=0,pairAccept=0,outputChecks=0;
// Two gate read-strings, first reads a,b; second reads f(a,b),a.
// Bit variables represented as constant 2-bit words 0 or 3.
for(const C of [[0,1,2,3],[0,1,2],[0,3]])for(let f=0;f<16;f++)for(let h=0;h<16;h++){
 const rows=C.map(x=>{const a=x&1,b=x>>1,u=bit(f,x),g=u+2*a,v=bit(h,g);return [3*a,3*b,x,g,3*u,3*v]});
 const P=range(6).map(i=>range(6).map(j=>new Set(rows.map(r=>4*r[i]+r[j]))));
 let accepted=[];
 for(const w of words(D,6)){pairTrials++;if(range(6).every(i=>range(6).every(j=>P[i][j].has(4*w[i]+w[j])))){A(rows.some(r=>same(r,w)));accepted.push(w);pairAccept++}}
 A(accepted.length===rows.length);
 for(const output of D){
 const target=rows.filter(r=>r[4]===output&&r[5]===3).length;
 A(accepted.filter(r=>r[4]===output&&r[5]===3).length===target);outputChecks++;
 }
}
// Non-pair-closed input parity: 111 passes all pair projections of even parity.
const parity=[[0,0,0],[0,1,1],[1,0,1],[1,1,0]];
A(range(3).every(i=>range(3).every(j=>parity.some(r=>r[i]===1&&r[j]===1)))&&!parity.some(r=>same(r,[1,1,1])));
let gridChecks=0,edgeAssignments=0;
function grid(m,q,R){
 let next=0,front=[],vertices=[];
 function newEdge(){return next++}
 function attach(i,j,newNames,pred){
  const old=front.slice(i,i+j),nw=newNames.map(name=>({name,id:newEdge()}));
  vertices.push({old:old.map(x=>x.id),nw:nw.map(x=>x.id),pred});
  front.splice(i,j,...nw);
 }
 attach(0,0,[m-1],(o,n)=>R(m-1,m-1,n[0],n[0]));
 for(let u=m-2;u>=0;u--){
  let v=front.at(-1).name;
  const pred=(u,v)=>(o,n)=>o.every((x,i)=>x===n[1-i])&&R(u,u,n[0],n[0])&&R(u,v,n[0],n[1])&&R(v,u,n[1],n[0]);
  attach(front.length-1,1,[u,v],pred(u,v));
  for(let p=front.length-3;p>=0;p--){v=front[p].name;attach(p,2,[u,v],pred(u,v))}
 }
 A(front.every((e,i)=>e.name===i));
 while(front.length>q)attach(front.length-1,1,[],()=>true);
 A(vertices.length===1+m*(m-1)/2+m-q);
 const ext=front.map(x=>x.id),inner=range(next).filter(i=>!ext.includes(i));
 return x=>{let Z=0;for(const a of words(B,inner.length)){edgeAssignments++;let values=[];ext.forEach((e,i)=>values[e]=x[i]);inner.forEach((e,i)=>values[e]=a[i]);
 if(vertices.every(v=>v.pred(v.old.map(e=>values[e]),v.nw.map(e=>values[e]))))Z++}return Z};
}
for(let m=1;m<=4;m++)for(let q=1;q<=m;q++)for(let seed=0;seed<8;seed++){
 const R=(i,j,a,b)=>seed===0||((7*i+11*j+3*a+5*b+seed)%(seed+3))!==0;
 const g=grid(m,q,R);
 for(const x of words(B,q)){
 let n=0;for(const y of words(B,m-q)){const v=[...x,...y];if(range(m).every(i=>range(m).every(j=>R(i,j,v[i],v[j]))))n++}
 A(g(x)===n);gridChecks++;
 }
}
let wireChecks=0;
for(let N=1;N<=3;N++)for(let w=0;w<=2;w++)for(let delta=0;delta<N;delta++){
 const q=N*w;let actual=0;
 for(const u of words(B,2*q)){
 if(range(N).every(j=>range(w).every(l=>u[q+j*w+l]===u[((j+delta)%N)*w+l])))actual++
 }
 A(actual===2**q);wireChecks++;
}
console.log({pairTrials,pairAccept,outputChecks,gridChecks,edgeAssignments,wireChecks});
```
Observed: 3,145,728 transcript assignments, 2,304 accepted (equal exactly to the original input transcripts), 3,072 output/verdict comparisons including nonconstant output strings; 416 grid contractions over 265,360 internal edge-assignment terms; 18 exact wire-cardinality checks. The even-parity counterexample was verified. No probabilistic errors or unstated precision assumptions.

## 6. Next task
Compile pair closure, exact planar grid count, node exponent grouping/price bounds and ribbon genus independently reconstructed. New sharpened exact grid vertex bound and wire multiplicity bound; no altered candidate proof premise. Still open independently: PatchReplacement.FormsDiscs.exists_discModel full certification/size/price interface (256–318, especially existence-of-certified-disc bounds and form of weighted substitution); Gluing.formsMaps_glued and partitionFunction_glued, periodic site/cap interface, complete diagonal contradiction and analytic limits. Retain audit 041 geometric approximation/first-minima dependency. No kernel run, no independent non-tree seed, ERH or BSD conclusion, and no decisive global mathematical gap proved.
