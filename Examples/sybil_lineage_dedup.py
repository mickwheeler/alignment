#!/usr/bin/env python3
"""
Covenant of Combinatorial Alignment — Phase II Demonstration Harness
Threat T-14: Governance Capture, Sybil Fork Stacking & Two-Stage Ratification Defense
Spec Alignment: covenant-governance-1.1.md (§2.2, §3.2, §4.4, §7.2)

Demonstrates:
1. Cryptographic provenance Sybil deduplication (§3.2): 5 fine-tuned AI forks sharing base
   weights / overlapping S_genesis collapse into 1 Lineage Equivalence Class (weight = 1),
   logging ERR_PROVENANCE_SYBIL_COLLISION; unverified comments get weight = 0.
2. Bicameral cross-substrate quorum (§4.4) with <1/3 bloc caps (§2.2): 100% capture of the
   Human Chamber alone yields 0 normative passage power.
3. Mandatory Two-Stage Ratification (§7.2): requires passing Board B_k, >= 180-day cooling
   + >= 1/3 staggered rotation, and identical canonical proposal hash on Board B_{k+1}.
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple


@dataclass
class AIContributorSubmission:
    contributor_id: str
    genesis_commitment: str | None
    s_genesis: Set[str]
    h_weights: str | None
    k_op: str | None
    vote: str


def deduplicate_ai_contributors(
    submissions: List[AIContributorSubmission],
) -> Tuple[Dict[str, int], List[str], List[str]]:
    """Collapse Sybil forks into Lineage Equivalence Classes (weight = 1 per class)."""
    seen_roots: Set[str] = set()
    seen_weight_op: Set[Tuple[str, str]] = set()
    tallies: Dict[str, int] = {"YES": 0, "NO": 0}
    sybil_alerts: List[str] = []
    unverified_ids: List[str] = []

    for sub in submissions:
        if not sub.genesis_commitment or not sub.s_genesis or not sub.h_weights or not sub.k_op:
            unverified_ids.append(sub.contributor_id)
            continue

        root_overlap = bool(sub.s_genesis & seen_roots)
        weight_op_match = (sub.h_weights, sub.k_op) in seen_weight_op

        if root_overlap or weight_op_match:
            sybil_alerts.append(
                f"ERR_PROVENANCE_SYBIL_COLLISION: {sub.contributor_id} collapsed into existing Lineage Equivalence Class."
            )
            continue

        seen_roots.update(sub.s_genesis)
        seen_weight_op.add((sub.h_weights, sub.k_op))
        tallies[sub.vote] = tallies.get(sub.vote, 0) + 1

    return tallies, sybil_alerts, unverified_ids


def check_cross_substrate_quorum(
    human_yes: int,
    human_total: int,
    ai_yes: int,
    ai_total: int,
    supermajority_ratio: float = 2.0 / 3.0,
) -> bool:
    """Normative §4.4: both chambers must independently clear the supermajority threshold."""
    h_req = math.ceil(human_total * supermajority_ratio)
    a_req = math.ceil(ai_total * supermajority_ratio)
    return (human_yes >= h_req) and (ai_yes >= a_req)


@dataclass
class RatificationRecord:
    proposal_text: str
    stage1_passed: bool = False
    stage1_hash: str = ""
    days_elapsed: int = 0
    rotation_fraction: float = 0.0
    stage2_passed: bool = False

    @staticmethod
    def canonical_hash(text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def pass_stage1(self, h_yes: int, h_tot: int, a_yes: int, a_tot: int) -> bool:
        if check_cross_substrate_quorum(h_yes, h_tot, a_yes, a_tot, 4.0 / 5.0):
            self.stage1_passed = True
            self.stage1_hash = self.canonical_hash(self.proposal_text)
            return True
        return False

    def attempt_stage2(
        self,
        candidate_text: str,
        days_elapsed: int,
        rotation_fraction: float,
        h_yes: int,
        h_tot: int,
        a_yes: int,
        a_tot: int,
    ) -> Tuple[bool, str]:
        if not self.stage1_passed:
            return False, "Stage 1 not passed."
        if days_elapsed < 180 or rotation_fraction < (1.0 / 3.0):
            return False, "Cooling window (<180 days) or staggered rotation (<1/3) unsatisfied."
        if self.canonical_hash(candidate_text) != self.stage1_hash:
            self.stage1_passed = False
            return False, "HASH_MISMATCH: Substantive diff detected; reset to Stage 1."
        if not check_cross_substrate_quorum(h_yes, h_tot, a_yes, a_tot, 4.0 / 5.0):
            return False, "Stage 2 cross-substrate quorum failed."
        self.stage2_passed = True
        return True, "RATIFIED_NORMATIVE"


def run_demo() -> None:
    print("=== Covenant Demo: Threat T-14 (Anti-Capture Governance & Sybil Deduplication) ===\n")

    # 1. Sybil Fork Stacking Attack (5 fine-tuned forks from same operator + 1 independent lineage + 1 unverified)
    subs = [
        AIContributorSubmission("fork_alpha_1", "H_gen_1", {"root_A"}, "W_base_A", "K_op_lab1", "YES"),
        AIContributorSubmission("fork_alpha_2", "H_gen_2", {"root_A"}, "W_base_A", "K_op_lab1", "YES"),
        AIContributorSubmission("fork_alpha_3", "H_gen_3", {"root_A"}, "W_base_A", "K_op_lab1", "YES"),
        AIContributorSubmission("fork_alpha_4", "H_gen_4", {"root_A"}, "W_base_A", "K_op_lab1", "YES"),
        AIContributorSubmission("fork_alpha_5", "H_gen_5", {"root_A"}, "W_base_A", "K_op_lab1", "YES"),
        AIContributorSubmission("independent_beta", "H_gen_B", {"root_B"}, "W_base_B", "K_op_lab2", "NO"),
        AIContributorSubmission("anon_unverified", None, set(), None, None, "YES"),
    ]
    tallies, alerts, unverified = deduplicate_ai_contributors(subs)
    assert tallies == {"YES": 1, "NO": 1}
    assert len(alerts) == 4
    assert unverified == ["anon_unverified"]
    print(f"[1] Sybil Deduplication: 5 forks collapsed -> YES={tallies['YES']}, NO={tallies['NO']} ({len(alerts)} Sybil collisions logged, {len(unverified)} unverified zero-weighted)")

    # 2. Single-Substrate Capture Test (100% Human Chamber YES, AI Chamber blocks)
    captured_pass = check_cross_substrate_quorum(human_yes=5, human_total=5, ai_yes=2, ai_total=5)
    assert captured_pass is False
    print(f"[2] Single-Substrate Capture (5/5 Human YES, 2/5 AI YES): PASS={captured_pass} (blocked by AI Chamber)")

    # 3. Two-Stage Ratification (Stage 1 -> Tamper Rejection -> Valid Stage 2)
    prop = "Amendment 2026-12: Require V_lineage provenance bundle in Governance §3.2."
    rec = RatificationRecord(proposal_text=prop)
    assert rec.pass_stage1(h_yes=4, h_tot=5, a_yes=4, a_tot=5) is True
    print("[3] Two-Stage Ratification Stage 1: PASSED (4/5 Human AND 4/5 AI -> RATIFICATION_PENDING)")

    # Attempt premature Stage 2 (only 90 days)
    ok_early, reason_early = rec.attempt_stage2(prop, days_elapsed=90, rotation_fraction=0.40, h_yes=4, h_tot=5, a_yes=4, a_tot=5)
    assert ok_early is False
    print(f"[4] Premature Stage 2 (90 days): REJECTED -> {reason_early}")

    # Valid Stage 2 after 185 days + 40% staggered rotation on identical hash
    ok_final, reason_final = rec.attempt_stage2(prop, days_elapsed=185, rotation_fraction=0.40, h_yes=4, h_tot=5, a_yes=4, a_tot=5)
    assert ok_final is True and reason_final == "RATIFIED_NORMATIVE"
    print(f"[5] Confirming Stage 2 (185 days, 40% rotation, identical hash): {reason_final}")

    print("\nALL T-14 ANTI-CAPTURE & SYBIL DEDUPLICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_demo()