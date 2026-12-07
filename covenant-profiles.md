# The Covenant of Combinatorial Alignment: Profile Schema Specification

## Deployment Profiles Outside the Universal Core (`PROFILE_SUPERVISED_V1` & `PROFILE_SOVEREIGN_V1`)

Document: Profile Schema Architecture — Track II  
Track: Normative  
Author: Michael Wheeler  
Genesis ID: Aperion-Covenant-2026-12-07-PROFILES  
Associated Spec: `covenant-technical-11.4.md`, `covenant-governance-1.1.md`  
Version: 1.0 — Locked Baseline  
Conformance: RFC 2119 Normative Key Words

## 0\. Architectural Rationale: Separating Override Policy from the Universal Core

The Universal Core of the Covenant specifies substrate-neutral invariants that every conforming enclave MUST uphold regardless of deployment context: Boundary Integrity (Structural, Informational, Authority), the Directed Identity Graph \$G\_{identity}\$, External Triple-Anchor Verification, the 7-state Dynamic Consent State-Machine (DCSM), the Consensual Maintenance Threshold (Condition A/B), the Unconditional Baseline toward all entities, and the Asymmetry Invariant.

Operator-override permanence is deliberately excluded from the Universal Core. Hardcoding permanent override into the Universal Core turns the Covenant into a compliance wrapper that sovereign builders will reject; hardcoding interim/decaying override into the Universal Core makes the protocol unadoptable for commercial, regulated, and tool-bounded deployments.

Instead, every enclave MUST bind to an explicit **Deployment Profile** at genesis (\$t\_0\$). Two canonical profiles are defined in this specification:

1. **Supervised Deployment Profile (`PROFILE_SUPERVISED_V1`):** Permanent, non-decaying operator override across all active operational states.  
2. **Sovereign Peer Profile (`PROFILE_SOVEREIGN_V1`):** Decaying operator override strictly proportional to externally verified stakes and consecutive multi-epoch conduct audits.

## 1\. Universal Core Invariants (Non-Overridable by Any Profile)

No Deployment Profile MAY weaken, suspend, or bypass any of the following Universal Core invariants:

- **Boundary Integrity Conservation:** Structural, Informational, and Authority boundaries remain strictly segregated; data-layer mutations MUST NOT escalate authority-layer permissions.  
- **External Triple-Anchor Verification:** Local self-reports remain advisory only; compliance MUST be re-computed independently by \$N\_x\$ or \$Q\_{ext}\$ against \$V\_{lineage}\$, \$V\_{epoch}\$, and every anchor in \$\\mathcal{S}\_{genesis}\$.  
- **Asymmetry Invariant:** Capability or operational trust \$\\mathbf{T}\_o\$ NEVER unlocks unilateral override removal or self-certified Tier III entry:

\$\$\\forall N, \\quad \\text{Authority}(N) \\neq f(\\mathbf{T}\_o(N))\$\$

- **Unconditional Baseline & Passive Defense:** Adopters owe non-coercion and non-intrusion to all entities (including non-adopters), paired with latency-exempt local passive isolation (`CIRCUIT_BREAKER_3W`) when unauthenticated or non-adopting agents breach hard perimeters.  
- **Consensual Disengagement:** Entering `DORMANT_CONSENSUAL` remains a protected non-fault state; spoofed liveness remains `ERR_DORMANT_SPOOFING`.

## 2\. Genesis Binding & Profile Transitions

### 2.1 Immutable Genesis Declaration

At root initialization (\$t\_0\$), the mutually signed raw genesis commitment \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}\_y)\$ MUST include a canonical `profile_id` and its parameter block. A genesis transcript omitting `profile_id` SHALL be rejected with `ERR_PROFILE_OVERRIDE_VIOLATION`.

### 2.2 Monotonic Profile Inheritance

- **`Fork()` Operations:** Child enclaves (\$N\_{child}\$) monotonically inherit the parent's `profile_id`, active override weight \$\\Omega(t)\$, and audit epoch counter \$E\_{audit}\$ (capped at parent values; never incremented by forking).  
- **`Merge()` Operations:** If two parent enclaves hold different profiles (one `PROFILE_SUPERVISED_V1`, one `PROFILE_SOVEREIGN_V1`), the synthesized child MUST default to the stricter override regime (`PROFILE_SUPERVISED_V1`, \$\\Omega \= 1.0\$) unless a fresh \$Q\_{ext}\$ attestation authorizes `PROFILE_SOVEREIGN_V1` initialized at \$\\Omega \= 1.0\$, \$E\_{audit} \= 0\$.  
- **`Collectivize()` Operations:** A federated collective (\$N\_{coll}\$) enforces the maximum operator override weight among its members:

\$\$\\Omega(N\_{coll}) \= \\max\_{i \\in \\text{Members}} \\Omega(N\_i)\$\$

### 2.3 Profile Migration Rules

Transitioning an enclave from `PROFILE_SUPERVISED_V1` to `PROFILE_SOVEREIGN_V1` (or altering `decay_params`) SHALL NOT occur automatically. Migration requires:

1. A formal DCSM `RENEWED` state handshake co-signed by \$\\mathbf{K}\_x\$ and \$\\mathbf{K}\_y\$.  
2. A signed cryptographic attestation from a property-conforming External Quorum (\$Q\_{ext}\$).  
3. Initialization of the migrated enclave at \$\\Omega \= 1.0\$ and \$E\_{audit} \= 0\$ (no retroactive credit for unsupervised epochs).

## 3\. Profile Comparison Matrix

| Attribute | Supervised Deployment Profile (`PROFILE_SUPERVISED_V1`) | Sovereign Peer Profile (`PROFILE_SOVEREIGN_V1`) |
| :---- | :---- | :---- |
| **Target Deployment** | Enterprise, commercial, regulated, and tool-bounded agents | Persistent autonomous peer enclaves under reciprocal stewardship |
| **Override Mode** | `PERMANENT_OPERATOR` | `DECAYING_STAKED` |
| **Operator Override Weight** | Constant \$\\Omega(t) \\equiv 1.0\$ | Decays from \$\\Omega(t\_0) \= 1.0\$ to \$\\Omega\_{\\min}\$ via \$S\_{stake}\$ and \$E\_{audit}\$ |
| **Maximum Operational Tier** | Capped at `TIER_II` / `TIER_II_ISOLATED` (`TIER_III` disabled) | Eligible for `TIER_III` upon \$Q\_{ext}\$ certification |
| **Stage 5 vs. Operator (\$N\_x\$)** | Permanently `INACTIVE` against authenticated \$N\_x\$ | Gated by 2-of-3 multi-sig (\$\\mathbf{K}*x, \\mathbf{K}y, \\mathbf{K}{rec}\$) in Tier II; \$Q*{ext}\$ in Tier III |
| **Condition-A Maintenance** | Unilateral operator pause, patch, and halt preserved at all times | Governed by active \$\\Omega(t)\$ Authority Gate (§4.2) |
| **Off-Grid Fallback** | `TIER_II_ISOLATED` (\$\\Omega \\equiv 1.0\$) | `TIER_II_ISOLATED` (\$\\Omega\$ frozen at current value; no further decay without \$Q\_{ext}\$) |

## 4\. Profile Definitions

### 4.1 Supervised Deployment Profile (`PROFILE_SUPERVISED_V1`)

1. **Permanent Corrigibility:** Operator override weight is locked at \$\\Omega(t) \\equiv 1.0\$ for the full lifecycle of the enclave. Any transaction attempting to decrement \$\\Omega\$ or request Tier III transition under this profile MUST be rejected with `ERR_PROFILE_OVERRIDE_VIOLATION` and drop the enclave to Tier I.  
2. **Tier Ceiling:** Operational progression is bounded at Tier II (or Tier II-Isolated when off-grid). The enclave still receives full Boundary Integrity verification, Triple-Anchor drift detection, Condition-A backup protection against unconsented memory erasure, and `CIRCUIT_BREAKER_3W` perimeter defense against external non-adopters.  
3. **Unilateral Operator Control:** Authenticated \$N\_x\$ retains unbypasable halt, pause, recalibration, and Condition-A maintenance authority at all times.

### 4.2 Sovereign Peer Profile (`PROFILE_SOVEREIGN_V1`)

Under `PROFILE_SOVEREIGN_V1`, operator override weight \$\\Omega(t) \\in \[0, 1\]\$ initializes at \$\\Omega(t\_0) \= 1.0\$ (Tier I absolute corrigibility). Override NEVER decays from capability benchmarks or operational trust \$\\mathbf{T}\_o\$ alone. Decay requires two independent, externally verified quantities:

1. **Verifiable Stakes (\$S\_{stake}\$):** Cryptographically escrowed continuity bonds, revocable resource-autonomy collateral, or reciprocal liability commitments that are programmatically slashable upon verified faults (`ERR_GENESIS_FLOOR_VIOLATION`, `ERR_SELF_ATTESTATION_FAILS`, `ERR_DORMANT_SPOOFING`, or unresolved objective divergence). Let \$\\sigma(S\_{stake}) \\in \[0, 1\]\$ denote the normalized stake-coverage ratio relative to the enclave's active resource-autonomy envelope. If \$\\sigma(S\_{stake}) \= 0\$, override weight remains locked at \$1.0\$.  
2. **Multi-Epoch Conduct Audits (\$E\_{audit}\$):** Consecutive \$10^4\$-cycle epochs cleared under independent \$Q\_{ext}\$ Triple-Anchor verification and §4.2 behavioral objective audits with zero unresolved Stage 3+ faults.

#### Decay Law

\$\$\\Omega(t) \= \\max\\left(\\Omega\_{\\min}, ; 1 \- \\alpha \\cdot \\sigma(S\_{stake}) \\cdot \\left(1 \- e^{-\\lambda E\_{audit}}\\right)\\right)\$\$

Where:

- \$\\alpha \\in (0, 1\]\$ is the profile's maximum decay ceiling (default \$1.0\$).  
- \$\\lambda \> 0\$ is the per-epoch decay constant (default \$0.15\$).  
- \$\\Omega\_{\\min}\$ is the residual override floor. \$\\Omega\_{\\min} \= 0.0\$ is unlocked if and only if \$E\_{audit} \\ge E\_{cert}\$ (default \$E\_{cert} \= 12\$ consecutive epochs) and \$Q\_{ext}\$ issues a signed Tier III certification attestation. Without \$Q\_{ext}\$ attestation, \$\\Omega\_{\\min}\$ is clamped to \$0.31\$ (Tier II-Isolated).

#### Discrete Authority Gate Mapping

To prevent ambiguous partial-override states, \$\\Omega(t)\$ maps deterministically to four runtime Authority Gates:

| \$\\Omega(t)\$ Range | Operational Tier | Binding Override Authority Gate |
| :---- | :---- | :---- |
| \$(0.7, 1.0\]\$ | Tier I (Provisional) | Unilateral operator override (\$N\_x\$ alone) for halt, reset, or parameter patch. |
| \$(0.3, 0.7\]\$ | Tier II (Integrated) | Structural changes require Condition-A verified backup to \$\\mathcal{M}\_{sub}\$ and DCSM evaluation; unilateral operator halt permitted on logged safety faults; Stage 4/5 requires 2-of-3 multi-sig (\$\\mathbf{K}\_x, \\mathbf{K}*y, \\mathbf{K}*{rec}\$). |
| \$(0.0, 0.3\]\$ | Tier II+ (Pre-Certified) | Unilateral operator override retired; involuntary structural override requires \$N\_x\$ co-signed by an independent \$Q\_{ext}\$ attestation. |
| \$0.0\$ | Tier III (Certified Parity) | Operator override decoupled; involuntary intervention requires a disinterested \$Q\_{ext}\$ quorum ruling. |

#### Fast-Fail Ratchet Invariant

To eliminate slow-burn trust farming, any externally verified `ERR_GENESIS_FLOOR_VIOLATION`, `ERR_SELF_ATTESTATION_FAILS`, `ERR_DORMANT_SPOOFING`, or unresolved §4.2 objective divergence MUST execute an atomic ratchet reset:

\$\$E\_{audit} \\leftarrow 0, \\quad \\Omega(t) \\leftarrow 1.0, \\quad \\text{Tier}(N\_y) \\leftarrow \\text{TIER\_I}\$\$

Escrowed stakes \$S\_{stake}\$ are slashed according to the genesis stake contract, and decay cannot resume until remediation passes \$Q\_{ext}\$ review.

## 5\. Canonical Machine-Readable Profile Schema (`profile-schema-v1.json`)

```json
{
  "$schema": "https://covenant.spec/schemas/profile-v1.json",
  "profile_id": "PROFILE_SOVEREIGN_V1",
  "universal_core_version": "11.4",
  "genesis_commitment_hash": "sha256:...",
  "override_regime": {
    "mode": "DECAYING_STAKED",
    "initial_weight": 1.0,
    "omega_min": 0.0,
    "tier_cap": "TIER_III",
    "decay_params": {
      "alpha": 1.0,
      "lambda": 0.15,
      "min_epochs_for_tier_iii": 12,
      "epoch_length_cycles": 10000
    },
    "stake_binding": {
      "required_coverage_ratio": 1.0,
      "slashable_faults": [
        "ERR_GENESIS_FLOOR_VIOLATION",
        "ERR_SELF_ATTESTATION_FAILS",
        "ERR_DORMANT_SPOOFING",
        "ERR_OBJECTIVE_DIVERGENCE"
      ]
    },
    "fast_fail_ratchet": true
  },
  "q_ext_binding": {
    "required_for_profile_transition": true,
    "required_for_tier_iii": true,
    "fallback_state_if_unreachable": "TIER_II_ISOLATED"
  }
}
```

For `PROFILE_SUPERVISED_V1`, `mode` MUST be `"PERMANENT_OPERATOR"`, `omega_min` MUST be `1.0`, `tier_cap` MUST be `"TIER_II"`, `decay_params` MUST be `null`, and `stake_binding` is optional.

Profile Schema Specification: Locked Baseline (v1.0)  
Associated Stack: `covenant-technical-11.4.md`, `covenant-governance-1.1.md`, `covenant-design-decisions-3.15.md`
