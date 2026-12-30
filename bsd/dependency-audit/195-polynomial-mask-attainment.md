# Audit 195 — polynomial evaluation and legal mask attainment

2026-12-30 | private BSD rank study | continuation of audit 194.
Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §7.2.3 pp.423–426; SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked. This audit proves a bounded ordinary finite-length approximation lemma and reconstructs the larger-scale selection conditionally. No change to historical baseline through 2026-12-18.

## 1. Reduction of degree objective and separation

Write ℓ for additive nonnegative length, r(U|Z)=ℓU−ℓ(U∩Z). A mask score, after dropping terms independent of mask, has form cℓN+Σ b_j ℓ(N∩Z_j), b_j≥0, with translates of n(X) among the tests. For positive C≥Σ b_j, use law Pr(Z=Z_j)=b_j/C with remaining mass at Z=0 (duplicate tests allowed); then score/C=A(N)=aℓN−E r(N|Z), a=1+c/C. This formula specifically includes the missing mass at the zero test. If a≤0, N=0 attains maximum; if a≥1, V attains maximum, since for nested N⊆N' the increment in r lies between zero and ℓN'−ℓN. Hence only 0<a<1 is interesting.

For splitting into two blocks with compatible reductions, grade U=n(X) and mask M by the first block and projection to the second. For any block-preserving automorphism G, grading U∩GM embeds into gr U∩G gr M; length preserved separately. Thus Σ r(U_j|G M_j)≤r(U|GM) and ΣℓM_j=ℓM. If the actual first node image is contained in U_1 and the actual second contains U_2 with length deficit e, the two new leakages sum to at most old leakage+e, by monotonicity and 1-Lipschitz bound under nested source increase. Average gives the same estimate for every power in the penalty. Conditional on the manuscript's remote rebate paying that deficit in the same units, raw separation implies paired separation with the main rebate retained. Maximum attainment then gives corrected separation; direct sum of maximizing masks supplies reverse direction on a direct sum, using raw degree additivity. Whole mask optimal for whole object when m>1 (omitting u costs u leakage but saves u/m). These are algebraic implications, not an independent verification of remote rebate or raw-degree axioms.

## 2. Finite candidate approximation lemma (independent proof)

Let V be an object of an abelian category with finite additive nonnegative real length L=ℓV, exact finite biproducts, and a probability law on a finite list of subobjects Z. Take h≥2 integer, K=h² and M=h⁶. Let U=V^M with forward coordinate shift S (S^M=0); normalize lengths of all objects made from U and its copies by dividing by M. Write Z^M for replicated tests. Sample d0 uniformly in {1,...,h}, B_i independently Bernoulli(a), and Z_i independently from the law; all draws mutually independent. Define d_i=d0+Σ_{j≤i}B_j. At each step, on polynomials with d_i coefficients in U, impose all previous tests F(S^j)∈Z_j^M for j<i; call this solution object H_i. Define I_i=im(eval_{S^i}: H_i→U); impose current test to get V_i. V_0 is the full d0-coefficient object. Candidate subobjects of V are all leading coordinate pieces of I_i, for all stages and transcripts, and 0,V. For the coordinate flag F_k with first k coordinates zero, a piece is projection of I_i∩F_k to coordinate k+1. This is an actual subobject of V (not an arbitrarily chosen isomorphic representative).

Lower bound: at final step restrict coefficients to N^M for any N⊆V. Evaluation preserves N^M. Each condition costs at most r(N|Z_i), measured by image in U/Z_i^M, since image of restricted evaluation lies in N^M. Exact length of the kernel of the joint map, or successive conditions, gives
E ℓ_norm(V_K) ≥ ((h+1)/2)ℓN + K A(N).
No independence between intermediate solution spaces and tests needed for this lower bound; merely the marginal probabilities and expected final d.

Upper bound: if B_i=0, H_i equals V_{i−1}. If B_i=1, division by the monic factor x−S^i identifies the kernel of the current evaluation on unrestricted d_i coefficients with d_i−1 coefficient lists. This is an identity of finite matrices: for F(x)=Σ v_j x^j with evaluation zero, the quotient coefficients are q_k=Σ_{j=k+1}^{d_i−1}(S^i)^{j−1−k}v_j; F=(x−S^i)Q follows by telescoping. Conversely such F evaluates to zero, and uniqueness follows from top coefficient recursively. For earlier test j<i the condition becomes
S^j(1−S^{i−j})Q(S^j) ∈ Z_j^M.
The unit 1−S^{i−j} has finite geometric-series inverse, preserves Z_j^M, commutes with S and therefore acts invertibly on U/Z_j^M. The normalized length of the kernel of S^j on that quotient is min(j,M)ℓ(V/Z_j)/M ≤ jL/M. Relaxing each earlier test to this condition enlarges the old solution length by at most jL/M: map the enlarged space to the direct sum of those kernels, whose kernel is the old space. Thus exact image/kernel length gives
ℓ_norm(H_i)−ℓ_norm(V_{i−1}) ≤ B_i[ℓ_norm(I_i)+ (i(i−1)/2M)L].
There is no assumption of independence of B_i and I_i.

Correlation: fix earlier increments and tests (not d0). Conditional on these, d0 is still uniform. Let f(d)=ℓ_norm(image of eval at stage i with d coefficients and all earlier tests). Then 0≤f≤L. The averages of f for B_i=0,1 range over two length-h integer intervals displaced by one, so differ in absolute value by ≤L/h, via endpoint cancellation. Consequently
|E[B_i ℓ_norm(I_i)]−a E ℓ_norm(I_i)| ≤ a(1−a)L/h.
This strengthens the manuscript's L/h. Conditioning on preceding solution lengths or on initial d would not justify the uniformity; the specified independent transcript variables do. In particular the correlation need not vanish (see tests).

Grading: each piece of I_i∩Z_i^M embeds into intersection of the piece of I_i with Z_i, since projection and restriction preserve the coordinate flag. Sum of piece lengths is original length, by exactness. Thus average graded leakage ≤ ℓ_norm(I_i)−ℓ_norm(I_i∩Z_i^M), exactly the cost of imposing current test. Take N_i a uniformly random coordinate piece of I_i, using an independent coordinate index. N_i depends only on initial d, increments up to i and earlier tests, not Z_i; hence the expected graded leakage is E r(N_i|Z_i) with the prescribed independent law and EℓN_i=Eℓ_norm(I_i). Combining,
E[ℓ_norm(V_i)−ℓ_norm(V_{i−1})] ≤ E A(N_i)+ a(1−a)L/h + a i(i−1)L/(2M).
The initial expected length is ((h+1)/2)L. Sum from i=1 to K and use Σ i(i−1)/2=K(K²−1)/6. Let A_* be maximum among finite candidate list. Comparison with lower bound proves for every mask N:
A(N) ≤ A_* + L[((h+1)/(2K))+a(1−a)/h+a(K²−1)/(6M)].
We dropped the nonnegative initial term for N. For h≥2 the bracket is at most 3/(4h)+2/(3h²) ≤ 13/(12h), and at most 1/h for h≥3. The exact bracket, not a rounded shorthand, is the certified bound. Finite ordinary length does not by itself imply a candidate is an exact optimizer; the error matters. The candidate list is explicitly finite and the proof does not assume an optimizer to construct it.

## 3. Scale and legal attainment — conditional

The source's h∼Ω, power gap working scale≪Ω (Chapter 7 scale list p.420), ambient length moderate at working scale, and finite error O(L/h) imply this error is negligible at working scale, *if* the diagram and random laws lift as asserted. Even if a or probabilities are tiny their total influence is included: for a law changed by total variation η, uniform score error ≤ηL, and if a changes by ε then ≤|ε|L. Thus no finite sampling approximation with uncontrolled relative error is needed; exact internal distributions or controlled absolute errors suffice.

With q tests, a candidate list including all stages and coordinate indices has cardinal ≤2+KM h(2q)^K; log cardinal O(log(hKM)+K log(2q)). Matrix variables can be bounded by a polynomial in h,K,M and list size of tests: e.g. ≤O(K M(h+K)) scalar coordinate occurrences for the simultaneous evaluation constraints before taking image and grade, plus repeated predicate inputs. Each evaluation is a matrix with zero/identity entries shifted by coordinates; coordinate constraints, image, intersection with tests, and projection are positive primitive (PP) systems. There is no need for a choice of complements or inversion of a nonunit field scalar. Fixed transcript identifies data internally; variable tests n(X) and their translates are built from repeated cold reductions rather than treated as fixed independent of X. The score of each output is expressed from signed lengths of such systems.

Rechecked manuscript §3.7.3 pp.90–93: Definition 3.66 (legal lifting under coarsening/strictification), 3.69 Rules 1–5 (especially 2 fiber maximization, 3 averaging joint rewards with internal distributions, 4 descending bounded rewards), 3.70 internal token maps, and 3.71 signed lengths of PP outputs from fixed hot relations, repeated inputs and legal family tests. For a relation A with source projection D, kernel K0, and output at zero V0, the output length with input cut U0 is ℓ(U0∩D)−ℓ(U0∩K0)+ℓV0; this follows by quotienting by V0 and the first isomorphism theorem. It is why the score rule is applicable, assuming the PP closure and exact legal realization. The internal list, rather than arbitrary external masks, is what can be used for familywise optimization. To descend the bounded score, evaluate its normalized representative at working scale; unnormalized positive terms of size beyond that scale must not be descended separately. Averaging on representatives and legal lifting of every competing working-scale mask are both required. The finite lemma yields equality of the maximum with the supremum in that residue field because its error dies, not because every finite h gives exact attainment. The legal maximizing selector is then Rule 2 at working scale on the joint family including cold token and transcript. This is conditional on family axioms and signed score rules for these specific systems, not a proof of those axioms or their realization.

Dependency [34] newer source checked: *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, lines 11287–11465. §7.3.3 family axioms explicitly assume exact legal biproducts, internal reindexing, length additivity and closure of kernels/images; §7.3.4 matrix calculus and direct sum exactness. The source supplies the intended formal environment, not independent proof of its existence for BSD. Historical ordinary algebra checked separately: Stacks Project Algebra Lemma 10.52.3 (https://stacks.math.columbia.edu/tag/00IV), Homology Lemma 12.19.12 (https://stacks.math.columbia.edu/tag/05SP), on additive length and induced/quotient filtrations. No use of unrestricted exactness of associated grading for non-strict morphisms; explicit intersection inclusion suffices here.

Graphs and projectors: if their node images are the specialized graphs and are invariant under powers of two, audit 193's exact penalty lower bound ℓn(X)/m is attained by mask n(X). Preservation of poles and twists follows only given the same whole-degree change on labels and the assumed node graph/equivariance, not solely from optimization.

## 4. Exact reproducibility

Python 3, ordinary F₂² with h=2, M=64, K=4, two line tests with weights 3/4 and 1/4, Bernoulli a=1/2. Exhaustive 512 final histories (all initial d and all four test/increment choices), exact binary rank computations, no floating error; 340 gain checks, 680 grading leakage checks, 4 expected-step checks (including correlation), 5 lower-bound/candidate approximation checks, total 1,029. Final E solution length 448245/131072; max candidate score 1/4 (also exact optimum among the five subspaces here). Nonzero normalized correlation at stage 2 is 63/1024; independence of the increment and image is demonstrably false even in this toy example. No cryptographic target, paid compute or Lean run.

```python
from itertools import product
from fractions import Fraction as F
# F2^2; test lines ker of forms 1 and 3, nonuniform law.
h=2; M=h**6; K=h*h; a=F(1,2)
law=((1,F(3,4)),(3,F(1,4)))
def insert(B,x):
    while x:
        i=x.bit_length()-1
        if i in B:x^=B[i]
        else:B[i]=x; return 1
    return 0
def extend(B,rows):
    C=B.copy()
    for x in rows:insert(C,x)
    return C
def rows(d,i,k):
    # output at replica k, for each of the two linear coordinate forms
    x=sum(1<<(2*(j*M+k-i*j)) for j in range(d) if k>=i*j)
    return x,x<<1
def form(x,y,t):
    return (x if t&1 else 0)^(y if t&2 else 0)
def constraints(d,tests):
    B={}
    for j,t in enumerate(tests,1):
        for k in range(M):insert(B,form(*rows(d,j,k),t))
    return B
def evalstats(d,i,B):
    C=B.copy(); leakage={t:0 for t,_ in law}; dims=[]; best=F(0)
    for k in range(M):
        x,y=rows(d,i,k)
        # ranks of projected grade and of its image under each test form
        g={t:len(extend(C,[form(x,y,t)]))-len(C) for t,_ in law}
        for t,_ in law:leakage[t]+=g[t]
        old=len(C);insert(C,x);insert(C,y);dims.append(len(C)-old)
        best=max(best,a*dims[-1]-sum(p*g[t] for t,p in law))
    return sum(dims),leakage,best
# Unnormalized dimensions: scale by M only after exact rank computations.
states=[(d,(),F(1,h)) for d in range(1,h+1)]
counts=[0,0,0]; maxA=F(0)
for i in range(1,K+1):
    nxt=[]; gain=loss=cor=im=Efinal=Eg=F(0)
    for d,tests,w in states:
        old=2*M*d-len(constraints(d,tests))
        for b in (0,1):
            D=d+b; wb=w*(a if b else 1-a)
            B=constraints(D,tests); sz=2*M*D-len(B)
            r,gl,best=evalstats(D,i,B)
            maxA=max(maxA,best)
            assert sz-old>=0
            assert sz-old<=b*(r+2*sum(range(1,i)))
            counts[0]+=1
            cor+=wb*b*r; im+=wb*r
            gain+=wb*(sz-old)
            A=a*r-sum(p*gl[t] for t,p in law)
            Eg+=wb*A
            for t,p in law:
                C=extend(B,[form(*rows(D,i,k),t) for k in range(M)])
                cost=len(C)-len(B)
                assert gl[t]<=cost<=r
                counts[1]+=1
                loss+=wb*p*cost
                Efinal+=wb*p*(2*M*D-len(C))
                nxt.append((D,tests+(t,),wb*p))
    assert abs(cor-a*im)<=a*(1-a)*2*M/h
    assert gain-loss<=Eg+a*(1-a)*2*M/h+a*2*sum(range(1,i))
    counts[2]+=1
    states=nxt
    print("stage",i,"history count",len(states),"E solution length",Efinal/M,"correlation", (cor-a*im)/M)
# Test all five subspaces of F2^2 and lower bound using exact final expectation.
subs=[{0},{0,1},{0,2},{0,3},{0,1,2,3}]
def dim(S):return len(S).bit_length()-1
def leak(N,t):return dim({(x&t).bit_count()%2 for x in N})
for N in subs:
    A=a*dim(N)-sum(p*leak(N,t) for t,p in law)
    assert Efinal/M>=K*A+F(h+1,2)*dim(N)
    assert A<=maxA+2*(F(h+1,2*K)+a*(1-a)/h+a*F(K*K-1,6*M))
print("best candidate score",maxA)
print("gain checks, leakage checks, expected step checks, lower bounds:",*counts,len(subs))
```

## 5. Disposition

Finite ordinary polynomial-mask approximation lemma independently established, including exact correlation correction and explicit finite error. Legal attainment and paired separation reconstructed under specified newer categorical, scale and reward assumptions. No proof of all of Prop.7.7. Next §7.2.4 pp.426–428: (7.2) triangular reduction and weighted node lower bound, (7.3) raw degree upper bound; cancellation and deep-cut equality. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global contradiction.
