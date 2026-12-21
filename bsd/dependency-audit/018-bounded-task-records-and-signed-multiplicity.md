# Audit 018 — bounded task records and exact signed multiplicity

Date: 2026-12-21 (America/Chicago). Continuation of audit 017, not a fresh BSD proof. Status: **limited conditional reconstruction; no global verification**.

## Sources and scope

* Newer-claim docket: [AR], pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, main.tex blob 0a77d073455e0aad605714aed0fc009598b633a6, lines 3650–3789 (aggregate checks, local tables, evaluation, multiplicity/caps; the next subsection begins after these paragraphs). Compare compressor lemma and its hypotheses at 2870–3010 and audits 016–017 for preceding algebra. Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked; no changes to the baseline or source.
* Historical dependency, independently checked: Yuri Gurevich and Saharon Shelah, “Nearly Linear Time,” in *Logic at Botik '89*, LNCS 363 (1989), pp. 108–118, Theorem 2 proof, [university-hosted PDF](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf). Their trace verification sorts records by address and time, checks initialization and consecutive values. This is a language-class simulation, not by itself a theorem of signed path-count preservation. Historical sorting background: K. E. Batcher, “Sorting Networks and Their Applications,” AFIPS (1968), pp. 307–314, [DOI](https://doi.org/10.1145/1468075.1468121); bibliographic check only, not a verification of the later lifting lemma. Both predate the cutoff; neither is a new BSD claim.
* Scope of this note: finite formal signed contractions and record arithmetic. No claims about security or concrete cryptographic instances.

## 1. Exact centered report

Let L be the lane count, t a positive divisor of L, and partition the lanes into L/t groups of size t. Let ell_x be their integer loads, mu = sum_x ell_x/L, and S_G their group totals. Expand the square:
 
    L sum_G (S_G-t mu)^2
      = L sum_G S_G^2 - 2Lt mu sum_G S_G + L(L/t)t^2 mu^2
      = L sum_G S_G^2 - t (sum_x ell_x)^2.

This is exact, with no approximation or statistical sampling. For |ell_x| <= B both sides have magnitude at most 4 L^2 t B^2, so O(log L + log B) bits suffice. In the source hypotheses L<=H=h^K and B is polynomial in h with fixed exponents; these are O(log h)-bit local words with constants permitted to depend on K. Summing reports over at most V^O(1) positions gives O(h)-bit aggregates where h is of order log V. Global rational threshold comparisons must use cleared denominators, fixed rounding and a fixed tolerance; they are not local single-word operations.

The source requires reports for *every* candidate transform, including those that fail: otherwise choosing any passing transform could multiply the number of histories. Its bounded candidate count O(h^(2 beta) polylog h) follows from the high-index bound H_hi<=U0, conditional on the previous shear-list construction. Global settings encode block totals/maxima, local settings encode base reports. Their counts follow from the previous O(s_i h^gamma) bases per phase and O(log h) phases. Local candidate scans, sums and comparisons use exact arithmetic. Public aggregation over V^o(1) graph blocks and polynomially many reports is V^o(1) bits/work, assuming the pinned bounds. This establishes the report identity and checks the scale, not an implementation of all record joins.

## 2. Canonical-extension lemma (proved under explicit hypotheses)

Fix a finite signed contraction, its exterior parameters and open pins. Suppose that a formal history specifies each numbered histogram and each digit choice exactly once; all required layout/report decisions are deterministic functions of prior history, with fixed ties; each internal label is a single shared variable (even if copied to two ports); all records and padding are canonical; and detached/absorbed sums are evaluated exactly in the local table before digit selection. Suppose the deterministic checks verify each of these conditions at its source, in an acyclic dependency order. The local final signed table entries are in {-1,0,1}.

Then for each admitted nonzero formal history and shared-label assignment there is exactly one accepting record assignment, with the same product of signs. Proof: induct on the dependency order. At the first step, the exterior parameters determine the original tables. Given the preceding values and the designated history choices, deterministic computations force each report, route, width, tree and copy. Canonical padding forces every remaining bit, so the extension exists and is unique. Conversely the checks force equality at each step by the same induction; a zero table entry rejects, and a nonzero one contributes its sign. Summing over the surviving histories preserves the weighted signed sum, exactly (zero arithmetic error); no assumption of positivity or correspondence to individual pre-contraction paths is made. In particular a contracted coefficient may vanish by cancellation. A single unchecked binary pad duplicates the contribution of a unit entry (1 becomes 2); two endpoint copies are not two independent labels, and re-guessing an absorbed variable can likewise change multiplicity.

Application to the source (conditional on all source-side record checks): the report and layout choices consist of loads/statistics, first passing transform, cuts, group sizes and best placement with fixed ties and count tests. Records follow prescribed source/XOR order and copies must be verified at their source; retain histograms/digit choices as formal history, never as unchecked auxiliary paths. At the final base evaluate the signed table once for each position, not by guessing an additional witness for absorbed selector sums. This proves the necessary uniqueness implication. It does not follow merely from a decision-verifier simulation or from an equality of signed scalar sums; the pointwise uniqueness proof is needed to transfer the path bound used in audit 017. The complete phase-by-phase local task implementation and subsequent large-word trace lifting are not independently certified.

## 3. Bound ledger, conditional on preceding geometric layout estimates

The source's high/low coset property follows algebraically for the shear (g,l)->(Ag+B,l+Mg): fixing g fixes the destination high index and translates the low coset bijectively. Provided subsequent subdivisions consume only designated high coordinates, the initial low coset remains together, so its open interval of Q bits reaches one final base. A cut field in source lane order has two endpoints even if they lie in one task. Count its shared message once for traffic and both reads for work. Active arc widths are bounded in sum by X_* and the padded cut widths by S h^(-0.03), as in audit 017.

The source's metadata estimate is

    s_i h^O(1) + O(log h * s_i h^gamma (H/w)
                         (h^(2 beta)+h^(4 gamma)) polylog h).

Relative to S_i=s_i H, with w of order h^kappa0, gamma=.002, beta=.05, kappa0=.25, the second exponent is .002-.25+.1=-.148, before logarithms. For any fixed polylog power, this is O(S_i h^(-.07)) as h grows, with slack .078 in the exponent. For the first term the conclusion requires the exponent to be basic (independent of K and chosen accuracy rates); then choose K sufficiently large to dominate it. These are asymptotic bounds, not numerical guarantees at small h. With that prerequisite, metadata plus cuts <= S h^(-.01) for large h, and W <= X_*+S h^(-.01). Uniform input reading takes time proportional to F_i+W_i, up to a polylog factor and constant for both endpoints; slack permits the source's S_i h^(-.04) overhead. This arithmetic checks the claimed exponents, not every low-level operation's cost. Source caps must be checked for fixed header lengths and port counts *before* accepting task inputs; cap violation rejects and overlong lists must be rejected before allocating them. A bound on successful paths alone would be insufficient.

Finite table advice: the source bounds the key by O(h^gamma) field/leaf occurrences with O(h^(kappa0+gamma)) bits each; product O(h^(.254)) before delimiter/polylog factors fits h^.8 asymptotically. Fixed-length binary keys of that size yield at most 2^O(h^.8)=V^o(1) ternary answers. A uniform leaf table is described once with a repeat flag, not expanded w times; absorbed fields use lengths and contraction instructions rather than extra witness bits. This establishes a finite dictionary cardinality upper bound under the encoding hypotheses. Dictionary access is granted as a primitive in this lemma; it is not implied that an ordinary O(log h)-word RAM can directly address a superpolynomial dictionary. Its eventual implementation/preprocessing and trace costs must be checked separately.

## 4. Exact reproducible finite tests

Python 3 standard library only. The following checks toy signed contractions, explicit acceptance multiplicities and the centered identities. It is an abstract finite-algebra test, not validation of the full geometric compressor.

```python
from itertools import product
from collections import Counter
from random import Random
rng=Random(18021)

# Toy formal contraction: A,B are signed tables with active bit a,
# cut bit c, external bit x or y, and one absorbed local label t.
# Contract the absorbed local label before a binary digit expansion.
def digit(v,d):return (1 if v>0 else -1 if v<0 else 0)*((abs(v)>>d)&1)
cases=paths=bad=0
for _ in range(80):
    A={p:rng.choice((-1,0,1)) for p in product(range(2),repeat=4)}
    B={p:rng.choice((-1,0,1)) for p in product(range(2),repeat=4)}
    DA={(x,a,c,d):digit(sum(A[x,a,c,t] for t in range(2)),d)
        for x,a,c,d in product(range(2),repeat=4)}
    DB={(y,a,c,d):digit(sum(B[y,a,c,t] for t in range(2)),d)
        for y,a,c,d in product(range(2),repeat=4)}
    for x,y in product(range(2),repeat=2):
        old=sum(A[x,a,c,t]*B[y,a,c,u] for a,c,t,u in product(range(2),repeat=4))
        expected={}
        # Each admitted history fixes two level choices; active and cut
        # bits are independent shared labels. Absorbed t,u are not witnesses.
        for d,e,a,c in product(range(2),repeat=4):
            v=DA[x,a,c,d]*DB[y,a,c,e]
            if v:expected[d,e,a,c]=v
        assert old==sum((2**(d+e))*v for (d,e,a,c),v in expected.items())
        admitted=Counter()
        # Record protocol: public exponent report j; two copies of active
        # bit and cut bit for each endpoint; one forced-zero pad per port.
        for d,e,a0,a1,c0,c1,p0,p1,j in product(range(2),range(2),range(2),range(2),range(2),range(2),range(2),range(2),range(3)):
            if j!=d+e or a0!=a1 or c0!=c1 or p0 or p1:
                bad+=1;continue
            v=DA[x,a0,c0,d]*DB[y,a1,c1,e]
            if v:admitted[(d,e,a0,c0,v)]+=1
        assert admitted==Counter({(*k,v):1 for k,v in expected.items()})
        cases+=1;paths+=len(expected)
print("entry checks",cases,"nonzero signed histories",paths,"invalid metadata rejected",bad)

# Exact centered-group report clearing: L sum(S-t mu)^2 = L sum(S^2)-t sum(ell)^2.
from fractions import Fraction as F
reports=0
for L in (4,8,16,32):
    for t in (1,2,4):
        for _ in range(40):
            ell=[rng.randrange(1,32) for i in range(L)]
            S=[sum(ell[i:i+t]) for i in range(0,L,t)]
            mu=F(sum(ell),L)
            assert L*sum((s-t*mu)**2 for s in S)==L*sum(s*s for s in S)-t*sum(ell)**2
            reports+=1
print("centered report identities",reports)
# An unchecked pad or duplicated absorbed label gives multiplicity 2 for a unit.
assert sum(1 for pad in (0,1))==2
assert sum(1 for pad in (0,1) if pad==0)==1

```

Observed:
```text
entry checks 320 nonzero signed histories 546 invalid metadata rejected 240640
centered report identities 480
```

Invalid metadata rejected counts candidates with unequal copies, nonzero padding or wrong exponent; it does not count zero-valued admissible histories. Fixed seed 18021. All checks exact; zero numerical tolerance. These tests cannot establish universal asymptotic work or independent verification of BSD.

## 5. Open proof obligations

Next bounded obligation: independently locate [ET]/OGeometry Lemmas 10.2 and 14.2 and Leighton's columnsort Section 2, verify hypotheses, distinguish stable sorting from arbitrary matching witnesses, and check precise trace-record consistency/uniqueness conditions. The ordinary historical decision-verifier result is insufficient as a signed-count theorem. Local joins, explicit uniform task-code costs and dictionary access still require scrutiny in the full construction. Compression/acceleration, modular-flat dimension induction, field-extension descent, general [36] comparisons, packet law (4.108) and BSD all remain unverified. No decisive global counterexample or independent proof has been established. Historical pre-December-19 baseline untouched; no speculative premise promoted.
