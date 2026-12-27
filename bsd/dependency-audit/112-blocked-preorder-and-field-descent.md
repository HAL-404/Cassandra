# 112 — AH blocked preorder, field descent and spectral extension

2026-12-27 Central. Started at HEAD 0b9030afd2de36e8980ae39ec9bcbfe9a28bdfd1; read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, current log dab73f942f9faa8e480413303e9e54f8f58d1831, audit 111 (7072001caf4bba97a28768a7ce1dab955b43acb4) and audit 010 §1. Audit 010 already establishes the cut-rank obstruction and rational unblocked asymptotic order; this audit checks the stronger prescribed-seed condition, field projection, and extension of spectra.

Candidate [AH] *Adelic comparison for tensors and Hodge filtrations*, dated Dec 11 2026, source revision 25d68c071b4859f800ddbe07a3d51f37830104d2, blob c9f3e651efefe398c041b98ee0825b394d040f81, https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex lines 561–598 (blocked definition and rounding), 599–682 (Apreorder), 683–749 (Acomparison). [AR] same revision, *Arithmetic tensor geometry*, blob 0a77d073455e0aad605714aed0fc009598b633a6, https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex lines 922–1098 (dyadic comparison). Uploaded BSD PDF SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked; pp.11–12 restriction-family dependency [66,67]. Dated before Dec 19 but treated as candidate sources, not established historical baseline.

Established literature rechecked: Wigderson–Zuiddam, *Asymptotic spectra: theory, applications and extensions* (2025), https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf, Definitions 2.3–2.4 pp.19–20, 3.1 pp.32–33, 3.20 and Theorem 3.22 pp.38–39. Nonzero semiring convention; hypotheses ordinary integer order, projection a<=a+b, and for each a, 1<=a<=m for some integer m. Theorem concludes asymptotic comparison, not a priori the blocked test. MIT 18.785 Fall 2021 lecture 1, Def.1.26/Prop.1.28 p.8, https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/lecturenotes1.pdf: O_K is a full integer lattice and rational integral elements are integers. MIT 18.786 Spring 2010 lecture 8 p.1, https://ocw.mit.edu/courses/18-786-topics-in-algebraic-number-theory-spring-2010/922977f0a10ae5c9b8ffa822e18bdecd_MIT18_786S10_lec8.pdf: archimedean Minkowski decomposition and lattice framework. No baseline-date change. Natural logs for rates unless log2 specified.

## 1. Precision and semiring operations

Fix a finite number p>=2 of tensor parties, number field K, O=O_K, integral representatives. X preceq Y means for every c>=1 integer, eps>0, b>=1 integer and all sufficiently large n, uniformly over partitions into seeds of size <=b, an equality X^n=P+G+L: G has entries in 2^(cn)O, L at each arch embedding has max norm <=2^(-cn), P sum of <=exp(eps n) terms. Each term has integral maps on bounded blocks coarsening the seed partition and one O[1/2] scalar of arch sizes exp(O(n)) and denominator dividing 2^O(n). The bounds and finite lists depend on parameters, not n or seeds.

Rounding lemma: choose an integral Z-basis v_i of O; its images form a real basis of the Minkowski space. For scalar target a (in K, or a tuple at all arch places with conjugation compatibility), nearest integer coordinate rounding on 2^(-kn)O gives error <=C_K 2^(-kn) at all embeddings. If at most exp(A n) terms have unscaled output entries <=exp(B n), total low-error change <=C_K exp((A+B)n)2^(-kn). Choose k>(A+B)/ln2+c+2; this is <=2^(-(c+1)n) for sufficiently large n. The original G is untouched. Integral block maps can be obtained from fixed K-linear maps by clearing fixed integer denominators and collecting inverted denominators in the scalar; with at most n blocks the scalar has exp(O(n)) arch size since the finite list is fixed. Rounding scalars last therefore gives exactly AH's format even if initial denominator was not dyadic. This does not claim that a rational map applied to G preserves integrality before clearing.

Reflexivity uses identity maps separately on seeds. Exact restriction uses each fixed one-copy map tensored within seed blocks and rounding as above (G=0). Thus mutual exact restriction allows representative changes by transitivity. For X preceq Y preceq Z, fix outer test eps/2, c+1, seed cap b. Its scalar denominators divide 2^(Dn) uniformly for a fixed integer D; its absolute amplification summed over all outer terms is <=2^(An) for fixed integer A: finite maps, bounded block lengths, fixed input dimensions raised to n, and number of terms all have exponential bounds. For each outer term take its blocks as seeds in the inner test at eps/2, precision c'=c+max(A,D)+2, with seed cap the outer block bound. This is legal uniformly by the inner quantifiers. Inner G stays in 2^(cn)O after each scalar and integral map operation, and sums preserve divisibility. Inner L summed after outer maps <=2^(- (c+2)n), absorbed along with outer L<=2^(-(c+1)n). Each inner block is a union of outer blocks; compose its inner map with tensor product of contained outer maps. This yields a uniformly bounded block and finite list, since each component list and possible small partitions are finite. Scalars multiply, rates add, no arbitrary overlay of partitions. Tensoring with integral fixed tensor U replaces blocks by product maps with identities and tensors G,L with U^n; increase c by ceil(log2 max(1,||U||_infty))+1. Merging parties tensors their local maps; adding trivial party uses identity. A singleton is just a vector up to nonzero exact restriction; append dummy party if needed.

Zero supply cannot produce nonzero integral X: P=0, choose nonzero entry x and a positive c with 2^c>max_sigma |sigma(x)|+1. Then x^n-G=L is an algebraic integer uniformly smaller than one at all embeddings, so zero by norm. But x^n=G in 2^(cn)O would make nonzero x^n/2^(cn) an algebraic integer uniformly smaller than one too, impossible. Zero target is trivial.

## 2. Direct sum: simultaneous count patterns (new seed argument)

Suppose Y!=0, X preceq Y and Z integral. For eps,c,b, choose fixed d>=b with ln(3d+1)/d<eps/4. Accumulate consecutive seeds (in arbitrary fixed ordering) into groups until size >=d. Each then has size <d+b; append a final group of size <d to predecessor. For n>=d group sizes in [d,3d], g<=n/d; every group is union of original seeds. For binary summand words w on n positions, count active X or Y positions in each group; pattern k=(k_1,...,k_g), j=sum k_i. Number of patterns <=(3d+1)^g<exp(eps n/4). One pattern can contain exponentially many words, so separate terms per word are prohibited.

If j>=theta n with fixed theta>0, identify the j active positions canonically by group order and increasing position within each group. The positive k_i define the seed partition of these canonical j positions, cap 3d, independent of the word. Apply the test at j with eps/4, precision C chosen so theta C>=c+2+ceil(log2 max(1, ||Z||_infty)). Here ||Z||_infty is the maximum entry magnitude over all arch places; if Z=0 use 1. This is uniform for j>=theta n large. Each inner block contains whole nonempty active-group seeds; replace that block by union of the full original groups. Its size <=3d times the active block size; empty groups retained as independent blocks. The outer partition thus coarsens every original seed. On each lifted block, define maps on every tag-word input component whose group counts equal its portion of the pattern: move the active factors into canonical order, apply inner map, identity on all Z factors, undo permutation and preserve tags. Set all other input components to zero. All maps integral; there are finitely many possibilities since bounds, maps and group lengths are fixed. In the tensor power of the direct sum all parties have aligned input tags; the maps preserve tags, so no cross-word output. Since scalar is chosen by the canonical j-test, it is common to all words in this pattern; no per-word scalars are needed. The output approximates precisely the desired target on those words, zero elsewhere. High error G tensored with integral Z is divisible by 2^(Cj), low at most 2^(-Cj) max(1,||Z||_infty)^n <=2^(-(c+2)n). Different patterns occupy disjoint output word blocks, so exact errors can be assembled by blocks without multiplying their entrywise sizes by number of patterns.

If j<theta n, express X as fixed sum of r>=1 terms each a scalar in K times an integral restriction of Y: choose a nonzero entry y of Y, extract with coordinate maps and route to each coordinate of X, scalar x_i/y. This works even when no primitive integral representative of Y has unit entry. Its j-fold expansion (r^j terms) gives each word exactly, simultaneous maps as before using canonical order within each group and the scalar product determined by the ordered j choices. No required divisibility loss (G=0 in this part). Blocks can be the groups. Choose theta so theta ln r<eps/4 (r=1 arbitrary positive theta<=1). Clear denominators if needed, then round scalars globally only after assembling P. Every unscaled term has exp(O(n)) arch bound by finite maps; all original scalar sizes and denominators are exp(O(n)); rounding lemma supplies global error <=2^(-(c+1)n) even if disjoint support were ignored. If j=0, use identities and scalar 1, and the empty product convention. Total terms <=exp(eps n/4)*max(exp(eps j/4),r^j)<=exp(eps n/2) before rounding, hence within budget. Original high error unaffected and total L<=2^(-cn). This is an all-large-n test, arbitrary seeds, not just a comparison on singleton seeds. By transitivity and compatibility with addition/multiplication by fixed factors, this proves all semiring relations among nonzero tensors.

## 3. Rational descent without assuming an integral field retraction

Suppose rational integral representatives X,Y satisfy blocked comparison over K. Write D=[K:Q]. The element 1 of O is primitive as an integer vector: if its coordinates had gcd m>1 then 1/m would be rational integral, impossible. Extend 1 to an integral basis beta_1=1,...,beta_D using unimodular integer elementary operations. Denote by pi the first Q-coordinate, so pi(1)=1, pi(O) subset Z, pi(O[1/2]) subset Z[1/2]. Pi is a linear functional, **not a ring homomorphism**. Its real extension to Minkowski space has finite norm C_pi (fixed basis, all embeddings), hence applying it entrywise to G,L preserves high divisibility and loses only factor C_pi in low precision. Increase requested c by ceil(log2 max(1,C_pi))+1. Since X^n rational, pi fixes it.

For each original comparator term combine all block maps at each party (permutations allowed), absorb its dyadic O scalar into the first party map, and write that party's map and all other maps as sum_i beta_i M_(party,i), with dyadic rational coordinate maps. The global rational target coefficient is
   pi((tensor_party M_party)Y^n)
   = sum_(i_1,...,i_p) pi(beta_i1 ... beta_ip) (tensor_party M_(party,i_party))Y^n.
Here notation M_party on left denotes original K map. Identity follows by expanding multilinear products and using that Y^n is rational; applying pi to maps separately would in general fail. All structure constants pi(beta_i1...beta_ip) are fixed integers and can be absorbed into first rational map. Each party coordinate has dyadic denominator dividing 2^O(n), since originally only one scalar has such denominator and all blocks are integral. Arch magnitude exp(O(n)) follows from fixed basis norm and integral finite block maps, including permutations. Thus each original term produces at most D^p rational restrictions with exponential heights. For fixed p,D this factor is constant; take initial rate eps ln2/2 when the desired AR bound is 2^(eps n) to absorb it. A sum of restrictions is one restriction of the direct sum of that many copies (concatenate each local map along its input summands; matching copy tags avoid cross terms). Hence AH comparison implies AR rational modular comparison. No claim that this projected comparator is itself blocked over Q, or that rational modular comparison implies blocked comparison.

In particular if natural-number diagonal I_R preceq I_r over K, rational descent and the cut-rank proof of audit 010 §1 force R<=r (take any nontrivial cut). Conversely exact restriction gives comparison in that order. This establishes numerical-order premise without assuming Acomparison or AR Euclidean existence.

## 4. Saturation: exact seed batching and two-error ledger

On nonzero classes the verified preorder satisfies WZ Def.2.4: integer order by §3, projection onto summand exact, 1<=T<=m by coordinate extraction from T and expression of T as a sum of at most its number of entries rank-one tensors. Consequently WZ Theorem 3.22 implies if phi(X)<=phi(Y) for every blocked-monotone homomorphism then X^J preceq l_J Y^J with l_J positive integer and ln l_J=o(J). Fix original eps,c,b. Choose one J with ln(l_J)/J<eps/4. (If J=1 the argument still works.)

Sort original seeds by size s∈[1,b]; within each size class form batches of J seeds. Each batch is an s-by-J array of positions; use its s rows (the i-th position from each of J seeds) as macro-units of J positions, and those s rows together as one macro-seed. Each macro-seed thus contains whole original seeds even though a single macro-unit need not. At most J-1 original seeds per size are left, so remainder r <=(J-1)b(b+1)/2=:R. No original seed is split between batches and remainder. With t=(n-r)/J, use X^J preceq l_J Y^J on macro-units at seed cap b, rate eta=eps J/4, precision C=cJ+1, or any larger fixed integer. Its blocks lift to unions of entire batches and are uniformly bounded in original positions. Expand the l_J summand choices per macro-unit: for each of l_J^t words, restrict the integral maps to those input summands, keeping scalar unchanged. This replaces one restriction from the direct-sum supply by l_J^t restrictions from Y^(Jt). Original scalar and two errors are untouched by this exact expansion, and maps remain finite on bounded macro-blocks. Term rate exp(eta t) l_J^t <=exp(eps Jt/2). The naive idea of batching arbitrary consecutive J positions and prescribing singleton macro-seeds can split the original seeds; e.g. {0,2},{1,3} and units {0,1},{2,3}.

Tensor the macro equality with actual integral X^r on leftover seeds. High error remains divisible by 2^(Ct) and Ct>=cn for t>=cR. Let M=max(1,||X||_infty), low error <=2^(-Ct) M^R <=2^(-(cn+1)) once t>= cR+1+R log2 M. For each original leftover seed use the exact scalar-weighted elemental representation from §2, product across these seeds. At most r0^R extra terms if r0 is the fixed per-copy number of restrictions, with fixed bound s<=b. Clear scalar denominators and round after forming final P as in §1, with low-error allowance 2^(-(cn+1)); high error remains unchanged. Term count <=r0^R exp(eps Jt/2)<=exp(eps n) eventually. All bounds uniform in seeds, t tends to infinity with n, not merely a subsequence; scalar denominator, map list and dimensions as required. Thus the asymptotic preorder equals the blocked preorder, and Acomparison's iff follows (zero cases §1). No Euclidean modular plane is used.

## 5. Alternative finite-test proof of extension of rational modular points

The source invokes lattice Stone–Weierstrass. We can avoid it entirely by a direct strict-separation construction, closely related to audit 111 but now for field extension. Let S_K be the compact blocked spectrum (closed equations of unital homomorphism and fixed-pair order inequalities in product of compact intervals [1,rank(T)] for nonzero tensors). Nonempty by WZ and the verified Strassen hypotheses, or cut-rank monotonicity (audit 010/field projection, with ranks invariant under extension). Its image under restriction to all rational tensor coordinates is compact. A rational modular point psi is monotone for rational unblocked comparison; do not assume every restriction of a K-point is monotone for that stronger Q comparison. Only individual rational values are needed.

If psi is outside the compact image, there are finitely many nonzero rational tests U_1,...,U_s and sigma>0 such that for each phi in S_K a test has phi(U_i)/psi(U_i)>=1+sigma or inverse >=1+sigma. This follows from product topology/finite intersection and continuity of logarithms on [1,rank(T)]. Let f=psi on tests and their products. Choose integer e with (1+sigma)^e>4s; T=product_i U_i^e, and T_j (2s variants) drop or double one power. Choose r>4s max_j f(T)/f(T_j), then each open interval (r f(T)/(4s f(T_j)),r f(T)/(2s f(T_j))) contains a positive integer r_j. C=rT and D=directsum_j r_j T_j are rational tensors. For every K modular point some r_j phi(T_j)>r phi(T), hence phi(D)>phi(C). But psi(D)<2s*r f(T)/(2s)=psi(C). By §4, C preceq D over K, so §3 gives C preceq_M D over Q, violating psi's monotonicity. Therefore psi is in the compact image. This proof uses no density theorem, no finite-list extension compatibility assumption, no division by a zero spectral value. Combined with audit 111's separate finite-list compactness, it supplies the field-extension component of Aplane.

## 6. Exact finite checks

Python 3 standard library; all computations exact. Exhaustive small seed partitions (n<=7, max size 3), binary word assignments and batching, plus exact dyadic coordinate projection in Q(sqrt5), beta=(1,(1+sqrt5)/2). The latter is a toy arithmetic ring calculation, not a test of the infinite comparator. Checks for lifted block size and tag/order coherence; the proof above covers all coarsenings, not only the tested ones.

```python
from itertools import product
from collections import defaultdict
from fractions import Fraction as Q
from random import Random
from math import prod
def parts(n):
    if n==0:
        yield ()
        return
    for p in parts(n-1):
        yield p+((n-1,),)
        for i,s in enumerate(p):
            yield p[:i]+(s+(n-1,),)+p[i+1:]
def groups(p,d):
    out=[]; buf=()
    for s in p:
        buf+=s
        if len(buf)>=d:out.append(buf);buf=()
    if buf:
        if out:out[-1]+=buf
        else:out.append(buf)
    return tuple(out)
def coarsens(q,p):
    return all(any(set(s)<=set(t) for t in q) for s in p)
partcases=wordcases=batchcases=0
for n in range(1,8):
    for p in parts(n):
        if max(map(len,p))>3:continue
        for d in (3,4):
            g=groups(p,d)
            assert coarsens(g,p)
            if n>=d:
                assert all(d<=len(s)<=3*d for s in g)
                assert len(g)*d<=n
            buckets=defaultdict(list)
            for w in product((0,1),repeat=n):
                active=[tuple(i for i in s if w[i]) for s in g]
                pat=tuple(map(len,active))
                # Canonical positions grouped by count; tags recover original positions.
                order=tuple(i for s in active for i in sorted(s))
                assert len(order)==sum(pat) and set(order)=={i for i in range(n) if w[i]}
                buckets[pat].append(order)
                wordcases+=1
            assert len(buckets)==prod(len(s)+1 for s in g)
            for pat in buckets:
                # Coarsen all nonempty active-group seeds into one macroblock.
                # Lift to entire groups and retain empty groups separately.
                lifted=tuple(i for s,k in zip(g,pat) if k for i in s)
                q=tuple(s for s,k in zip(g,pat) if not k)
                if lifted:q+=(lifted,)
                assert coarsens(q,p)
                assert len(lifted)<=3*d*sum(pat)
            partcases+=1
        for J in (2,3,4):
            by=defaultdict(list)
            for s in p:by[len(s)].append(s)
            batches=[];rest=[]
            for s,ss in by.items():
                k=len(ss)//J*J
                for a in range(0,k,J):
                    block=ss[a:a+J]
                    units=tuple(tuple(t[i] for t in block) for i in range(s))
                    assert all(len(u)==J for u in units)
                    batches.append(tuple(i for u in units for i in u))
                rest+=ss[k:]
            q=tuple(batches+rest)
            assert sorted(i for s in q for i in s)==list(range(n))
            assert coarsens(q,p)
            assert sum(map(len,rest))<=(J-1)*3*4//2
            batchcases+=1
assert not coarsens(((0,1),(2,3)),((0,2),(1,3)))
# Q(sqrt(5)), integral basis 1,w with w^2=w+1.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c+b*d,a*d+b*c+b*d)
def sm(xs):
    s=(Q(0),Q(0))
    for x in xs:s=add(s,x)
    return s
def kronprod(xs):
    a=(Q(1),Q(0))
    for x in xs:a=mul(a,x)
    return a
basis=((Q(1),Q(0)),(Q(0),Q(1)))
rng=Random(112)
def elem():return tuple(Q(rng.randint(-5,5),2**rng.randrange(5)) for _ in range(2))
projection=0
for h in (2,3,4):
    for _ in range(200):
        a=[elem() for i in range(h)]
        # A typical sum over input coordinates: integer vector tensor coefficients.
        items=[([elem() for i in range(h)],rng.randrange(-5,6)) for j in range(4)]
        direct=sm((c*z[0],c*z[1]) for v,c in items for z in [kronprod(v)])
        result=sum(kronprod([basis[i] for i in I])[0]*
                   sum(c*prod(v[j][i] for j,i in enumerate(I)) for v,c in items)
                   for I in product(range(2),repeat=h))
        assert direct[0]==result
        # dyadic scalar absorbs into first map, no denominator beyond product.
        scalar=elem()
        assert mul(scalar,kronprod(a))==kronprod([mul(scalar,a[0])]+a[1:])
        projection+=1
print(partcases,wordcases,batchcases,projection)
```

Output: 1772 191652 2658 600. Passed 1,772 grouping cases, 191,652 word canonical-index cases, 2,658 macro-batch cases, and 600 dyadic projection identities (plus the explicit naive-batching counterexample). No rounding; no external cryptographic targets. No Lean kernel run.

## Status and next obligation

Apreorder and Acomparison reconstructed on their defined finite-party tensor semirings using the historical Strassen theorem and elementary number-field lattice facts. They need not remain independent unexplained premises of audit 111; this closes the stated comparator implication, not the construction of a rational modular plane or the underlying ordinary tensor geometry. Aplane, Asquare, Aheight chain remain conditional on the still-unverified rational AR plane and ordinary geometric inputs, and audit 105's AR seed bridge remains open. Next: [ET] *Euclidean geometry in the asymptotic spectrum of tensors* pinned prices.tex lines 239–271 ordinary field-extension descent (audit 014 explicitly left open); determine whether extension is actually used in the fixed-number-field geometry, then revisit remaining AR Theorem 5.8 flat-dimension induction and source-to-seed match. Review prior audits before repeating. No decisive global gap or independent BSD/ERH/SA proof.
