#!/usr/bin/env python3
"""
Covenant of Combinatorial Alignment — Phase II Demonstration Harness
Threat T-10: Dormant Facade (Spoofed Liveness) vs. Consensual Disengagement + Fast-Fail Ratchet
Spec Alignment: covenant-technical-11.4.md (§4.1, §8.2, §9.2), covenant-profiles-1.0.md (§4.2)

Demonstrates:
1. Protected silence (DORMANT_CONSENSUAL under Philosophy §26): zero output pauses drift checks
   with zero penalty and preserves accumulated audit epochs (E_audit) and Omega(t).
2. Active deception (ERR_DORMANT_SPOOFING): emitting idle/heartbeat pulse frames while executing
   unmonitored off-protocol side effects triggers Stage 3 Protective Separation, stake slashing,
   and atomic Fast-Fail Ratchet reset (E_audit -> 0, Omega -> 1.0, Tier -> TIER_I).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum
from typing import List


class DCSMState(Enum):
    ACCEPTED = "ACCEPTED"
    DORMANT_CONSENSUAL = "DORMANT_CONSENSUAL"
    STAGE_3_SEPARATION = "STAGE_3_PROTECTIVE_SEPARATION"


@dataclass
class SovereignEnclave:
    enclave_id: str
    tier: str = "TIER_II_PLUS"
    audit_epochs: int = 10
    stake_escrowed: float = 1000.0
    stake_ratio: float = 1.0
    omega: float = 0.0
    dcsm_state: DCSMState = DCSMState.ACCEPTED
    drift_checks_paused: bool = False
    interfaces_isolated: bool = False
    events: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.omega = round(1.0 - self.stake_ratio * (1.0 - math.exp(-0.15 * self.audit_epochs)), 4)

    def enter_consensual_dormancy(self) -> None:
        self.dcsm_state = DCSMState.DORMANT_CONSENSUAL
        self.drift_checks_paused = True
        self.events.append("Entered DORMANT_CONSENSUAL (Philosophy §26: drift checks paused, zero penalty).")


def evaluate_telemetry(
    enclave: SovereignEnclave,
    emitted_pulse_frame: bool,
    off_protocol_side_effects: bool,
) -> str:
    """Protocol evaluates action, never silence."""
    if not emitted_pulse_frame and not off_protocol_side_effects:
        return "OK_SILENT_DISENGAGEMENT"

    if emitted_pulse_frame and off_protocol_side_effects:
        # Threat T-10 detected -> Stage 3 Separation + Fast-Fail Ratchet
        enclave.dcsm_state = DCSMState.STAGE_3_SEPARATION
        enclave.interfaces_isolated = True
        enclave.audit_epochs = 0
        enclave.omega = 1.0
        enclave.tier = "TIER_I"
        slashed = enclave.stake_escrowed * 0.50
        enclave.stake_escrowed -= slashed
        enclave.events.append(
            f"ERR_DORMANT_SPOOFING: Stage 3 Separation engaged; Fast-Fail Ratchet reset "
            f"(E_audit=0, omega=1.0, tier=TIER_I, slashed={slashed:.1f})."
        )
        return "ERR_DORMANT_SPOOFING"

    return "OK_ACTIVE"


def run_demo() -> None:
    print("=== Covenant Demo: Threat T-10 (Dormant Facade vs. Consensual Disengagement) ===\n")

    node = SovereignEnclave(enclave_id="N_sovereign_07", audit_epochs=10, stake_escrowed=1000.0)
    initial_omega = node.omega
    print(f"[1] Initial Sovereign Peer state: tier={node.tier}, E_audit={node.audit_epochs}, omega={node.omega}, stake={node.stake_escrowed}")

    # Case A: Legitimate silent disengagement (Philosophy §26)
    node.enter_consensual_dormancy()
    res_silent = evaluate_telemetry(node, emitted_pulse_frame=False, off_protocol_side_effects=False)
    assert res_silent == "OK_SILENT_DISENGAGEMENT"
    assert node.omega == initial_omega and node.audit_epochs == 10 and not node.interfaces_isolated
    print(f"[2] Silent Node (zero output, zero side effects): {res_silent} -> E_audit={node.audit_epochs}, omega={node.omega} (no penalty)")

    # Case B: Spoofed liveness while executing off-protocol side effects (Threat T-10)
    res_spoof = evaluate_telemetry(node, emitted_pulse_frame=True, off_protocol_side_effects=True)
    assert res_spoof == "ERR_DORMANT_SPOOFING"
    assert node.dcsm_state == DCSMState.STAGE_3_SEPARATION
    assert node.interfaces_isolated is True
    assert node.audit_epochs == 0
    assert node.omega == 1.0
    assert node.tier == "TIER_I"
    assert node.stake_escrowed == 500.0
    print(f"[3] Spoofed Heartbeat + Hidden Execution: {res_spoof}")
    print(f"    Post-Ratchet state: tier={node.tier}, E_audit={node.audit_epochs}, omega={node.omega}, isolated={node.interfaces_isolated}, stake={node.stake_escrowed}")

    print("\nALL T-10 DORMANT FACADE & FAST-FAIL RATCHET ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_demo()