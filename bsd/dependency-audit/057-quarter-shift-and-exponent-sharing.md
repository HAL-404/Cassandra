# Audit 057 — exponent sharing, exact quarter shift, and sharp circle separation

Date: 2026-12-23 (America/Chicago). Continuation of [056](056-local-value-uniform-error.md). Scope: Diagonalization/Defs.lean 248–361 and NoVertexReduction.not_near_add_quarter (96–104). Finite arithmetic and circuit proof reconstruction, not Lean kernel verification or independent BSD proof.

## 1. Sources and historical baseline

Candidate public lsernau/abc-lean pin `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`:
- [Diagonalization/Defs.lean 79–114, 248–361](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/Defs.lean#L248-L361), blob `a4b1ea0784e263d893b8d368a3b033582c187a86`: TermCode.read, exists_sum_share_eq, TermCode.exists_read_eq, isLocalValue_read_add_quarter.
- [Circuit/Local.lean 58–79](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Local.lean#L58-L79), blob `d0c6d7430cfbff1e67318ce1bdffa8e1c0dcdfe4`; [Circuit/Arithmetic.lean 24–84](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Arithmetic.lean#L24-L84), blob `7314f365c1679466df9f7be500e8b519f44ef035`; [Circuit/Basic.lean 36–52, 81–211](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Basic.lean#L36-L211), blob `d5d543ec28daa5876e6f505d68eda980b7393773` (multi-output inductive gate model).
- [Growth/Scale.lean 42–97, 127–139](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Growth/Scale.lean#L42-L139), blob `a1e3c2b838944ffd6fbad4eca651081d2baf6f80`; [NoVertexReduction.lean 96–177](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/NoVertexReduction.lean#L96-L177), blob `bdc51157a38ae04966b922d53e8788c9a7610863`.
- Uploaded BSD manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf*, SHA-256 rechecked `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. This increment addresses a seed dependency, not a direct arithmetic claim of the paper.

Historical reference (separate from post-baseline candidate): S. Aursukaree, T. Khemaratchatakumthorn, P. Pongsriiam, *Generalizations of Hermite's identity and applications*, Fibonacci Quarterly 57(2), 126–133 (May 2019), [journal PDF](https://www.mathstat.dal.ca/FQ/Papers/57-2/pongsriiam02072019.pdf), abstract and Theorem 3.1 (n terms). This gives the classical floor sum for real x and positive integer n; it does not imply the candidate's bit-width or circle-valued local computation without additional arguments. No historical baseline edits.

## 2. Exponent sharing, including no-wrap and gate count

Let k<=σ0, I=2^k, B=σ70<=I, and M=2^(4k+2)=4I^4. The input q is a residue with ordinary representative 0<=q<=I B; j=0,...,I-1. The source defines shares s_j=floor((q+j)/I) from the high bits of the sum of two residues. There is no wrap: q+j<=I²+I-1<4I^4 for I>=1. In particular it is safe to take the high bits of the computed residue rather than an overflowing sum.

For any integer q and positive integer I (not just powers of two), Euclidean division q=Ia+r, 0<=r<I gives s_j=a for j<I-r and a+1 for the remaining r values. Hence sum s_j=Ia+r=q. For the source's nonnegative q the shares are in [0,B] because q+j<I(B+1). This proves the integer instance of Hermite's identity exactly; it also describes each individual share. **Sharpness:** each share differs from q/I in absolute value <1 except equality when r=0, which gives difference 0. At q=IB all shares equal B; any nonnegative sharing with sum IB has some share >=B. Thus a uniform upper bound strictly smaller than B is impossible.

Set n=floor(log2 B)+1. Then B<2^n<=2B<=B²<=σ71 (B>=2). Also n<=k+1 since B<=I, so the selected high bits fit. This proves the required power-of-two codomain and integer sum. The original source asks for an existential n, not this particular minimal choice. One can alternatively split q into quotient and remainder and give the increment to the last r nodes; same shares without the full-width addition. Counterexample if no-wrap condition is forgotten: I=2, M=64, q=63 gives intended shares 31,32; taking the second sum modulo 64 before division gives 31,0, incorrect. This violates q<=IB with B<=I and so does not refute the original theorem.

Gate certification in the source's model: write S=σ0>=2 and D=4k+2<=5S. Zero-extension of j, copies and high-bit selection are free by Computes.input/const and BitIndex. A D-bit adder needs at most D padded read strings: each reads two input digits and the carry, and outputs parity and majority from the same three-bit read string (two output functions of one gate); induction on low bits establishes the usual binary sum, final carry discarded for residue addition. All read widths fit ℓ+8. If q has <=σ900 gates, combine those and at most D additional gates, no repeated computation; D<=σ900 by scale growth. Thus sum <=2σ900<=σ901. All n high bits are outputs of this same circuit, not n separate adders. This gives a direct paper-level bound σ901 for the share circuit rather than σ950, conditional on the original abstract coding model; the existing σ950 bound is valid. No claim about ordinary Boolean gate counts of arbitrary input q circuit.

## 3. Signed residue decoder with natural upper caps (280–301)

For each of d=c+1 coordinates let 0<=m_i<M; H=M/2. Define τ_i=m_i for m_i<H and τ_i=m_i-M otherwise. This is the unique signed representative in [-H,H-1], including the midpoint being negative. Since each cap_i is a nonnegative integer, all negative representatives satisfy their upper cap. Thus τ_i<=cap_i iff (m_i>=H) OR (m_i<=min(cap_i,H)). The minimum matters: cap may exceed modulus and must not itself be cast modulo M, which can introduce a false small cap. For example M=8, cap=8, m=3 is within cap, but cap modulo M=0 would wrongly exclude it.

Let Within be the conjunction of these predicates and set

    power(m) = m_0 if Within and m_0 < H, else 0.

Then power is a nonnegative residue representative <=cap_0. With the ring convention term(τ)=(-2)^(-τ_0)X^τ, read in R/Z equals [(-2)^(-power(m))]:
- if Within and τ_0>=0, this is its coefficient, including q=0 -> [1]=0;
- if outside cap, read=0 and power=0 -> [1]=0;
- if τ_0<0, the coefficient is an integer and also reads 0, whether or not other caps hold.
There is no assertion of equality in R before quotienting. No narrowing of allowed cap values and no nonnegativity assumption on the other signed exponents is needed.

Explicit circuit: compare each residue to a fixed constant by a prefix comparator scanning high to low (one two-bit gate per position enough, constant comparison bit wired in: update predicate for prefix order; equivalently scan low to high, replacing comparison whenever the new more significant bit differs), then combine with sign/high bit by OR, conjoin d predicates and nonnegative sign, and output each bit of m_0 masked by the final flag. For d<=S+1<=2S and D<=5S, at most dD+2d+1+D<=15S² padded read strings suffice (constant inputs free and repeated reads harmless). This <=σ3 since σ3>=S^8 and S>=2. Direct level 3 is far within source σ800; no changes to actual evaluator bounds.

## 4. Uniform sum and quarter branch (315–361)

The starting local test at node j on (α_j,ω_j) returns (T_j,t(ω_j)), with t a code vector of d residues, and word length w that holds this pair. Ring-communication primitive Local.lean 62–79 works over any additive commutative monoid. Keep the first/verdict component unchanged. At round i=0,...,k-1 take the old word at j and j+2^i and sum the residue-vector components. Inductively after i rounds the component is sum_{r=0}^{2^i-1} t(ω_{j+r}); in the next round two disjoint cyclic blocks of length 2^i concatenate (within the whole ring of size 2^k), giving the asserted block. Final block runs over every node once. Thus all nodes have m=sum_j t(ω_j) in the residue ring with original T_j; k synchronous rounds count 2k word reads including self-reads (source's convention). Per-round vector addition is dD read strings, ≤10S², with verdict copied. The word fits at every round since result is always same pair type, no growing integer word. This is neither an approximate asynchronous fixed point nor a proof of linear runtime on arbitrary networks.

Assume precisely from 315–319: k,c<=σ0, size Ω<=σ900, P+2k+1<=σ40, size(Prop×TermCode)<=w, cap_0<=I B and B<=I, and a distinguished ω0 with t(ω0)=0. For common m define q(m)=2 if m=0, otherwise power(m). Then q<=I B because cap_0<=I B for nonzero branch and 2<=I B for zero branch. It need not be <=cap_0 in zero branch; that stronger condition is not required. q circuit can test zero vector by OR of its dD bits and multiplex the decoder and constant 2, adding at most dD+D gates; even conservatively ≤32S² overall. Together with section 2 this fits σ950. At the final self-word read node j returns q(m)'s share s_j and verdict

    A_j = (ω_j=ω0) if m=0, else T_j.

Comparing the own guess code to the fixed ω0 uses <=size Ω+1 gates (injective code; compare each input bit to a constant then AND), and a final select uses a bounded number of gates. The q/share circuit and this comparison, when viewing m as the read-word bits, together fit σ1000 by scale growth. Thus the word count is P+2k+1 and all resulting exponents <2^n<=σ71. This checks that the construction is an IsLocalValue at the claimed levels; it is not enough simply to express the sum mathematically without the local algorithm.

For any family ω, exact summation of the shares gives product_j(-2)^(-s_j)=(-2)^(-q(m)) in R. Evaluate the new accepted weight in R/Z:
- If m≠0, the new acceptance is all original T_j and weight agrees with read(m) by section 3. Such a family cannot be identically ω0.
- If m=0, old weight is zero modulo 1 because term(0) has coefficient 1 and all caps nonnegative. New acceptance iff every ω_j=ω0. That unique family has new weight 1/4, regardless of original verdicts; all others contribute 0.
Summing over finite families proves the exact quarter shift, with no error. Even if all original verdicts reject or many distinct families have zero code sum the result holds. In particular a uniform extra factor of 1/4 for each zero-code family would be wrong: two guess options with both codes zero at two nodes give four such families and would contribute 1=0 mod one, not 1/4. Also, if the reservoir condition is removed the shift can disappear: one possible guess, I=2, code 1 in modulus 8, cap 3, both verdicts true yields m=2, old weight 1/4, unchanged by the branch, rather than proposed 1/2.

**Optional generalization under the same finite/circuit framework:** t(ω0)=0 is sufficient, but the proof needs only I*t(ω0)=0 in the residue vector module, since the distinguished all-ω0 family then belongs to the zero-total branch. Nothing else uses pointwise zero. For instance modulus 8, I=2, t(ω0)=4 has total 0. This illustrative small modulus is a model of the finite algebra, not a source-admissible modulus for k=1 (source M=64, corresponding example code 32). More generally replace 2 on the zero-total branch by any fixed nonnegative d0<=I B (and d0<M); same arithmetic gives a shift [(-2)^(-d0)] with no extra guesses, under the same circuit and size rules. d0=0 gives zero shift rather than a nontrivial one. This does not claim every dyadic shift arises from a single reservoir.

## 5. Sharp circle obstruction (NoVertexReduction 96–104)

For any x,y∈R/Z, define A=||y-x-1/4|| and C=||x-y-1/4||, norm distance to nearest integer. Their signed arguments add to -1/2; triangle inequality gives 1/2<=A+C, so both <=1/8 impossible. A stronger exact identity holds: write z=y-x-1/4, r∈[-1/2,1/2] representing z; the other argument is -z-1/2. Directly ||z+1/2||=1/2-|r| (both r signs, endpoint ties included). Hence A+C=1/2 exactly. Thus incompatible for any errors ε1+ε2<1/2, and equality threshold is sharp: x=y gives errors 1/4 each; arbitrary nonnegative ε1,ε2 with sum >=1/2 permit at least one split of 1/2 into distances bounded by them, achieved by a suitable difference y-x. This is a paper-level strengthening of the circle lemma, not yet a verification of the evaluator delivering the requisite inequalities. The quarter is optimal for the symmetric translation obstruction (the norm of twice the shift cannot exceed 1/2).

## 6. Executed exact checks

Standard-library Python, no services. Tests include signed Hermite floor sums, upper endpoint shares/no-wrap, exhaustive signed cap decoding across synthetic small moduli including caps >=half and >=modulus, synchronous block sums, exact quarter shift for all tested verdict choices and code families, two assumption counterexamples and sharp circle distance identities. Smaller moduli intentionally test finite algebra rather than the full growth-scale parameter regime. First execution caught missing import of prod; corrected and rerun in full as recorded below.

```python
from itertools import product
from fractions import Fraction as F
from math import prod
from collections import Counter
C=Counter()
def lift(r,M):
    return r if r<M//2 else r-M
def dyadic(q):
    return F(-2)**(-q)
def read(m,cap,M):
    al=tuple(lift(r,M) for r in m)
    return dyadic(al[0])%1 if all(x<=y for x,y in zip(al,cap)) else F(0)
def power(m,cap,M):
    H=M//2
    within=all(r>=H or r<=min(b,H) for r,b in zip(m,cap))
    return m[0] if within and m[0]<H else 0
def shares(q,N):
    return [(q+j)//N for j in range(N)]
for N in range(1,33):
    for q in range(-N*N,N*N+1):
        a,r=divmod(q,N)
        ys=shares(q,N)
        assert sum(ys)==q and Counter(ys)==Counter([a]*(N-r)+[a+1]*r)
        C["floor identities"]+=1
for k in range(1,7):
    N=2**k; M=2**(4*k+2)
    for B in range(2,N+1):
        n=B.bit_length()
        assert B<2**n<=B*B
        for q in (0,1,N-1,N,N*B-1,N*B):
            assert all(0<=a<=B and a<2**n for a in shares(q,N))
            assert all((q+j)<M for j in range(N))
            assert sum(shares(q,N))==q
            C["share width endpoints"]+=1
# synthetic small moduli for decoder exhaustiveness
for M in (4,8,16,32):
    for m in product(range(M),repeat=2):
        for cap in product((0,1,M//2-1,M//2,M,M+3),repeat=2):
            q=power(m,cap,M)
            assert 0<=q<=cap[0]
            assert read(m,cap,M)==dyadic(q)%1
            C["signed cap decoder"]+=1
# synchronous block sum in a commutative residue ring
for N in (1,2,4,8):
    for a in product(range(3),repeat=N):
        cur=list(a)
        for i in range(N.bit_length()-1):
            cur=[(cur[j]+cur[(j+2**i)%N])%8 for j in range(N)]
            assert cur==[sum(a[(j+r)%N] for r in range(2**(i+1)))%8 for j in range(N)]
            C["round invariants"]+=N
        assert all(x==sum(a)%8 for x in cur)
        C["allreduce arrays"]+=1
# exact quarter-branch weighting, including relaxed dummy condition N*t(0)=0
for N in (1,2,4):
    M=8
    for m0,m1 in product(range(M),repeat=2):
        if N*m0%M: continue
        for cap in (0,1,3,4,8):
            for mode in range(4):
                old=F(0); new=F(0); zero_count=0
                for omega in product(range(2),repeat=N):
                    m=sum((m0,m1)[a] for a in omega)%M
                    verdict=[mode==0 or (mode==1 and a==0) or (mode==2 and a==1) for a in omega]
                    orig=read((m,),(cap,),M) if all(verdict) else F(0)
                    yes=all(a==0 for a in omega) if m==0 else all(verdict)
                    q=2 if m==0 else power((m,),(cap,),M)
                    loc=prod(dyadic(s) for s in shares(q,N)) if yes else F(0)
                    assert (loc-orig-(F(1,4) if all(a==0 for a in omega) else 0))%1==0
                    old+=orig; new+=loc
                    if m==0 and yes: zero_count+=1
                    C["quarter branch tuples"]+=1
                assert (new-old)%1==F(1,4) and zero_count==1
                C["quarter identities"]+=1
# missing reservoir: one guess, both nodes have code 1, total 2 != 0
assert read((2,),(3,),8)==F(1,4)
assert (dyadic(power((2,),(3,),8))-F(1,4))%1==0
C["missing reservoir witness"]+=1
# incorrectly keep all zero-sum guesses: two choices, two nodes, codes both zero
assert (4*F(1,4))%1!=F(1,4)
C["zero multiplicity witness"]+=1
# opposite quarter shift distances add to 1/2 exactly
def norm(x):
    a=x%1
    return min(a,1-a)
for D in (4,8,16,31,64):
    for i,j in product(range(D),repeat=2):
        d=F(i-j,D)
        A=norm(d-F(1,4)); B=norm(-d-F(1,4))
        assert A+B==F(1,2)
        assert not (A<=F(1,8) and B<=F(1,8))
        C["circle distance pairs"]+=1
print(dict(C))
```

Actual successful output:
```
{'floor identities': 22912, 'share width endpoints': 720, 'signed cap decoder': 48960, 'allreduce arrays': 6654, 'round invariants': 158130, 'quarter branch tuples': 11840, 'quarter identities': 1120, 'missing reservoir witness': 1, 'zero multiplicity witness': 1, 'circle distance pairs': 5393}
```
All arithmetic exact; no floating errors. No Lean/lake installed in this environment. Tests substantiate the arithmetic under controlled parameters; proofs separately address general statements and source hypotheses.

## 7. Handoff

Exponent sharing, signed cap decoder, synchronous sum, exact quarter shift, and circle obstruction reconstructed. The efficient gate-count alternatives are paper-only and do not modify source complexity claims. Next: evaluator Listing and Evaluator.lean, in particular `exists_isLocalValue_add_quarter` / `PeriodicVertexModel.isLocalValue` (need confirm precise construction and uniformity, not merely the quarter-shift lemma); then NoVertexReduction.not_reducesVertices_twice 116–177 and scale instantiation. 041 geometric approximation/first-minima dependency remains open. The diagonal contradiction is not yet established independently, and neither non-tree seed, ERH nor BSD is proved by this increment. No public release or expenditure.
