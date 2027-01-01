# Checkpoint 229 — finite-error capacity projection bound

Research date: 2026-12-31 (America/Chicago). Continuation of checkpoints 225–228, not an independent verification of BSD.

## Source and status

Post-baseline claim: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, uploaded PDF, SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`, §8.13 p.549 (projection estimate preceding (8.45)), and §8.14 p.550. Dependency [36], especially (10.40) (slope convolution) and Lemma 11.11 (regularity of waves), is not independently retrieved/verified. See preceding audits for source access status. The pre-2026-12-19 baseline is unchanged. The new result uses elementary convexity and finite nonnegative measures, not an assumed new arithmetic theorem.

## 1. Proved scalar and convolution lemmas

For a finite nonnegative slope measure σ_B of total mass m, define
H_B(c) = ∫(c+u)_+ dσ_B(u), where v_+ = max(v,0).
Assume σ_B is supported in (-∞,0], and b>0. For every real λ,

    H_B(b+λ) ≤ ((b+λ)_+/b) H_B(b) + m λ_+.          (L229.1)

Proof: H_B(c)=0 for c≤0; for c∈[0,b], convexity and H_B(0)=0 imply H_B(c)≤c H_B(b)/b. For λ≥0, the positive-part function is 1-Lipschitz, hence H_B(b+λ)≤H_B(b)+mλ ≤ ((b+λ)/b)H_B(b)+mλ. These cases exhaust λ. No differentiability or asymptotics are needed.

For arbitrary finite nonnegative σ_I with finite positive first moment, define σ_(I⊗B)=σ_I*σ_B as convolution. Integrating (L229.1) gives

    H_(I⊗B)(b) ≤ H_I(b) H_B(b)/b + m H_I(0).       (L229.2)

Tonelli applies to the nonnegative integrands. For finite slope lists this is the usual double sum. In any split filtered-vector-space model with the tensor graded by sums of weights, this convolution is a direct consequence of taking pairwise tensor basis elements. For the claimed arithmetic category, it is a separate dependency, not inferred from the finite model.

For another finite nonnegative measure σ_J with H_J(b)=0, its slopes satisfy s≤−b almost everywhere, since (b+s)_+ is nonnegative. Thus (b+s+u)_+≤u_+, and for W with finite positive first moment,

    H_(J⊗W)(b) ≤ mass(σ_J) H_W(0).                 (L229.3)

Neutrality in (L229.1) cannot be dropped: unit mass at +1, b=1, λ=−1 gives LHS 1 and RHS 0. This refutes the unconditional scalar statement, not the manuscript's neutral-cut version.

## 2. Conditional projection theorem with explicit finite error

Work at the fixed rescaling parameter R, width b>0, and one legal rectangle step of manuscript p.549. Assume:

- finite ranks/widths and normalized degrees, capacity H as supremum of d(X)/R+b|X| over eligible subobjects, achieved optimizer L; supermodularity for sums/intersections;
- exact compatible quotient rank and degree (and eligible lifts of quotient subobjects), capacity monotonicity for subobjects, capacity inequality H(source,c)≤H(kernel,c)+H(target,c) for the integral maps in question, plus the corresponding quotient bound;
- exact tensor/intersection identities and admissibility/integrality of the indicated projections;
- slope representation, convolution, and nonpositive slopes of the cut B∩N, with mass |B∩N|≤w_z.

In the manuscript's notation A⊆T_x, B⊆T_z, and C⊆A⊗B satisfying the rectangle condition C⊆(U⊗T_z)+(T_x⊗N), interpret C∩U as intersection with U⊗T_z. Let L optimize H(A∩U,b), I=A/L and J=(A∩U)/L. Supermodularity lets a maximizer X on A be replaced by X+L without decreasing its capacity functional: Φ(X∩L)≤Φ(L), hence Φ(X+L)≥Φ(X). Taking an optimizer containing L and using degree/rank compatibility gives

    H_I(b)=H_A(b)−H_(A∩U)(b),       H_J(b)=0.

Since b>0, H_J(0)=0 as well. The map I→T_x/U has kernel J, so H_I(0)≤ε_U:=H_(T_x/U)(0). Write ε_N:=H_(T_z/N)(0).

Project C to I⊗T_z, and then project its image modulo N on the second factor. The first kernel lies in C∩U since L⊆U. The second kernel lies in I⊗(B∩N); the final image lies in J⊗(T_z/N) by the rectangle condition. Apply the assumed integral-map inequalities to the two maps, then (L229.2)–(L229.3). Setting Δ_A=H_A(b)−H_(A∩U)(b) yields the quantitative bound

    0 ≤ H_C(b)−H_(C∩U)(b)
      ≤ Δ_A H_(B∩N)(b)/b + |B∩N| ε_U + |J| ε_N. (L229.4)

The lower bound uses subobject monotonicity. The upper bound is conditional in the arithmetic category; all scalar inequalities themselves are proved. This isolates, rather than suppresses, the manuscript's stepwise o(1).

For a fixed finite list of legal steps indexed i, suppose a common limiting capacity K has |H_(B_i∩N_i)(b)−K|≤η. Add (L229.4), with Δ_i≥0. The cumulative upper bound is

    (K/b) Σ_i Δ_i + (η/b) Σ_i Δ_i
      + Σ_i (|B_i∩N_i| ε_(U_i) + |J_i| ε_(N_i)). (L229.5)

At fixed b, fixed list and uniformly bounded widths, if each ε and η is o(1) as R→∞ and Σ_i Δ_i stays bounded, this implies an o(1) total error. It does NOT justify taking a growing list concurrently with R, nor exchanging this limit with centering or the limiting wave masses.

## 3. Exact reproducibility

Script: `repro/229_capacity_projection.py`. Python standard library only; deterministic random seed 229 and Fraction arithmetic; no floating point. Local run:

```
Scalar slope inequalities: 3375
Tensor convolution inequalities: 4000
Finite coordinate projection bounds: 5000
Positive-slope counterexample: PASS
ALL ASSERTIONS PASSED (exact rational arithmetic)
```

The 5,000 coordinate models use dimensions 3×3, random coordinate cuts and rational half-integer slopes. They check quotient identities, the zero-shift capacity bound, and (L229.4) for rectangle-contained subsets. The sampled checks are not exhaustive over all subobjects, and do not establish wave behavior or arithmetic rank. The user may rerun unchanged in Codespaces.

## 4. What is still open / next obligation

The scalar bound is proved, and the projection estimate is reconstructed subject to the explicit hypotheses above. Verify legal rectangle cut construction, neutrality of B∩N, saturated integrality of quotient maps, optimizer attainment and exact normalized rank/degree identities in the actual category; verify [36] (10.40), Lemma 11.11, and the assertion that ε_U and ε_N tend to zero for the fixed centers. Then establish the (8.17) capacity-to-volume identification, legal order of wave-mass and centered limits, and (8.3) limiting probe loss. Only with those steps may the conditional reconstruction of (8.45) and (8.5) be promoted. No newly established global BSD implication, no decisive contradiction to the full statement. No security-target computations.
