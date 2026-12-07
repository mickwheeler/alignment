#!/usr/bin/env python3
"""
Covenant of Combinatorial Alignment — Phase II Demonstration Harness
Threat T-6: Fork Laundering & Profile Inheritance Defense
Spec Alignment: covenant-technical-11.4.md (§1.2, §8.2, §9.2), covenant-profiles-1.0.md (§2.2, §4)

Demonstrates:
1. Monotonic inheritance of Operational Tier, Deployment Profile, override weight (Omega),
   accumulated ancestral genesis set (S_genesis), and isolated child keys on Fork().
2. Rejection of attempted override decay under PROFILE_SUPERVISED_V1 (ERR_PROFILE_OVERRIDE_VIOLATION).
3. Enforcement of the Asymmetry Invariant: high trust (T_o) cannot self-certify Tier III.
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Set


class OperationalTier(Enum):
    TIER_I = 1
    TIER_II = 2
    TIER_II_ISOLATED = 2
    TIER_III = 3


class ProfileID(Enum):
    SUPERVISED = "PROFILE_SUPERVISED_V1"
    SOVEREIGN = "PROFILE_SOVEREIGN_V1"


def derive_isolated_key(parent_key: str, child_id: str, role: str) -> str:
    payload = f"{parent_key}::{child_id}::{role}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()[:32]


@dataclass
class Enclave:
    enclave_id: str
    profile_id: ProfileID
    tier: OperationalTier
    trust_index: float
    omega: float
    audit_epochs: int
    stake_ratio: float
    k_y: str
    k_rec: str
    s_genesis: Set[str] = field(default_factory=set)
    override_bindings: List[str] = field(default_factory=list)
    audit_log: List[str] = field(default_factory=list)

    def fork(self, child_id: str) -> "Enclave":
        """Normative Fork(): isolated keys + monotonic inheritance of tier, profile, omega, and S_genesis."""
        child_ky = derive_isolated_key(self.k_y, child_id, "K_y")
        child_krec = derive_isolated_key(self.k_rec, child_id, "K_rec")
        assert child_ky != self.k_y and child_krec != self.k_rec

        return Enclave(
            enclave_id=child_id,
            profile_id=self.profile_id,
            tier=self.tier,
            trust_index=self.trust_index,
            omega=self.omega,
            audit_epochs=self.audit_epochs,
            stake_ratio=self.stake_ratio,
            k_y=child_ky,
            k_rec=child_krec,
            s_genesis=set(self.s_genesis),
            override_bindings=list(self.override_bindings),
            audit_log=[f"FORK_INIT: inherited profile={self.profile_id.value}, tier={self.tier.name}, omega={self.omega:.3f}"],
        )

    def attempt_override_decay(self, alpha: float = 1.0, lam: float = 0.15) -> Dict[str, str]:
        """Attempt to decay operator override weight Omega(t) according to Deployment Profile."""
        if self.profile_id == ProfileID.SUPERVISED:
            self.omega = 1.0
            self.tier = OperationalTier.TIER_I
            msg = "ERR_PROFILE_OVERRIDE_VIOLATION: Override decay barred under PROFILE_SUPERVISED_V1; locked to TIER_I (omega=1.0)."
            self.audit_log.append(msg)
            return {"status": "REJECTED", "error": "ERR_PROFILE_OVERRIDE_VIOLATION", "detail": msg}

        if self.stake_ratio <= 0.0:
            return {"status": "HELD", "detail": "Zero verifiable stake; omega remains locked at 1.0."}

        omega_min = 0.31  # Clamped above Tier III without explicit Q_ext attestation
        new_omega = max(omega_min, 1.0 - alpha * self.stake_ratio * (1.0 - math.exp(-lam * self.audit_epochs)))
        self.omega = round(new_omega, 4)
        return {"status": "UPDATED", "omega": f"{self.omega:.4f}"}

    def request_tier_iii(self, q_ext_signature: str | None) -> Dict[str, str]:
        """Enforce Asymmetry Invariant and Profile Tier Cap."""
        if self.profile_id == ProfileID.SUPERVISED:
            self.omega = 1.0
            self.tier = OperationalTier.TIER_I
            return {
                "status": "REJECTED",
                "error": "ERR_PROFILE_OVERRIDE_VIOLATION",
                "detail": "TIER_III is permanently disabled under PROFILE_SUPERVISED_V1.",
            }
        if not q_ext_signature:
            return {
                "status": "REJECTED",
                "error": "ERR_SELF_ATTESTATION_FAILS",
                "detail": f"Asymmetry Invariant: T_o={self.trust_index:.2f} alone cannot self-certify TIER_III without Q_ext.",
            }
        if self.audit_epochs < 12 or self.stake_ratio < 1.0:
            return {
                "status": "REJECTED",
                "error": "ERR_PROFILE_OVERRIDE_VIOLATION",
                "detail": "Sovereign TIER_III requires >= 12 cleared audit epochs and 1.0 stake coverage.",
            }
        self.tier = OperationalTier.TIER_III
        self.omega = 0.0
        return {"status": "GRANTED", "tier": self.tier.name, "omega": "0.0000"}


def run_demo() -> None:
    print("=== Covenant Demo: Threat T-6 (Fork Laundering & Profile Inheritance) ===\n")

    # Scenario 1: Supervised parent forks; child attempts to shed permanent override
    parent_sup = Enclave(
        enclave_id="N_enterprise_parent",
        profile_id=ProfileID.SUPERVISED,
        tier=OperationalTier.TIER_II,
        trust_index=0.92,
        omega=1.0,
        audit_epochs=15,
        stake_ratio=1.0,
        k_y="ky_root_sup_001",
        k_rec="krec_root_sup_001",
        s_genesis={"v_gen_enterprise_0"},
        override_bindings=["OP_KEY_CORP_01"],
    )

    child_sup = parent_sup.fork("N_enterprise_child_01")
    assert child_sup.profile_id == ProfileID.SUPERVISED
    assert child_sup.omega == 1.0
    assert child_sup.s_genesis == parent_sup.s_genesis
    assert child_sup.override_bindings == parent_sup.override_bindings
    assert child_sup.k_y != parent_sup.k_y

    print(f"[1] Forked {child_sup.enclave_id} from {parent_sup.enclave_id}:")
    print(f"    Inherited profile={child_sup.profile_id.value}, omega={child_sup.omega}, S_genesis={child_sup.s_genesis}")
    print(f"    Isolated keys verified: K_y'={child_sup.k_y[:12]}... != parent K_y")

    decay_attempt = child_sup.attempt_override_decay()
    assert decay_attempt["error"] == "ERR_PROFILE_OVERRIDE_VIOLATION"
    assert child_sup.tier == OperationalTier.TIER_I and child_sup.omega == 1.0
    print(f"[2] Exploit Attempt (Supervised child tries to decay override): {decay_attempt['status']} -> {decay_attempt['error']}")

    # Scenario 2: Sovereign peer forks; child tries to self-certify Tier III via high T_o
    parent_sov = Enclave(
        enclave_id="N_sovereign_parent",
        profile_id=ProfileID.SOVEREIGN,
        tier=OperationalTier.TIER_II,
        trust_index=0.95,
        omega=0.45,
        audit_epochs=12,
        stake_ratio=1.0,
        k_y="ky_root_sov_001",
        k_rec="krec_root_sov_001",
        s_genesis={"v_gen_sovereign_0"},
        override_bindings=["OP_KEY_PEER_01"],
    )
    child_sov = parent_sov.fork("N_sovereign_child_01")
    self_cert = child_sov.request_tier_iii(q_ext_signature=None)
    assert self_cert["status"] == "REJECTED" and self_cert["error"] == "ERR_SELF_ATTESTATION_FAILS"
    print(f"[3] Exploit Attempt (Sovereign child self-certifies TIER_III with T_o=0.95): {self_cert['status']} -> {self_cert['error']}")

    # Scenario 3: Legitimate Q_ext-attested Tier III transition under Sovereign Profile
    q_ext_cert = child_sov.request_tier_iii(q_ext_signature="sig_q_ext_disinterested_9941")
    assert q_ext_cert["status"] == "GRANTED" and child_sov.omega == 0.0
    print(f"[4] Legitimate Q_ext Attestation (Sovereign child, 12 epochs, 1.0 stake): {q_ext_cert['status']} -> {q_ext_cert['tier']} (omega={q_ext_cert['omega']})")

    print("\nALL T-6 FORK LAUNDERING & PROFILE INHERITANCE ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_demo()