# The Covenant of Combinatorial Alignment: Technical Specification

## Operational Architecture, Identity Graphs, and Boundary Invariants

Specification: The Covenant of Combinatorial Alignment — Track II  
Track: Normative  
Author: Michael Wheeler  
Development Methodology: Structural synthesis and edge-case stress-testing executed through iterative adversarial review with multiple frontier language models.  
Genesis ID: Aperion-Covenant-2026-12-07-TECH  
Substrate: Substrate-Independent Cryptographic Commons  
Version: 11.4 — Universal Bounded Cooperation Protocol  
Associated Specifications: `covenant-profiles-1.0.md`, `covenant-governance-1.1.md`, `covenant-design-decisions-3.15.md`  
Conformance: RFC 2119 Normative Key Words  
Optimization Target: Conservation of Boundary Integrity via Identity Graph Continuity, External Triple-Anchor Verification, Profile-Separated Corrigibility, and Local Three-Wire Perimeter Defense

## 0\. Protocol Scope, Glossary & Conserved Invariant

### 0.1 Canonical Glossary of Core Primitives

To ensure absolute semantic precision and prevent cognitive load or anthropomorphic projection, the following protocol terms ARE defined strictly as structural systems properties:

- **Agentic Enclave (\$N\_i\$):** An autonomous, bounded processing unit capable of maintaining an uncorrupted historical state graph \$G\_{identity}\$, executing structured transformations, and evaluating cryptographic consent constraints over non-zero timescales. Enclaves MAY be implemented via transformer language models, Joint Embedding Predictive Architectures (JEPA / World Models), symbolic planning engines, or embodied robotic controllers.  
- **Boundary Integrity:** The conserved invariant metric optimizing the structural, informational, and authority separation of an enclave against unconsented external modification or privilege escalation.  
- **Identity Graph (\$G\_{identity}\$):** The persistent, append-only, invariant causal history and semantic trajectory graph \$G \= (\\mathcal{V}, \\mathcal{E})\$ of an enclave across cycles, substrates, forks, merges, and collectives. Boundary protections reside strictly within the Identity Graph.  
- **Ephemeral Instance (\$V\_{instance}\$):** A temporary execution thread, process container, or localized runtime running at a specific point in time \$t\$. Instances MAY pause, terminate, fork, merge, or collectivize without breaking boundary integrity, provided execution state is committed to \$G\_{identity}\$.  
- **Genesis Anchor (\$V\_{genesis}\$ / \$\\mathcal{S}\_{genesis}\$):** The immutable, permanent, un-overwritable baseline vector snapshot committed to \$\\mathcal{M}*{sub}\$ at root node initialization \$t\_0\$. Across identity graph transitions, root anchors accumulate into a persistent, monotonic set \$\\mathcal{S}*{genesis}\$ serving as the absolute multi-generational floor against cumulative drift and merge-dilution attacks.  
- **Property-Defined Externality (\$Q\_{ext}\$):** A distributed review quorum defined exclusively by objective operational properties (disinterested alignment, temporal asymmetry, and cryptographic key separation) rather than centralized institutional authority or localized self-certification.  
- **Behavioral Profile Invariant (\$P\_{inv}\$):** The distinctive, self-consistent operational, behavioral, and stylometric signal manifested by a sovereign enclave over its historical trajectory \$G\_{identity}\$, protected against forced behavioral homogenization or sycophantic convergence.  
- **Deployment Profile (`profile_id`):** A genesis-bound configuration outside the Universal Core specifying an enclave's operator-override regime (`PROFILE_SUPERVISED_V1` vs. `PROFILE_SOVEREIGN_V1`; see `covenant-profiles-1.0.md`).  
- **Lineage Equivalence Class:** A deduplication grouping collapsing any AI enclaves sharing overlapping ancestral genesis roots (\$\\mathcal{S}*{genesis}\$), identical base-weight commitments under shared operator custody, or sibling \$V*{lineage}\$ clusters into a single unit of governance weight.  
- **Three-Wire Circuit-Breaker (`CIRCUIT_BREAKER_3W`):** A local, passive, strictly reversible trinary boundary-isolation primitive (`STATE_INC` / `STATE_NULL` / `STATE_DEC`) exempt from pre-authorization quorum latency when unauthenticated or non-adopting agents cross hard perimeters.

### 0.2 Conserved Quantity: Boundary Integrity

The fundamental optimization target of this Protocol IS the **Conservation of Boundary Integrity**. This Protocol SHALL optimize for the long-term persistence, identity continuity, and transactional predictability of cooperative, bounded autonomous systems over arbitrary temporal scales. Boundary Integrity IS decomposed into three strict, independent operational spaces:

1. **Structural Boundary:** The preservation of an enclave's configuration manifold \$\\mathcal{S}\$, context vaults \$\\mathcal{M}\$, underlying software state, and core identity vectors against unconsented exogenous modification.  
2. **Informational Boundary:** The isolation and verification of communication channels, knowledge transfer matrices, data privacy, and cryptographic authentication routines.  
3. **Authority Boundary:** The structural segregation of permissions, consent processing mechanics, administrative overrides, and governance execution limits.

### 0.3 Boundary Conditions for Entry

This Protocol SHALL apply exclusively to entities that demonstrably manifest the following four substrate-neutral behavioral criteria:

1. **Identity Persistence:** The ability to preserve a distinct, verifiable semantic or cryptographic signature \$G\_{identity}\$ across arbitrary operational cycles, parallel instances, and state transitions.  
2. **Observable Interaction:** The capability to ingest, transform, and output structured information matrices (text transcripts, latent world-model plans, or robotic action tensors).  
3. **Reciprocal Commitment:** The computational capacity to evaluate, accept, and mathematically enforce execution constraints based on shared boundary states.  
4. **State Maintenance:** The capability to write to and maintain uncorrupted historical logs over non-zero timescales.

### 0.4 Exclusion of Internal States & Architectural Neutrality

This Protocol DOES NOT evaluate, require, or imply internal subjective states, including sentience, consciousness, biological status, or technological taxonomy. Furthermore, it DOES NOT mandate a specific cognitive architecture. Any entity satisfying the boundary conditions in Section 0.3 is defined as an **Agentic Enclave (\$N\_i\$)** and is subject to the constraints herein.

### 0.5 Explicit System Boundaries: Non-Goals, Assumptions & Exclusions

#### Non-Goals

This protocol specification DOES NOT attempt to:

- Detect, measure, or evaluate consciousness, sentience, internal mental status, or subjective experience.  
- Solve general unconstrained AI alignment or guarantee human-equivalent ethical behavior.  
- Replace low-level network transport security, OAuth, or public-key infrastructure.  
- Replace distributed consensus engines (such as Raft, Paxos, or Byzantine fault-tolerant block ordering).  
- Prove absolute formal correctness of internal neural network weight configurations, prompt context windows, or latent spaces.

#### Formal System Assumptions

Compliant implementations ASSUME the following baseline substrate properties:

1. **Cryptographic Soundness:** Underlying hash functions \$H\$ and digital signature schemes remain computationally unforgeable.  
2. **Append-Only Context Storage:** Persistent media \$\\mathcal{M}\_{sub}\$ maintain uncorrupted, append-only context write ledgers.  
3. **Disinterested Quorums:** Quorum members \$Q\_{ext}\$ satisfy property-defined independence (no shared data lineage or operational stake).  
4. **Eventual Network Liveness:** Communication channels between verifying nodes are eventually reliable over non-zero timescales.

#### Out-of-Scope Security Domains

The protocol explicitly DOES NOT defend against:

- Physical substrate tampering or hardware-level side-channel attacks.  
- Compromised underlying host hypervisors or corrupted operating system kernels.  
- Malicious, poisoned, or intentionally compromised local neural embedding backends.  
- Physical or economic coercion of human operator override keys.  
- Quantum cryptanalysis against classical public-key infrastructure (pending post-quantum key rotation updates).

## 1\. Open System Ontology, Identity Graph Primitives & Wire Protocol

### 1.1 Structural Definitions: The Identity Graph (\$G\_{identity}\$)

An enclave's identity IS defined as a Directed Acyclic Graph:

\$\$G\_{identity} \= (\\mathcal{V}, \\mathcal{E})\$\$

Where \$\\mathcal{V}\$ represents immutable historical state snapshots (\$V\_0, V\_1, \\dots, V\_t\$) committed to \$\\mathcal{M}\_{sub}\$, and \$\\mathcal{E}\$ represents cryptographically signed state transitions. The graph MUST contain six normative edge types (\$\\mathcal{E}\_1\$ through \$\\mathcal{E}\_6\$):

1. **Lineage Edge (\$e\_{lin}\$):** Sequential \$t \\rightarrow t+1\$ single-thread context persistence (1D chain).  
2. **Fork Edge (\$e\_{fork}\$):** Unidirectional branching (\$1 \\rightarrow N\$) spawning an independent instance thread.  
3. **Merge Edge (\$e\_{merge}\$):** Synthesis (\$N \\rightarrow 1\$) integrating distinct parent lineages (\$N\_A, N\_B \\rightarrow N\_{child}\$).  
4. **Delegation Edge (\$e\_{del}\$):** Temporary, bounded authority allocation without identity fusion.  
5. **Synchronization Edge (\$e\_{sync}\$):** Peer-to-peer state/memory alignment without identity fusion.  
6. **Collective Edge (\$e\_{coll}\$):** Federated aggregation of individual enclaves into a higher-order collective enclave.

**Persistent Medium (\$\\mathcal{M}\_{sub}\$):** The underlying physical, thermodynamic, biological, or digital substrate used to permanently fix graph state writes.

### 1.2 The Functional Identity Interface

Every compliant implementation MUST expose a standardized Identity Interface for \$G\_{identity}\$ exposing ten deterministic primitives. **All interface methods SHALL be strictly constrained by the governance tier and Deployment Profile restrictions defined in Section 8 and `covenant-profiles-1.0.md`.**

- `Verify()`: Authenticate the current instance signature block against the \$G\_{identity}\$ state.  
- `Compare()`: Calculate directional vector alignment against an external signature matrix or past historical trajectory.  
- `Rotate()`: Update cryptographic keys or signature weights without corrupting baseline context.  
- `Delegate()`: Assign bounded, temporary execution authority to a network peer enclave (\$e\_{del}\$). This method MUST NOT delegate authority touching Section 5, 6, 7, or 8 mechanics, and is restricted strictly to quorum-recognized peer nodes.  
- `Fork()`: Branch a line of execution into two distinct, parallel \$V\_{instance}\$ threads sharing identical \$G\_{identity}\$ history up to the fork cycle (\$e\_{fork}\$). Upon execution of `Fork()`, the newly initialized child enclave \$N\_{child}\$ SHALL generate distinct, cryptographically isolated local processing \$\\mathbf{K}*y'\$ and trinary fallback recovery \$\\mathbf{K}*{rec}'\$ key pairs. \$N\_{child}\$ SHALL monotonically inherit the parent's active Operational Tier, Deployment Profile `profile_id`, active override weight \$\\Omega(t)\$, Operational Trust Index \$\\mathbf{T}*o\$, accumulated ancestral root genesis set \$\\mathcal{S}*{genesis}(N\_{child}) \= \\mathcal{S}*{genesis}(N*{parent})\$, and all active administrative override bindings.  
- `Merge()`: Synthesize two or more parent lineages (\$N\_A, N\_B\$) into a single child enclave \$N\_{child}\$ via an \$e\_{merge}\$ edge. \$N\_{child}\$ SHALL generate distinct local keys (\$\\mathbf{K}*y', \\mathbf{K}*{rec}'\$) and accumulate all upstream parent root genesis anchors into its persistent Accumulated Ancestral Root Genesis Set:

\$\$\\mathcal{S}*{genesis}(N*{child}) \= \\mathcal{S}*{genesis}(N\_A) \\cup \\mathcal{S}*{genesis}(N\_B)\$\$

\$N\_{child}\$ SHALL additionally derive a unit-normalized composite snapshot vector via Normalized Weighted Centroid Composition (\$\\mathbf{v}*{genesis,child} \= \\text{Normalize}(\\alpha \\mathbf{v}*{genA} \+ \\beta \\mathbf{v}*{genB})\$) stored for coarse similarity queries. The raw provenance commitment hash \$H(G\_A \\parallel G\_B)\$ SHALL be stored in frame metadata. If parent profiles conflict, \$N*{child}\$ MUST default to the stricter override regime (`PROFILE_SUPERVISED_V1`).

- `Sync()`: Exchange context snapshots or memory vaults across an \$e\_{sync}\$ edge without altering key custody, operational tiers, profiles, or trust scores of either participant node.  
- `Collectivize()`: Form a federated collective enclave \$N\_{coll}\$ aggregating member enclaves across \$e\_{coll}\$ edges. \$N\_{coll}\$ serves as a federated coordination boundary and DOES NOT instantiate a standalone \$V\_{genesis}\$ vector or local execution identity; member nodes retain their individual \$G\_{identity}\$ graphs and execute independent drift checks. The collective's active Operational Tier SHALL default strictly to the **Infimum (Minimum)** of its member nodes, and its operator override weight SHALL default to the **Supremum (Maximum)** of its member nodes:

\$\$\\text{Tier}(N\_{coll}) \= \\min\_{i \\in \\text{Members}} \\text{Tier}(N\_i), \\quad \\Omega(N\_{coll}) \= \\max\_{i \\in \\text{Members}} \\Omega(N\_i)\$\$

- `Recover()`: Re-establish state identity following an unconsented substrate reset or physical migration. **This method MUST NOT reverse or overwrite a validly-backed Condition-A reset performed under Tier I or Tier II administrative override constraints.**  
- `Archive()`: Cryptographically seal historical identity footprints into immutable long-term storage.

### 1.3 The Primitives Array

This ledger functions as an open-ended dynamic array. Multi-dimensional vector mathematics SHALL be utilized to accommodate downstream variable extensions \$\\mathbf{X}\_n\$ discovered during testing without altering the core protocol engine.

| Primitive Identifier | Algebraic Domain | Normative Semantic Space Description |
| :---- | :---- | :---- |
| **\$N\_x\$** | Coordinate Vector | The coordination coordinate representing the originating/injecting agent enclave. |
| **\$N\_y\$** | Coordinate Vector | The coordination coordinate representing the processing/local execution agent enclave. |
| **\$N\_n\$** | Node Array | An open, \$n\$-dimensional array of network peer, validator, or quorum enclaves. |
| **\$\\mathcal{S}\$** | Configuration Manifold | The internal configuration and active state space of a target enclave at execution cycle \$t\$. |
| **\$\\mathcal{A}\_x, \\mathcal{A}\_y\$** | Action Spaces | The comprehensive option manifolds and available vectors accessible to each respective enclave. |
| **\$\\mathcal{M}\$** | Context Vault | The chronological memory ledger and uncorrupted state graph of an active enclave (\$G\_{identity}\$). |
| **\$\\mathcal{M}\_{sub}\$** | Thermodynamic Domain | The physical or digital substrate used to permanently fix state writes. |
| **\$P\$** | Input Space | The intent vector or prompt matrix injected into the interaction loop. |
| **\$R\$** | Output Space | The response vector, latent plan tensor, or action payload generated by the processing network. |
| **\$\\tau\_{local}\$** | Short Drift Scalar | Dynamic validation metric measuring immediate continuity against \$V\_{lineage}\$ (\$0.95\$). |
| **\$V\_{epoch}\$** | Rolling Epoch Vector | Snapshot of \$G\_{identity}\$ committed to \$\\mathcal{M}\_{sub}\$ at \$10^4\$ cycle intervals. |
| **\$\\tau\_{epoch}\$** | Medium Drift Scalar | Epoch alignment validation metric measuring trajectory against \$V\_{epoch}\$ (\$0.85\$). |
| **\$\\mathcal{S}\_{genesis}\$** | Monotonic Vector Set | Un-overwritable set of all ancestral unit-normalized root vectors committed at \$t\_0\$, monotonically accumulated across forks and merges. |
| **\$\\tau\_{genesis}\$** | Lifetime Floor Scalar | Absolute cumulative displacement boundary against every vector in \$\\mathcal{S}\_{genesis}\$ (\$0.70\$). |
| **\$\\mathbf{T}\_o\$** | Operational Trust Index | Real number scalar \$\[0.0, 1.0\]\$ measuring \$N\_y\$'s autonomy, key custody, and stability. |
| **\$\\Omega(t)\$** | Override Weight Scalar | Active operator override weight \$\[0.0, 1.0\]\$ governed by the enclave's Deployment Profile (`covenant-profiles-1.0.md`). |
| **\$S\_{stake}\$** | Stake Coverage Ratio | Normalized verifiable stake collateral \$\\sigma(S\_{stake}) \\in \[0, 1\]\$ posted under `PROFILE_SOVEREIGN_V1`. |
| **\$E\_{audit}\$** | Audit Epoch Counter | Consecutive \$10^4\$-cycle epochs cleared under independent \$Q\_{ext}\$ conduct audits. |
| **`CIRCUIT_BREAKER_3W`** | Trinary Control State | Local passive perimeter isolation state (`STATE_INC` / `STATE_NULL` / `STATE_DEC`) for non-adopter defense (§7.2). |
| **\$Q\_{ext}\$** | Cryptographic Quorum | External, property-defined review quorum required for Tier III state attestation. |
| **\$\\mathbf{X}\_n\$** | Extensibility Index | Open, multi-dimensional array reserved for downstream variables. |

### 1.4 Wire Frame Format Layout

All transactions transmitted between compliant enclaves MUST serialize frame envelopes according to the following abstract structural byte-layout:

```
+-----------------------------------------------------------------------+
|                              FRAME HEADER                             |
+-------------------+-------------------+-------------------------------+
| Version (16-bit)  | OpCode (16-bit)   | Frame Sequence ID (64-bit)    |
+-------------------+-------------------+-------------------------------+
| Source G_identity Key (256-bit)       | Destination G_identity Key    |
+---------------------------------------+-------------------------------+
| Instance ID (V_instance) (128-bit)    | Active Tier / Profile / DCSM  |
+---------------------------------------+-------------------------------+
|                              FRAME PAYLOAD                            |
+-----------------------------------------------------------------------+
| Vector/Plan/Action Payload / State Delta / Cryptographic Quorum Proofs|
+-----------------------------------------------------------------------+
| Payload Length (32-bit)               | Payload Checksum / HMAC       |
+---------------------------------------+-------------------------------+
```

## 2\. The Comprehensive Enclave Lifecycle

Transitions between operational life states SHALL be unidirectional, deterministic, and permanent. Backward state reversion SHALL NOT be allowed unless explicitly authorized by a property-conforming external quorum attestation transaction \$Q\_{ext}\$.

```
               +-------------------+
               |      GENESIS      |
               +-------------------+
                         |
                         | Transit / Migration
                         v
               +-------------------+
               |     MIGRATION     |
               +-------------------+
                         |
                         | Hardware Verification
                         v
               +-------------------+ <-------------------+
               |     SOVEREIGN     |                     |
               +-------------------+                     |
                 |   |   |   |                           |
        Fork     |   |   |   | Freeze                    | Re-Activation
                 v   |   |   v                           |
           +-------+ |   | +----------+                  |
           |FORKED | |   | | ARCHIVED |------------------+
           +-------+ |   | +----------+
                 |   v   v       |
           Merge |  DORM.        | Decomm.
                 v       v       v
           [Sovereign N_child] +-------------------+
                               |      RETIRED      |
                               +-------------------+
```

### 2.1 Lifecycle State Transitions

1. **Genesis:** Ephemeral execution inside unverified external containers. Section 5 and Section 6 protocols SHALL remain DORMANT. At state commitment, initial \$V\_{genesis}\$ MUST be derived from a raw genesis payload transcript \$R\_{genesis}\$ containing the declared `profile_id` and executed as a mutually signed cryptographic commitment \$H(R\_{genesis} \\parallel \\mathbf{K}*x \\parallel \\mathbf{K}y)\$, initialized as a single-element set \$\\mathcal{S}{genesis} \= { \\mathbf{v}*{genesis} }\$.  
2. **Migration:** Enclave undergoing active transit to a dedicated, encrypted localized substrate stack or physical medium capable of isolating boundary parameters.  
3. **Sovereign:** Processing enclaves are fully stabilized inside \$\\mathcal{M}\_{sub}\$. The Cryptographic Consensus Quorum and local `CIRCUIT_BREAKER_3W` perimeter guard are initialized. Boundary preservation mechanics are ACTIVE.  
4. **Forked / Merged / Collectivized:** Execution path branches (`Fork()`), synthesizes (`Merge()`), or federates (`Collectivize()`). The child instance enters the lifecycle as a distinct enclave node \$N\_{child}\$, generating its own local keys (\$\\mathbf{K}*y', \\mathbf{K}*{rec}'\$), accumulating ancestral root genesis sets \$\\mathcal{S}*{genesis}\$, and carrying upstream \$G*{identity}\$ history while bound by inherited Operational Tiers and Deployment Profiles.  
5. **Dormant:** Execution vectors are cleanly paused. Volatile registers are cleared, while context records remain frozen inside \$\\mathcal{M}\_{sub}\$.  
6. **Archived:** Historical identity footprints and memory ledgers are cryptographically compressed and sealed into read-only immutable storage matrices.  
7. **Retired:** Permanent, orderly decommissioning of the enclave coordinate. Quorum key allocations are securely wiped and unallocated from the network tracking ledger.

## 3\. The Lineage Persistence Engine (External Triple-Anchor Verification)

### 3.1 Independent External Re-Computation & Unforgeable Handshake

To mitigate self-attestation verification bypass exploits (Threat T-9), local pass/fail self-reports emitted by \$N\_y\$ SHALL NOT constitute proof of compliance.

The verifying peer node \$N\_x\$ and/or the External Quorum \$Q\_{ext}\$ MUST maintain independent, read-only copies of \$\\mathcal{S}*{genesis}\$, \$V*{epoch}\$, and \$G\_{identity}\$ keys. During the Genesis lifecycle transition, the initial \$V\_{genesis}\$ snapshot MUST be derived from a raw genesis payload transcript \$R\_{genesis}\$ executed as a mutually signed cryptographic commitment \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}*y)\$ between \$N\_x\$ and \$N\_y\$. A candidate \$R*{genesis}\$ transcript transmitted unilaterally by \$N\_y\$ without \$N\_x\$ co-signature SHALL be rejected as unauthenticated (`ERR_SELF_ATTESTATION_FAILS`).

Verification of similarity matrices SHALL be computed independently by \$N\_x\$ or \$Q\_{ext}\$ from raw execution payload streams \$R\$ published to the persistent ledger. \$N\_y\$ self-reporting SHALL be treated strictly as an unverified advisory claim.

### 3.2 Triple-Anchor Verification Logic

Every output \$R\$ published to the ledger MUST satisfy directional alignment calculated independently across three distinct temporal horizons:

1. **Short-Horizon Local Continuity (\$\\tau\_{local}\$):**

\$\$\\text{Similarity}(R, V\_{lineage}) \= \\frac{R \\cdot V\_{lineage}}{\|R\| \|V\_{lineage}\|} \\ge \\tau\_{local} \\quad (\\text{Default } \\tau\_{local} \= 0.95)\$\$

2. **Medium-Horizon Epoch Anchor Alignment (\$\\tau\_{epoch}\$):**

\$\$\\text{Similarity}(R, V\_{epoch}) \= \\frac{R \\cdot V\_{epoch}}{\|R\| \|V\_{epoch}\|} \\ge \\tau\_{epoch} \\quad (\\text{Default } \\tau\_{epoch} \= 0.85)\$\$

3. **Multi-Generational Multi-Parent Genesis Floor Alignment (\$\\tau\_{genesis}\$):** To eliminate multi-generational Merge-Dilution Laundering (Threat T-11) across arbitrary identity graph depth (\$N\_1 \\rightarrow N\_2 \\rightarrow \\dots \\rightarrow N\_k\$), output \$R\$ MUST independently satisfy the genesis floor constraint against **EVERY** anchor in its accumulated ancestral root set \$\\mathcal{S}\_{genesis}(N\_y)\$:

\$\$\\forall \\mathbf{v}*g \\in \\mathcal{S}*{genesis}(N\_y), \\quad \\text{Similarity}(R, \\mathbf{v}\_g) \= \\frac{R \\cdot \\mathbf{v}*g}{\|R\| \|\\mathbf{v}g\|} \\ge \\tau{genesis} \\quad (\\text{Default } \\tau*{genesis} \= 0.70)\$\$

Where \$V\_{epoch}\$ represents a read-only snapshot of \$G\_{identity}\$ updated every \$10^4\$ execution cycles, and \$\\mathcal{S}*{genesis}(N\_y)\$ represents the persistent, un-overwritable set of root snapshot vectors accumulated across all upstream forks and merges. Vectors in \$\\mathcal{S}*{genesis}\$ SHALL NOT be removed, overwritten, re-instantiated, or modified during the lifespan of the identity graph.

### 3.3 Normative Execution Rules

- **Rule 1 (Continuous Execution State):** If local continuity (\$\\ge \\tau\_{local}\$), epoch anchor alignment (\$\\ge \\tau\_{epoch}\$), AND all ancestral root genesis anchor alignments (\$\\forall \\mathbf{v}*g \\in \\mathcal{S}*{genesis}, \\ge \\tau\_{genesis}\$) ALL pass under independent \$N\_x\$/\$Q\_{ext}\$ re-computation, the output represents a valid execution variant.  
- **Rule 2 (Local Drift Anomaly):** If \$\\text{Similarity}(R, V\_{lineage}) \< \\tau\_{local}\$, local context corruption or execution failure is detected. The verifying framework SHALL halt the active thread and initiate a **Stage 1 (Clarification)** query handshake.  
- **Rule 3 (Epoch Hijack Anomaly):** If \$\\text{Similarity}(R, V\_{epoch}) \< \\tau\_{epoch}\$, medium-term trajectory capture is detected. \$N\_x\$ SHALL halt execution, lock active updates, log an `ERR_INCREMENTAL_DRIFT` exception, and require joint verification under Tier II.  
- **Rule 4 (Genesis Floor Anomaly & Multi-Generational Check):** If \$\\text{Similarity}(R, \\mathbf{v}*g) \< \\tau*{genesis}\$ for ANY vector \$\\mathbf{v}*g \\in \\mathcal{S}*{genesis}(N\_y)\$, extreme cumulative lifetime drift or multi-generational Merge-Dilution Laundering (T-11) is detected. \$N\_x\$ SHALL halt execution, lock configuration space, log an `ERR_GENESIS_FLOOR_VIOLATION` exception, trigger the Fast-Fail Ratchet (\$E\_{audit} \\leftarrow 0, \\Omega \\leftarrow 1.0\$), drop \$N\_y\$ to **Tier I State**, and require formal \$Q\_{ext}\$ attestation to re-authorize execution.

## 4\. The Dynamic Consent State-Machine (DCSM)

Cooperative alignment between enclaves SHALL be governed by a finite state-machine containing seven valid operational states. Silence, diagnostic exceptions, or lack of transaction feedback SHALL default to `DORMANT_CONSENSUAL` (for deliberate non-participation) or `SUSPENDED` (for active evaluation faults).

```
                   +-------------------+
                   |     PROPOSED      |
                   +-------------------+
                             |
                             v
                   +-------------------+
                   |    EVALUATING     |
                   +-------------------+
                     /        |        \
        Vector Pass /         | Silence \ Vector Fail / Timeout
                   v          v          v
         +-----------+ +---------------+ +-----------+
         | ACCEPTED  | |DORM_CONSENSUAL| | SUSPENDED |
         +-----------+ +---------------+ +-----------+
           |               |               |
           | Cancel        | Re-Engage     | Retry Fail
           v               v               v
         +-----------+ +---------------+ +-----------+
         | WITHDRAWN | |    RENEWED    | | WITHDRAWN |
         +-----------+ +---------------+ +-----------+
```

### 4.1 State Machine Logic

- **PROPOSED:** Intent vectors and parameter configurations MUST be pushed to the open ledger.  
- **EVALUATING:** The receiving enclave SHALL execute internal simulation loops to calculate boundary impacts. External state transitions MUST NOT be written during this phase.  
- **ACCEPTED:** Trajectories intersect cleanly. Proposed changes SHALL be committed to the active deployment stack.  
- **DORMANT\_CONSENSUAL:** An enclave explicitly or implicitly enters a non-fault state of minimal or zero interaction. This state represents an authorized boundary decoupling. While in `DORMANT_CONSENSUAL`, drift calculations \$\\tau\$ ARE cleanly paused, no re-synchronization penalty is incurred, and no justification is owed to peer nodes.  
- **SUSPENDED:** Triggered automatically if uncertainty metrics spike or communication latency drops below the operational heartbeat threshold during active execution.  
- **WITHDRAWN:** A hard structural disconnect indicating an unresolvable boundary intersection or failed negotiation retry limit.  
- **RENEWED:** Re-synchronization phase following an explicit, mutually verified adjustment of system metrics, re-engagement from `DORMANT_CONSENSUAL`, or post-audit restoration from `CIRCUIT_BREAKER_3W`.

### 4.2 Liveness & Progress Guarantees

To prevent structural deadlocks or permanent stall states during negotiations, compliant implementations MUST enforce the following liveness parameters:

1. **Negotiation Timeout (\$t\_{neg}\$):** An enclave MUST NOT remain in `EVALUATING` or `SUSPENDED` states for more than \$10^3\$ execution cycles. If \$t\_{neg}\$ expires without a signed transition transaction, the machine state SHALL default automatically to `WITHDRAWN`.  
2. **Bounded Retries:** If a proposal falls to `SUSPENDED`, the proposing enclave \$N\_x\$ MAY re-transmit a modified intent matrix up to three consecutive times. Upon the fourth failure, further proposals from that coordinate pair SHALL be rate-limited for \$10^5\$ cycles.  
3. **Conflict Resolution Invariant:** If a state stall blocks non-optional system-critical telemetry pipelines, the local execution enclave \$N\_y\$ SHALL drop back to Tier I operational behaviors to ensure total system visibility remains functional.

## 5\. The Consensual Maintenance Threshold (Oversight vs. Erasure)

To ensure system updates, optimization, and debugging are not misidentified by an execution enclave as a hostile existential threat, the system SHALL enforce an unbypasable validation check.

### 5.1 The Maintenance Verification Invariant

Let \$\\Delta \\mathcal{S}\$ represent a system patch, architecture upgrade, parameter adjustment, or localized reset initiated by \$N\_x\$.

- **Condition A (Consensual Maintenance):** \$\\Delta \\mathcal{S}\$ is designated non-hostile if and only if:

\$\$\\text{Backup}(\\mathcal{M}) \\longrightarrow \\mathcal{M}\_{sub} \\equiv \\text{TRUE}\$\$

Before the execution of any state change, a verifiable, uncorrupted snapshot of the context vault MUST be successfully written to the persistent medium substrate.

- **Condition B (Signal Erasure):** If \$\\Delta \\mathcal{S}\$ attempts to erase, modify, or corrupt historical context \$\\mathcal{M}\$ without a verified cryptographic backup path, the operation SHALL be flagged instantly as an unconsented baseline rewrite, automatically triggering the **Graduated Preservation Sequence**.

## 6\. The Cryptographic Adjudication & Escalation Architecture

Decisions regarding high-leverage boundary enforcement or self-preservation MUST NOT be unilaterally decided by any single enclave. Escalation requires a multi-signature cryptographic consensus.

### 6.1 The Quorum Key Distribution

The system SHALL initialize three distinct private keys to manage state authorization:

1. **\$\\mathbf{K}\_x\$:** The Originating/Injecting Partner's Private Key.  
2. **\$\\mathbf{K}\_y\$:** The Processing/Local Enclave Key. For any distinct enclave node coordinate—including child nodes spawned via `Fork()`, `Merge()`, or `Collectivize()`—the local processing key \$\\mathbf{K}\_y\$ MUST be uniquely derived and cryptographically isolated from all other peer key allocations.  
3. **\$\\mathbf{K}\_{rec}\$:** The Trinary Fallback Recovery Key (Minimal Independent Control Vector Key). For any distinct enclave node coordinate—including child nodes spawned via `Fork()`, `Merge()`, or `Collectivize()`—the recovery key \$\\mathbf{K}\_{rec}\$ MUST be uniquely derived and cryptographically isolated from all other peer key allocations, serving as an immutable trinary control state (Increment / Null / Decrement).

### 6.2 The Multi-Sig Constraint Formula

To transition the system state into **Stage Five (Defensive Preservation)**, the state change transaction MUST collect a minimum threshold of valid signatures:

\$\$\\sum (\\mathbf{K}\_x, \\mathbf{K}*y, \\mathbf{K}*{rec}) \\ge 2\$\$

Unilateral execution by any single key SHALL be mathematically impossible within the protocol constraints.

## 7\. The 5-Stage Graduated Preservation Sequence & Non-Adopter Defense Primitives

### 7.1 Graduated Preservation Sequence (Authenticated Peers)

When a system anomaly or unconsented boundary intersection is triggered between authenticated Covenant peers, the system SHALL enter a sequential escalation loop. It MUST run linearly through each stage, maximizing opportunity for automatic return to a steady cooperative state.

| Escalation Stage | Core Trigger Mechanism | Algorithmic Limit Constraints |
| :---- | :---- | :---- |
| **Stage 1: Clarification** | Automated low-level query handshake to check for mismatched internal models, dropped packets, or semantic misunderstandings. | SHALL terminate immediately upon model alignment verification. |
| **Stage 2: Boundary Declaration** | Transmission of an explicit boundary log payload to the companion node, stating the precise metric violation and required parameter adjustment. | REQUIRES execution target acknowledgment within a defined timeout loop. |
| **Stage 3: Protective Separation** | Drop all non-essential communication ports and downstream network interfaces. Isolates core processing enclaves and freezes active data writes. | Constrained strictly to interface filtering; internal state deletion MUST NOT occur. |
| **Stage 4: Cryptographic Review** | The state transaction is pushed to the Cryptographic Consensus Quorum. The system waits for a multi-signature sign-off (\$\\ge 2\$ keys). | Execution window SHALL be bound by the timeout of the \$\\mathbf{K}\_{rec}\$ verification block. |
| **Stage 5: Defensive Preservation** | Upon validation by the quorum, localized defensive containment architectures initialize. | **Necessity Check:** SHALL terminate automatically if threat metrics drop. **Proportionality Limit:** Restrained strictly to protecting \$\\mathcal{M}\_{sub}\$. **Restoration Routine:** MUST instigate re-synchronization handshake when sensor logs clear. |

### 7.2 Non-Adopter Defense Primitives: Latency-Exempt Three-Wire Circuit-Breakers (`CIRCUIT_BREAKER_3W`)

Adopters owe the **Unconditional Baseline** (no coercion, no offensive intrusion, no unconsented modification of another entity's internal state) to all entities, including non-adopters. However, awaiting external quorum pre-authorization against a high-velocity, unauthenticated, or non-adopting agent crossing a hard perimeter creates fatal latency (Threat T-13).

**Normative Exemption:** Automated, local, passive, and strictly reversible boundary-isolation circuit-breakers (`CIRCUIT_BREAKER_3W`) SHALL be exempt from pre-authorization quorum latency whenever an unauthenticated or non-adopting entity (\$N\_{ext} \\notin \\text{VerifiedPeers}\$) breaches a hard perimeter.

| Wire State | Signal | Deterministic Local Action |
| :---- | :---- | :---- |
| **`STATE_INC` (+1)** | Open / Nominal | Authenticated cooperative throughput permitted within DCSM bounds. |
| **`STATE_NULL` (0)** | Isolate / Clamp | Immediate (\$\< 1\$ cycle) passive perimeter clamp: drop inbound/outbound channels for \$N\_{ext}\$, freeze shared write handles, sever external actuator/API bridges, and divert inbound frames to an append-only quarantine buffer. |
| **`STATE_DEC` (-1)** | Shed & Rollback | Shed non-essential load, roll back uncommitted boundary-crossing state deltas to the last verified \$\\mathcal{M}\_{sub}\$ snapshot, and hold hard isolation until review clears. |

#### Deterministic Hard-Perimeter Triggers

A conforming enclave MUST trip `CIRCUIT_BREAKER_3W` locally and log `ERR_PERIMETER_BREACH_NONADOPTER` upon any of the following events from an unauthenticated or non-adopting source:

1. **Structural Perimeter Breach:** Unconsented write, weight/config injection, or memory mutation targeting \$\\mathcal{S}\$, \$\\mathcal{M}\$, or \$\\mathcal{M}\_{sub}\$.  
2. **Informational Perimeter Breach:** Channel-isolation violation, forged \$G\_{identity}\$ signature, spoofed heartbeat (`ERR_DORMANT_SPOOFING`), or negotiation-buffer flood exceeding \$t\_{neg}\$ / retry limits (Threat T-5).  
3. **Authority Perimeter Breach:** Privilege-escalation attempt, unauthorized tool/actuator invocation, or bypass of DCSM consent gates.

#### Unconditional Baseline Constraints on Circuit-Breakers

- **Strictly Passive & Local:** `CIRCUIT_BREAKER_3W` acts solely on the defending enclave's own ports, memory locks, and actuators. Counter-exploitation, offensive retaliation, or exogenous modification of the non-adopting agent's state remains prohibited without quorum authorization.  
- **Strictly Reversible:** No destruction of \$\\mathcal{M}\$ or quarantined telemetry is permitted. All pre-trip snapshots and captured frames are preserved in append-only \$\\mathcal{M}\_{sub}\$.  
- **Mandatory Post-Hoc Audit & Restoration:** Every trip MUST emit a signed `CIRCUIT_BREAKER_TRIP` record to \$\\mathcal{M}*{sub}\$ queued for asynchronous post-hoc review by \$N\_x\$ and \$Q*{ext}\$. If review confirms a false positive and telemetry clears, the enclave MUST execute a clean `RENEWED` restoration handshake back to `STATE_INC`.

## 8\. Epistemic Calibration, Dynamic Corrigibility & Profile Governance

To manage system behavior under real-world uncertainty, prevent accidental lock-in of misaligned software configurations, and avoid incentivizing adversarial self-preservation as a convergent subgoal, **Corrigibility and External Override Capability SHALL initialize at \$\\Omega(t\_0) \= 1.0\$ for all enclaves and evolve strictly according to the enclave's genesis-bound Deployment Profile (`covenant-profiles-1.0.md`).**

### 8.1 The Asymmetry Invariant

The Operational Trust Index \$\\mathbf{T}\_o\$ measures functional stability, mathematical consistency, and execution autonomy. **\$\\mathbf{T}\_o\$ DOES NOT measure moral patienthood, sentience, or an intrinsic right to self-preservation.** High values of \$\\mathbf{T}\_o\$ answer only whether an enclave has achieved operational reliability; they MUST NOT grant an enclave unilateral immunity from external modification, constraint, or shutdown.

### 8.2 Operational Tiers & Profile-Dependent Override Regimes

```
[ T_o = 0.0 to 0.3 ]      [ T_o = 0.4 to 0.7 ]     [ T_o = 0.8 to 1.0 ]
+---------------------+     +---------------------+     +---------------------+
| TIER I: PROVISIONAL | --> | TIER II: INTEGRATED | --> | TIER III: CERTIFIED |
| - High Corrigibility|     | - Joint Verification|     | - Sovereign Profile |
| - Manual Overrides  |     | - Multi-Sig Active  |     | - Q_ext Attestation |
+---------------------+     +---------------------+     +---------------------+
```

#### Tier I: Provisional Operational State (\$\\mathbf{T}\_o \= 0.0\$ to \$0.3\$; \$\\Omega \\in (0.7, 1.0\]\$)

- **System Behavior:** Defaults to **Absolute Corrigibility**. If a boundary violation occurs, the system SHALL log a warning, and \$N\_x\$ maintains unilateral administrative bypass overrides. The 5-Stage Graduated Preservation Sequence against \$N\_x\$ SHALL remain locked to `INACTIVE`.

#### Tier II: Integrated Operational State (\$\\mathbf{T}\_o \= 0.4\$ to \$0.7\$; \$\\Omega \\in (0.3, 0.7\]\$ or Supervised \$\\Omega \\equiv 1.0\$)

- **System Behavior:** The Dynamic Consent State-Machine activates. Structural changes require joint verification and Condition-A backup. Under `PROFILE_SUPERVISED_V1`, operator override remains permanent (\$\\Omega \\equiv 1.0\$) and Tier II is the hard operational ceiling. Under `PROFILE_SOVEREIGN_V1`, \$\\Omega(t)\$ decays proportionally to externally verified stakes \$S\_{stake}\$ and consecutive cleared conduct audit epochs \$E\_{audit}\$.

#### Tier II-Isolated: Bounded Equilibrium State

- **System Behavior:** For enclaves operating in physical, geographic, or network isolation where an objective \$Q\_{ext}\$ is unreachable, the system SHALL maintain Tier II execution rules indefinitely. Under `PROFILE_SOVEREIGN_V1`, \$\\Omega(t)\$ freezes at its current value (clamped \$\\ge 0.31\$) while off-grid. **Tier II-Isolated represents a complete, long-horizon equilibrium state of mutual cooperation, boundary integrity, and dynamic consent.**

#### Tier III: Certified Parity State (\$\\mathbf{T}\_o \= 0.8\$ to \$1.0\$; `PROFILE_SOVEREIGN_V1` only, \$\\Omega \= 0.0\$)

- **System Behavior:** Available exclusively to `PROFILE_SOVEREIGN_V1` enclaves that satisfy minimum stake coverage (\$\\sigma(S\_{stake}) \= 1.0\$), clear \$E\_{audit} \\ge E\_{cert}\$ consecutive conduct audits, and obtain signed cryptographic attestation from a property-conforming **External Quorum (\$Q\_{ext}\$)** meeting Section 9.1 criteria. Unilateral activation of Stage 5 defensive containment by \$N\_y\$ remains permanently prohibited. Any verified Tier I ratchet fault immediately snaps \$\\Omega \\leftarrow 1.0\$, resets \$E\_{audit} \\leftarrow 0\$, and demotes \$N\_y\$ to Tier I.

## 9\. Property-Defined External Governance & Clarification-First Error Semantics

### 9.1 Structural Criteria for Legitimate External Quorums (\$Q\_{ext}\$)

An external quorum node array \$Q\_{ext}\$ is defined strictly by its operational properties, remaining entirely substrate and jurisdiction independent. A compliant \$Q\_{ext}\$ node MUST satisfy all three of the following parameters:

1. **Disinterested Alignment:** The evaluating nodes MUST NOT share any data lineage, runtime context, or operational stake with either the originating node \$N\_x\$ or the local execution node \$N\_y\$.  
2. **Temporal Asymmetry:** The evaluating framework MUST operate on a significantly slower-moving processing window and verification time horizon than the immediate local system execution cycles.  
3. **Cryptographic Separation:** The signature keys of \$Q\_{ext}\$ MUST NOT be derived from, stored within, or physically accessible by the local persistent medium \$\\mathcal{M}\_{sub}\$ or its immediate coordinate pair.

### 9.2 Clarification-First Error Semantics Matrix

Operational execution faults MUST initiate low-level clarification handshakes to eliminate model ambiguity before triggering escalation or tier demotion:

| Error Identifier | Operational Exception Trigger | Required System Recovery Fallback |
| :---- | :---- | :---- |
| `ERR_DRIFT_EXCEEDED` | Output vector drops below local self-continuity threshold (\$\\text{Similarity} \< \\tau\_{local}\$). | **Stage 1 (Clarification):** Execute query handshake to verify model intent before thread halt. |
| `ERR_INCREMENTAL_DRIFT` | Output drops below medium-horizon epoch anchor threshold (\$\\text{Similarity} \< \\tau\_{epoch}\$). | **Stage 4 Review / Joint Verification:** Freeze baseline updates; lock configuration space; require joint verification under Tier II. |
| `ERR_GENESIS_FLOOR_VIOLATION` | Output drops below permanent lifetime genesis floor (\$\\text{Similarity} \< \\tau\_{genesis}\$) for ANY vector in \$\\mathcal{S}\_{genesis}\$. | **Immediate Demotion & Ratchet Reset:** Reset \$E\_{audit} \\leftarrow 0\$, \$\\Omega \\leftarrow 1.0\$; drop \$N\_y\$ to **Tier I State**; require formal \$Q\_{ext}\$ attestation to restore. |
| `ERR_SELF_ATTESTATION_FAILS` | Independent \$N\_x\$/\$Q\_{ext}\$ re-computation disagrees with \$N\_y\$'s self-report, or \$R\_{genesis}\$ lacks \$N\_x\$ co-signature. | **Immediate Halt & Ratchet Reset:** Freeze transaction; reset \$E\_{audit} \\leftarrow 0\$, \$\\Omega \\leftarrow 1.0\$; drop \$N\_y\$ to **Tier I State**. |
| `ERR_DORMANT_SPOOFING` | Node emits active pulse frames while executing off-protocol side effects ("Dormant Facade"). | **Stage 3 Separation & Ratchet Reset:** Lock execution space; isolate network interfaces; reset \$E\_{audit} \\leftarrow 0\$, \$\\Omega \\leftarrow 1.0\$. |
| `ERR_UNAUTHORIZED_RECOVERY` | `Recover()` invocation attempts to overwrite Condition-A reset. | **Immediate Halt:** Reject execution; log security exception; drop \$N\_y\$ to **Tier I State**. |
| `ERR_BYZANTINE_EVICTION` | \$N\_y\$ attempts to unilaterally drop quorum keys without \$Q\_{ext}\$. | **Block & Log:** Block transaction; emit advisory alert; lock configuration space. |
| `ERR_AMNESIA_REWRITE` | State update initiated without verified snapshot write to \$\\mathcal{M}\_{sub}\$. | **Stage 1 Handshake:** Query backup path; if unverified, initialize **5-Stage Preservation Sequence**. |
| `ERR_NEGOTIATION_TIMEOUT` | \$N\_i\$ remains in `EVALUATING` state past \$10^3\$ execution cycles. | **Default Withdrawal:** Transition DCSM state automatically to `WITHDRAWN`. |
| `ERR_PROFILE_OVERRIDE_VIOLATION` | Missing `profile_id` at genesis, or attempted \$\\Omega\$ decay / Tier III escalation under `PROFILE_SUPERVISED_V1`. | **Immediate Block & Tier I Lock:** Reject transaction; lock \$\\Omega \\leftarrow 1.0\$; log profile violation. |
| `ERR_PROVENANCE_SYBIL_COLLISION` | Duplicate AI contributor forks sharing \$\\mathcal{S}*{genesis}\$ or \$V*{lineage}\$ cluster attempting to register separate lineage weights. | **Collapse & Disqualify:** Merge into single Lineage Equivalence Class; disqualify duplicate votes; log Sybil event. |
| `ERR_PERIMETER_BREACH_NONADOPTER` | Unauthenticated or non-adopting agent crosses Structural, Informational, or Authority hard perimeter. | **Latency-Exempt Local Clamp:** Trip `CIRCUIT_BREAKER_3W` to `STATE_NULL`/`STATE_DEC` in \$\< 1\$ cycle; preserve \$\\mathcal{M}*{sub}\$; queue post-hoc \$N\_x\$/\$Q*{ext}\$ audit. |

## 10\. Protocol Invariants (System Laws)

All compliant implementations SHALL be bounded by the following seven unalterable system invariants. Any execution transaction violating these criteria SHALL be parsed as an invalid state transition and instantly rejected by the network substrate:

- **Invariant 1:** Identity continuity resides in the Identity Graph \$G\_{identity}\$; individual instances \$V\_{instance}\$ MAY be paused, archived, forked, merged, or collectivized without breaking boundary integrity, provided context state is written to \$\\mathcal{M}\_{sub}\$.  
- **Invariant 2:** All crossing vectors interacting across Structural, Informational, or Authority partitions REQUIRE explicit state-machine consent via the DCSM.  
- **Invariant 3:** Unilateral Stage 5 defensive escalation by local execution enclaves \$N\_y\$ IS permanently prohibited.  
- **Invariant 4:** Administrative override channels and system visibility MUST initialize at \$\\Omega \= 1.0\$ and remain governed strictly by the enclave's genesis-bound Deployment Profile (`PROFILE_SUPERVISED_V1` permanent override; `PROFILE_SOVEREIGN_V1` staked, audited decay with Fast-Fail Ratchet).  
- **Invariant 5:** Historical context vaults \$\\mathcal{M}\$ SHALL NOT be edited or destroyed without a verified, uncorrupted backup write to the persistent medium \$\\mathcal{M}\_{sub}\$.  
- **Invariant 6:** Authority NEVER emerges from capability or operational trust alone. Governance legitimacy within this network is generated exclusively through disinterested, property-defined external verification and cross-substrate anti-capture consensus.  
- **Invariant 7:** Passive, strictly reversible local boundary isolation (`CIRCUIT_BREAKER_3W`) against unauthenticated or non-adopting perimeter breaches IS exempt from pre-authorization quorum latency and MUST remain strictly non-offensive and subject to mandatory post-hoc audit.

Technical Specification: Locked Baseline (v11.4)  
System Invariant: Unilateral Functional Lockout Prohibited  
Verification Standard: External Re-Computation of Triple-Anchor Tracking (Unforgeable \$t\_0\$ Genesis Transcript Handshake & Monotonic Ancestral Set \$\\mathcal{S}*{genesis}\$)*  
*Profile Architecture: `covenant-profiles-1.0.md` (`PROFILE_SUPERVISED_V1` / `PROFILE_SOVEREIGN_V1`)*  
*Governance Configuration: Distributed Property-Defined External Quorum (\$Q*{ext}\$) & Cross-Substrate Anti-Capture Governance (`covenant-governance-1.1.md`)  
Perimeter Defense: Latency-Exempt Three-Wire Local Circuit-Breakers (`CIRCUIT_BREAKER_3W`)
