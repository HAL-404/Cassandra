# Checkpoint 145 — Nested-cut optimization, incidence boundary and local answers

Date: 2026-12-28 (Central). Continued from audit 144. Starting main c7c1520119bee08dd411c1c29520b0ac5bb82aae; read charter, log and latest audit first.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-read Prop. 3.43 pp.62–68, especially p.68 nested-cut locality, and Definition 3.25, Theorem 3.26 and its proof pp.46–50.
- New-claim dependency [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec. 19, 2026. [Pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Read lines 35538–35566, 36592–36810, 22916–23366, 24454–24597, 12939–12979. Distinguish the source's theorem conditional on its hypotheses from an independently constructed realization.
- Historical comparators, not proof of the new result: Artemova–Yu, [SPUR+ report Aug. 3, 2022, §1 pp.1–2](https://math.mit.edu/documents/spur/2022Artemova_Yu.pdf), definitions of submodularity and rank on finite sets; our proof uses the modular lattice of subobjects, not optimization on arbitrary subsets. [Stacks Tag 05SP, Lemma 12.19.12](https://stacks.math.columbia.edu/tag/05SP) for exact sequences of induced filtrations and quotients. [Stanford Encyclopedia, First-order Model Theory, spring 2002 archived edition](https://plato.stanford.edu/archives/spr2002/entries/modeltheory-fo/), elementary embeddings via ultrapowers (Łoś). No classical theorem here supplies the manuscript's global design or selection guarantees. Dated pre-Dec.19 baseline left unchanged.

## 1. Correction of an open size sub-check from audit 144

BSD pp.62–63 explicitly requires c_K Tiny, hence c_K<=d^.0001, and e99<=n<=e101, with e_j=exp((log d)^j) at infinite d. Then (c_K+log 3)/sqrt(n) is infinitesimal: its logarithm is bounded by .0001 log d + O(1) − .5(log d)^99. In particular c_K+log 3 <= sqrt(n). This discharges the numerical allowance condition in audit 144 *under the manuscript's field/precision bounds*. It is not a new proof that its chosen division field has these bounds.

## 2. Finite categorical score lemmas

[34] 35538–35566, 36592–36665. Assume an abelian category with additive nonnegative faithfully strict length, submodular nonnegative height h, zero height on zero and whole tape, L=e16 Lipschitz in Δ(A,B)=|A+B|−|A∩B|; degree −h and the saturation bundle laws from earlier audits. Scores on a word are

  B(X)=−e24 h(X)−e21 Σ_f (|X+fX|−|X|),
  D(X)=.001 Σ_s α_s W_s(X)/(r_s(H_s+μ_sν_s)),

where α_s are internal nonnegative probabilities summing to one, μ=k/r with positive Fine-moderate integers k,r, ν=t_thickness(1/a0−1/b0), H the station height bound. The variable t in the objective is distinct from thickness. W is degree of transported cut after k tape copies regrouped to r critical sections and evaluated in the canonical bundle.

Leakage ℓ_f(X)=|X+fX|−|X| is nonnegative. F(X)=X+fX preserves joins, with F(X∩Y)⊂F(X)∩F(Y). Thus by modularity

 |F(X)|+|F(Y)| = |F(X)+F(Y)|+|F(X)∩F(Y)|
               >= |F(X+Y)|+|F(X∩Y)|.

Subtract the modular lengths of X,Y to prove ℓ_f submodular; −ℓ_f and −h supermodular. B<=0, B(0)=B(whole)=0. For complementary word blocks with block-diagonal f, write K=X∩A and I=pr_B X. Then K+fK⊂(X+fX)∩A, I+fI=pr_B(X+fX); add lengths and subtract |X|=|K|+|I|. Hence ℓ_f(K)+ℓ_f(I)<=ℓ_f(X). The degree separation gives the corresponding lower bound on split negative-height scores. External direct sums add leakage exactly, and isomorphisms commuting with f preserve it. These arguments require block compatibility, not arbitrary f.

Regrouping: with b=ceil(exp(n/r)), row norm of q radix coefficients is <=q b^(q−1). Since log b−n/r <= exp(−n/r), normalized cost is at most (q−1)/r + (log q)/n +(q−1)exp(−n/r)/n. Source uses q=k or r and the residue width rule. The two radix packings preserve degree zero and are invertible by the assumed digit isomorphism; integral invertible maps of equal degree have integral inverses. Evaluation gives an object isomorphism to the critical bundle, not necessarily degree-preserving; applied to the induced interval for X⊂Y, its integral comparison implies

  W(Y)−W(X) >= −k(h(Y)−h(X)).

Consequently −kh(X)<=W(X)<=W(whole)−kh(X)<=W(whole). The upper bound here uses h>=0 and h(whole)=0. The bound W(whole)<=r v(H+μν) gives D<=.001 times whole word length (in the stated volume normalization). With ν>=μ/b0 by integrating s^-2 >= b0^-1 s^-1 on [a0,b0], normalization has inverse

  1/[r(H+μν)] <= b0/(r μ²),

provided H nonnegative. Because k,r and b0 are Fine-moderate and positive integers have inverses<=1, μ and μ^-1 moderate. This extra condition belongs to the optimization theorem; the wider saturation theorem alone need not have μ^-1 moderate. If B(X) is Fine-moderate, h(X)<=−B(X)/e24, so weighted normalized k h(X) is Fine-negligible. Thus D is monotone through Fine on nested cuts having Fine-moderate B and bounded above, even for competitors of very negative B. Degree Lipschitz on the High restored PP intervals is essential to the next lemma: pullback of a subobject of an interval quotient contains the fixed bottom U, so Δ is unchanged by exact quotient; regroup k copies multiplies Δ by k. This gives |W(X)−W(Y)|<=kLΔ(X,Y).

## 3. Uncrossing/nesting as a rank penalty

[34] 36666–36707. Let t in [0,.1], and score

  S(X,Y)=B(X)+B(Y)+D(Y)+(1−t)|X|−(1+t)|Y|.

Define η=|X+Y|−|Y|=|X|−|X∩Y|>=0. Then X'=X∩Y, Y'=X+Y are nested, and each cut has moved distance η. B sum cannot decrease by supermodularity. Linear score decreases by exactly 2η, independent of t. D(Y')−D(Y) is bounded below by −K_D η, with K_D=.001 L Σ_s α_s k_s/[r_s(H_s+μ_sν_s)]; the max in the source dominates the probability average. Thus

  [S(X',Y')−C η(X',Y')] − [S(X,Y)−C η(X,Y)] >= (C−2−K_D)η.

For C=e22, K_D <= e16 times a Fine-moderate coefficient, so C>2+K_D on the High scale. Sorting a penalized near-optimizer never decreases the penalized score; it increases it strictly if η>0. In a merely coarsened category η=0 may not mean equality of subobjects, but sorting produces an actual inclusion regardless. No assumed monotonicity of D at High, and no assumption that an arbitrary maximizer happens to be nested. Without Lipschitz or a large enough penalty this argument fails: on two distinct lines X,Y, B=D=0 and t=0, unsorted unpenalized score 0, sorted score −2. With C<2 the penalized score decreases upon sorting.

For leakage use the rank of two copies of X via the sum map (x1,x2)↦x1+fx2, minus |X|. Inclusion penalty is rank of the addition map on X⊕Y minus |Y|. Incidence counts both occurrences of X in each leakage test even if f=1 or rank equals |X|. Counting only distinct variables is not valid for the diagram theorem.

## 4. Degree height substitution and exact incidence boundary

[34] 36709–36753. The High PP presentation gives a representative relation R between k copies of the tape and the ambient output register; on its upper endpoint there is a quotient map q with kernel U and a specified identification with the k tapes. For cut Y, Z=q^-1(Y^k), so |Z|=k|Y|+|U| and W(Y)=−h(Z)+h(U). Introduce an independent register cut T. Lipschitz gives

  −h(T)−LΔ(T,Z)<=−h(Z), with equality T=Z.

Let r_R=|T⊕Y^k|−|(T⊕Y^k)∩R| (rank modulo R). The intersection projects isomorphically onto T∩Z because each representative determines its input uniquely (relation is graph of q in reversed coordinates). Hence |T∩Z|=|T|+k|Y|−r_R. Modularity gives

  Δ(T,Z)=|U|−|T|−k|Y|+2r_R.

Substituting, the variable part of the surrogate is −h(T)+L|T|+Lk|Y|−2Lr_R. Put station weight β=.001 α/[r(H+μν)]>=0. For T the coefficients (a,c,load)=(β,βL,2βL), so BOTH inequalities c<=La, load−c<=La are equalities. This also works when β=0. No margin from smallness of β: strict inequalities would exclude this auxiliary variable whenever β>0. Relation R must be ordinary PP; if output representatives did not determine input uniquely, the formula would miss kernel length (e.g. all-pairs relation, zero T and nonzero input, predicts negative distance). Thus this is an exact rank substitution, not an independent table for W.

Explicit other coefficients for m=endomorphism count and λ_s=β_s: with tape clipping penalty e23 rank modulo tape on each of X,Y,

  a_X=a_Y=e24,
  c_X=e21 m+1−t, load_X=2e21 m+e22+e23,
  c_Y=e21 m+e22−(1+t)+LΣ_s λ_s k_s,
  load_Y=2e21 m+e22+e23+2LΣ_s λ_s k_s.

The station rank contains k_s occurrences of Y, not one. If m=O(e19) and station counts/normalizations Fine-moderate as stated, these are O(e23), while L a_i=e16 e24, vastly larger. Thus both inequalities hold already internally under the raw parameter bounds, not after informal cancellation in residue. (The source bound O(e22) is before tape clipping.) Clipping to tape C cannot raise height: h(X∩C)<=h(X)+h(C)−h(X+C)<=h(X). Rank penalties are monotone in inputs. The reward loss is at most max(c_i,0) times |X/(X∩C)| and the removed e23 tape penalty covers it strictly for that quotient of positive length. Restore W after clipping, then sort with the inclusion penalty as above; these are individually nondecreasing transformations of the relevant score.

## 5. Check the boundary hypotheses of the diagram optimizer

[34] 22927–23175 defines one-register optimizer, global predictor, legal families, zero height, doubling invertible and additive strict length. The exact theorem at 23168–23176 assumes all those hypotheses and internal coefficients (nonnegative height and rank penalties); every legal family of problems has legal solutions whose unboosted score is at least every legal challenger's boosted score minus 1/e34. It is not a general theorem of optimizing arbitrary measurable functions. The predictor is used for PP noise via the projection kernel identity |D(P∩ker C)|=|(D,C)P|−|CP|, previously audited.

Check why equality is allowed (23181–23213). Replace c_i by La_i and add singleton rank test of coefficient La_i−c_i>=0; it cancels the change exactly. New incidence load <=2La_i follows from load_i−c_i<=La_i. With K=e35, take k_i=ceil(Ka_i)+1 copies of register i and floor(Kb_t/(2L)) copies of test t. The number of required slots of variable i is <=K load_i'/(2L)<=Ka_i<k_i. This proof counts multiplicities (even repeated inputs to one map) and needs no strict slack. If a_i=0 then c_i=load_i=0 and the extra unused slot still exists. On diagonal products, before dividing by K, absolute rounding error is bounded by

  2 Σ_i ((1+δ)h(X_i)+L|X_i|) + 2L Σ_t r_t

for boosted scores, δ=1/e15 (replace 1+δ by 1 for unboosted); since all normalized inputs, counts and coefficients are e31-moderate, height<=L|X| and length<=e26 volume imply this is e31-moderate, hence <=e32. This gives the claimed e32/K rounding bound under the source hypotheses. Not a proof of the initial one-register table.

For completeness checked the subsequent comparison mechanism (23215–23366): signed involutions preserve h; for a g-invariant subobject splitting into positive/negative slots, twice each coordinate projector is 1±g. Invertibility of doubling on the ambient gives injectivity on the subobject; finite additive faithful length implies the restricted doubling map surjective. Hence the actual projectors preserve it and split it. Without doubling invertible, diagonal in F2⊕F2 is invariant under all sign changes but fails to split. Negative ranks and negative heights are supermodular; random meet/join never decreases expected future objective. The same randomness for paired slots and modularity give submodularity of Δ on pairs. Coupling low bits first in reverse shift order gives identical integer addresses modulo 2^m with m=ceil(log2 e36); discrepancy after reducing modulo k_i occurs with probability <=k_i/2^m. To see this, each unreduced address is in [0,2^m+k_i−2], and unequal congruent addresses have common residue <k_i. Uniform increments make this probability bound exact as an upper bound; multiply by 2|register_i| to bound expected distance. The total expected copying loss <=4L Σ_i k_i (2 |register_i| k_i/2^m)<=1/e35 by scale separation. In particular the final diagram error <=(2e32+1/e35)/e35<=1/e34. Internally coded histories and simultaneous tree equations are important: with depth O(log e36) and bounded branching, their log size is poly(log d) and thus Mid. Independent occurrences of leaves permit the sum/image/kernel operations to realize exactly the intended root; identifying repeated witnesses prematurely could impose extra constraints. Full legality still relies on the family realization axioms and internal representatives, not external induction over a nonstandard number of steps.

## 6. Challenger error and Base locality

[34] 36755–36810 and 24454–24597; BSD p.68. Let Q be the total weighted height penalty of a challenger in the diagram. Boosting decreases the challenger score by δQ. Choose T=Z at each station (surrogate exact); the ordinary PP constructions give a legal family of these witnesses conditional on the presentation and exact family hypotheses. After clip, restore and sort, the solution has true nested score at least original challenger score −e34^-1−e15^-1 Q. If both B-values are Fine-moderate, e24 h(X), e24 h(Y) are Fine-moderate, and h(Z)=h(U)−W(Y) with h(U) Middle-moderate and W(Y) Fine-moderate by §2. Weighted auxiliary penalties are Middle-moderate, including the station count; hence Q/e15 is Fine-negligible. If either B is unbounded below at Fine, D is bounded above and both length terms Fine-moderate; the resulting original score is negative beyond Fine, so compare instead to the zero pair (whose auxiliary bottom heights still incur at most Fine-negligible boost loss). This avoids undefined subtraction of infinite extended-degree values.

The internal predictor and primitive optimizer in [34] 24565–24597 come from its finite design; the global predictor is ordinary matrix entropy divided by V, and one-register table S/V supplies a boosted upper bound and an unboosted lower bound by its optimizing primitive. Those assumptions are independent proof obligations (design pressure H5 and exact realization), not consequences of generic locality. The displayed H5 slack 1/(MV)+(v+mean v(noise))/(V e55) vanishes at High with the design volume bounds; no manipulation of unbounded numbers of unnormalized queries.

The distinction in the BSD proof is essential. Definition 3.25, Theorem 3.26 and [34] 12939–12979 use a possibly external answer predicate A, single-valued on internal query codes. On each allowed internal list (queries plus constraints), a common domain point matches A on that list. For fixed parameters a query list is internal; its answer array is internal *on that list*, realized by evaluating the internal affine functions at that point. For two allowed lists, if their union is allowed, one common point matches both; restrictions agree because A is single-valued, even if the points differ. A Base expression has log size/depth/positive log volume within Mid, about d^.0003+o(1); one competitor and an internally indexed moderate family of selected tests and histories with uniform Mid bounds are still local (log counts add, and fit d^β for some β<.00056). BSD locality range log N=d^.00057+o(1) also covers that union. As a result, the comparisons on the selected family and *any one legal Base competitor* can all use compatible representatives of the same answer function. No necessity that every possible cut or every row of every candidate table fit onto one list. [34] chooses the history using internal representatives of scores on the permitted moderate history list; the original table comparison is pointwise against arbitrary legal challengers, so its maximum bound applies to each rival even when the full competitor class is much larger.

Do not infer global internal score arrays from listwise locality. Finite counterexample: domain {(x,y,z)≥0:x+y+z=1}, queries the three coordinates, prescribe 0 to each. Every list of size at most two has a common realizing point, yet all three do not. Repeated realizations of individual tests do not supply a realizer of an unallowed list. In the nonstandard model, even an external answer function consistent on all allowed lists need not be a single internal function on a much larger candidate set. Existence of the Final expansion and its additional selection guarantee is a separate theorem, not merely Łoś or countable saturation. The BSD p.68 argument is sound as a listwise comparison conditional on the transferred design, Base syntax and joint legality; it does not establish those premises. No decisive contradiction found here.

## 7. Exact finite controls

Python 3 standard library, binary subspaces and rational-scaled scores; non-security finite algebra checks, not verification of the actual arithmetic height, pressure or local predicates. h models quotient rank by a fixed plane, W models dimension of intersection. In the toy score D=W/10, t=1/10 and inclusion penalty 4; the integer scaling makes all checks exact. Verify submodularity of leakage, sorting lower bound, representative-rank formula with kernel, maximum of the auxiliary envelope and k=2 multiplicity.

```python
from itertools import combinations, product

def subs(n):
    V=range(1<<n)
    return [frozenset(s) for k in range(1,len(V)+1)
            for s in combinations(V,k)
            if 0 in s and all(x^y in s for x in s for y in s)]
def dim(s): return len(s).bit_length()-1
def join(x,y): return frozenset(a^b for a in x for b in y)
def delta(x,y): return dim(join(x,y))-dim(x&y)
def ap(f,x):
    y=0
    for i,z in enumerate(f):
        if x>>i&1: y^=z
    return y
S=subs(3); V=subs(2); H=frozenset((0,1,2,3))
def h(x): return dim(x)-dim(x&H)
def W(x): return dim(x&H)
def leak(x,f): return dim(join(x,frozenset(ap(f,a) for a in x)))-dim(x)
counts=[0]*5
for f in product(range(8),repeat=3):
    ell={x:leak(x,f) for x in S}
    B={x:-5*h(x)-7*ell[x] for x in S}
    # scale score by 10: D=W/10, t=1/10, inclusion penalty 4
    def F(x,y): return 10*(B[x]+B[y])+W(y)+9*dim(x)-11*dim(y)-40*(dim(join(x,y))-dim(y))
    for x,y in product(S,repeat=2):
        meet=x&y; sup=join(x,y); eta=dim(sup)-dim(y)
        assert ell[x]+ell[y]>=ell[meet]+ell[sup]
        counts[0]+=1
        assert F(meet,sup)-F(x,y)>=19*eta
        counts[1]+=1
for p in product(range(4),repeat=3):
    if len({ap(p,x) for x in range(8)})!=4: continue
    U=frozenset(x for x in range(8) if ap(p,x)==0)
    for y in V:
        Z=frozenset(x for x in range(8) if ap(p,x) in y)
        assert dim(Z)==dim(U)+dim(y)
        vals=[]
        for T in S:
            inter=dim(frozenset(x for x in T if ap(p,x) in y))
            r=dim(T)+dim(y)-inter
            assert delta(T,Z)==dim(U)-dim(T)-dim(y)+2*r
            counts[2]+=1
            vals.append(-h(T)-delta(T,Z))
        assert max(vals)==-h(Z)
        counts[3]+=1
# k=2 copies of a one-dimensional base
for y in subs(1):
    yy=frozenset(a+2*b for a in y for b in y)
    Z=frozenset(x for x in range(8) if x&3 in yy)
    for T in S:
        r=dim(T)+2*dim(y)-dim(T&Z)
        assert delta(T,Z)==1-dim(T)-2*dim(y)+2*r
        counts[4]+=1
print(counts)
```

Output (exit 0): [131072, 131072, 3360, 210, 32]. 265,746 exact cases, zero rounding error. No Lean run.

## Status / next obligation

Independently proved uncrossing and rank-substitution lemmas, coefficient equality and rounding bounds; reconstructed the nested-cut score error and Base comparisons conditional on the manuscript's actual design and realization. The internal-field cost numerical condition from audit 144 is discharged under explicit stated bounds. Remaining dependencies: actual simultaneous entropy/height design, Final selection and legal realization, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD. Next: BSD Definition 3.44 and Lemma 3.45 pp.68–69, [34] Theorem 17.17 synchronization, multilinear interpolation across internal field branches, uniform address-count/cost bounds, and why branch sums exceeding the scale are avoided. No decisive global gap or unconditional BSD proof. Historical baseline unchanged; no cryptographic targets, other repos, spending or workflows changed.
