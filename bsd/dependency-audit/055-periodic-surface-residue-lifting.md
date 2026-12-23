# Audit 055 — periodic surface realization, residue lifting, and total site caps

Date: 2026-12-23 (America/Chicago). Continues [054](054-gluing-disc-configurations.md), specifically `NodeSurface.exists_isSurface_of_discModel` 136–212. Finite paper reconstruction, relative to the ribbon genus and gluing lemmas of 052/054. No Lean kernel recheck or claim of global BSD, ERH or seed verification.

## 1. Source lock and baseline

Candidate dependency: public `lsernau/abc-lean` commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
- [NodeSurface.lean 112–212](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/NodeSurface.lean#L112-L212), blob `6a7b9b8987b8afe34f98cb0d86a1689b0e2f371e` (also inspected ribbons at 45–110).
- [Diagonalization/Defs.lean 69–207](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/Defs.lean#L69-L207), blob `a4b1ea0784e263d893b8d368a3b033582c187a86`, in particular read_prod_eq 100–114, periodic data/caps.
- [VertexReduction/Defs.lean 80–158](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Defs.lean#L80-L158), blob `fd15d89ea6a834035d1ddd290141ca0ea0b043e1`; [Weight.lean 35–113](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Weight.lean#L35-L113), blob `e4cb8733c8bc72bbeb2161292597123db9e2fb42`; [Circuit/Local.lean 28](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Local.lean#L28), blob `d0c6d7430cfbff1e67318ce1bdffa8e1c0dcdfe4`.
- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf*, SHA-256 rechecked `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. This is an upstream combinatorial dependency, not a new manuscript-level implication.

Historical background (pre-2026-12-19), not a source of the new candidate result: Cornell CS3410, Spring 2014, [Numbers and Arithmetic I, slide 34](https://www.cs.cornell.edu/courses/cs3410/2014sp/lecture/03-numbers-and-arithmetic-i-notes.pdf#page=34), gives the signed representative interval for two's complement and addition in the residue ring. Independently derive the bound needed here below. The historical baseline is unmodified.

## 2. Exact input and translation / tile indexing

Let J=Z/(2^k), rho>0 own bits/channels, w bits per word, t>0, t^4<=k, c and v natural. DiscModel has q=e+1 legs, |I| private names, degree<=4, |I|+q<=2^t, site count <=2^floor(t^4/4), integer vector tau(s) of c+2 coordinates, |tau_i(s)|<=2^t, price tau_0+tau_1>=2t^4, and FormsDiscs. The theorem uses a ribbon-order epsilon independent of the displacement delta and D, from 052, root leg 0 an own bit. Its cardinality q=rho+2rho*w follows from the disjoint leg alphabet.

Since t<=t^4<=k, rho*w+|I| <=q+|I|<=2^t<=2^k, so an injective numbering of wire components and private names into J exists. This is an injection of two disjoint alphabets, not identification of equal numeric indices. A translated edge keeps its kind, orientation, fixed edge-number and datum and adds j only to the node coordinate modulo 2^k. Explicitly, a private edge or sent wire at node 0 has node coordinate 0, received wire delta(channel), own leg 0. Translating them gives respectively j,j,j+delta,j, exactly the glued maps of node j; the same holds for the outer end by flip. This proves moved in 154–158, including arbitrary offsets and self wires.

Filter the original sites to those with leg data in the range of constantString, yielding finite T. By 054, every site in a configuration at bit-valued legs is retained and the restricted model still satisfies FormsDiscs. A row stores ordered list of <=4 translated-from-zero letters and signed exponent residues, one row per site of T. Because FormsDiscs excludes empty site lists, each genuine row is nonblank. There are <=2^floor(t^4/4)<=2^(t^4) available indices; choose an injection of site indices into Z/(2^(t^4)), fill unused rows with empty lists and zero code. Nonblank row indices are exactly the image and form a bijection with T. This is crucial: even equal row contents need not be identified, so no partition-function multiplicities are lost. The general row lemma 116–127 needs nonempty rows and a finite index set, not distinct content.

The resulting periodic model Q has sites J×Tile. Its local lists at j are translates of those at zero, giving an indexed model isomorphism with glued copies of the restricted disc model. In particular, it has the same pairing relation for every boundary datum, not just the padded-bit input. 052 (ribbon genus) and 054 (gluing preserving FormsMaps) give the first field of IsSurface, algebraic genus <=2^k rho. No equality to classical topological genus is introduced here. No extra assumption on input-code injectivity is needed at this step: both expressions use the same inputBits function; later decoding of full inputs is separate.

## 3. Exact signed-residue recovery; sharpened width

For b>=1, let M=2^b and define lift(r)=r if 0<=r<M/2 and r-M otherwise for 0<=r<M. It is the unique representative of residue r in [-M/2,M/2-1]. Thus lift(S mod M)=S whenever |S|<M/2. The strict upper inequality matters; at S=M/2 the result is -M/2, though both are congruent.

For read_prod_eq, K is any finite set with N=|K|<=2^(2k), integer vectors tau(s), |tau_i(s)|<=2^k. The aggregate S_i=sum_s tau_i(s) satisfies the **sharper** bound |S_i|<=2^(3k) by triangle inequality (this is also the source prose's estimate; the proof's 2^(4k) is safe but looser). Code addition is coordinatewise modulo M, so it yields S_i mod M, regardless of intermediate wrap. With source b=4k+2, M/2=2^(4k+1)>2^(3k) for every k>=0, including empty K. No overflow error remains upon final signed recovery.

**Alternative exact width under the theorem's numeric hypotheses:** b'=3k+2 suffices, hence k fewer bits per coordinate for k>0. It is minimal for recovering *all* integers under the abstract cardinality and coordinate bounds in two's complement: choose 2^(2k) entries each 2^k to reach S=2^(3k); at width 3k+1 it lifts to -S. For the actual Weight.read identity this can cause failure too: k=1, four single-coordinate terms with exponent 2, cap 8, give actual reading 1/256, but with width 4 (=3k+1) the lift is -8, an integer coefficient reading zero. The original source width is correct. This counterexample concerns an attempted smaller generic width, not an instantiated DiscModel or a defect in source.

A still tighter sufficient width applies to the periodic-disc construction: |K| <= |J| |Tile| <=2^(k+floor(t^4/4)), not just 2^(2k). Per-coordinate summands are <=2^t, so |S_i|<=2^(k+floor(t^4/4)+t). Therefore b_disc=k+floor(t^4/4)+t+2 suffices. By t<=k and floor(t^4/4)<=k, b_disc<=3k+2. This is a paper-level alternative local encoding; neither changing downstream circuit assumptions nor claiming minimal width over actual configurations. Source 4k+2 remains used.

For monomial weight term(tau)=(-2)^(-tau_0) X^tau, the product over K equals term(S) because integer powers of a nonzero base and exponents add. This holds for signed exponents and empty product. Applying Weight.read cap to the recovered monomial gives exactly the same class in R/Z as direct formal multiplication, as stated in read_prod_eq 100–114. The equality is of group elements, error zero, not an approximation; no real floating exponentiation is needed in the finite rational experiments.

## 4. Site cap and the order of evaluation

For Q.weight(kappa,K), represent each selected site by its original retained index. The general cardinality bound for any finite subset of Q.Site (not just a paired configuration) is <=2^(k+floor(t^4/4))<=2^(2k); t<=k bounds exponents by 2^k. Thus section 3 applies *before* using capped, so there is no circular dependence on the desired cardinal bound. For kappa=caps(t,V,cap) with V=2^k v, first two coordinates are t^4 V. If the resulting modular reading is nonzero then S_i<=kappa_i for all i; failure of any cap would force zero. But site cost summed yields 2t^4 |K| <= S_0+S_1 <=2t^4 V. Divide by 2t^4>0 to obtain |K|<=V. This establishes IsSurface.capped for all K, including unpaired K. The converse does not hold: an in-cap integer coefficient also vanishes modulo one. There is one total site budget over all nodes; source does not apply v to each copy independently.

Precisely, let read_kappa be the additive map from the ring of real Laurent polynomials to R/Z that sums coefficients at exponent vectors componentwise <=kappa, then reduces modulo integers. It is additive since selection of exponent coordinates is a linear sum on finite supports and quotient projection additive. It need not be multiplicative. Hence let Z be the formal (unread) glued partition sum. For each K, section 3 gives Q.weight(kappa,K)=read_kappa(product of entries). By finite additivity, Q.valueModOne=read_kappa(Z). Apply the glued-configuration bijection 054 in the Laurent polynomial ring (not in R/Z), then identify the retained-disc values with original D values. Finally use additivity on the finite bit-assignment sum:
    
    Q.valueModOne(kappa,x)
       = read_kappa(sum_{u agrees} product_j D.value(u_j ∘ epsilon))
       = sum_{u agrees} read_kappa(product_j D.value(u_j ∘ epsilon)).

The last read is exactly DiscModel.valueModOne(cap,V,u·∘epsilon) by definition (VertexReduction/Defs 149–158). Reindex J by Fin(2^k). This reconstructs all statements of NodeSurface 136–212 conditional only on earlier finite topology/gluing ingredients; no limiting exchange, uniform error, or unresolved positivity premise in this increment.

Two order-of-operations warnings and exact examples:
- Reducing individual coefficients modulo 1 before multiplying is not well-defined as an operation on R/Z: a term with q=0 and coefficient 1 reads as zero, but multiplied in the ring by the q=1 term, the result reads as 1/2 (cap 2 on one coordinate). Thus multiplying representatives of individually read terms can give zero rather than 1/2.
- Applying caps to each factor is not generally valid with signed counters: exponents 3 and -2, cap 1, first factor excluded; product exponent 1 survives and reads 1/2. The second factor alone also reads zero because its coefficient is an integer. This shows why truncation or modular reduction cannot precede formal multiplication. Neither example is a counterexample to the source, which reads after the product.

## 5. Exact finite reproducibility

Python 3 standard library; no external packages. Exhaustively test full generic signed interval at k=0..4; coordinate-wise modular reading for pairs of signed vectors; budget implications with signed prices; translation of all four edge types; duplicate-row content indexing; alternative width inequalities; and actual one-leg, one-site disc monomial checks (t=1, rho=1,w=0, q=chi=1, one fixed boundary bit, exactly one site per node; at total budget V>=2^k the unique global configuration reads 2^(-2^k) since 2^k is even, else 0). The latter tests total-budget expression, including nonmultiples of 2^k; those nonmultiples are not parameters of NodeSurface's surface statement. Toy price experiments are numeric implications, not claimed full DiscModels.

```python
from itertools import product
from collections import Counter
from fractions import Fraction
C=Counter()
def signed(z,b):
    m=1<<b
    r=z%m
    return r-m if r>=m//2 else r
def read(tau,cap):
    if any(a>b for a,b in zip(tau,cap)): return Fraction(0)
    q=tau[0]
    return ((Fraction(-2)**(-q))%1)
# Entire attainable interval for generic read_prod_eq at small k.
for k in range(5):
    B=1<<(3*k)
    for z in range(-B,B+1):
        assert signed(z,4*k+2)==signed(z,3*k+2)==z
        C["signed interval points"]+=1
    assert signed(B,3*k+1)==-B
    C["sharp generic overflow witnesses"]+=1
# Exact sums and cap reading for two 2-coordinate terms, k=2.
vectors=list(product(range(-4,5),repeat=2))
for a,b in product(vectors,repeat=2):
    t=tuple(x+y for x,y in zip(a,b))
    for cap in [(0,0),(1,3),(3,1),(4,4),(8,8)]:
        mod=1<<8 # generous for this experiment, not source's 4k+2
        r=tuple(signed((x%mod+y%mod)%mod,8) for x,y in zip(a,b))
        assert r==t and read(r,cap)==read(t,cap)
        C["two-vector reading checks"]+=1
# Exact implication: nonzero read implies number of paid factors <= budget.
# Toy price 2, allowed signed exponents of abs <= 3; NOT a claim of a full disc model.
paid=[v for v in product(range(-3,4),repeat=2) if sum(v)>=2]
for n in range(4):
    for vs in product(paid,repeat=n):
        s=tuple(map(sum,zip(*vs))) if vs else (0,0)
        for V in range(5):
            r=read(s,(V,V))
            if r: assert n<=V
            if n>V: assert not r
            C["site-budget checks"]+=1
# Translation of (kind, node coordinate, fixed index, direction, data)
for k in range(1,5):
    m=1<<k
    for delta,j,h,b in product(range(m),range(m),range(m),range(2)):
        for typ in ("own","private","send","recv"):
            def gl(j):
                return ("leg" if typ=="own" else "inner",
                        (j+(delta if typ=="recv" else 0))%m,
                        {"own":0,"private":1,"send":2,"recv":2}[typ],
                        b^(typ=="recv"),1)
            def move(p,h):
                tag,node,a,b,d=p
                return tag,(node+h)%m,a,b,d
            assert move(gl(j),h)==gl((j+h)%m)
            C["translation checks"]+=1
# Distinct row indices preserve even identical contents.
rows=[(("leg0",), (1,1)), (("leg0",),(1,1)), (("leg1",),(2,0))]
table={i:row for i,row in zip((0,2,3),rows)}
full=[table.get(i,((),(0,0))) for i in range(4)]
assert [full[i] for i in range(4) if full[i][0]]==rows
C["duplicate row test"]+=1
# Tighter per-disc width bound via exponent inequalities, without materialising model.
for t in range(1,33):
    for k in [t**4,t**4+1,2*t**4]:
        e=k+t**4//4+t
        assert e>=0 and e<=3*k and e<t**4+2*k+1
        C["disc width inequalities"]+=1
# Specific reading failures: positive sign wrap, early read/product, early cap.
assert read((8,), (8,))==Fraction(1,256) and read((signed(8,4),),(8,))==0
assert read((0,), (2,))*read((1,), (2,))==0!=read((1,), (2,))
assert read((3,), (1,))==0 and read((-2,), (1,))==0 and read((1,), (1,))==Fraction(1,2)
C["reading counterexamples"]+=3
# Site budget is one total: t=1, two copies of a one-leg one-site disc q=chi=1.
# The only global configuration contains the two sites; V is total budget.
for k in range(1,5):
    n=1<<k
    tau=(n,n)
    for budget in [n-1,n,n+1]:
        r=read(tau,(budget,budget))
        assert r==(Fraction(1,2**n) if budget>=n else 0)
        C["actual one-tile disc examples"]+=1
print(dict(C))
```

Executed output:
```
{'signed interval points': 9367, 'sharp generic overflow witnesses': 5, 'two-vector reading checks': 32805, 'site-budget checks': 18080, 'translation checks': 37440, 'duplicate row test': 1, 'disc width inequalities': 96, 'reading counterexamples': 3, 'actual one-tile disc examples': 12}
```
Exact arithmetic, no rounding; proofs establish general statements separate from empirical checks. No Lean/lake available in this session.

## 6. Handoff

Periodic site indexing, translation, restricted boundary data, exact modular residue lifting, total cap, and read-after-gluing identity reconstructed. The general signed width can be improved on paper but no formal source or downstream evaluator changed. Next uncompleted obligations: NodeSurface.exists_eq_sum_valueModOne (298–365) and exists_isSurface_of_isLocalValue (367 onward): inspect local guess-to-disc realization hypotheses, global vertex reduction scale assumptions, uniform approximation over the exponentially many bit assignments, and the diagonal error transfer. Audit 041 geometric approximation/first-minima dependency remains open; no decisive global mathematical gap demonstrated, and BSD, ERH and the non-tree seed are not independently established. No public publication or paid services.
