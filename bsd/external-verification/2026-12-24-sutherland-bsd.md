# External evidence intake: Sutherland's weak BSD verification and proof explorer

**Intake date:** 2026-12-31 (America/Chicago). **Evidence classification:** later than the pre-2026-12-19 historical baseline. **Status:** external formal verification reported by Andrew V. Sutherland; source-index and limited textual checks by Cassandra; independent mathematical reconstruction still open. This note supplements, not replaces, the numbered manuscript audits.

## Primary source and resources

Andrew V. Sutherland (MIT), *Verification files for Lean proofs of the weak Birch and Swinnerton-Dyer conjecture and related results*, 2026-12-19; page updated 2026-12-24 04:33 UTC, accessed 2026-12-31: https://math.mit.edu/~drew/openai-bsd/

- [Proof explorer](https://math.mit.edu/~drew/openai-bsd/explorer/index.html) and [cross-result atlas](https://math.mit.edu/~drew/openai-bsd/explorer/atlas.html): source reading, declaration edges, theorem dependency graphs, cross-result coverage.
- [Published SHA256SUMS](https://math.mit.edu/~drew/openai-bsd/exports/SHA256SUMS), with individual files indexed below.
- [Two-machine verification procedure](https://math.mit.edu/~drew/abc-lean/procedure/index.html). The primary page's “How to check an export” and “The record” sections link the challenge configuration, manifests, name lists, scripts, challenge/solution exports, environment/build logs, machine timelines, kernel/comparator logs and 24 December repeat logs. Its “proof explorer” section links the data generator, viewer tools, and tests/results including documented exceptions. Use the original links rather than assuming a viewer's rendered graph is a certified statement.
- [OpenAI pinned repository](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2), not the moving default branch. Lean 4.34.1, Mathlib v4.34.1 (short commit d13f23b7), lean4export v4.34.0 (076e8e57). Allowed axioms: `propext`, `Classical.choice`, `Quot.sound`.

## Reported formal results, with precise scope

Eight successful checks per challenge on 20 December and eight again on 24 December (48/48 each round). The second round used newly created check machines, after the original machines were removed, in distinct AWS zones, and the challenge exports matched the originals byte-for-byte according to the record. Formal verification is stronger than merely building the authors' project: it compared exports with independently compiled Mathlib-only challenge statements and checked the restricted axiom closure.

| Challenge | Exact Lean theorem(s) | Mathematical scope | 20 Dec final UTC |
|---|---|---|---|
| BSD | `WeierstrassCurve.Affine.Rat.weakBSD` | Rank equality for elliptic curves over Q, with meromorphic continuation | 04:24 |
| ShaFiniteness | `WeierstrassCurve.Affine.Rat.finite_tateShafarevich` | Finite Sha of elliptic curves over Q | 04:00 |
| ShaAV | `SAV.AbVar.finite_tateShafarevich` | Finite Sha for abelian varieties over number fields | 04:21 |
| FunctionFieldBSD | `OAI.ArithmeticGeometry.FunctionField.Comparator.birch_swinnerton_dyer` | BSD leading-term formula and Sha finiteness over global function fields | 04:57 |
| TateDivisorsSurface | `OAI.ArithmeticGeometry.FunctionField.Comparator.tate_divisors_surface`, `OAI.ArithmeticGeometry.FunctionField.Comparator.tate_divisors_surface_integral` | Divisor Tate conjecture for smooth projective schemes over finite fields of dimension at most 2, rational and integral l-adic coefficients | 04:08 |
| EllipticRH (Sutherland's extracted challenge) | `OAI.NumberTheory.EllipticRank.arithmetic` | Arithmetic bundle including elliptic RH over Q, rank upper bound and radial assertion; shares BSD solution export | 06:30 |

Eight steps counted per challenge: independent challenge export, comparator, con-leche and its comparison, con-ron and its comparison, leanchecker-paranoid, nanoda. Cross-version export checks used Lean 4.36 and 4.37.0-rc2 tools: the older Lean could not run the later isolated export comparator; compatibility is reported and a refusing lean4lean checker was not counted. The record describes mismatch/forbidden-axiom/sorry rejection tests. The intentionally incomplete challenge theorem bodies are placeholders for the proposition, not permitted axioms of the accepted solution. Kernel and comparator validation have different purposes: a kernel validates the environment; a comparator establishes challenge fidelity and the permitted assumptions.

Weak BSD statement, in mathematical notation: for every elliptic Weierstrass curve E/Q, there is L meromorphic on C such that L agrees with Mathlib's Hasse–Weil L-series for Re(s)>3/2, and ord at 1 of L equals rank_Z E(Q). Sutherland separately reports definitional equality of the unfolded statement and challenge. The local polynomial variable T is p^(-s); at a good prime the polynomial is 1-a_p T+pT^2, and in split multiplicative, nonsplit multiplicative and additive reduction it is 1-T, 1+T and 1 respectively. These are the factors for a minimal local equation. Existence of a meromorphic continuation in the statement is not itself the strong leading-term BSD identity. The formal Sha statement is the finiteness of the intersection of kernels of first continuous cohomology restriction at finite and infinite places, not a formula for its order. Function-field BSD must not be substituted for full BSD over Q.

The extracted elliptic RH bundle is not a claim checking every symmetric-power RH. Its quantification over completed L-functions assumes the completion predicate: entire L and Lambda, Euler product for L, positive conductor candidate N, gamma-factor normalization on Re(s)>0, and a functional equation with sign ±1. The predicate requires that any zero of Lambda lie on Re(s)=1. Existence is separately supplied mathematically by modularity (and the pinned code has a separate completion-existence predicate); inspect the existence proof in its own right. No classical zeta, Dirichlet or Dedekind RH check is part of this result set. The page also compares the weak statement to a pinned Formal Conjectures source, not a new build of that project.

## Bounded Cassandra increment: inspect pinned entry points

The following files were read through the public GitHub contents API at the precise commit above, not just inferred from the page. Blob SHAs identify the exact sources; this is a **source-text** audit, not local Lean execution.

| Source | Blob SHA | Reading result |
|---|---|---|
| [ComparatorChallenges/BSD.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/BSD.lean) | c3ea383b41d990a4c104ffecf493d81a6cd90494 | Mathlib-only independent challenge; continuation and rank definition |
| [BSD/WeakBSD.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/WeakBSD.lean#L31-L105) | b721dd449544af9721b6bc31a0a862203723887d | `atlas_coeff` and `lSeries_eq` establish the Mathlib Euler-series bridge; lines 96–104 call `RADCOM.main`, use its existence and rank identity, and convert analytic order/cardinal rank to meromorphic order/finite rank |
| [BSD/RADCOM.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/RADCOM.lean) | 352682ec631c9c5c1d89beb052c365dd58f7ad9b | `main` is supplied by `Join.MainStatement`; `lower` by `Join.Lower`; `independent` uses `EllipticRank.upper` and `Join.LowerShort` |
| [EllipticRank/Main.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/EllipticRank/Main.lean) | 704aed786c367aaa185ba9b2f87cff5516e2aea7 | `arithmetic` uses `placeAPI`, `production Desk.luxury`, `Down.finish`, `Tunnel.stood`, `Down.activate` |
| [RankCircuits/Arithmetic.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/RankCircuits/Arithmetic.lean) | 417bbe23818831ad9e52094b6589a9ac953ddcf4 | Explicit `RankBound`, `EllipticRH`, `Radial`, `Arithmetic`, `CompletionExistence` predicates; last is not contained syntactically in `Arithmetic` |
| [ComparatorChallenges/ShaFiniteness.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/ShaFiniteness.lean) | 12361027ec693664001a893b952fc208df2d2119 | Lines 64–74 define the global kernel intersection and finite challenge |
| [ShaFiniteness/Comparator.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/ShaFiniteness/Comparator.lean) | 7100c2df71393da82b221937c250c4dbae227728 | `toSha` maps continuous-cohomology classes into the authors' Sha representation, proves injectivity via quotient/coboundary calculation, and transfers finiteness from `ShaFiniteness.main` |

Exact text cross-check (3/3 PASS): extracting each definition from `def HasMeromorphicContinuation` to `end HasseWeil`, and `def WeakBSD` to `end NumberField`, with trim, yielded byte-identical slices in challenge and solution (137 and 119 JS string code units). Extracting the `noncomputable def tateShafarevich [NumberField K]` definition up to `namespace Rat` yielded identical slices in the Sha challenge and solution (361 code units). Reproduce by fetching the above pinned blobs, slicing between markers and comparing trimmed strings. This verifies source-text fidelity only, not definitional equality of separately elaborated terms or every dependency. Sutherland provides independent comparator evidence for the latter.

The weak root thus separates four audit targets: (i) modular L-function/Euler factor bridge, (ii) rank upper inequality, (iii) rank lower inequality/point production, and (iv) conversion of the finite order and rank. The two inequalities remain separate mathematical reconstruction obligations. Do not infer a manuscript theorem-to-Lean declaration identity solely from similar names.

## Proof-explorer scale and limits

The source import closure is reported as 19,775 project modules and 2,937,788 lines (excluding Mathlib). The explorer indexes 334,478 declarations, of which 272,048 are used by exported theorem proofs. The reported separate checks concern declaration names/kinds, dependency edges, source equality/import closure, and root/used-mark consistency; they document exceptions and injected-error tests. Graph layout and JavaScript are not part of those tests. Source-only declarations outside export closures are not kernel-certified by these exports. The tool is a powerful search aid, not a proof of the manuscript correspondence.

| Solution module | Modules | Total lines | Code lines |
|---|---:|---:|---:|
| OAI.NumberTheory.BSD.WeakBSD (BSD, EllipticRH) | 14,694 | 2,088,968 | 1,623,746 |
| OAI.NumberTheory.ShaFiniteness.Comparator | 4,946 | 632,242 | 485,093 |
| OAI.NumberTheory.ShaAV.Comparator | 5,493 | 694,620 | 531,495 |
| OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator (both function-field challenges) | 3,585 | 736,815 | 558,412 |
| Union | 19,775 | 2,937,788 | 2,266,284 |

## Export manifest

All 22 distinct filename/hash pairs below were parsed from the linked SHA256SUMS and cross-matched against the primary page (22/22 PASS; unique filenames). This is a metadata consistency check, **not** hashing the downloaded exports. Direct compressed-file links use the verified export base `https://math.mit.edu/~drew/openai-bsd/exports/`.

| File stem | Compressed nominal MB | Uncompressed nominal size |
|---|---:|---:|
| [BSD-solution](https://math.mit.edu/~drew/openai-bsd/exports/BSD-solution.ndjson.zst) | 1152 | 9.33 GB |
| [ShaFiniteness-solution](https://math.mit.edu/~drew/openai-bsd/exports/ShaFiniteness-solution.ndjson.zst) | 481 | 3.83 GB |
| [ShaAV-solution](https://math.mit.edu/~drew/openai-bsd/exports/ShaAV-solution.ndjson.zst) | 516 | 4.11 GB |
| [FunctionFieldBSD-solution](https://math.mit.edu/~drew/openai-bsd/exports/FunctionFieldBSD-solution.ndjson.zst) | 374 | 2.94 GB |
| [TateDivisorsSurface-solution](https://math.mit.edu/~drew/openai-bsd/exports/TateDivisorsSurface-solution.ndjson.zst) | 308 | 2.42 GB |
| [BSD-challenge](https://math.mit.edu/~drew/openai-bsd/exports/BSD-challenge.ndjson.zst) | 36 | 278 MB |
| [ShaFiniteness-challenge](https://math.mit.edu/~drew/openai-bsd/exports/ShaFiniteness-challenge.ndjson.zst) | 35 | 269 MB |
| [ShaAV-challenge](https://math.mit.edu/~drew/openai-bsd/exports/ShaAV-challenge.ndjson.zst) | 83 | 643 MB |
| [FunctionFieldBSD-challenge](https://math.mit.edu/~drew/openai-bsd/exports/FunctionFieldBSD-challenge.ndjson.zst) | 98 | 770 MB |
| [TateDivisorsSurface-challenge](https://math.mit.edu/~drew/openai-bsd/exports/TateDivisorsSurface-challenge.ndjson.zst) | 57 | 449 MB |
| [EllipticRH-challenge](https://math.mit.edu/~drew/openai-bsd/exports/EllipticRH-challenge.ndjson.zst) | 35 | 269 MB |

Published SHA-256 inventory (sha256sum format):
```text
c2327151e29c760b517d08201c5c254d08d567b52db6d2eed7fefb0361396481  BSD-solution.ndjson.zst
f66afb7644f13b6a445796484080d253efd4f4417edd397941f5989379419e7e  BSD-solution.ndjson
291ab590fd748af1b8f23fff9f30e86acddb560ba9410667ceb555ffb9b04c9d  ShaFiniteness-solution.ndjson.zst
19b4f6768e880cd1c95b3c775374d948124b0f605d31ead6f02ce3b9adbd5ab0  ShaFiniteness-solution.ndjson
82c56ed6e2e13e3414312d834295316515d08b7b3b340f768e44ee5d2dd50413  ShaAV-solution.ndjson.zst
deea1ee91dd25e79e9e35595e8e3d24dd0ed5fe3871f19321c8db211500d05fc  ShaAV-solution.ndjson
1d2f1b45baf6758c6441a0f3f5492e176dd68f59f48bf6485e24c82a2cb7d7fd  FunctionFieldBSD-solution.ndjson.zst
ffbbd2f3e3558c5e4730c3b9ddcc2b892740233866a438c626ab62dff84a94e2  FunctionFieldBSD-solution.ndjson
472c6b123c82a02306e8a686cfc14da02f0ab6c4d9cc56688880d06850b55f6f  TateDivisorsSurface-solution.ndjson.zst
e972d1a7f876319bf233df23c883369baa0d0b76e7c1184b48c50976f4fc5d47  TateDivisorsSurface-solution.ndjson
a85a9f4a42badaa2f3c64eadf2e33788374a36e232bd9f61d573ffcb6980aef3  BSD-challenge.ndjson.zst
13da703ca49ddd72d4c15e900abb12a7814aae1aeb587e7a3aa1ab32c53cca3f  BSD-challenge.ndjson
e1bff41b701f8a6b83f55f7a1d2f3967bb598f3e1fd06c765f5de1d36e84c13f  ShaFiniteness-challenge.ndjson.zst
35076a8cb082d72557fd0bafde64135b93856859805a794eb0cdc402f40aa8f5  ShaFiniteness-challenge.ndjson
e974c2bc81b79432bc6c413654170d9b84370af70d2a8c153eb6a5cf2c73cf15  ShaAV-challenge.ndjson.zst
fd8db81e3eb0f2c8acaf7bb09a9f2442450db753b890a81a081dc75491381d82  ShaAV-challenge.ndjson
a4e78d9232a3d0ae319976386e55f20fab1fbb6f2dbe9a473200f41377df837d  FunctionFieldBSD-challenge.ndjson.zst
2ab98d8ac6f2beb85239750609f9bde8082991762fbfeb73eb24694914759369  FunctionFieldBSD-challenge.ndjson
e8f5a6b918874ca40eb9a33ca9362d07ed6151ddece7686fbf2a4d5ab5afec35  TateDivisorsSurface-challenge.ndjson.zst
742240e45ce9b1905a5b6fff6f11b72d6025bba371344b2dbcf51efef1345a03  TateDivisorsSurface-challenge.ndjson
884644f0e3895c8fb0af56751603b2f95ce45d0bc1e9f2be3403e54c5abf5116  EllipticRH-challenge.ndjson.zst
4bf8a48c3c983f943d71eda5096c063360512d3beea0b810b9bea50613245ef2  EllipticRH-challenge.ndjson
```

Approx. 3.175 GB compressed and 25.31 GB uncompressed altogether (decimal units, rounded published sizes); EllipticRH reuses BSD solution. No multi-GB file was downloaded, no new paid compute provisioned, no budget or repository visibility change. If a separate, explicitly resourced independent run is undertaken, download only the chosen pair, validate both compressed and decompressed digests, independently build the challenge and use the published isolated protocol and toolchain. A hash match establishes file identity only; an export kernel pass and matching challenge/axiom audit are separate checks.

## Application to the next existing proof obligation (229 -> 230)

The next manuscript obligation remains the finite-error capacity projection and centered limits, not a repeat of matrix tests. The missing [36] source can now be read in narrow ranges at the same pinned commit: [ERH manuscript LaTeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob `12fe1d7513ec9d97d2b1977f44b4a49fa674d521`. Directly inspected source lines 45995–46020 (Theorem 10.19, label st:10.2, generic/common-law and short-band assumptions); 46542–46556 (constraint enforcement and equation 10.40, tilted convolution); 47055–47079 (Lemma 11.11, label st:11.3, short-interval subadditivity and regularity assumptions). This removes the prior *source-access* blocker, not the mathematical obligations. Equation (10.40) is the proposed integral of H(A,w+lambda) against the slope law of S; the proof invokes monotonically decreasing integrands dominated by the integrable unconstrained transform after the upper-cut penalty. Lemma 11.11 uses positive bounded polynomial profiles on G and short bands, and states regularity for sums of waves. Neither has yet been independently reconstructed in the actual legal/saturated cut model.

Next: (1) reconstruct those two local results with their hypotheses, especially legal cuts, saturated optimizers and degree, neutrality, integrable domination and regularity; (2) use explorer searches beginning at the pinned `RADCOM.main` / `Join.MainStatement` and `EllipticRank.arithmetic` roots to find exact Lean counterparts, record declaration/path/line and the assumptions in both directions, and analyze mismatches without silently upgrading them; (3) prove or find failure of the fixed-center positive-slope vanishing and identify capacity with volume (8.17), leading to (8.3); (4) maintain separate Sha route via `ShaFiniteness.main` and `toSha`. Avoid using the verified final theorem as a premise in the alternative proof.

**Conclusion:** Strong, dated evidence of successful independent *formal checking* is now indexed. It neither replaces the classical pre-December-19 baseline nor establishes Cassandra's independent end-to-end mathematical proof. No local kernel execution or fresh verification of the raw multi-GB artifacts occurred in this intake. No claim of a global proof or a decisive global contradiction. Keep all working findings in this private repository.
