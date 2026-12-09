# R&D simulation and optimization (classical first, quantum-inspired optional)

Checked 2026-12-09.

## The honest position
No peer-reviewed study shows a quantum or quantum-inspired solver beating good classical solvers (OR-Tools CP-SAT, MILP) on test-suite minimization or design-space search. Published quantum test-minimization work (for example Wang et al., arXiv 2308.05505 and 2312.15547) states it does not demonstrate advantage, and the field review by Abbas et al. (Nature Reviews Physics, 2024; arXiv 2312.02279) calls for benchmarking against classical methods. So:
- **Default to classical.** It is faster to set up, exact for small problems and easy to explain.
- **Use quantum-inspired methods as an experiment**, always reported next to a classical baseline.
- **Real quantum hardware is research**, out of scope unless the owner approves cost and data handling.

## What this is good for in a studio
| Problem | Formulation | Solver tier |
|---|---|---|
| Shrink a slow test suite while keeping coverage | Weighted set cover | Classical (exact for small, greedy for large) |
| Pick the best design or feature mix under a budget | Knapsack or MILP | Classical (OR-Tools, PuLP) |
| Schedule tasks across people and days | Constraint programming | Classical (CP-SAT) |
| Split a site map or component graph into balanced groups | Max-cut or graph partition, unconstrained QUBO | Classical anneal; Simulated Bifurcation as an experiment |
| Explore many layout or parameter combinations quickly | Monte Carlo sampling, Latin hypercube | Classical |
| A/B or multivariate test planning | Statistical power analysis | Classical |

Never force constrained problems (cover, assignment, scheduling) into a QUBO with penalty terms just to use a quantum-style solver. It usually loses accuracy and adds tuning work.

## The bundled router
`scripts/rd_sim_router.py` (standard library only; in Claude Code the path is `${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/scripts/rd_sim_router.py`) prints one compact JSON result so large data never enters the conversation.

```
python "${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/scripts/rd_sim_router.py" self-test
python "${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/scripts/rd_sim_router.py" test-minimize --input coverage.json
python "${CLAUDE_PLUGIN_ROOT}/skills/devgio-agentkit/scripts/rd_sim_router.py" qubo --input matrix.json [--solver auto|exact|anneal|sb]
```

`coverage.json`:
```json
{"tests": {"login.spec": ["auth", "session"], "cart.spec": ["cart", "session"]},
 "costs": {"cart.spec": 2.5},
 "requirements": ["auth", "session", "cart"]}
```
`matrix.json`: `{"matrix": [[-2, 1], [1, -2]]}` (minimize x^T Q x over binary x).

- `exact` brute force up to 20 variables; `anneal` classical simulated annealing for larger; `sb` uses the `simulated-bifurcation` package and also reports the classical baseline energy.

## Optional libraries
| Library | License | Install | Use |
|---|---|---|---|
| simulated-bifurcation (bqth29) | MIT | `pip install simulated-bifurcation` (import `simulated_bifurcation`, needs PyTorch) | `sb.minimize` / `sb.maximize` for QUBO and Ising; v2.0.0 |
| pqblocks-bifurcation (PQBlocks) | Apache-2.0 | `pip install pqblocks-bifurcation` | Separate clean-room project with a different API; first release Dec 2026 |
| OR-Tools | Apache-2.0 | `pip install ortools` | CP-SAT, MILP, routing: the classical baseline to beat |
| Qiskit 2.x, Cirq 1.7, PennyLane 0.45 | Apache-2.0 | pip | Quantum circuit simulation for learning and research only |

Run optional tiers on CPU by default; GPU only when available and the problem is large enough to matter.
