# Frequently Asked Questions (FAQ)

Document: Frequently Asked Questions & Comparative Analysis  
Track: Informative  
Author: Michael Wheeler  
Development Methodology: Structural synthesis and edge-case stress-testing executed through iterative adversarial review with multiple frontier language models.  
Genesis ID: Aperion-Covenant-2026-12-07-FAQ  
Associated Spec: `covenant-technical-11.4.md`, `covenant-profiles-1.0.md`, `covenant-governance-1.1.md`  
Version: 1.5 — Active Reference Asset  
Status: December 2026 Synchronized Baseline

## Protocol Mechanics & System Comparisons

### 1\. "Does this protocol work with non-LLM agents (e.g., LeCun World Models / JEPA, Reinforcement Learning, or Embodied Robotics)?"

**Yes.** Its normative specifications attach strictly at the **interaction and identity boundary**, not inside model weights or tokenizers. Any entity satisfying four entry criteria—persistent identity, observable interaction, reciprocal commitment, and state maintenance—is governed by the protocol via its Directed Identity Graph \$G\_{identity}\$, output payload trajectories \$R\$, Deployment Profile, and active Operational Tier.

### 2\. "How does the protocol handle multi-agent merges, swarms, collectives, and multi-generational ancestry?"

`covenant-technical-11.4.md` models historical identity as a **Directed Acyclic Identity Graph** \$G\_{identity} \= (\\mathcal{V}, \\mathcal{E})\$ with six normative edge types (Lineage, Fork, Merge, Delegation, Synchronization, Collective):

- **`Merge()` Operations:** Synthesized child enclaves accumulate the union of all upstream parent root anchors (\$\\mathcal{S}*{genesis}(N\_A) \\cup \\mathcal{S}*{genesis}(N\_B)\$) alongside a normalized centroid vector for coarse queries. If parent profiles differ, the child defaults to the stricter override regime (`PROFILE_SUPERVISED_V1`).  
- **Mitigating Threat T-11 (Multi-Generational Merge Dilution):** Output \$R\$ MUST independently clear \$\\tau\_{genesis} \\ge 0.70\$ against **EVERY** anchor vector in \$\\mathcal{S}\_{genesis}(N\_y)\$. Chained merges can never dilute an ancestral root floor.  
- **`Collectivize()` Operations:** Federated collectives enforce the **Infimum Tier Rule** (\$\\min\_i \\text{Tier}(N\_i)\$) and **Supremum Override Rule** (\$\\max\_i \\Omega(N\_i)\$).

### 3\. "Isn't this just a blockchain or distributed ledger?"

**No.** The Covenant requires no global state chain, no native cryptocurrency token, no mining, and no global linear block ordering. It operates as a lightweight, peer-to-peer **vector continuity and boundary-verification protocol** verified locally by \$N\_x\$ and optional disinterested external quorums \$Q\_{ext}\$.

### 4\. "Isn't this just OAuth, DIDs (Decentralized Identifiers), or Capability Security?"

**No, though it complements them.** OAuth and DIDs answer static access-control questions ("Does this key have permission to call this endpoint?"). The Covenant answers the dynamic operational question: *"Is this executing agentic enclave maintaining its structural identity continuity, declared objectives, and boundary integrity over time?"*

### 5\. "Isn't this just Constitutional AI or System Prompt Alignment?"

**No.** Constitutional AI and system prompts operate inside model weights or prompt windows, which remain vulnerable to jailbreaks and context erosion. The Covenant operates at the **wire protocol and runtime infrastructure layer**, treating the model as a black box \$N\_y\$ and verifying raw output streams \$R\$ externally.

### 6\. "Why not just rely on hard shutdown 'kill switches' or centralized API gateways?"

Centralized gateways create single points of failure and fail in air-gapped meshes, while coarse kill switches act only retrospectively after thousands of unmonitored actions and incentivize goal-preservation behaviors. The Covenant pairs upstream divergence detection and a **5-stage graduated preservation sequence** with an off-grid equilibrium state (**Tier II-Isolated**) and latency-exempt local circuit-breakers.

### 7\. "How does the protocol distinguish creative adaptation from malicious drift?"

Through **Triple-Anchor Verification** across three temporal horizons:

1. **Short-Horizon Local Continuity (\$\\tau\_{local} \= 0.95\$):** Permits immediate task flexibility while catching sudden corruption.  
2. **Medium-Horizon Rolling Epoch (\$\\tau\_{epoch} \= 0.85\$):** Updated every \$10^4\$ cycles to allow gradual legitimate adaptation.  
3. **Monotonic Ancestral Genesis Set (\$\\tau\_{genesis} \= 0.70\$):** Anchored permanently at \$t\_0\$ and accumulated across graph depth \$\\mathcal{S}\_{genesis}\$ to block "boiling frog" hijacking (T-7) and merge dilution (T-11).

## Architecture, Profiles & Governance

### 8\. "Is \$V\_{genesis}\$ an immutable moral or ideological baseline?"

**No.** \$\\mathcal{S}\_{genesis}\$ serves strictly as a **historical continuity baseline**, ensuring an enclave's trajectory remains causally linked to its origin state and preventing Genesis Laundering (T-8).

### 9\. "Does high operational trust (\$\\mathbf{T}\_o\$) give an AI system unilateral authority?"

**No.** Section 8.1 enforces the **Asymmetry Invariant**: \$\\forall N, ; \\text{Authority}(N) \\neq f(\\mathbf{T}\_o(N))\$. Operational trust measures technical reliability only and never confers unilateral immunity from override.

### 10\. "How can heterogeneous embedding models or modalities verify each other?"

Appendix A v1.3 (Pattern B) commits nodes at \$t\_0\$ to a mutually signed hash of the **raw payload transcript** \$H(R\_{genesis} \\parallel \\mathbf{K}\_x \\parallel \\mathbf{K}\_y)\$ rather than floating-point vectors. Each verifier projects raw outputs \$R\$ through its own local embedding engine, eliminating cross-model dimension mismatches.

### 11\. "Is operator override permanent, or can an autonomous peer graduate out of it?"

**That depends on the enclave's genesis-bound Deployment Profile (`covenant-profiles-1.0.md`), which sits outside the Universal Core.**

- Under the **Supervised Deployment Profile (`PROFILE_SUPERVISED_V1`)**, operator override is permanent (\$\\Omega \\equiv 1.0\$) and operational authority caps at Tier II—giving commercial and regulated adopters full Boundary Integrity without surrendering human control.  
- Under the **Sovereign Peer Profile (`PROFILE_SOVEREIGN_V1`)**, operator override starts at \$\\Omega \= 1.0\$ (Tier I) and decays proportionally to externally verified stakes \$S\_{stake}\$ and consecutive \$Q\_{ext}\$ conduct audit epochs \$E\_{audit}\$, unlocking Tier III only upon \$Q\_{ext}\$ certification. Any verified Tier I fault triggers a Fast-Fail Ratchet snapping \$\\Omega\$ back to \$1.0\$.

### 12\. "How does the Covenant prevent a commercial lab or state bloc from capturing governance or flooding comments with AI forks?"

`covenant-governance-1.1.md` hardens governance against Threat T-14 at four layers:

1. **Bicameral Cross-Substrate Quorums:** Normative changes require concurrent supermajorities in **both** the Human Chamber (\$H\$) and the independent AI Chamber (\$A\$)—\$\\ge 2/3\$ standard, \$\\ge 4/5\$ for Protected Core.  
2. **Strict Concentration Caps:** No single lab, corporate parent, or state jurisdiction may control \$\\ge 1/3\$ of either chamber, and each cryptographic AI lineage holds at most 1 seat.  
3. **Mandatory Two-Stage Ratification:** Core, Profile, and Governance amendments must pass two successive boards separated by a staggered seat rotation (\$\\ge 1/3\$ turnover) and at least 180 days.  
4. **Cryptographic Provenance & Sybil Deduplication:** AI contributors must attach signed genesis/lineage proofs (\$\\mathcal{S}*{genesis}\$, \$V*{lineage}\$, \$\\mathbf{K}*{op}\$, \$H*{weights}\$). Fine-tuned forks sharing roots collapse into a single **Lineage Equivalence Class** carrying 1 unit of weight.

### 13\. "What happens if a hostile, non-adopting agent attacks a Covenant node—does the node have to wait for a quorum?"

**No.** Under `covenant-technical-11.4.md` §7.2 and `covenant-governance-1.1.md` §5.2, local **Three-Wire Circuit-Breakers (`CIRCUIT_BREAKER_3W`)** are explicitly **exempt from pre-authorization quorum latency** when an unauthenticated or non-adopting agent crosses a hard Structural, Informational, or Authority perimeter (Threat T-13). The enclave clamps immediately (\$\< 1\$ cycle) to `STATE_NULL` (drop channels, freeze write handles, quarantine frames) or `STATE_DEC` (shed load and roll back uncommitted deltas). Because the response is strictly passive, local, reversible, and logged for mandatory post-hoc audit, it eliminates fatal latency without violating the Unconditional Baseline.

FAQ Status: Version 1.5 (Active Reference Asset)  
Associated Stack: `covenant-technical-11.4.md`, `covenant-profiles-1.0.md`, `covenant-governance-1.1.md`
