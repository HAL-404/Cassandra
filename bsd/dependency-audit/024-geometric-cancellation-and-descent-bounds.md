# 024 — Geometric cancellation and descent bounds
Date: 2026-12-21. Continuation of audit 023; independent pure-mathematics track.

## Sources and scope
Read current charter, research log, and audit 023 before this increment. Candidate dependency [AR], *Arithmetic tensor geometry*, source dated 2026-12-11, pinned at [commit 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4778), blob 0a77d073455e0aad605714aed0fc009598b633a6: lines 2638–2651 (parameters), 3870–3901 (stage/height conventions), 4778–5042 (descent), 5044–5068 (iteration). The uploaded BSD manuscript SHA-256 was freshly checked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This candidate-dependency audit is not a statement of accepted pre-December-19 mathematical knowledge; historical baseline files are unchanged. Historical reference at 5032–5042: K. E. Batcher, “Sorting networks and their applications,” AFIPS Spring Joint Computer Conference (1968), pp. 307–314, DOI [10.1145/1468075.1468121](https://doi.org/10.1145/1468075.1468121); bibliographic record confirmed via [CiNii](https://cir.nii.ac.jp/crid/1363951795753981824), publisher full text inaccessible in this run. Not used as an independently checked exact-contraction theorem.

## 1. Height and uniform size arithmetic (conditional)
Use base-two logarithms as in [AR]. Fix t in (0,1), b0 nonnegative, and g_(i+1)=floor(t g_i)-b0 while g_i >= (log h)^2. For positive heights g_i <= t^i h. Consequently J=O(log h/log(1/t)), and more precisely J <= 1+log h/log(1/t) for sufficiently large h. At any retained layer i<J, W_i=2^(13i) ceil(D h^(2κ)), D=Y h^(-a)+e. Since D>=e>=1, and 13/log(1/t)<κ, W_i=O(D h^(3κ)), uniformly; the ceiling costs at most a factor two. Geometric sums through any layer are <=(8192/8191)W_i. From g_0=h-(A+10)log h and 2^g0=P/h^10, monotonicity of positive g_i gives TR_i <= T 2^g0 ceil(h^(1+κ)) = O(e h^(-9+κ))=o(e) for κ<1.

The abstract load-balancing statement is correct: arrange nonnegative sorted loads x_1>=...>=x_(rd)>=0 cyclically into r cells, d per cell. The maximum and minimum cell sums differ by at most x_1, because at each round the difference x_(jr+1)-x_(jr+r) is bounded by x_(jr+1)-x_((j+1)r+1) (append zero), which telescopes. If individual volume is <=CW_i/(rd), total enabled volume <=W_i/16, d>=16C, every cell has enabled volume <=W_i/(8r). For m=ceil(W_i/(rR_i)) the common rounded total U_i=rmR_i satisfies W_i<=U_i<W_i+rR_i<=2W_i eventually. This proves the scalar load and padding inequalities only, not the canonical extension and identical-layout hypotheses.

The propagation of the asserted enabled-volume cap is arithmetically consistent: 200W_i+o(W_i) <= W_(i+1)/16=512W_i. The accumulated retained sizes are O(D h^(3κ) polylog h)=o(D h^(4κ)), assuming the per-layer bounds have uniform constants and delayed contributions really are uniformly little-oh. A per-layer little-oh that depends uncontrolledly on the layer would not suffice.

## 2. Independent Euclidean estimate
For positive a and nonnegative b,
sqrt(a^2+b^2)-a = b^2/(sqrt(a^2+b^2)+a) <= b^2/(2a).
If the two end segments of a line have longitudinal components >=L-C_a q and transverse norms <=C_b q, their combined excess is <=C_b^2 q^2/(L-C_a q), at most 2 C_b^2 q^2/L whenever L>=2C_a q. This proves an explicit version of the geometric bound at 4940–4987. Suppose the intermediate collinear segments and marked length-two intervals partition the longitudinal displacement 2L and the marked intervals have total length 2rmN_c. Then the unmarked total length over E lines is at most 2LE-2rmN_c+2 C_b^2 E q^2/L. Under the candidate's separate local value premise 2rmN_c-U_i/(2M), addition cancels the marked length exactly. Normalizing by L=L0 q gives
    2E + 2 C_b^2 E/L0^2 - U_i/(2M L0 q).
If U_i/q>=c_* E with c_*>0 independent of h and stage, choose L0>=max(2C_a,8M C_b^2/c_*,1). Then the normalized bound <=2E-δE with δ=c_*/(4M L0)>0. The same δ works uniformly if the assumed constants are uniform. This is a geometric inequality, not verification of the modular spectral functional or local substitution premise. Without cancellation or uniform c_* the conclusion does not follow. In a finite tensor contraction, equivalence of inserted identity factors requires exactly the specified serial equalities, no extra shared variable among formerly independent components; this remains a structural hypothesis of the candidate construction.

## 3. Abstract two-error window
Write B=2048E, W=W_i>=E, U>=W, and assume at most 2^(C1 W) contributing signed unit-weight paths with all relevant calls cut, summed over descriptors (or an equivalent absolute-weight bound). The count must be independent of accuracy c; integrality alone provides no magnitude bound. For j<-B-(C1+2)W the absolute total is <=2^(-B-2W)<2^(-B). For j>=B, integrality makes those terms integer multiples of 2^B. For retained j, -B-(C1+2)W<=j<B, the local high error divisible by 2^(cU) remains divisible by 2^B after scaling since
    cU+j >= (c-C1-2)W-B >= B
when c>C1+5000. Local absolute low errors <=2^(-cU) have contracted total <=2^(C1 W+B-cU)<=2^(-B) under the same absolute-weight hypothesis. These operations are in a telescoping sum of complete expressions, not a later rescaling of previous errors. Include both truncation and replacement contributions: per layer low magnitude <=2*2^(-B), plus initial compression <=2^(-B). With J=O(log h), E=2^(h+o(h)) from [AR] 2651, (2J+1)2^(-2048E)<=2^(-1800E) for sufficiently large h. The high sum is also divisible by 2^(1800E). This verifies the numerical implication, with the factor two made explicit. The precision-independent absolute path bound C1 and signed-canonical contraction remain independent premises (audit 023).

## 4. Outer affine descent
Let α=a-4κ>0. The stated recurrence in [AR] 5044–5068 is Y_(j+1)<=h^(-α) Y_j+e h^(4κ). By induction,
    Y_j/e <= h^(A-jα)+h^(4κ)(1-h^(-jα))/(1-h^(-α))
from Y_0/e<=h^A. For a fixed integer j>A/α, first term tends to zero; second is o(h^(ε/2)) if 4κ<ε/2. The stopping rule therefore reaches the desired numerical size bound, conditional on each descent lemma being applicable. With fixed j, any per-descent additive absolute errors <=2^(-1800E) sum to <=2^(-1000E) eventually; divisible contributions keep divisibility by 2^(1000E). The simultaneous strict spectral bound on the sum of discarded terms additionally needs the source's spectral sum inequality and descriptor-count estimate; arithmetic here does not prove them.

## 5. Exact finite checks
The following standalone Python 3 exercise tests only rational scalar inequalities on synthetic values. No cryptographic target or operational use; it is not an empirical test of BSD or of the candidate spectral theorem.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement
# Convex Euclidean upper bound: sqrt(a^2+b^2)<=a+b^2/(2a).
geom=0
for a in range(1,41):
    for b in range(0,31):
        assert (F(a)+F(b*b,2*a))**2>=a*a+b*b
        geom+=1
# Layer error ledger; use scaled-down illustrative constants B, C.
errs=0
for E in range(1,5):
    B=8*E
    for W in range(E,E+7):
        for U in range(W,2*W+1):
            C=3;c=C+18
            jmin=-B-(C+2)*W
            assert c*U+jmin>=B
            assert C*W+B-c*U<=-B
            assert C*W+jmin==-B-2*W
            errs+=1
# Affine recurrence and geometric sum, exact rational.
rec=0
for q in (F(1,2),F(1,3),F(1,7)):
    for b in range(1,7):
        for x0 in range(1,11):
            x=F(x0)
            for n in range(1,9):
                x=q*x+b
                assert x==q**n*x0+b*(1-q**n)/(1-q)
                assert x<=q**n*x0+b/(1-q)
                rec+=1
print("geometric bounds",geom,"error-window checks",errs,"affine recurrence checks",rec)
```

Observed: geometric bounds 1240; error-window checks 182; affine recurrence checks 1440. All assertions passed.

## 6. Status and next obligation
Verified the scalar size bounds, cyclic averaging, Euclidean excess/cancellation implication, and numerical error/affine recurrence conditional on explicit upstream hypotheses. No decisive mathematical counterexample to the manuscript found in this increment. Full canonical-extension/layout, precision-independent absolute-weight estimate, local spectral premises, and spectral sum inequality remain unverified. Next: inspect [AR] final acceleration assembly after 5069, focusing on the theorem's fixed-exterior-index and spectral-sum hypotheses; then return to modular-flat induction and the link back to BSD packet law (4.108). General [36] comparisons, field-extension descent and BSD remain unverified. 
