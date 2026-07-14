#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Reference calculator for Proof-Adjusted Autonomy (PAA).
# Concept by Michal Piszczek — https://piszczek.pl/proof-adjusted-autonomy
"""
Proof-Adjusted Autonomy (PAA) reference calculator.

    PAA = P(A) x P(C|A) x P(R|A,C) x P(T|A,C,R)

where each factor is a conditional probability estimated from production logs:
    A = autonomous execution        (no human intervention)
    C = complete evidence           (given A)
    R = independent validation      (given A, C)
    T = delivery in decision window (given A, C, R)

The unproven remainder feeds Proof Debt:
    ProofDebt(t+1) = max(0, ProofDebt(t) + Generated - Proven - Rejected)
"""
from __future__ import annotations
import argparse


def paa(a: float, c: float, r: float, t: float) -> float:
    """Return Proof-Adjusted Autonomy as the product of the four conditional gates."""
    for name, v in (("A", a), ("C", c), ("R", r), ("T", t)):
        if not 0.0 <= v <= 1.0:
            raise ValueError(f"factor {name}={v} must be in [0, 1]")
    return a * c * r * t


def proof_debt(prev: float, generated: float, proven: float, rejected: float) -> float:
    """One step of the Proof Debt recurrence (non-negative stock of unproven work)."""
    return max(0.0, prev + generated - proven - rejected)


def _interpret(score: float, raw: float) -> str:
    gap = raw - score
    return (
        f"Raw autonomy claims {raw:.0%}. Proof-Adjusted Autonomy is {score:.1%}. "
        f"The {gap:.0%} gap is review queues, silent risk, and work done twice."
    )


def main() -> None:
    p = argparse.ArgumentParser(description="Compute Proof-Adjusted Autonomy (PAA).")
    p.add_argument("--a", type=float, required=True, help="P(A): autonomous execution rate")
    p.add_argument("--c", type=float, required=True, help="P(C|A): evidence coverage")
    p.add_argument("--r", type=float, required=True, help="P(R|A,C): independent validation pass rate")
    p.add_argument("--t", type=float, required=True, help="P(T|A,C,R): on-time delivery rate")
    args = p.parse_args()

    score = paa(args.a, args.c, args.r, args.t)
    print(f"PAA = {score:.4f}  ({score:.1%})")
    print(_interpret(score, args.a))


if __name__ == "__main__":  # pragma: no cover
    main()
