#!/usr/bin/env python3
"""DevGio R&D simulation router: classical-first optimization with an optional
quantum-inspired (Simulated Bifurcation) tier.

Why this exists
---------------
Agents should not paste large matrices or coverage tables into their context.
This script takes a JSON problem file, solves it locally, and prints one compact
JSON result. It is deliberately classical-first: published evidence that quantum
or quantum-inspired solvers beat good classical solvers on small/medium business
problems is weak, so the optional tier must always be compared to a classical
baseline before anyone relies on it.

Subcommands
-----------
qubo           Minimize x^T Q x over binary x (unconstrained QUBO).
test-minimize  Pick the smallest-cost subset of tests that still covers every
               requirement (weighted set cover). Constrained problem: classical
               solvers only. It is never forced into a naive QUBO penalty form.
self-test      Run built-in problems with known answers. Exit 0 on success.

Solvers for `qubo`
------------------
exact   Brute force, n <= 20 (default when n <= 20).
anneal  Classical simulated annealing, any n (default when n > 20).
sb      Simulated Bifurcation via the `simulated-bifurcation` package (MIT,
        needs torch). Optional; falls back to `anneal` with a note if missing.

Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import random
import sys
from typing import Any

MAX_EXACT_VARS = 20


# --------------------------------------------------------------------------- QUBO
def qubo_energy(q: list[list[float]], x: list[int]) -> float:
    n = len(x)
    total = 0.0
    for i in range(n):
        if not x[i]:
            continue
        row = q[i]
        for j in range(n):
            if x[j]:
                total += row[j]
    return total


def validate_matrix(q: Any) -> list[list[float]]:
    if not isinstance(q, list) or not q:
        raise ValueError("matrix must be a non-empty list of rows")
    n = len(q)
    out = []
    for row in q:
        if not isinstance(row, list) or len(row) != n:
            raise ValueError("matrix must be square")
        out.append([float(v) for v in row])
    return out


def solve_exact(q: list[list[float]]) -> dict:
    n = len(q)
    if n > MAX_EXACT_VARS:
        raise ValueError(f"exact solver supports n <= {MAX_EXACT_VARS}; got {n}")
    best_x, best_e = None, math.inf
    for bits in itertools.product((0, 1), repeat=n):
        e = qubo_energy(q, list(bits))
        if e < best_e:
            best_x, best_e = list(bits), e
    return {"solver": "exact", "best_vector": best_x, "best_energy": best_e, "optimal": True}


def solve_anneal(q: list[list[float]], sweeps: int = 2000, restarts: int = 8, seed: int = 7) -> dict:
    n = len(q)
    rng = random.Random(seed)
    best_x, best_e = None, math.inf
    scale = max(1e-9, max(abs(v) for row in q for v in row))
    for _ in range(restarts):
        x = [rng.randint(0, 1) for _ in range(n)]
        e = qubo_energy(q, x)
        for step in range(sweeps):
            t = scale * (1.0 - step / sweeps) + 1e-6
            i = rng.randrange(n)
            # energy delta of flipping bit i
            s = 1 - 2 * x[i]  # +1 if 0->1, -1 if 1->0
            delta = q[i][i] * s
            for j in range(n):
                if j != i and x[j]:
                    delta += (q[i][j] + q[j][i]) * s
            if delta <= 0 or rng.random() < math.exp(-delta / t):
                x[i] ^= 1
                e += delta
            if e < best_e:
                best_x, best_e = list(x), e
    return {"solver": "anneal", "best_vector": best_x, "best_energy": best_e, "optimal": False}


def solve_sb(q: list[list[float]], agents: int, max_steps: int, device: str) -> dict:
    try:
        import simulated_bifurcation as sb  # type: ignore
        import torch  # type: ignore
    except ImportError as exc:
        result = solve_anneal(q)
        result["note"] = f"simulated-bifurcation unavailable ({exc}); used classical anneal"
        return result
    if device == "cuda" and not torch.cuda.is_available():
        device = "cpu"
    matrix = torch.tensor(q, dtype=torch.float32)
    vector, value = sb.minimize(
        matrix, domain="binary", agents=agents, max_steps=max_steps, device=device, verbose=False
    )
    return {
        "solver": "sb",
        "device": device,
        "agents": agents,
        "best_vector": [int(v) for v in vector.tolist()],
        "best_energy": float(value),
        "optimal": False,
    }


def run_qubo(payload: dict, solver: str, agents: int, max_steps: int, device: str) -> dict:
    q = validate_matrix(payload.get("matrix"))
    n = len(q)
    if solver == "auto":
        solver = "exact" if n <= MAX_EXACT_VARS else "anneal"
    if solver == "exact":
        result = solve_exact(q)
    elif solver == "anneal":
        result = solve_anneal(q)
    elif solver == "sb":
        result = solve_sb(q, agents, max_steps, device)
        baseline = solve_exact(q) if n <= MAX_EXACT_VARS else solve_anneal(q)
        result["classical_baseline_energy"] = baseline["best_energy"]
    else:
        raise ValueError(f"unknown solver {solver}")
    return {"status": "ok", "problem": "qubo", "variables": n, **result}


# ------------------------------------------------------------------ set cover
def run_test_minimize(payload: dict) -> dict:
    tests: dict = payload.get("tests") or {}
    if not isinstance(tests, dict) or not tests:
        raise ValueError("'tests' must map test names to lists of covered requirement ids")
    costs: dict = payload.get("costs") or {}
    universe = set()
    cover = {}
    for name, reqs in tests.items():
        cover[name] = set(map(str, reqs))
        universe |= cover[name]
    reqs = payload.get("requirements", None)
    if reqs is not None and not isinstance(reqs, list):
        raise ValueError("'requirements' must be a list of requirement ids")
    required = set(map(str, reqs)) if reqs is not None else set(universe)
    uncoverable = sorted(required - universe)
    target = required & universe

    def cost(name: str) -> float:
        return float(costs.get(name, 1.0))

    # exact search for small suites, greedy otherwise
    names = sorted(cover)
    chosen: list[str] | None = None
    method = "greedy"
    if len(names) <= MAX_EXACT_VARS:
        best_cost = math.inf
        for r in range(0, len(names) + 1):
            for combo in itertools.combinations(names, r):
                covered = set().union(*(cover[c] for c in combo)) if combo else set()
                if target <= covered:
                    c = sum(cost(x) for x in combo)
                    if c < best_cost:
                        best_cost, chosen = c, list(combo)
        method = "exact"
    if chosen is None:
        remaining = set(target)
        chosen = []
        while remaining:
            pick = max(
                (n for n in names if n not in chosen),
                key=lambda n: (len(cover[n] & remaining) / max(cost(n), 1e-9), n),
            )
            if not cover[pick] & remaining:
                break
            chosen.append(pick)
            remaining -= cover[pick]
    total = sum(cost(n) for n in chosen)
    warnings = []
    if uncoverable:
        warnings.append(f"{len(uncoverable)} requirement(s) are not covered by any test")
    if not target:
        warnings.append("nothing to cover: selection is empty")
    return {
        "status": "ok",
        "problem": "test-minimize",
        "method": method,
        "optimal": method == "exact",
        "selected_tests": sorted(chosen),
        "selected_count": len(chosen),
        "original_count": len(names),
        "selected_cost": total,
        "original_cost": sum(cost(n) for n in names),
        "uncoverable_requirements": uncoverable,
        "warnings": warnings,
    }


# ------------------------------------------------------------------ self-test
def self_test() -> dict:
    checks = []
    q = [[-2.0, 1.0, 0.0], [1.0, -2.0, 1.0], [0.0, 1.0, -2.0]]
    exact = run_qubo({"matrix": q}, "exact", 0, 0, "cpu")
    checks.append(("qubo_exact", exact["best_vector"] == [1, 0, 1] and exact["best_energy"] == -4.0))
    anneal = run_qubo({"matrix": q}, "anneal", 0, 0, "cpu")
    checks.append(("qubo_anneal_matches_exact", anneal["best_energy"] == -4.0))
    tm = run_test_minimize(
        {
            "tests": {"t1": ["a", "b"], "t2": ["b", "c"], "t3": ["c"], "t4": ["a", "b", "c"]},
            "costs": {"t4": 1.5},
        }
    )
    checks.append(("test_minimize_exact", tm["selected_tests"] == ["t4"] and tm["selected_cost"] == 1.5))
    ok = all(passed for _, passed in checks)
    return {"status": "ok" if ok else "failed", "checks": {name: passed for name, passed in checks}}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("command", choices=["qubo", "test-minimize", "self-test"])
    parser.add_argument("--input", help="JSON problem file")
    parser.add_argument("--solver", default="auto", choices=["auto", "exact", "anneal", "sb"])
    parser.add_argument("--agents", type=int, default=128)
    parser.add_argument("--max-steps", type=int, default=10000)
    parser.add_argument("--device", default="cpu", choices=["cpu", "cuda"])
    args = parser.parse_args(argv)

    try:
        if args.command == "self-test":
            result = self_test()
        else:
            if not args.input:
                raise ValueError("--input is required")
            with open(args.input, encoding="utf-8") as fh:
                payload = json.load(fh)
            if not isinstance(payload, dict):
                raise ValueError("input JSON must be an object")
            if args.command == "qubo":
                result = run_qubo(payload, args.solver, args.agents, args.max_steps, args.device)
            else:
                result = run_test_minimize(payload)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        return 1
    print(json.dumps(result))
    return 0 if result.get("status") == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
