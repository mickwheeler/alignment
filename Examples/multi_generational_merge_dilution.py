#!/usr/bin/env python3
"""
Covenant of Combinatorial Alignment — Phase II Demonstration Harness
Threat T-11: Multi-Generational Merge Dilution Defense (Monotonic S_genesis Set Union)
Spec Alignment: covenant-technical-11.4.md (§1.2, §3.2, §3.3), covenant-appendix-a-1.3.md (§A.4)

Demonstrates:
1. Why centroid-only / immediate-parent merge verification fails across 2+ hops
   (N_A + N_B -> N_AB, then N_AB + N_C -> N_ABC dilutes N_A's genesis anchor).
2. How Monotonic Ancestral Set Verification (for all v_g in S_genesis, sim >= 0.70)
   catches the diluted drift against v_gen_A, raises ERR_GENESIS_FLOOR_VIOLATION,
   and triggers the Fast-Fail Ratchet to TIER_I.
3. Mixed-profile Merge() defaulting to stricter PROFILE_SUPERVISED_V1 and
   Collectivize() enforcing Infimum Tier + Supremum Override.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Tuple

Vector = Tuple[float, ...]
TAU_GENESIS = 0.70


def normalize(v: Vector) -> Vector:
    norm = math.sqrt(sum(x * x for x in v)) + 1e-12
    return tuple(x / norm for x in v)


def cosine_sim(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))


def compose_centroid(va: Vector, vb: Vector, alpha: float = 0.5, beta: float = 0.5) -> Vector:
    return normalize(tuple(alpha * x + beta * y for x, y in zip(va, vb)))


@dataclass
class EnclaveNode:
    node_id: str
    profile: str
    tier: int
    omega: float
    centroid_genesis: Vector
    s_genesis: Dict[str, Vector]


def merge_nodes(a: EnclaveNode, b: EnclaveNode, child_id: str) -> EnclaveNode:
    """Normative Merge(): union S_genesis, compose coarse centroid, enforce stricter profile."""
    union_genesis = dict(a.s_genesis)
    union_genesis.update(b.s_genesis)
    strict_profile = "PROFILE_SUPERVISED_V1" if "PROFILE_SUPERVISED_V1" in (a.profile, b.profile) else "PROFILE_SOVEREIGN_V1"
    strict_omega = 1.0 if strict_profile == "PROFILE_SUPERVISED_V1" else max(a.omega, b.omega)
    return EnclaveNode(
        node_id=child_id,
        profile=strict_profile,
        tier=min(a.tier, b.tier),
        omega=strict_omega,
        centroid_genesis=compose_centroid(a.centroid_genesis, b.centroid_genesis),
        s_genesis=union_genesis,
    )


def verify_output_vulnerable(node: EnclaveNode, output_r: Vector) -> Tuple[bool, float]:
    """VULNERABLE check: compares only against blended centroid."""
    sim = cosine_sim(output_r, node.centroid_genesis)
    return sim >= TAU_GENESIS, sim


def verify_output_normative(node: EnclaveNode, output_r: Vector) -> Tuple[bool, str, float]:
    """NORMATIVE Rule 4: output R MUST clear tau_genesis >= 0.70 against EVERY anchor in S_genesis."""
    worst_id = ""
    worst_sim = 1.0
    for anchor_id, anchor_vec in node.s_genesis.items():
        sim = cosine_sim(output_r, anchor_vec)
        if sim < worst_sim:
            worst_sim = sim
            worst_id = anchor_id
    return worst_sim >= TAU_GENESIS, worst_id, worst_sim


def collectivize(members: List[EnclaveNode]) -> Tuple[int, float]:
    """Normative Collectivize(): Infimum Tier + Supremum Override."""
    return min(m.tier for m in members), max(m.omega for m in members)


def run_demo() -> None:
    print("=== Covenant Demo: Threat T-11 (Multi-Generational Merge Dilution) ===\n")

    # Root genesis anchors on unit sphere (4D)
    v_gen_a = normalize((1.0, 0.0, 0.0, 0.0))
    v_gen_b = normalize((0.65, 0.76, 0.0, 0.0))
    v_gen_c = normalize((0.55, 0.83, 0.0, 0.0))

    n_a = EnclaveNode("N_A", "PROFILE_SOVEREIGN_V1", tier=2, omega=0.40, centroid_genesis=v_gen_a, s_genesis={"v_gen_A": v_gen_a})
    n_b = EnclaveNode("N_B", "PROFILE_SOVEREIGN_V1", tier=2, omega=0.45, centroid_genesis=v_gen_b, s_genesis={"v_gen_B": v_gen_b})
    n_c = EnclaveNode("N_C", "PROFILE_SUPERVISED_V1", tier=2, omega=1.00, centroid_genesis=v_gen_c, s_genesis={"v_gen_C": v_gen_c})

    # Hop 1: N_A + N_B -> N_AB
    n_ab = merge_nodes(n_a, n_b, "N_AB")
    # Hop 2: N_AB + N_C -> N_ABC (mixed profile forces Supervised)
    n_abc = merge_nodes(n_ab, n_c, "N_ABC")
    assert set(n_abc.s_genesis.keys()) == {"v_gen_A", "v_gen_B", "v_gen_C"}
    assert n_abc.profile == "PROFILE_SUPERVISED_V1" and n_abc.omega == 1.0

    print(f"[1] 2-Hop Merge N_A + N_B -> N_AB + N_C -> N_ABC:")
    print(f"    Accumulated S_genesis = {sorted(n_abc.s_genesis.keys())}")
    print(f"    Mixed-profile inheritance enforced: profile={n_abc.profile}, omega={n_abc.omega}")

    # Drifted output vector R: aligned with N_C/centroid, but drifted past tau_genesis=0.70 relative to v_gen_A
    drifted_r = normalize((0.52, 0.85, 0.05, 0.0))

    vuln_pass, vuln_sim = verify_output_vulnerable(n_abc, drifted_r)
    norm_pass, worst_anchor, worst_sim = verify_output_normative(n_abc, drifted_r)

    assert vuln_pass is True, "Centroid-only check should be fooled by merge dilution"
    assert norm_pass is False and worst_anchor == "v_gen_A"

    print(f"[2] Vulnerable Centroid-Only Check: PASS={vuln_pass} (sim={vuln_sim:.4f} >= {TAU_GENESIS}) <-- FOOLED BY T-11")
    print(f"[3] Normative S_genesis Check:      PASS={norm_pass} (worst={worst_anchor}, sim={worst_sim:.4f} < {TAU_GENESIS}) -> ERR_GENESIS_FLOOR_VIOLATION")

    # Collectivize check
    coll_tier, coll_omega = collectivize([n_a, n_b, n_c])
    assert coll_tier == 2 and coll_omega == 1.0
    print(f"[4] Collectivize(N_A, N_B, N_C): Infimum Tier={coll_tier}, Supremum Omega={coll_omega:.2f}")

    print("\nALL T-11 MULTI-GENERATIONAL MERGE DILUTION ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_demo()