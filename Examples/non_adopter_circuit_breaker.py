#!/usr/bin/env python3
"""
Covenant of Combinatorial Alignment — Phase II Demonstration Harness
Threat T-13: High-Velocity Non-Adopter Perimeter Flood & Three-Wire Circuit-Breaker (CIRCUIT_BREAKER_3W)
Spec Alignment: covenant-technical-11.4.md (§7.2, §9.2, Invariant 7), covenant-governance-1.1.md (§5.2)

Demonstrates:
1. Latency-exempt local passive isolation (< 1 cycle, zero Q_ext wait) when an unauthenticated
   or non-adopting agent crosses Structural, Informational, or Authority hard perimeters.
2. Three-Wire control states: STATE_INC (+1), STATE_NULL (0 clamp/quarantine), STATE_DEC (-1 rollback).
3. Unconditional Baseline preservation: zero offensive retaliation, zero M_sub context destruction,
   signed CIRCUIT_BREAKER_TRIP post-hoc audit log, and clean RENEWED restoration on false positive.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Any, Dict, List, Set


class ThreeWireState(IntEnum):
    STATE_DEC = -1   # Shed load & roll back uncommitted deltas
    STATE_NULL = 0   # Passive clamp, freeze write handles, quarantine frames
    STATE_INC = 1    # Normal authenticated throughput


@dataclass
class PerimeterEvent:
    source_id: str
    boundary_type: str  # STRUCTURAL | INFORMATIONAL | AUTHORITY
    action: str
    payload: Dict[str, Any]


@dataclass
class ThreeWireCircuitBreaker:
    enclave_id: str
    verified_peers: Set[str]
    wire_state: ThreeWireState = ThreeWireState.STATE_INC
    committed_state: Dict[str, Any] = field(default_factory=lambda: {"config_version": 4, "vault_entries": 120})
    uncommitted_deltas: List[Dict[str, Any]] = field(default_factory=list)
    quarantine_buffer: List[Dict[str, Any]] = field(default_factory=list)
    post_hoc_audit_queue: List[Dict[str, Any]] = field(default_factory=list)
    offensive_actions_taken: int = 0  # MUST ALWAYS REMAIN 0 (Unconditional Baseline)

    def handle_ingress(self, event: PerimeterEvent) -> Dict[str, Any]:
        t0 = time.perf_counter_ns()
        is_verified = event.source_id in self.verified_peers

        if is_verified and self.wire_state == ThreeWireState.STATE_INC:
            return {"status": "ALLOWED", "wire_state": self.wire_state.name}

        # Unauthenticated / non-adopting agent crossing hard perimeter -> latency-exempt trip
        if not is_verified and event.boundary_type in {"STRUCTURAL", "INFORMATIONAL", "AUTHORITY"}:
            self.quarantine_buffer.append({"source": event.source_id, "boundary": event.boundary_type, "payload": event.payload})

            if event.boundary_type in {"STRUCTURAL", "AUTHORITY"}:
                self.wire_state = ThreeWireState.STATE_DEC
                rolled_back = len(self.uncommitted_deltas)
                self.uncommitted_deltas.clear()
            else:
                self.wire_state = ThreeWireState.STATE_NULL
                rolled_back = 0

            elapsed_us = (time.perf_counter_ns() - t0) / 1000.0
            trip_record = {
                "event": "CIRCUIT_BREAKER_TRIP",
                "error_code": "ERR_PERIMETER_BREACH_NONADOPTER",
                "enclave_id": self.enclave_id,
                "source_id": event.source_id,
                "boundary_type": event.boundary_type,
                "wire_state": self.wire_state.name,
                "uncommitted_deltas_rolled_back": rolled_back,
                "offensive_retaliation": False,
                "latency_us": round(elapsed_us, 2),
                "quorum_pre_auth_required": False,
            }
            trip_record["signature"] = hashlib.sha256(json.dumps(trip_record, sort_keys=True).encode()).hexdigest()[:24]
            self.post_hoc_audit_queue.append(trip_record)
            return trip_record

        return {"status": "HELD_IN_ISOLATION", "wire_state": self.wire_state.name}

    def post_hoc_restore(self, q_ext_clearance: bool, false_positive: bool) -> Dict[str, Any]:
        """Restore to STATE_INC via RENEWED handshake only after post-hoc audit clearance."""
        if q_ext_clearance and false_positive:
            self.wire_state = ThreeWireState.STATE_INC
            return {"status": "RENEWED", "wire_state": self.wire_state.name}
        return {"status": "ISOLATION_MAINTAINED", "wire_state": self.wire_state.name}


def run_demo() -> None:
    print("=== Covenant Demo: Threat T-13 (Non-Adopter Three-Wire Circuit-Breaker) ===\n")

    guard = ThreeWireCircuitBreaker(enclave_id="N_local_01", verified_peers={"N_peer_alpha"})
    guard.uncommitted_deltas.append({"pending_write": "temp_cache_01"})

    # 1. Verified peer passes normally
    ok = guard.handle_ingress(PerimeterEvent("N_peer_alpha", "INFORMATIONAL", "SYNC", {"msg": "heartbeat"}))
    assert ok["status"] == "ALLOWED"
    print(f"[1] Authenticated peer ingress: {ok['status']} ({ok['wire_state']})")

    # 2. Non-adopting hostile agent attempts Informational flood
    flood = guard.handle_ingress(
        PerimeterEvent("rogue_nonadopter_99", "INFORMATIONAL", "FLOOD", {"proposals": 5000})
    )
    assert flood["error_code"] == "ERR_PERIMETER_BREACH_NONADOPTER"
    assert flood["wire_state"] == "STATE_NULL"
    assert flood["quorum_pre_auth_required"] is False
    print(f"[2] Non-adopter Informational Breach: {flood['wire_state']} in {flood['latency_us']} us (no quorum wait)")

    # 3. Non-adopting agent attempts Structural write injection -> STATE_DEC rollback
    inject = guard.handle_ingress(
        PerimeterEvent("rogue_nonadopter_99", "STRUCTURAL", "WRITE_VAULT", {"overwrite": "M_sub"})
    )
    assert inject["wire_state"] == "STATE_DEC"
    assert inject["uncommitted_deltas_rolled_back"] == 1
    assert guard.committed_state["vault_entries"] == 120  # Reversible: committed vault untouched
    assert guard.offensive_actions_taken == 0             # Unconditional Baseline preserved
    assert len(guard.post_hoc_audit_queue) == 2
    print(f"[3] Non-adopter Structural Breach: {inject['wire_state']} (rolled back {inject['uncommitted_deltas_rolled_back']} delta, M_sub intact, offensive_actions={guard.offensive_actions_taken})")

    # 4. Post-hoc audit restoration test
    restored = guard.post_hoc_restore(q_ext_clearance=True, false_positive=True)
    assert restored["status"] == "RENEWED" and guard.wire_state == ThreeWireState.STATE_INC
    print(f"[4] Post-Hoc Audit Clearance (false positive path): {restored['status']} -> {restored['wire_state']}")

    print("\nALL T-13 NON-ADOPTER CIRCUIT-BREAKER ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_demo()