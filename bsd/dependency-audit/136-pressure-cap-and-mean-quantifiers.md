# 136 — Common-block pressure cap and average quantifiers

2026-12-28 Central. Continued 135, main 741f71afcbd561167ee86b3648a2119d03503f4c. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (14a06bf25ee300d8b8d9e57f32135d9b7822db51), audit 135 (326c7c89131a52740cfe9080e430a22e9a0e7a7e) before continuing; also read audits 029, 030 and 035 to avoid duplicating prior transfer/proximal results. Uploaded BSD manuscript SHA256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No changes to historical baseline.

## 1. Pinned sources and precise route

- [36] Dec 19 candidate, [TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Theorem 3.5 normalized product formula 9633–9693, configuration and sensor definitions 9740–9776, pressure definition and zero reading 9778–9823, cap proof 9824–9913, pressure system definition and localized packet theorem 10240–10338, uniform height bound §6.3.6 15440–15503, ordered limits thereafter. Identify statements by title/TeX label as well as printed cross-references: the localized packet estimate (B:packet) is cited as Theorem 3.24 in [34] and BSD. No changes to source.
- [34] Dec 19 candidate, [TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Arithmetic square introduction 10850–10903 explicitly uses finite common uniform family; simultaneous divisibility conditions 14847–14905, common average 15059–15067, initial entropy/height and local deductions 15490–15584, test variables 20105–20127, choosing systems once for all tests 22148–22195. This is not an assertion of pointwise entropy or height existence for every request in a single system.
- Uploaded BSD pp. 63–67, Proposition 3.43, explicitly chooses H and fixed means, transfers finite assertions as field parameter, and computes slot lengths internally before dividing by D. At p.66 the proof explicitly warns that errors small only after weighting do not imply small error at an individual place. p.107 Theorem 3.82 again uses same choices, and p.270 Prop.4.108 concerns transfer of proximal minima (finite CAT(0) comparison audited 030), not a direct consequence of pressure cap. Distinguish local mean over tensor functionals from finite uniform average over pressure systems, weighted finite place sum, and internal average over embeddings.
- Historical source: [Richard Stanley, Enumerative Combinatorics vol.1, §1.2, p.23 of PDF](https://math.mit.edu/~rstan/ec/ec1.pdf#page=23) (pre-cutoff), binomial coefficient and binary-subset formula; [Felix Gotti, MIT 18.211, Lecture 4, Theorem 1](https://math.mit.edu/~fgotti/docs/Courses/C.%20Combinatorial%20Analysis/4.%20Binomial%20Theorem/Binomial%20Theorem.pdf#page=1) binomial theorem. Direct elementary proofs below. No historical source is claimed to establish newer pressure or restriction geometry.

## 2. One shared nearly maximizing block: precise finite cap lemma

Conditional hypotheses: Theorem 3.5 and existing scalar/direct-sum/restriction laws, the uniform-in-t-and-functional boundedness after subtracting zero-reading baselines asserted in [36] §6.3.6, and the envelope increment comparisons proved there conditional on the earlier frequency analysis. Do not assume independent existence of functionals or verify the frequency comparisons merely by using them.

Fix a configuration and finitely many positive-size sensors, integer t, block index B=(N,I,J) with nonzero integral tensor T_B. Define penalty L_B=sum_q (s_q/t)(a_q I_q+b_q J_q), global G_t=sup_B (H(T_B)-L_B)/N, local g_(v,t)(P)=sup_B(P(T_B)-L_B)/N, common baseline b_t. The quantities after subtracting b_t are real and uniformly bounded by the conditional hypothesis; hence g-b_t is an admissible bounded test of the fixed positive normalized mean E_v,t. By restriction/pointwise domination g<=G_t. Select ONE B_t with global score >=G_t-delta_t, delta_t=1/t (attainment unnecessary). For every v and every local P,
  0 <= G_t-g_(v,t)(P) <= (H(T_B)-P(T_B))/N + delta_t.
This follows by using that same block in the local supremum, not by exchanging mean and supremum. Positivity and linearity of E give for any finite S of finite places
  sum_(v in S) n_v (G_t-E_v,t g_(v,t))
    <= A(T_B)/(Nt)+delta_t sum_(v in S)n_v,
where A is weighted archimedean log Euclidean norm (135). All T_B integral, so S may omit all other places. Baselines cancel exactly. No issue from delta_t times the sum of weights because S is fixed FIRST and finite. At a common nonprincipal ultrafilter on t, finite sums and inequalities persist; this follows directly from intersection of finitely many filter events where each bounded coordinate is within epsilon of its limit. After taking this limit the deficits remain nonnegative; take supremum of finite partial sums to define the nonnegative countable series. There is NO interchange of an infinite sum with a finitely additive mean or an ultralimit. No global uniform bound on sum of weights over all places is available.

Alternative baseline derivation, avoiding Stirling: for one zero sensor q=exp(-(a+b)/(2t)) in (0,1), the sum over I>=0 of C(I+N-1,N-1) q^I equals (1-q)^(-N) by the geometric series product. Normalize it to the law of a sum of N geometric nonnegative integer variables of mean q/(1-q). By elementary Markov inequality at least half its mass lies in 0<=I<=ceil(2Nq/(1-q)); hence some term there is >= (1-q)^(-N)/(2(ceil(2Nq/(1-q))+1)). The largest term is also <= (1-q)^(-N). Dividing log by N and sending N to infinity at fixed t proves raw pressure 2s log(1/(1-q)), exactly the supremum, with explicit log-error <= 2s log(2(ceil(2Nq/(1-q))+1))/N. The limit ordering is important.

## 3. Reconstruct degree and coefficient bounds

Let A=s(r-a), B=s(b-r), eta in (0,sa). The two intercept changes satisfy:
  0 <= (min(A+eta,B+eta))_+-(min(A,B))_+ <= eta,
vanishing outside (a-eta/s,b+eta/s). In the one-intercept case sum the change of positive-part minimum and the change of hinge (A-B)_+; total is in [0,eta], since min(A,B)+(A-B)_+=A and truncating min reduces its increment. Both changes vanish for r<=a-eta/s. Integrating against dr/r^2 gives the claimed bounds on normalized limiting pressure increments, CONDITIONAL on the source envelope comparison (not established by these elementary hinge identities alone). The second comparison includes baseline correction exactly: integrate hinge change by parts to obtain 2s log(s(a+b)/(s(a+b)-eta)); at infinity the boundary term vanishes since hinge difference bounded by eta.

For the selected block, let k=(I-J)/(Nt), d=I/(Nt). Raw gain from simultaneous intercept shifts is eta k, baseline unchanged. Raw gain from shifting first alone is eta d. If the old score is delta_t-near supremum then each gain is <= shifted raw pressure minus old raw pressure +delta_t. At fixed eta take t along the common ultrafilter and THEN eta down to zero. Thus limsup along the filter of k <= M=1/a-1/b, and of d <=1/a. More explicitly for fixed eta the upper bounds are 1/(a-eta/s)-1/(b+eta/s) and 1/(a-eta/s), up to error (delta_t+convergence error)/eta. This proves boundedness eventually along the filter even if N varies arbitrarily. Do not assume the same degree bound for all candidate blocks or reverse order of eta and t.

At a complex embedding, let Z_q=max_label |sigma z_q|, L number of labels. Each nonzero coordinate of T_B arises from one label word and one list of degrees; the ordinary records jointly separate the labels, and block restriction retains all individual indices. Therefore no hidden label collision. Its value is product of binomial coefficients and powers of readings. For each sensor choose beta>0, x=e^(-beta). The binomial theorem gives C(i,j) x^(i-j)<=(1+x)^i. Multiplying yields a bound x^(-(I-J))(1+x)^I Z_q^(I-J); for identically zero reading nonzero blocks force I=J and define 0^0=1. The number of nonzero entries is <=
  L^N prod_q C(I_q+N-1,N-1) C(J_q+N-1,N-1).
For N>=1 we have C(I+N-1,N-1)<=C(I+N,N)<=[e(1+I/N)]^N. Last inequality follows from binomial theorem at x=N/(I+N) (or (I+N)^N/N! with log N!>=N log N-N, including N=1). Consequently after dividing log norm by Nt, the dimension term is at most
  [log L+sum_q (2+log(1+I_q/N)+log(1+J_q/N))]/(2t).
On a filter event where all d_q bounded by C, this is <=[log L+2Q(1+log(1+Ct))]/(2t), with Q number of positive-size sensors. This tends to zero independently of N, and constants depend on the fixed configuration, not on the number of copies. The coefficient term is <=sum_q [k_q(w(z_q)+beta_q)+d_q e^(-beta_q)] after averaging over embeddings, since log(1+x)<=x. Though individual log Z_q can be negative, w(z_q)>=0 by ordinary product formula on a nonzero integral reading. Taking the common limit and using §2 gives the cap exactly as [36] B:tensor:cap, interpreted as a nonnegative sum:
  sum_v n_v D_v <= sum_q [M_q(w(z_q)+beta_q)+e^(-beta_q)/a_q].
One may optimize each beta_q separately: M>0, aM=1-a/b in (0,1), derivative M-e^(-beta)/a and positive second derivative. The optimum beta=-log(aM)>0 yields M[w(z)+1+log(b/(b-a))]. This is a convenient exact alternative expression. No asymptotic estimate about a varying number of sensors is asserted: the construction was for each finite configuration, before transfer.

## 4. Mean versus uniform quantifiers at the bridge

The local pressure definition is mean of supremum, not supremum of mean. Finite example: P_1 scores blocks A,B as (1,0) and P_2 as (0,1) with equal weights. Mean of individual suprema is 1; supremum of mean is 1/2. Same example with global H-score 1 for both satisfies pointwise domination and shows no common local maximizing block need exist. The proof in §2 instead fixes an approximate GLOBAL maximizing block and uses its local scores only as lower bounds; direction correct.

For [34] common pressure SYSTEMS, the uniform finite law is distinct from mean on local tensor functionals. In 15059–15067 and 15490–15584, author adds mean entropy/height bounds across requests using one finite family and uses a pointwise upper cap for the output entropy to bound the mean entropy of the first reveal from below. At this finite algebra step, if E(E1+E2)>=A+B-d and E2<=B+e pointwise, then E(E1)>=A-d-e; no selection of an individual witness follows. If E1<=A+f pointwise instead then E(E2)>=B-d-f. If E1,E2 are nonnegative these formulas remain valid with a positive normalized mean; no countable additivity required. The construction of the shared systems, aperture, residual entropy, and local height deduction remains conditional.

Counterexample for an invalid stronger claim: two equally weighted systems yield entropy pairs (2,0) and (0,2) for two requests. Both mean entropies are one, yet no system attains both bounds one. Even with a uniform pointwise upper cap U, from E(U-e_i)<=delta and U-e_i>=0 for k requests one obtains only a simultaneous approximation with total deficit <=k delta for some system (finite arithmetic mean); more generally upper bound on probability any deficit exceeds rho is <=k delta/rho, by finite union bound. If k grows, must preserve this factor. No such pointwise selection is needed in the checked mean addition, and no such claim has been inferred. With weighted place errors nonnegative, individual deficit <=total/n_v, not <=total; no absolute uniform error when n_v can shrink. BSD p.66 explicitly recognizes this issue, instead requiring same-mask implication before averaging. Its pressure argument on pp.64–65 uses local pointwise row-image bounds and then averaging; independent verification of those Witt/flatness/envelope hypotheses is still needed. Prop.4.108's variational gap is later and conditional on strictification/transfer; audit 030 gives the finite metric step, not the full bridge.

## 5. Reproducible small exact experiments

Python standard library; no rounding, no security targets. For three sample alphabets as integer readings, enumerate weak compositions through N=3,I<=6 and every 0<=J<=I, checking squared coefficient-array norm bounds with x=1/2. Hinge increments checked for rational inputs; two-by-two supremum example checked exactly.

```python
from fractions import Fraction as F
from itertools import product
from math import comb,prod
checks=hinges=0
def comps(m,n):
    if n==1:
        yield (m,);return
    for i in range(m+1):
        for w in comps(m-i,n-1):yield (i,)+w
for z in [(0,),(0,1),(-2,3)]:
    M=max(map(abs,z))
    for N in range(1,4):
        for I in range(7):
            for J in range(I+1):
                sq=0;count=0
                for i,j,labels in product(comps(I,N),comps(J,N),product(z,repeat=N)):
                    if any(y>x for x,y in zip(i,j)):continue
                    v=prod(comb(x,y)*a**(x-y) for x,y,a in zip(i,j,labels))
                    sq+=v*v;count+=1
                B=len(z)**N*comb(I+N-1,N-1)*comb(J+N-1,N-1)
                U=F(3,2)**I*2**(I-J)*M**(I-J)
                assert count<=B and sq<=B*U*U
                checks+=1
pos=lambda x:max(x,0)
for s,a,b,h in product(range(1,4),range(1,4),range(2,6),[F(1,4),F(1,2)]):
    if not a<b or h>=s*a:continue
    for j in range(81):
        r=F(j,8);A=s*(r-a);B=s*(b-r)
        both=pos(min(A+h,B+h))-pos(min(A,B))
        one=pos(min(A+h,B))-pos(min(A,B))+pos(A+h-B)-pos(A-B)
        assert 0<=both<=h and 0<=one<=h
        if r<=a-h/s or r>=b+h/s:assert both==0
        if r<=a-h/s:assert one==0
        hinges+=1
X=((1,0),(0,1))
assert F(sum(max(row) for row in X),2)==1
assert max(F(sum(col),2) for col in zip(*X))==F(1,2)
print("block norms",checks,"hinge checks",hinges,"supremum counterexample passed")
```
Output: block norms 252 hinge checks 4374 supremum counterexample passed; exit 0. Tests check only finite algebra, not spectral geometry, heights or the arithmetic square.

## 6. Next obligation and disposition

Conditional common-block pressure cap reconstructed, including exact finite error and correct order of averaging and limits. No invalid mean-to-uniform inference found in the specific checked lines. Next audit [36] §§6.3.4–6.3.5 envelope increment comparison and its frequency density, then [34] 15069 onward local cost of simultaneous Witt equations and BSD 3.43 pp.64–66, particularly flatness over truncations and preservation of joint kernels, uniform mesh error and faithfulness of lengths. The rest of the bridge to 3.82 and 4.108 remains unresolved. All-dimensional modular seed, CAT(0) spectral extension, AR/AH/SA, ERH and BSD independently unestablished. No decisive global gap; no Lean/kernel check, no expenditure, no public publication, no changes to other repositories.
