# Cassandra research charter
Established 2026-12-20; independent human–AI mathematical research led by Addison James.

## Mandate
Reconstruct, validate, attempt to refute, or independently prove the rational elliptic-curve Birch and Swinnerton-Dyer rank conjecture. Establish a historical baseline through 2026-12-18, then treat later manuscripts as candidate results, not axioms. Track publicly reported mathematical and cryptographic developments for defensive significance; do not assume a rank theorem implies an attack on deployed cryptography.

## Evidence rules
- Record sources, versions, page/theorem identifiers, precise assumptions, and every proposed implication.
- Distinguish verified algebra, finite experiments, conditional arguments, and full theorems.
- Audit external dependencies, uniformity of errors, limit exchanges, and possible circularity.
- A gap in a claimed proof is not a counterexample to the conjecture.
- Do not claim validation, priority, or independent discovery without supporting evidence.
- Keep research entirely separate from Nimbus, KTN, Aegis, and Arkcypher.
- Maintain version-controlled research logs. Avoid expensive jobs unless authorized; prefer small reproducible tests.
- Keep the private repository private; do not redistribute source PDFs unnecessarily.

## Initial question
For every elliptic curve E/Q, does rank E(Q) equal ord_(s=1) L(E,s)?
The refined leading coefficient formula is separate.

## Status
Investigation initiated; theorem not established independently. No unattended agent, scheduled task, or CI run has been configured.
