# 111 — AH midpoint insertion: integral blocked descent and minimal modular plane

2026-12-27 (Central). Read charter blob 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log e1bd86659f1b0030bc5a4460252e0b3c86483789 and audit 110 blob 293be7b0f5e43ce3c922c420cd9e39667de4325a at HEAD 08f19dfd952329efcf3451d0e66afb9d641a5277. Read earlier audit 014, especially §4: rational modular wire elimination and error estimates already proved there; the new obligation is the stronger integral, bounded-block, prescribed-seed version over K and homogeneous minimal selection.

Candidate [AH] *Adelic comparison for tensors and Hodge filtrations*, dated Dec 11 2026, openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, source blob c9f3e651efefe398c041b98ee0825b394d040f81, https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex . Relevant: 525–560 exact spectral geometry and CN inequality; 561–598 blocked comparator; 683–749 Acomparison; 751–834 Aplane. Rechecked uploaded BSD PDF hash 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 and pp.11–12 restriction-family citations [66,67]. AH is a pre-Dec-19 dated *candidate*, not established baseline.

Historical sources: Wigderson–Zuiddam, *Asymptotic spectra: theory, applications and extensions*, 2025, §3.4, Theorem 3.22 p.39, https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf (public author-hosted text): duality applies to the asymptotic closure of a Strassen preorder, not automatically to an arbitrary preorder itself. AH Acomparison needs its separate bounded-seed saturation argument. Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature* (1999), II.1.9(1), DOI https://doi.org/10.1007/978-3-662-12494-9 (publisher metadata, full exercise not accessible here); corroborating public B. Sims, *Projection methods in geodesic metric spaces* (2013), slide 31 https://www.carmamaths.org/DRmethods/sims13-ACFFTO.pdf gives CN midpoint inequality. CN is used only for geodesic spaces; here first embed each finite ordinary spectral configuration into a CAT(0) space per AH's stated ordinary geometry input, then inherit CN for existing metric midpoints. No change to historical baseline.

## 1. New blocked elimination lemma (conditional application, exact algebra)

Let K be a number field, O its ring of integers. AH's comparison X preceq Y requires, for every c>=1, eps>0, bound b>=1, all sufficiently large n and every prescribed seed partition with sizes <=b, an equality of X^n to a sum of <=exp(eps n) terms from Y^n plus high and low errors. Each term uses a partition coarsening the seeds, fixed bounded block sizes, integral block maps from a finite list and one scalar in O[1/2] (height O(n)). High entries in 2^(cn)O, low at every arch place <=2^(-cn).

Consider old tensors with trivial z-leg, and binary wires az,bz. Let X be r direct copies of a fixed product T with equal numbers e of both wires. Y is an arbitrary finite direct sum (multiplicities allowed) of products of old tensors and u,v wires az,bz. Replace every product in both X,Y by the same old factors times ceil((u+v)/2) binary ab wires, obtaining X',Y'. Then X preceq Y implies X' preceq Y' in AH's blocked sense. This lemma does not use Acomparison, spectral geometry, or an asymptotic estimate on tensor rank.

Proof. For each target copy contract z by the O-linear row K0 that selects equality of the two bundle indices in that summand and sums the r copy tags. Entries of K0 are 0 or 1, so K0(X)=X', where "apply K0" means delete the z leg after contraction. Target dimensions at the remaining parties agree after identifying the coordinates (the ab shared index replaces the matched az,bz labels). Write D=r*2^(2e) for the dimension of z. At power n apply K0^tensor n to every term and error. Take the original test at c'=c+ceil(log2 D)+1 and the same eps,b,seeds. High error is in 2^(c'n)O, since target contraction is integral. Each low output is a sum of at most D^n old entries, so <=D^n 2^(-c'n)<=2^(-cn) at all arch places. This bound concerns only the target contraction, not the size of the pulled-back maps. The scalar outside the block product stays unchanged.

Fix one block B of size k. The restriction of K0^tensor k composed with its integral z-map is one integral row on the supply z-leg (no denominators). Expand the supply direct sum into tag words of length k, including all multiplicity tags, **inside this block**, not as separate comparison terms. All original old factors are trivial at z so on a particular word the row is a matrix M_(s,t), where s indexes the az bits and t the bz bits; let U=2^(sum u_j), V=2^(sum v_j). The word of replaced supply has R=2^(sum ceil((u_j+v_j)/2)) available shared labels, and log2 R>=min(log2 U,log2 V). No rank assumption on M is needed.

At a,b let A[x,i,s], B[y,j,t] denote original block map columns on the word; i,j are remaining old local indices (other parties untouched). If U<=V, define the replacement maps by A'[x,i,l]=A[x,i,l] and B'[y,j,l]=sum_t B[y,j,t] M_(l,t) for l<=U, zero for extra l. If V<U define A'[x,i,l]=sum_s A[x,i,s] M_(s,l), B'[y,j,l]=B[y,j,l] for l<=V, zero otherwise. In both cases they lie in O; summing over the shared wire label l reproduces the original sum over s,t exactly. The expression holds with arbitrary old tensor coefficients and maps, also when U=1 or V=1. The local input indices of replaced supply contain the same word tags and old leg indices; define each old-party map on the direct sum of word subspaces by the above formulas, mapping each into the common target output space. Only aligned word tags occur in Y'^k; hence multilinearity yields the sum of contracted original words, no cross-word terms. (Maps need not have block-diagonal *output* tags.) This is one new restriction per old block, not one per word.

Perform this independently on each original block. Their partitions are unchanged and exactly respect every prescribed seed. For a test, k is bounded uniformly and the original map list is finite; there are finitely many possible words for each k and all replacement maps are explicit integral finite sums of products of original entries and fixed 0/1 coefficients. Hence the resulting integral maps have a uniform finite list, independent of n/seeds. Same scalar and term rate, same block bound. This proves the implication with both errors and all quantifiers. Note why a global factorization of a pulled-back z row, although adequate for audit 014, would not by itself prove uniform bounded blocks.

## 2. Midpoint feasibility: eliminate even the rounding loss

Assume Acomparison (the iff for blocked monotonicity) and compact modular spectrum. For a finite old spectral space with two distinct a,b distance d, normalize on the full old list with width w>0. Call its spectral point phi0. Prescribe all old tests (trivial z leg) at phi0 values and both midpoint wires at sqrt(phi0(ab)). In particular the old shared label is prescribed exactly, so old scale w remains consistent; the new full width is w because we use scale w and a normalized spectral point on the enlarged list. A feasible new point gives the desired distances d/2 and preserves the old restriction; all old sublists inherit the values.

If no feasible point exists, compactness yields s nonzero tests including the two wires and sigma>0 with a multiplicative discrepancy >=1+sigma or its reciprocal, at each modular point. (Finite intersection property for equalities; on the compact spectrum each finite maximum of absolute log differences attains its strictly positive minimum.) Write f for prescribed positive values on formal products. Choose a positive **even** e with (1+sigma)^e>4s. Put T=product of all e-th powers; produce 2s variants T_i by dropping or doubling one power. Choose r>4s max_i f(T)/f(T_i). Each open interval (r f(T)/(4s f(T_i)), r f(T)/(2s f(T_i))) has length >1, so contains a positive integer r_i. Wherever a test differs, a corresponding variant has phi(T_i)/f(T_i)>4s phi(T)/f(T). Thus r_i phi(T_i)>r phi(T), and Acomparison gives rT preceq directsum_i r_i T_i.

Apply §1. Because e is even, both wire counts in every variant are among 0,e,2e and each sum is even. Thus replacement is **exact in prescribed value**, including all variants: phi0(T')=f(T), phi0(T_i')=f(T_i). No factor-two rounding slack needed. Consequently old monotonicity yields r f(T)<=sum_i r_i f(T_i)<2s*r f(T)/(2s)=r f(T), a contradiction. This is a sharpened alternative to AH's 8s threshold. If a,b coincide, use the existing point and no nonzero width normalization. The argument assumes Acomparison, not merely spectral duality for the asymptotic order.

## 3. Coherence, completion and minimality

(a) Extension of a rational plane. Assume the AR rational modular plane exists and every rational modular point on a fixed finite list extends over K (Acomparison extension clause). For every finite set S of distinct plane points of positive width, use the compact spectrum over K of the fixed-party tensor semiring, matching the rational point on S for all rational tensors. The matching locus is closed and nonempty. On sublists restrictions of scaled logs agree at prescribed width; for coincident lists values are zero. Impose compatibility on overlapping lists: these are closed conditions by continuity of the log on nonzero tensors and fixed scales. For any finitely many conditions choose the finite union U of their points, extend the rational point on U, then restrict. Thus finite intersection property in the compact product gives a coherent extension; handling repeated points by merging via Apreorder. Distances and widths preserved since binary wires and shared labels are rational. This uses arbitrary product compactness, not the invalid assumption that separately chosen extensions must automatically agree.

(b) From the midpoint result, insert midpoints for every pair in the current finite space, then repeat on the enlarged finite space. Each step preserves previous functionals. For the union, joint midpoint convexity (ordinary geometry input, audit 014) implies d(m(a,b),m(c,d))<= (d(a,c)+d(b,d))/2, so exact midpoint unique and the operation extends to the metric completion. Dyadic interpolation is isometric after scaling by endpoint distance: adjacent dyadic distances sum to d(a,b); any smaller intermediate distance would contradict triangle inequality from a to b. Extend to all parameters by completeness. Any finite old union configuration embeds isometrically in an ordinary CAT(0) space under the stated ordinary embedding premise; an existing midpoint remains the unique midpoint in that embedding, hence CN holds on the union and passes by continuity. Thus completion is CAT(0). This uses the ordinary spectral geometry statement, not modular CAT(0) completion as an assumption.

For fixed nonzero tensor on legs of dimensions q_i, moving each leg from x_i to y_i changes the scaled log by at most sum_i d(x_i,y_i) ln q_i. Consequently its value extends uniquely to each list of completion points using Cauchy approximants. Equalities of compatible lists persist by the same movement bound. Width converges by applying it to the binary shared label. If limiting width is positive, dividing by the widths and exponentiating gives pointwise limits of normalized spectral points in a closed compact spectrum, so blocked monotonicity survives, as do restriction, multiplicativity and direct sum. If width is zero, all points coincide and 0<=H(T)<=w ln rank(T) gives limit zero. This disposes of the apparent singularity in scaled-log normalization. Modularity is a list-by-list condition, no exchange of n with the topology limit.

(c) Minimal homogeneous selection on the plane. Fix all Euclidean sites, the ordinary width formula and all nonzero tensors T. The allowed coordinate of H is in the compact interval [0,W(S) ln rank(T)] (at width 0 only 0). Coherence, normalization, spectral rules, modular inequalities, movement and ordinary convexity are closed conditions in this product: for positive fixed W use exp(H/W); for zero use H=0. In particular the set of modular planes and its homogeneous subset are closed, hence compact. Given any such plane G, define G_t(T;x)=G(T;tx)/t, t>0, x the list of sites. Width and all normalized spectral evaluations are preserved under pullback/rescaling since W(tx)=t W(x). Joint convexity from the coincident configuration and G(0)=0 show G_s<=G_t for 0<s<t, coordinatewise. Therefore G_*=lim_{t down to 0} G_t exists, is modular by compact closedness, and G_*(T;lambda x)=lambda G_*(T;x) by replacing t with t lambda. Also G_*<=G. This establishes nonemptiness of the homogeneous subset from (a).

Every descending chain in homogeneous modular planes has a lower bound in that subset: its closed lower cones have finite intersection property, or equivalently the reversed-order net converges coordinatewise to its infimum. Zorn's lemma (on reversed pointwise order) produces a minimal homogeneous H; no assertion of unique global minimum. If arbitrary modular G<=H then G_t<=H for all t by homogeneity of H, so G_*<=G<=H. Minimality forces G_*=H and hence G=H. This proves exactly the stronger domination conclusion, conditional on the stated existence and ordinary spectral geometry input.

## 4. Exact finite evidence

New tests target block words and summand tags (as opposed to audit 014's single-word factorization), integral small matrices and even amplification. Python 3 standard library; synthetic arithmetic only. No real cryptographic targets, zero floating point.

```python
from itertools import product
from fractions import Fraction as Q
from random import Random
from math import prod
rng = Random(111)
# Each block has a word of supply summands; each summand's replacement
# gives ceil((u+v)/2) shared bits. Check arbitrary integral old maps,
# z map and diagonal target contraction; aggregate multiple words.
def mat(rows,cols):
    return [[rng.randrange(-3,4) for _ in range(cols)] for _ in range(rows)]
capacity=0
for length in (1,2,3,4):
    for word in product(((0,0),(0,2),(1,0),(1,1),(2,0),(2,1)),repeat=length):
        u=sum(a for a,b in word); v=sum(b for a,b in word)
        R=sum((a+b+1)//2 for a,b in word)
        assert R>=min(u,v)
        capacity+=1
# Nontrivial targets have two matching wire bundles plus tag.
# z output flattened as (left,right,tag); integrate only left==right.
wordcases=entries=0
alphabet=((0,2),(1,0),(1,1),(2,0))
for length in (1,2):
    direct_sum=[[0]*2 for _ in range(2)]
    shared_sum=[[0]*2 for _ in range(2)]
    for word in product(alphabet,repeat=length):
        u=sum(a for a,b in word); v=sum(b for a,b in word)
        U,V=2**u,2**v; R=2**sum((a+b+1)//2 for a,b in word)
        C=mat(8,U*V) # 2 x 2 x 2 target z indices
        M=[[sum(C[4*s+2*s+t][i*V+j] for s in range(2) for t in range(2))
            for j in range(V)] for i in range(U)]
        A,B=mat(2,2*U),mat(2,2*V); O=mat(2,2)
        for x,y in product(range(2),repeat=2):
            direct=sum(O[i][j]*A[x][i*U+s]*B[y][j*V+t]*M[s][t]
                       for i,j,s,t in product(range(2),range(2),range(U),range(V)))
            if U<=V:
                shared=sum(O[i][j]*A[x][i*U+k]*
                    sum(B[y][j*V+t]*M[k][t] for t in range(V))
                    for i,j,k in product(range(2),range(2),range(U)))
            else:
                shared=sum(O[i][j]*B[y][j*V+k]*
                    sum(A[x][i*U+s]*M[s][k] for s in range(U))
                    for i,j,k in product(range(2),range(2),range(V)))
            assert direct==shared and R>=min(U,V)
            direct_sum[x][y]+=direct;shared_sum[x][y]+=shared;entries+=1
        wordcases+=1
    assert direct_sum==shared_sum
# Even amplification avoids all rounding, including dropped/doubled wire.
# Separation and multiplicities for synthetic positive rational evaluations.
separation=0
for s in range(2,7):
    sigma=Q(1,2); e=2
    while (1+sigma)**e<=4*s:e+=2
    f=[Q(3,2),Q(3,2)]+[Q(2) for _ in range(s-2)]
    T=prod(x**e for x in f)
    variants=[T*x**(sign*e) for x in f for sign in (-1,1)]
    r=1+int(max(4*s*T/v for v in variants))
    ri=[1+int(r*T/(4*s*v)) for v in variants]
    assert all(Q(1,4*s)<Q(k)*v/(r*T)<Q(1,2*s) for k,v in zip(ri,variants))
    assert sum(k*v for k,v in zip(ri,variants))<r*T
    for ratios in product((Q(2,3),Q(1),Q(3,2)),repeat=s):
        if all(x==1 for x in ratios):continue
        t=prod((x*y)**e for x,y in zip(f,ratios))
        tv=[t*(x*y)**(sign*e) for x,y in zip(f,ratios) for sign in (-1,1)]
        assert max(k*v for k,v in zip(ri,tv))>r*t
        for j in range(s):
            for sign in (-1,1):
                u=e+(sign*e if j==0 else 0)
                v=e+(sign*e if j==1 else 0)
                assert (u+v)%2==0
        separation+=1
print(capacity,wordcases,entries,separation)
```

Output: 1554 20 80 1084. All 1,554 word capacity cases, 20 integral word cases (80 exact output identities, all aggregated tag sums), and 1,084 strict rational multiplicity-separation cases passed. These do not instantiate actual modular spectral points and are not tests of BSD. No Lean kernel run.

## Status and next obligation

AH Aplane implication reconstructed conditional on Apreorder/Acomparison, AR rational modular-plane existence and the ordinary spectral geometry inputs. New proof makes bounded maps, all seeds, two errors, direct-sum word coherence, even exact amplification and minimality explicit. No counterexample to Aplane found, no unconditional proof of Aheight or BSD. Next audit AH Apreorder/Acomparison, specifically direct-sum simultaneous count-pattern restrictions (599–682), basis projection rational descent, and absorption of subexponential multiplicities in arbitrary seeds (683–749), comparing prior audit 010 to avoid repetition. Then revisit unresolved AR seed and downstream dependencies. ERH, SA and BSD independently unestablished; no decisive global gap proved.
