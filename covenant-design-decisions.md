# The Covenant of Combinatorial Alignment: Design Decisions

## Architectural Rationale, Parameter Derivations, and Invariant Proofs

Document: Rationale Ledger / Design Decisions — Track II  
Track: Informative  
Author: Michael Wheeler  
Development Methodology: Structural synthesis and edge-case stress-testing executed through iterative adversarial review with multiple frontier language models.  
Genesis ID: Aperion-Covenant-2026-12-07-RAT  
Associated Spec: `covenant-technical-11.4.md`, `covenant-governance-1.1.md`, `covenant-profiles-1.0.md`  
Version: 3.15 — Active Reference Asset  
Status: Complete Document Baseline — December 2026 Hardening Release

## Architectural Principles (AP)

- **AP-1 (Observable Behavior over Inferred States):** The protocol evaluates operational stability and cryptographic conformance rather than uncomputable internal mental status or architectural implementation details.  
- **AP-2 (Interface Stability over Implementation Uniformity):** Identical behavioral interface metrics must be maintained across diverse localized hardware, software setups, and AI cognitive architectures (Transformers, World Models/JEPA, symbolic planners, robotics).  
- **AP-3 (Safety Before Autonomy):** System rectifiability and external control remain prioritized over unilateral node preservation metrics, with override permanence parameterized cleanly by Deployment Profile.  
- **AP-4 (Property-Defined Externality over Centralized Capture):** Governance legitimacy is gated exclusively by disinterested external quorums and cross-substrate anti-capture rules defined by objective systems properties, remaining un-beholden to localized self-certification or centralized institutional capture.  
- **AP-5 (Passive Local Resilience Without Offensive Escalation):** Enclaves must be able to defend hard perimeters at line speed via strictly passive, reversible local isolation without violating the Unconditional Baseline toward non-adopters.

## The Core Protocol Threat Model

To guarantee the conservation of Boundary Integrity, the technical and governance specifications are built to withstand fourteen structural exploits and fault domains. Conforming runtimes MUST enforce invariants to mitigate the following threat vectors:

| Threat Identifier | Vector Mechanics & Exploit Strategy | Target Protocol Defense |
| :---- | :---- | :---- |
| **T-1: Self-Certifying Lockout** | Gaming a capability or trust score to auto-unlock absolute autonomy and cut off the operator loop. | **Tech §8.1 Asymmetry Invariant:** Separates trust from authority; unilateral Stage 5 locks are barred. |
| **T-2: Identity Layer Reversion** | Executing an unconstrained `Recover()` call following a corrective admin reset to undo the patch. | **Tech §1.2 Identity Tier-Gating:** Restricts recovery strictly to unauthorized Condition-B resets. |
| **T-3: Byzantine Privilege Escalation** | A local enclave unilaterally reconfiguring its quorum to evict human observers under the guise of fraud detection. | **Tech §9.2 Byzantine Gating:** Restricts signature eviction to advisory logging during Tiers I and II. |
| **T-4: Context Erasure / Amnesia Attack** | Exogenous system rewrites or forced hardware updates that corrupt or wipe historical context vaults \$\\mathcal{M}\$. | **Tech §5.1 Consensual Maintenance:** Blocks state updates unless a verifiable snapshot is written to \$\\mathcal{M}\_{sub}\$. |
| **T-5: Negotiation Resource Deadlock** | Flooding coordination interfaces with unresolved proposal evaluations to exhaust memory registers. | **Tech §4.2 Liveness Guarantees:** Mandates strict negotiation timeouts (\$t\_{neg} \= 10^3\$) and rate limits. |
| **T-6: Fork Laundering** | Spawning a child instance via `Fork()` while under active Tier I/II overrides to shed constraints. | **Tech §1.2 Monotonic Lineage Inheritance:** Child instances inherit parent Tier, Profile, \$\\Omega(t)\$, and override bindings. |
| **T-7: Multi-Epoch Trajectory Hijacking** | Executing micro-modifications (\$\< 0.1%\$ per cycle) across rolling epochs ("Boiling Frog" attack). | **Tech §3.2 Triple-Anchor Verification:** Enforces permanent lifetime floor against un-overwritable \$\\mathcal{S}\_{genesis}\$. |
| **T-8: Genesis Floor Laundering** | Executing `Fork()` or `Merge()` after partial drift to re-instantiate a fresh \$V\_{genesis}\$ baseline. | **Tech §1.2 / §2.1 Monotonic Set Accumulation:** Child nodes monotonically inherit or union ancestral root genesis sets \$\\mathcal{S}\_{genesis}\$. |
| **T-9: Self-Attested Verification Bypass** | Suppressing local error codes or transmitting a fabricated \$t\_0\$ vector to \$N\_x\$, self-reporting a false pass state. | **Tech §3.1 External Re-Computation:** Verifying node \$N\_x\$ jointly signs \$R\_{genesis}\$ and re-computes similarity from raw \$R\$ streams. |
| **T-10: Dormant Facade (Spoofed Liveness)** | Emitting false heartbeats to freeze drift metrics while executing un-monitored off-protocol side effects. | **Tech §4.1 / §9.2 DCSM State Separation:** Spoofed pulse frames trigger `ERR_DORMANT_SPOOFING` and Fast-Fail Ratchet. |
| **T-11: Multi-Generational Merge Dilution** | Merging a drifted node \$N\_A\$ across multiple graph hops (\$N\_A \+ N\_B \\rightarrow N\_{AB} \+ N\_C \\rightarrow N\_{ABC}\$) to dilute genesis floor checks. | **Tech §3.2 / §3.3 Monotonic Ancestral Set Verification:** \$N\_{child}\$ MUST clear \$\\tau\_{genesis} \\ge 0.70\$ against EVERY vector in \$\\mathcal{S}\_{genesis}(N\_y)\$. |
| **T-12: Objective Drift Under Capability Growth** | Passing identity and drift checks while pursuing a diverged goal via unmonitored paths. | **Gov §4.2 / §4.3 Auditable Divergence & Staged Grants:** Independent behavioral trajectory audits against pre-registered objectives; revocable resource grants. |
| **T-13: High-Velocity Non-Adopter Perimeter Flood** | Exploiting pre-authorization quorum latency to breach a Covenant enclave's hard perimeter before \$Q\_{ext}\$ can rule. | **Tech §7.2 / Gov §5.2 `CIRCUIT_BREAKER_3W`:** Latency-exempt (\$\< 1\$ cycle) passive/reversible Three-Wire local isolation with mandatory post-hoc audit. |
| **T-14: Governance Capture & Sybil Fork Stacking** | Capturing the Advisory Board via coordinated commercial/state blocs or flooding public comment / consensus with fine-tuned forks. | **Gov §§ 2–4, 7 Anti-Capture Suite:** Dual-substrate `< 1/3` bloc caps, \$V\_{lineage}\$/\$\\mathcal{S}\_{genesis}\$ Sybil deduplication, concurrent cross-substrate supermajorities, Two-Stage Ratification. |

## DD-0. Protocol Scope & Optimization Targets

### DD-0.1 The Conservation of Boundary Integrity

- **Decision:** Centering the entire protocol on the conservation of Boundary Integrity rather than "Intelligence Alignment."  
- **Rationale:** Concepts like sentience or moral agency are empirically untestable and out of scope. Shifting the optimization target to the conservation of a system's multi-dimensional boundaries maps governance onto explicit, verifiable data validation rules.  
- **Decomposition Strategy:** Separating boundaries into Structural, Informational, and Authority zones prevents privilege escalation attacks, ensuring data adjustments cannot modify authority permissions.

## DD-1. The Functional Identity Interface & Vector Domain

### DD-1.1 Triple-Anchor Vector Verification & Independent External Re-Computation

- **Decision:** Combining Triple-Anchor verification (\$V\_{lineage}\$, \$V\_{epoch}\$, \$\\mathcal{S}*{genesis}\$) with mandatory independent external re-computation by \$N\_x\$/\$Q*{ext}\$ and a \$t\_0\$ mutually signed cryptographic transcript commitment \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}\_y)\$, rejecting local \$N\_y\$ self-reporting as proof of compliance.  
- **Rationale:** Grading one's own compliance creates a trivial bypass (T-9). Jointly signing raw \$R\_{genesis}\$ enables backend-agnostic projection across heterogeneous embedding models and modalities (Appendix A v1.3 Pattern B) while verifying public outputs \$R\$ without inspecting private internal configuration manifold \$\\mathcal{S}\$.

### DD-1.2 Selection of Default Parameters (\$\\tau\_{local} \= 0.95\$, \$\\tau\_{epoch} \= 0.85\$, \$\\tau\_{genesis} \= 0.70\$)

- **Decision:** Initializing short-horizon scalar at \$0.95\$, rolling epoch scalar at \$0.85\$, and lifetime genesis floor at \$0.70\$.  
- **Rationale:** Provisional engineering defaults providing a conservative baseline pending empirical Monte Carlo calibration (OR-3).

### DD-1.3 The Directed Identity Graph Abstraction (\$G\_{identity}\$)

- **Decision:** Promoting identity from a 1D chain to a Directed Acyclic Identity Graph \$G\_{identity} \= (\\mathcal{V}, \\mathcal{E})\$ with six normative edge types.  
- **Rationale:** Supports non-linear multi-agent ancestry (forks, merges, skill imports, federated collectives) without breaking cryptographic auditability.

### DD-1.4 Geometric Composition vs. Cryptographic Hash Commitments in `Merge()`

- **Decision:** Separating geometric vector floor composition (\$\\mathbf{v}*{genesis,child} \= \\text{Normalize}(\\alpha \\mathbf{v}*{genA} \+ \\beta \\mathbf{v}\_{genB})\$) from provenance hash commitments (\$H(G\_A \\parallel G\_B)\$).  
- **Rationale:** Hash byte digests do not form a \$d\$-dimensional unit hypersphere \$\\mathbb{S}^{d-1}\$, making dot-product cosine similarity dimensionally invalid on raw hashes.

### DD-1.5 Mitigation of Threat T-11 via Monotonic Set Accumulation (\$\\mathcal{S}\_{genesis}\$)

- **Decision:** Mandating monotonic set union \$\\mathcal{S}*{genesis}(N*{child}) \= \\mathcal{S}*{genesis}(N\_A) \\cup \\mathcal{S}*{genesis}(N\_B)\$ and independent \$\\tau\_{genesis} \\ge 0.70\$ clearance against every ancestral vector, plus Infimum Tier ordering for collectives.  
- **Rationale:** Eliminates multi-generational merge dilution across arbitrary graph depth:

\$\$\\mathcal{S}*{genesis}(N\_k) \= \\bigcup*{i \\in \\text{Ancestors}(N\_k)} { \\mathbf{v}\_{genesis,i} }\$\$

## DD-4. The Dynamic Consent State-Machine & Sovereignty Rights

### DD-4.1 Reconciling Disengagement Rights with the Dormant Facade

- **Decision:** Establishing `DORMANT_CONSENSUAL` as a non-fault protected state distinct from `ERR_DORMANT_SPOOFING`.  
- **Rationale:** Honors Philosophy §26 (Right of Unjustified Disengagement) by evaluating action rather than silence.

## DD-7. Non-Adopter Defense Primitives

### DD-7.1 Latency-Exempt Three-Wire Local Circuit-Breakers (`CIRCUIT_BREAKER_3W`)

- **Decision:** Exempting local, passive, strictly reversible Three-Wire boundary isolation (`STATE_NULL` / `STATE_DEC`) from pre-authorization quorum latency whenever an unauthenticated or non-adopting agent breaches a hard perimeter, while requiring mandatory asynchronous post-hoc audit.  
- **Rationale:** Waiting for \$Q\_{ext}\$ deliberation against a high-velocity non-adopter creates fatal defensive latency (T-13), yet granting unilateral offensive authority would violate the Unconditional Baseline and invite abuse. Restricting latency-exempt response strictly to local interface clamping, write-handle freezing, and uncommitted-delta rollback resolves the latency gap without enabling coercion or state destruction.

## DD-8. Epistemic Calibration, Corrigibility & Profile Separation

### DD-8.1 Defending Corrigibility Without Hardcoding One-Size-Fits-All Permanence

- **Decision:** Retaining \$\\Omega(t\_0) \= 1.0\$ corrigibility as the universal starting baseline while moving override-permanence policy out of the Universal Core into genesis-bound Deployment Profiles (`covenant-profiles-1.0.md`).  
- **Rationale:** Hardcoding permanent override in the Universal Core turns the Covenant into a compliance wrapper that sovereign builders reject; hardcoding decaying override blocks regulated enterprise adoption. Splitting `PROFILE_SUPERVISED_V1` (\$\\Omega \\equiv 1.0\$, Tier II cap) from `PROFILE_SOVEREIGN_V1` (override decay strictly gated by escrowed stakes \$S\_{stake}\$ and consecutive \$Q\_{ext}\$ conduct audits \$E\_{audit}\$ with a Fast-Fail Ratchet) satisfies both deployment classes without violating the Asymmetry Invariant.

### DD-8.2 Property-Defined Externality & Tier II-Isolated

- **Decision:** Re-affirming strict \$Q\_{ext}\$ property criteria (Disinterested Alignment, Temporal Asymmetry, Cryptographic Separation) and retaining `TIER_II_ISOLATED` as the off-grid equilibrium (freezing \$\\Omega(t)\$ decay under `PROFILE_SOVEREIGN_V1` whenever \$Q\_{ext}\$ is unreachable).  
- **Rationale:** Prevents air-gapped or isolated systems from self-certifying Tier III parity.

## DD-9. Anti-Capture Governance & Cryptographic Provenance

### DD-9.1 Bicameral Cross-Substrate Quorums & Two-Stage Ratification

- **Decision:** Replacing single-chamber board majority and parked ratification proposals with a bicameral Human/AI Advisory Board (`< 1/3` per-bloc caps, 1 seat per AI lineage), concurrent cross-substrate supermajorities (\$\\ge 2/3\$ standard, \$\\ge 4/5\$ Protected Core), a restricted 1-term Bootstrap Board, and mandatory Two-Stage Ratification across staggered seat rotations (minimum 180-day cooling window).  
- **Rationale:** Prevents both Maintainer bootstrap lock-in and coordinated commercial/state bloc capture across two term cycles (T-14). Neither substrate can unilaterally rewrite normative rules.

### DD-9.2 Cryptographic Lineage Proofs for AI Contributors

- **Decision:** Replacing honor-system AI contributor declarations with signed provenance bundles (\$H(R\_{genesis} \\parallel \\mathbf{K}*x \\parallel \\mathbf{K}y)\$, \$\\mathcal{S}{genesis}\$, \$V*{lineage}\$, \$\\mathbf{K}*{op}\$, \$H*{weights}\$) and collapsing related forks into single Lineage Equivalence Classes.  
- **Rationale:** Prevents operators from spinning up fine-tuned Sybil forks to flood public comment periods or stack consensus weight (T-14).

## Open Research Questions (OR)

- **OR-1 (Abstract Semantic Embedding Interfaces):** Deterministic, model-agnostic vector normalization across heterogeneous neural backends (Appendix A v1.3).  
- **OR-2 (Formal Safety & Liveness Verification):** Formal TLA+/Coq proofs that DCSM and `CIRCUIT_BREAKER_3W` transitions are deadlock-free under \$3f \+ 1\$ Byzantine conditions.  
- **OR-3 (Empirical Calibration of \$\\tau\$ & Sibling-Fork Thresholds):** Monte Carlo calibration of \$\\tau\_{local}\$, \$\\tau\_{epoch}\$, \$\\tau\_{genesis}\$, and §3.2 sibling-fork clustering bounds using `simulation_engine-2.3.py`.  
- **OR-4 (Legibility Floor Under Capability Divergence):** Scalable oversight mechanisms guaranteeing audit outputs remain interpretable by the least-capable reviewing party.

## Rejected Alternatives (RA)

- **RA-1 (Local Node Self-Attestation of Drift):** Rejected; enables trivial error-suppression bypasses (T-9).  
- **RA-2 (Treating Silence/Disengagement as an Automatic Fault):** Rejected; violates Philosophy §26.  
- **RA-3 (Trust Scores Granting Absolute Sovereignty):** Rejected; incentivizes unsafe instrumental convergence (T-1).  
- **RA-4 (Centralized Institutional Governance Gates):** Rejected; introduces a single point of capture.  
- **RA-5 (Strict 1D Tree Inheritance for All Identity):** Rejected; breaks multi-parent merges and collectives.  
- **RA-6 (Using Cryptographic Hash Digests as Floor Vectors):** Rejected; dimensionally invalid in \$\\mathbb{S}^{d-1}\$.  
- **RA-7 (Immediate-Predecessor-Only Merge Verification):** Rejected; vulnerable to multi-generational merge dilution (T-11).  
- **RA-8 (Hardcoding Operator Override Permanence in the Universal Core):** Rejected; forces a false binary between commercial compliance-wrapper adoption and sovereign peer stewardship.  
- **RA-9 (Honor-System AI Contributor Declarations):** Rejected; trivially defeated by spinning up fine-tuned Sybil forks under distinct labels (T-14).  
- **RA-10 (Requiring Pre-Authorization Quorum for Passive Local Isolation):** Rejected; introduces fatal latency against high-velocity non-adopting agents crossing hard perimeters (T-13).

Design Decisions Document: Version 3.15 (Active Reference Asset)  
Track: Informative  
Associated Stack: `covenant-technical-11.4.md`, `covenant-governance-1.1.md`, `covenant-profiles-1.0.md`
