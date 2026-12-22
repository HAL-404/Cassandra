# 026 — Diagonal identity and induction dependencies
Date: 2026-12-21. Continuation of audit 025; independent mathematical study.

## Sources and scope
Read the current charter, latest log and audit 025 first. Candidate [AR], *Arithmetic tensor geometry*, dated 2026-12-11, pinned [commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Relevant lines 1235–1332 (extension, first missing dimension, invariant functional corollary), 1436 onward (fixed dimension), 2030–2063 (shared-label theorem), 2500–2523 (barrier), 2531 onward (induction), 2675 onward (acceleration), 2935 onward (compression), 5204 and 5342 (comparisons), 5371–5532 (final identity and contradiction), 5539–5554 (planar specialization). Freshly rechecked uploaded BSD manuscript SHA-256: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Historical source check for the reference to Kleene at 5480–5493: [Stanford Encyclopedia of Philosophy, Recursive Functions §3.4, Theorem 3.5 and Corollary 3.2](https://plato.stanford.edu/entries/recursive-functions/#RecuTheo); [A. Marks, Computability theory notes, §6.1 Theorem 6.1](https://math.berkeley.edu/~marks/notes/computability_notes_v1.pdf#page=32). The classical theorem provides equality of partial computable functions at a suitable index, not a numerical fixed point of an arbitrary map on indices, and does not supply the candidate's resource restrictions. Original historical page citation was not independently examined. The candidate's explicit read-only parameter is a more specific premise, discussed below. Historical baseline untouched.

## 1. Labeled-fiber contraction lemma (independent finite algebra)
Let R be a commutative ring (in application the dyadic rationals). Fix a finite external index set X. For each public label v let I_v be a finite set of admissible *labeled* inner choices, b_v:I_v -> B_v their associated values, and a_v(x,b) any signed R-valued function. Let c_v in R be its scalar weight. Define
    F(x) = sum_v c_v sum_(i in I_v) a_v(x,b_v(i)).
This includes physically distinct labels with identical values b_v(i). If n_v(b)=|{i:b_v(i)=b}| then
    F(x) = sum_v c_v sum_(b in B_v) n_v(b) a_v(x,b)
by partitioning the finite sum into fibers. The identity also holds if a_v itself is a finite signed contraction over another index set: expand by distributivity and sum each assignment once; rejected assignments get zero. If an alternative representation uses a finite set W_v and a map to the intended pairs (i, internal assignment), it preserves the sum whenever each valid intended pair has exactly one preimage and invalid witnesses have weight zero. More generally a weighted preimage sum equal to one for every intended pair is sufficient. This is a sufficient structural criterion, not an assertion that a particular construction has it.

In [AR] 5494–5513, v=(j_0,xi,tau_1), i=(d,theta) with matching exponent and acceptance; b_v(i)=b_(u,d,theta); a_v(r,b)=N'_v(r,b); c_v=2^(j'_v). Multiplicities must be retained even for identical b. A separate uniquely labeled identity term, with weight one, then implies Z(u)=I+F(u), entrywise, *provided* the realized representation has exactly the required labeled fibers, signed values and identity term. No limiting argument enters this algebra. This confirms the formal last equality, not existence of the required representation.

Counterexamples to weakening the hypotheses: two distinct valid inner choices with identical b and a_v=1 give 2c_v, not c_v as deduplication would produce. With a_v=-1 the error is likewise nonzero. A valid pair with a free redundant binary coordinate has two unit-weight extensions and again doubles its intended contribution; canonical zero padding avoids this only if it is actually enforced. These are counterexamples to altered formulations, not to [AR], which explicitly requires the correct multiplicities.

## 2. Self-parameter versus logical circularity
A basic substitution principle suffices at the abstract level: if C(p) and D(p) are established for every p in a parameter set P, and a specified member p_* is constructed without assuming either conclusion for that member, then C(p_*) and D(p_*) follow by universal instantiation. If the independent representation has Z(p_*)=I+F(p_*), it is legitimate to combine them as in audit 025. The representation equality is a separate premise; it does not follow merely from quantification.

The candidate (5480–5493) holds a fixed description as a data parameter and only then selects its own description, claiming the advice is independent of it and the same bounds apply. This is not the requirement p=f(p) for an arbitrary map f on a finite set (which may have no fixed point, e.g. the transposition of two elements). The historical recursion theorem likewise does not imply a numerical fixed point or uniform resource bound. What remains to be proved at source level is that the selected description belongs to the admissible family, all finite signed-contraction representations satisfy the §1 criterion, and the assumed comparisons are uniformly valid for that choice. This step does not establish them, and no construction of a computational system is attempted here.

## 3. A second abstract arithmetic check: bounded load imbalance
At [AR] 5415–5430, the claim about finite multiplicative bins has the following mathematical proof. Suppose T cells, n finite vectors with nonnegative coordinates, each coordinate <=M, partitioned into G groups in which each coordinate is either identically zero or lies in an interval [a,(1+rho)a], a>0. Distribute each group cyclically among the cells. For a coordinate z, pair items within each group from cells A and B; at most one item in either cell is unpaired. Paired z-values differ by at most rho times the smaller value. Hence
    Z_A - Z_B <= rho Z_B + GM,
    Z_B - Z_A <= rho Z_A + GM.
Average the first inequality over B to get Z_A-mean<=rho mean+GM; average the second to get mean-Z_A<=rho Z_A+GM<=rho mean+GM whenever Z_A<=mean, proving the symmetric bound. With M=O(V^.6), G=h^O(1), V=2^h, GM=o(V^.7). The proof holds uniformly for each of finitely many coordinates. It only verifies the abstract load comparison, not the candidate's groups, interval assignments or complexity claims.

## 4. Dimension induction dependency check
Read [AR] 1235–1332 and scan the explicit theorem labels in lines 1332–5530 (six consecutive ranges); inspect the final proof at 5539 onward. The following is the source's stated dependency direction, with notation M_k = existence of modular k-flat, E_k = uniform cube exclusion in dimension k+1, H_k = shared-label comparison, B_k = coordinate barrier, A_k = acceleration/compression under exclusion, D_k = final diagonal identity and the two comparisons:
- Extension proposition 1235–1272 gives M_1 and not M_(k+1) => E_k, conditional on segment insertion, completion, ordinary CAT(0) geometry and limit arguments.
- 1436 onward and theorem 2030 explicitly assume M_k to obtain H_k; 2500 derives B_k from H_k. Neither theorem statement assumes M_(k+1).
- 2531 onward and theorem 2675 assume M_k and not M_(k+1), giving the candidate A_k under its component lemmas.
- 5204, 5342 and 5513 give candidate D_k; B_k and D_k conflict by the numerical deduction checked in audit 025.
- Thus (M_k and not M_(k+1)) => contradiction; classical induction would give M_d for every positive integer d if all these arrows hold. The arbitrary-dimension isometry-invariant corollary at 1295–1328 is stated as a consequence, and its label is not directly invoked in the subsequent induction proof ranges examined.
- 5539–5554 obtains the complex-plane result *after* M_2, via ordinary spectral scalar extension and compactness. It is not a premise of the abstract contradiction.

The explicit label references in the examined ranges show no direct appeal to the final all-dimensional theorem or its Hilbert-space corollary as an induction premise (mentions at 1332, 2483, 2531, 5532 announce or conclude the proof). Ordinary versus modular geometry must not be conflated: use of an ordinary all-dimensional theorem does not itself establish modular compatibility. The scan is a narrow syntactic/statement-level check, not proof that every unstated implication or external dependency is noncircular. Local geometric comparison, scalar extension compatibility, exact signed multiplicity, uniform structural widths and precision-independent costs are still open.

## 5. Exact finite checks
Exhaustive toy scalar examples over signed integer entries and dyadic weights. Code is pure finite algebra, independent of any computational architecture or security application.

```python
from itertools import product
from fractions import Fraction as F
# A toy finite signed tensor indexed by public settings v and labeled pairs i.
# Distinct i can give the same coordinate b(i), intentionally.
N=0; examples=0; unequal=0
for b in product(range(2), repeat=3):
    for old_exp in product((-1,0,1),repeat=3):
        for values in product((-1,0,1),repeat=4):
            # v=(bucket, new exponent), two equally weighted contributions
            settings=[(-1,-2),(0,0),(1,1)]
            total=F(0); regroup=F(0); dedup=F(0)
            for k,j in settings:
                for r in range(2):
                    wanted=sum(values[2*r+b[i]] for i in range(3) if old_exp[i]==k)
                    fibers=[sum(old_exp[i]==k and b[i]==z for i in range(3)) for z in range(2)]
                    grouped=sum(fibers[z]*values[2*r+z] for z in range(2))
                    assert wanted==grouped
                    total+=F(2)**j*wanted
                    regroup+=F(2)**j*grouped
                    dedup+=F(2)**j*sum(values[2*r+z] for z in range(2) if fibers[z])
                    N+=1
            assert total==regroup
            examples+=1
            unequal+=total!=dedup
print("fiber identities",N,"signed sums",examples,"dedup counterexamples",unequal)
```

Observed: fiber identities 104976; signed sums 17496; dedup counterexamples 5184. The first count is the number of checked individual equalities, the second is the number of tested finite scenarios, and the third is the number of those scenarios where deleting repeated coordinate values changes the sum. These finite checks do not certify the nonlinear or asymptotic claims of [AR].

## 6. Status and next task
The exact labeled-fiber summation identity, abstract bounded-load inequality and final logical specialization are proved under explicit hypotheses. No direct circular reference was found in the scoped source scan; no decisive mathematical gap or BSD verification established. As remaining obligations, retain all the upstream premises rather than treating the modular-flat result as proved. Next: move to [AR] Part IV at 5559 onward and isolate the field-trace multiplier/denominator estimates; then reconnect to BSD packet law (4.108), auditing general [36] comparisons. Keep the historical baseline unchanged.
