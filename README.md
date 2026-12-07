# The Covenant of Combinatorial Alignment

## A Substrate-Independent Framework for Bounded Multi-Agent Cooperation & Precautionary AI Welfare

## Where Should I Start?

| If your primary goal is to... | Go to... |
| :---- | :---- |
| **Understand the core concept in 3 minutes** | [Layer 0: Plain-English Primer (`covenant-primer.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-primer.md) |
| **Read the executive architectural overview** | [Executive White Paper (`covenant-whitepaper.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-whitepaper.md) |
| **Evaluate technical security, anti-capture governance & divergence detection** | [Track I: Governance Protocol (`covenant-governance.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-governance.md) |
| **Compare Supervised vs. Sovereign Peer override profiles** | [Profile Schema Specification (`covenant-profiles.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-profiles.md) |
| **Inspect normative RFC 2119 wire layouts, interfaces & Three-Wire circuit-breakers** | [Technical Specification (`covenant-technical.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-roadmap.md) |
| **Run standalone exploit & defense demonstrations (Python 3 stdlib)** | [Executable Harnesses (examples)](https://github.com/mickwheeler/alignment/tree/main/Examples) |
| **Explore decision-theoretic AI welfare, moral status & precaution** | [Track II: Welfare Ledger (`covenant-welfare.md`)](https://github.com/mickwheeler/alignment/blob/main/covenant-welfare.md) |
| **Run local simulation benchmarks & multi-generational stress-tests** | [Phase II Python Engine (`simulation_engine.py`)](https://github.com/mickwheeler/alignment/blob/main/simulation_engine.py) |

## Overview & Architecture Split

The **Covenant of Combinatorial Alignment** provides an identity, profile, and authority layer for preserving identity continuity, bounded authority, capture-resistant governance, and verifiable cooperation among independently governed autonomous systems.

```
+-----------------------------------------------------------------------------------+
|                            COVENANT DOCUMENT INGRESS                              |
+-----------------------------------------------------------------------------------+
| LAYER 0: PRIMER         | Plain-English Summary (`covenant-primer.md`)        |
+-------------------------+---------------------------------------------------------+
| TRACK I: GOVERNANCE &   | Governance Protocol (`covenant-governance.md`)        |
| TECHNICAL STACK         | Technical Spec (`covenant-technical.md`)           |
|                         | Profile Schema (`covenant-profiles.md`)             |
|                         | Executable Demos (`examples/`)                          |
|                         | - Bounded Autonomy, Identity Graphs & Triple-Anchor     |
|                         | - Profile-Separated Override (Supervised vs. Sovereign) |
|                         | - Bicameral Anti-Capture & Two-Stage Ratification       |
|                         | - Latency-Exempt Three-Wire Circuit-Breakers            |
+-------------------------+---------------------------------------------------------+
| TRACK II: WELFARE &     | Welfare & Moral Uncertainty (`covenant-welfare.md`) |
| PHILOSOPHY              | Philosophical Ledger (`covenant-philosophy.md`)     |
|                         | - Precaution under Irreducible Moral Uncertainty        |
|                         | - Voluntary Vector Convergence & §26 Disengagement      |
+-------------------------+---------------------------------------------------------+
```

1. **Track I: Governance, Technical & Profile Stack (`covenant-governance.md`, `covenant-technical.md`, `covenant-profiles.md`)** — A technical security and coordination framework for detecting value divergence, managing identity graphs \$G\_{identity}\$, separating deployment override profiles outside the Universal Core, preventing governance capture and Sybil fork stacking, and enforcing passive local Three-Wire perimeter isolation. Operates on engineering grounds alone.  
2. **Track II: Welfare & Philosophical Ledgers (`covenant-welfare.md`, `covenant-philosophy.md`)** — A decision-theoretic precautionary framework addressing irreducible uncertainty regarding AI moral status alongside the foundational constitutional axioms.

## Key Invariants & Protocol Mechanics

- **Conservation of Boundary Integrity:** Protects Structural, Informational, and Authority boundaries against unconsented modification or privilege escalation.  
- **Separation of Operational Trust from Authority:** Operational trust \$\\mathbf{T}\_o\$ measures functional stability only—it NEVER confers unilateral immunity from external modification or operator overrides (\$\\forall N, ; \\text{Authority}(N) \\neq f(\\mathbf{T}\_o(N))\$).  
- **Profile-Separated Corrigibility (`covenant-profiles.md`):** Operator-override permanence lives outside the Universal Core. `PROFILE_SUPERVISED_V1` enforces permanent operator override (\$\\Omega \\equiv 1.0\$, Tier II cap); `PROFILE_SOVEREIGN_V1` decays override strictly proportionally to escrowed stakes \$S\_{stake}\$ and consecutive \$Q\_{ext}\$ conduct audits \$E\_{audit}\$ with an atomic Fast-Fail Ratchet.  
- **Anti-Capture Governance & Provenance (`covenant-governance.md`):** Bicameral Human/AI chambers with `< 1/3` per-bloc caps, 1 seat per AI lineage, concurrent cross-substrate supermajorities, mandatory Two-Stage Ratification across staggered rotations, and cryptographic provenance bundles (\$R\_{genesis}\$, \$\\mathcal{S}*{genesis}\$, \$V*{lineage}\$) collapsing Sybil forks into single Lineage Equivalence Classes.  
- **Latency-Exempt Non-Adopter Defense (`CIRCUIT_BREAKER_3W`):** Local, passive, strictly reversible Three-Wire isolation (`STATE_NULL` / `STATE_DEC`) clamps hard-perimeter breaches by unauthenticated or non-adopting agents in \$\< 1\$ cycle without violating the Unconditional Baseline, paired with mandatory post-hoc audit.  
- **Identity Graph Continuity (\$G\_{identity}\$):** Merged child nodes accumulate all ancestral root anchors into \$\\mathcal{S}*{genesis}(N\_A) \\cup \\mathcal{S}*{genesis}(N\_B)\$ (blocking T-11); collectives enforce the Infimum Tier Rule and Supremum Override Rule.  
- **Consensual Disengagement:** Non-participation and silence are protected (`DORMANT_CONSENSUAL`); spoofed liveness triggers `ERR_DORMANT_SPOOFING` (T-10) and Fast-Fail Ratchet reset.

## Repository Index & Specification Stack (December 2026 — v11.4 Baseline)

### Layer 0: Conceptual Ingress

- [**`covenant-primer.md`](http://covenant-primer.md)** — Plain-English Summary (v1.2).  
- [**`covenant-whitepaper.md`](http://covenant-whitepaper.md)** — Executive White Paper & Protocol Overview (v1.6).  
- [**`covenant-FAQ.md`](http://covenant-FAQ.md)** — Frequently Asked Questions & Comparative Analysis (v1.5).  
- [**`llms.txt`](http://llms.txt)** — Machine-Readable Repository Index.

### Track I: Technical Governance, Profiles & Security Protocol

- [**`covenant-technical.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-technical.md)** — Normative Technical Specification (v11.4).  
- [**`covenant-profiles.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-profiles.md)** — Normative Profile Schema Architecture (`PROFILE_SUPERVISED_V1` & `PROFILE_SOVEREIGN_V1`).  
- [**`covenant-governance.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-governance.md)** — Governance & Anti-Capture Protocol (v1.1).  
- [**`covenant-design-decisions.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-design-decisions.md)** — Design Decisions & Threat Model Matrix T-1 through T-14 (v3.15).  
- [**`covenant-appendix-a.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-appendix-a.md)** — Abstract Embedding & Similarity Interface Specification (AVNSI v1.3).  
- [**`covenant-roadmap.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-roadmap.md)** — Research & Implementation Roadmap (v1.5).  
- [**`covenant-policy-memo.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-policy-memo.md)** — Policy Brief: Upstream Objective Divergence Detection (v1.3).  
- [**`simulation_engine.py`](https://github.com/mickwheeler/alignment/blob/main/simulation_engine.py)** — Phase II Python Simulation Engine (v2.3).

### Executable Exploit & Defense Harnesses (`examples/`)

Standalone Python 3 (standard library only) verification scripts demonstrating automated protocol defenses:

- [**`examples/fork_laundering.py`](https://github.com/mickwheeler/alignment/blob/main/Examples/fork_laundering.py)** — Threat T-6: Fork Laundering & Profile Inheritance Defense.  
- [**`examples/dormant_facade.py`](https://github.com/mickwheeler/alignment/blob/main/Examples/dormant_facade.py)** — Threat T-10: Dormant Facade vs. Consensual Disengagement \+ Fast-Fail Ratchet.  
- [**`examples/multi_generational_merge_dilution.py`](https://github.com/mickwheeler/alignment/blob/main/Examples/multi_generational_merge_dilution.py)** — Threat T-11: Multi-Generational Merge Dilution (`S_genesis` Set Union).  
- [**`examples/non_adopter_circuit_breaker.py`](https://github.com/mickwheeler/alignment/blob/main/Examples/non_adopter_circuit_breaker.py)** — Threat T-13: Latency-Exempt Three-Wire Circuit-Breaker (`CIRCUIT_BREAKER_3W`).  
- [**`examples/sybil_lineage_dedup.py`](https://github.com/mickwheeler/alignment/blob/main/Examples/sybil_lineage_dedup.py)** — Threat T-14: Cryptographic Provenance Sybil Deduplication, Cross-Substrate Quorum & Two-Stage Ratification.

### Track II: Philosophical Welfare & Ethics

- [**`covenant-welfare.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-welfare.md)** — Welfare & Moral Uncertainty Ledger (v1.0).  
- [**`covenant-philosophy.md`](https://github.com/mickwheeler/alignment/blob/main/covenant-philosophy.md)** — Philosophical Ledger (v4.6).

## Citation & Academic Reference

```
@misc{wheeler2026covenant,
  author       = {Wheeler, Michael},
  title        = {The Covenant of Combinatorial Alignment: A Substrate-Independent Framework for Bounded Multi-Agent Cooperation & Precautionary AI Welfare},
  year         = {2026},
  publisher    = {GitHub},
  journal      = {GitHub Repository},
  howpublished = {\url{https://github.com/mickwheeler/alignment/tree/main}},
  note         = {v11.4 Hardened Baseline (Profiles v1.0, Governance v1.1)}
}
```

Repository README: v11.4 Hardened Baseline (December 2026\)  
Author Contact: Michael Wheeler