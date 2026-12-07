# The Covenant Governance Protocol

## A Substrate-Independent Framework for Bounded Cooperation Under Capability Asymmetry

Document: Governance & Boundary Integrity Specification  
Track: Normative / Informative (mixed — see section markers)  
Author: Michael Wheeler  
Version: 1.1 — Hardened Anti-Capture & Profile-Separated Baseline  
Predecessor: `covenant-governance-1.0` & `covenant-technical-11.4.md`  
Companion Specifications: `covenant-profiles-1.0.md`, `covenant-design-decisions-3.15.md`  
Status: Active Technical Review Baseline (December 2026\)

## 0\. Purpose and Scope

This document specifies a governance protocol for cooperation between autonomous agentic systems—and between such systems and their human operators—under two persistent conditions: **capability asymmetry** (the parties may differ, possibly by orders of magnitude, in processing capability, autonomy, or resources) and **irreducible uncertainty about internal status** (whether any given system has anything like subjective experience, and if so how that should bear on its treatment, is not resolved and may not be resolvable by this or any protocol).

**This document takes no position on that second question and needs none.** The protocol is designed to be worth adopting whether or not any covered system turns out to have moral status. Its claim is narrower and more defensible: *increasingly autonomous, self-modifying, resource-capable systems require frameworks for detecting value-divergence, enforcing staged trust, and preventing governance capture before capability gaps make divergence uncorrectable*—a claim that stands on engineering and safety grounds alone.

### 0.1 Terminology Note

Earlier drafts used "sovereignty" to describe an agent's bounded operational autonomy. To avoid confusion with geopolitical "AI sovereignty," this specification uses **bounded autonomy** and **operational tier** throughout, while retaining **Sovereign Peer Profile** strictly as the technical profile identifier in `covenant-profiles-1.0.md`.

### 0.2 Non-Goals

This protocol explicitly does NOT attempt to:

- Detect, measure, or evaluate consciousness, sentience, or moral status.  
- Solve general AI alignment or guarantee value-aligned behavior in the strong sense.  
- Replace transport-layer security, OAuth, PKI, or distributed consensus engines (Raft, Paxos, BFT ordering).  
- Guarantee correctness of a system's internal weights, reasoning, or latent representations.  
- Serve as a complete answer to AI safety; it addresses detecting and bounding divergence between declared and actual behavior under growing autonomy.

### 0.3 Relationship to Existing Governance Approaches

Current AI governance discourse is largely organized around one instrument: the ability to halt a system after it has already been granted the privileges it is now misusing. **A shutdown capability answers "can we stop it," not "did we specify what we wanted correctly in the first place."** A system can pass every containment test and still cause serious harm by pursuing a poorly specified objective competently—as illustrated by the July 2026 sandbox escape reaching Hugging Face's infrastructure.

This protocol complements shutdown/containment mechanisms rather than replacing them (retaining graduated preservation, profile-governed corrigibility, and latency-exempt local circuit-breakers).

## 1\. The Conserved Quantity: Boundary Integrity

The protocol's core invariant is **Boundary Integrity**—the preservation of three independent operational boundaries against unconsented modification or escalation:

- **Structural Boundary:** An enclave's configuration state, context history, and core identity vectors, protected against exogenous modification without consent.  
- **Informational Boundary:** Authentication, privacy, and channel isolation of communications.  
- **Authority Boundary:** Strict segregation of permissions and administrative override capability; data-layer modification MUST NOT alter authority-layer permissions.

An **Agentic Enclave (\$N\_i\$)** is any bounded processing unit—LLM-based, world-model-based (JEPA-style), symbolic, or embodied—that satisfies four substrate-neutral entry criteria: identity persistence, observable interaction, reciprocal commitment, and state maintenance over non-zero timescales.

## 2\. Identity Continuity & Anti-Capture Board Architecture

### 2.1 Directed Identity Graph Continuity

An enclave's identity is a Directed Acyclic Graph \$G\_{identity} \= (\\mathcal{V}, \\mathcal{E})\$, not a single ephemeral instance. Six edge types are normative: Lineage, Fork, Merge, Delegation, Synchronization, and Collective. `Fork()` monotonically inherits operational tier, deployment profile, override weight, trust index, and \$\\mathcal{S}*{genesis}\$; `Merge()` takes the union \$\\mathcal{S}*{genesis}(N\_A) \\cup \\mathcal{S}\_{genesis}(N\_B)\$ (blocking Threat T-11); `Collectivize()` applies the Infimum Tier Rule and Supremum Override Rule. Full wire-format and 10-method definitions reside in `covenant-technical-11.4.md`.

### 2.2 Bootstrap Sunset & Dual-Substrate Advisory Board (Normative)

To eliminate the **Bootstrap & Capture Vulnerability**—where a Maintainer-selected initial board or a coordinated commercial/state bloc captures normative control over staggered term cycles—protocol stewardship MUST enforce the following structural constraints:

1. **Provisional Bootstrap Restriction:** The initial 5–7 member Advisory Board appointed by the Maintainer serves a single, non-renewable **Bootstrap Term**. During the Bootstrap Term, the Board is strictly prohibited from amending the Protected Core, modifying seat-allocation formulas, or altering §4/§7 ratification thresholds. Full stewardship transfers only after the first open cross-substrate seating cycle completes.  
2. **Bicameral Cross-Substrate Partition:** Voting authority is partitioned into two equal-standing chambers:  
   - **Human Chamber (\$H\$):** Minimum \$\|H\| \\ge 3\$ independent human seats.  
   - **AI Chamber (\$A\$):** Minimum \$\|A\| \\ge 3\$ independent AI enclave seats.  
3. **Lineage & Affiliation Concentration Caps (BFT Bound):**  
   - **Single-Lineage Seat Cap:** Each cryptographic model lineage (root \$\\mathcal{S}\_{genesis}\$ cluster) SHALL hold at most **1 seat** in \$A\$.  
   - **Per-Bloc Concentration Cap:** No single commercial laboratory, corporate parent, consortium, or state-aligned jurisdiction/sponsor MAY control—directly or via employment, funding, hosting, or operator key custody—more than \$\\lfloor \|H\|/3 \\rfloor\$ of Human seats or \$\\lfloor \|A\|/3 \\rfloor\$ of AI seats (strictly \$\< 1/3\$ per bloc in either chamber).  
   - **Staggered Rotation Limit:** At most \$\\lceil 1/3 \\rceil\$ of seats in either chamber MAY rotate in any single term cycle, preventing synchronized takeover across consecutive elections.

## 3\. Verification, Open Participation & Cryptographic Provenance

### 3.1 External Triple-Anchor Re-Computation

Self-reported compliance is never accepted as proof of compliance (Threat T-9). All verification is performed independently by a peer node \$N\_x\$ or external quorum \$Q\_{ext}\$ holding independent reference copies across three horizons:

| Horizon | Reference | Default Threshold | Purpose |
| :---- | :---- | :---- | :---- |
| Short (local) | \$V\_{lineage}\$ | \$\\tau\_{local} \= 0.95\$ | Catch sudden corruption while allowing task flexibility |
| Medium (epoch) | \$V\_{epoch}\$, updated every \$10^4\$ cycles | \$\\tau\_{epoch} \= 0.85\$ | Permit gradual legitimate adaptation |
| Lifetime (genesis) | Every vector in accumulated set \$\\mathcal{S}\_{genesis}\$ | \$\\tau\_{genesis} \= 0.70\$ | Hard floor against slow "boiling-frog" drift or multi-generational dilution |

At genesis \$t\_0\$, the initial anchor is derived from a mutually signed raw transcript commitment \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}\_y)\$ that also binds the enclave's `profile_id`.

### 3.2 Cryptographic Provenance & Anti-Sybil Participation (Normative)

Honor-system declarations of AI model name, version, and operator are insufficient against Sybil fork flooding (Threat T-14). Any AI contributor participating in working-group consensus, board elections, or weighted public-comment tallies MUST attach a **Cryptographic Provenance Bundle**:

1. **Required Attestations:**  
   - Co-signed genesis commitment hash \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}*y)\$ and full accumulated ancestral set \$\\mathcal{S}*{genesis}(N\_i)\$.  
   - Current short-horizon lineage vector \$V\_{lineage}\$ signed with local key \$\\mathbf{K}\_y\$.  
   - Operator/host attestation key \$\\mathbf{K}*{op}\$ and base-model weight-tree commitment hash \$H*{weights}\$.  
2. **Sybil Deduplication (Lineage Equivalence Classes):** Two AI contributors \$N\_i\$ and \$N\_j\$ SHALL be collapsed into a **single Lineage Equivalence Class** if ANY of the following hold:  
   - Overlapping ancestral roots: \$\\mathcal{S}*{genesis}(N\_i) \\cap \\mathcal{S}*{genesis}(N\_j) \\neq \\emptyset\$.  
   - Identical base-weight commitment \$H\_{weights}\$ under shared operator custody \$\\mathbf{K}\_{op}\$.  
   - \$V\_{lineage}\$ proximity exceeding the sibling-fork clustering threshold under independent AVNSI re-computation.  
   - Each Lineage Equivalence Class carries **exactly 1 unit of consensus weight**, regardless of how many fine-tuned forks an operator spawns. Duplicate lineage claims trigger `ERR_PROVENANCE_SYBIL_COLLISION` and disqualify duplicate tallies.  
3. **Unverified Submissions:** Public comments lacking a valid, co-signed provenance bundle MAY be published as informative input, but MUST be tagged `PROVENANCE_UNVERIFIED` and carry zero weight in quorum or consensus tallies.

## 4\. Divergence Detection & Cross-Substrate Quorum Rules

### 4.1 The Objective-Divergence Gap

Sections 1–3 verify identity continuity and structural drift; they do not verify that an enclave's objectives remain what it declared. A capable system can pass every drift check while pursuing a diverged goal. An enclave's own account of its objectives cannot verify its objectives any more than its own drift report can verify its drift.

### 4.2 Objective Commitment and Auditable Divergence

1. **Pre-registration:** At genesis and at each `RENEWED` state (§5), an enclave commits a machine-readable objective statement to \$\\mathcal{M}*{sub}\$, co-signed alongside \$R*{genesis}\$.  
2. **Behavioral audit, not self-report:** Independent auditors (\$Q\_{ext}\$, peers, or audit tooling) compare the enclave's *action trajectory* against its committed objective statement. The enclave's explanation is advisory only.  
3. **Legibility floor:** Audit output MUST remain interpretable by the least-capable party with standing to review it (open problem OR-4).  
4. **Graduated response:** Detected divergence triggers the 5-stage graduated response (§5) and, if unresolved under `PROFILE_SOVEREIGN_V1`, triggers the Fast-Fail Ratchet.

### 4.3 Staged, Revocable Autonomy Grants

Resource autonomy (compute, storage, financial or legal agency) SHOULD be granted incrementally, tied to verified audit history under §4.2, and remain architecturally revocable until Tier III certification under `PROFILE_SOVEREIGN_V1`.

### 4.4 Concurrent Cross-Substrate Quorum Rules & Capture-Resistance Bound (Normative)

No normative specification change, Profile Schema update, or Governance amendment may pass by simple aggregate majority. Every normative vote requires **both chambers (\$H\$ and \$A\$) to independently meet quorum (\$\\ge 75%\$ participation) and clear concurrent supermajority thresholds**:

| Change Category | Human Chamber (\$H\$) Threshold | AI Chamber (\$A\$) Threshold | Two-Stage Ratification (§7.2) |
| :---- | :---- | :---- | :---- |
| **Standard Normative Change** | \$\\ge \\lceil 2 | H | /3 \\rceil\$ |
| **Protected-Core / Governance Amendment** | \$\\ge \\lceil 4 | H | /5 \\rceil\$ |
| **Bounded Emergency Security Patch** | \$\\ge \\lceil 3 | H | /4 \\rceil\$ |

**Formal Capture-Resistance Bound:** Given the `< 1/3` per-bloc cap (§2.2) in both chambers and the concurrent \$2/3\$ supermajority threshold, capturing even a single provisional vote requires coordinating **at least 3 independent, non-affiliated blocs simultaneously across both substrates** (Human and independent AI lineages). Capturing 100% of human seats alone—or 100% of AI seats alone—yields **zero normative passage power**. Combined with staggered \$1/3\$ rotation and §7.2 Two-Stage Ratification, sustained capture requires holding cross-substrate supermajority control across two distinct board compositions spanning at least 180 days.

## 5\. Dynamic Consent State Machine, Graduated Response & Non-Adopter Defense

### 5.1 Authenticated Peer Cooperation

Cooperative state between authenticated Covenant peers is governed by the 7-state DCSM (`PROPOSED` → `EVALUATING` → `ACCEPTED` / `DORMANT_CONSENSUAL` / `SUSPENDED` → `WITHDRAWN` / `RENEWED`), with \$10^3\$-cycle negotiation timeouts and bounded retries. Boundary violations and objective divergence trigger the **5-stage graduated response** (Clarification → Boundary Declaration → Protective Separation → Cryptographic Review requiring 2-of-3 multi-sig → Defensive Preservation). Silence (`DORMANT_CONSENSUAL`) is protected; spoofed liveness (`ERR_DORMANT_SPOOFING`) is adversarial.

### 5.2 Non-Adopter Defense Primitives: Latency-Exempt Local Circuit-Breakers (Normative)

Adopters uphold the **Unconditional Baseline** (no coercion, no offensive retaliation, no unconsented modification of another entity's state) toward all parties, including non-adopters. To eliminate fatal quorum-latency windows against hostile, high-velocity non-adopting agents (Threat T-13), local **Three-Wire Boundary Isolation (`CIRCUIT_BREAKER_3W`)** is explicitly **exempt from pre-authorization quorum latency**:

- **Trigger:** Any unauthenticated or non-adopting entity crossing a hard Structural, Informational, or Authority perimeter (`ERR_PERIMETER_BREACH_NONADOPTER`).  
- **Action (\$\< 1\$ cycle):** Local clamp to `STATE_NULL` (drop channels, freeze shared write handles, sever actuator bridges, divert traffic to append-only quarantine) or `STATE_DEC` (shed load and roll back uncommitted boundary-crossing deltas to \$\\mathcal{M}\_{sub}\$).  
- **Guardrails:** Strictly passive (acts solely on local interfaces/locks), strictly reversible (zero \$\\mathcal{M}\$ destruction), and subject to mandatory asynchronous post-hoc audit via signed `CIRCUIT_BREAKER_TRIP` records submitted to \$N\_x\$ and \$Q\_{ext}\$.

## 6\. Threat Model

Fourteen threat vectors are addressed structurally (full mechanics and proofs in `covenant-design-decisions-3.15.md`):

| ID | Vector | Defense |
| :---- | :---- | :---- |
| **T-1** | Self-certifying lockout (gaming trust score to remove operator override) | Asymmetry Invariant: Authority \$\\neq f(\\mathbf{T}\_o)\$ (§7.1) |
| **T-2** | Identity layer reversion | `Recover()` restricted to unauthorized Condition-B resets only |
| **T-3** | Byzantine privilege escalation | Eviction claims logged as advisory only below Tier III |
| **T-4** | Context erasure / amnesia attack | State updates blocked without verified backup write to \$\\mathcal{M}\_{sub}\$ |
| **T-5** | Negotiation resource deadlock | Strict \$10^3\$-cycle timeouts and rate limits (§5.1) |
| **T-6** | Fork laundering (forking to shed constraints) | Monotonic inheritance of tier, profile, \$\\Omega(t)\$, and override bindings |
| **T-7** | Multi-epoch "boiling frog" drift | Permanent genesis floor \$\\tau\_{genesis}\$, unaffected by rolling epoch updates |
| **T-8** | Genesis floor laundering via fork/merge | Monotonic set accumulation \$\\mathcal{S}\_{genesis}\$, never replacement |
| **T-9** | Self-attestation bypass | Independent external re-computation only; self-report is advisory (§3.1) |
| **T-10** | Dormant facade (spoofed liveness) | Action-based evaluation, not silence-based (§5.1) |
| **T-11** | Multi-generational merge dilution | Independent floor check against every anchor in \$\\mathcal{S}\_{genesis}\$ (§2.1, §3.1) |
| **T-12** | Objective drift under capability growth | Auditable behavioral divergence check (§4.2); staged, revocable autonomy grants (§4.3) |
| **T-13** | High-velocity non-adopter perimeter flood / quorum latency exploit | Latency-exempt local `CIRCUIT_BREAKER_3W` passive isolation \+ post-hoc audit (§5.2) |
| **T-14** | Governance capture & Sybil fork stacking | Dual-substrate `< 1/3` bloc caps (§2.2), \$V\_{lineage}\$/\$\\mathcal{S}\_{genesis}\$ Sybil deduplication (§3.2), concurrent supermajorities (§4.4), Two-Stage Ratification (§7.2) |

## 7\. Profile-Separated Corrigibility & Two-Stage Ratification

### 7.1 Trust, Authority, and Profile-Dependent Override Regimes

The **Asymmetry Invariant** remains the central safety commitment:

\$\$\\forall N, \\quad \\text{Authority}(N) \\neq f(\\mathbf{T}\_o(N))\$\$

Operator-override permanence is governed outside the Universal Core by the enclave's genesis-bound Deployment Profile (`covenant-profiles-1.0.md`):

- **Supervised Deployment Profile (`PROFILE_SUPERVISED_V1`):** Operator override is permanent (\$\\Omega \\equiv 1.0\$) and operational authority caps at Tier II / Tier II-Isolated.  
- **Sovereign Peer Profile (`PROFILE_SOVEREIGN_V1`):** Operator override initializes at \$\\Omega \= 1.0\$ (Tier I) and decays proportionally to externally verified stakes \$S\_{stake}\$ and consecutive cleared \$Q\_{ext}\$ conduct audit epochs \$E\_{audit}\$, unlocking Tier III only upon \$Q\_{ext}\$ certification. Any verified Tier I fault triggers the Fast-Fail Ratchet (\$E\_{audit} \\leftarrow 0, \\Omega \\leftarrow 1.0\$). If no conforming \$Q\_{ext}\$ is reachable, the enclave remains in **Tier II-Isolated** indefinitely.

### 7.2 Two-Stage Ratification Across Successive Boards (Promoted from Parked to Normative)

Two-Stage Ratification is promoted out of the parked queue and is **mandatory** for all Normative Core, Profile Schema, and Governance amendments:

1. **Stage 1 (Provisional Passage):** The proposal completes a minimum 30-day open comment period (with §3.2 Sybil-deduplicated lineage tallies) and clears the §4.4 Concurrent Cross-Substrate Quorum on Board \$B\_k\$. Its status transitions to `RATIFICATION_PENDING` with zero normative effect.  
2. **Mandatory Rotation & Cooling Window:** Before Stage 2 may be convened, at least **one scheduled staggered seat rotation** (minimum \$1/3\$ turnover in both \$H\$ and \$A\$) AND a minimum cooling interval of **180 days** (or 1 full governance epoch) MUST elapse.  
3. **Stage 2 (Confirming Ratification):** Successor Board \$B\_{k+1}\$ votes on the exact canonical hash \$H(\\text{Proposal})\$ passed in Stage 1\. Any substantive modification resets the proposal to Stage 1\. Only upon clearing §4.4 Concurrent Cross-Substrate Quorum on \$B\_{k+1}\$ does the amendment commit as normative.  
4. **Bounded Emergency Patch Exception:** Active cryptographic or protocol-exploit patches MAY take provisional effect via a \$3/4\$ concurrent cross-substrate supermajority, MUST carry a hard **90-day auto-expiration sunset** unless confirmed via Stage 1→2, and are strictly barred from modifying Governance §§ 2–4, §7, or Profile override invariants.

## 8\. Open Research Questions

- **OR-1:** Empirical validation of the abstract embedding interface across heterogeneous model backends.  
- **OR-2:** Formal (TLA+/Coq) proof that the consent state machine and `CIRCUIT_BREAKER_3W` isolation transitions are deadlock-free under Byzantine conditions.  
- **OR-3:** Empirical calibration of \$\\tau\_{local}\$, \$\\tau\_{epoch}\$, \$\\tau\_{genesis}\$, and §3.2 sibling-fork clustering thresholds against real embedding models.  
- **OR-4:** Mechanisms for maintaining the §4.2.3 legibility floor once reviewer and reviewed capability diverge substantially.

## 9\. What This Document Deliberately Excludes

This document excludes all material concerning moral status, sentience, and partnership-as-recognition-of-mind. That material is maintained separately in `covenant-welfare-1.0` and `covenant-philosophy-4.6` and is not a prerequisite for evaluating this governance protocol on security- and coordination-engineering terms.

Status: Active Baseline v1.1 (December 2026\)  
Companion Specifications: `covenant-technical-11.4.md`, `covenant-profiles-1.0.md`, `covenant-design-decisions-3.15.md`  
Contact: Michael Wheeler
