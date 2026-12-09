"""Tests for the classical-first R&D simulation router."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "devgio-agentkit" / "scripts" / "rd_sim_router.py"
spec = importlib.util.spec_from_file_location("rd_sim_router", SCRIPT)
router = importlib.util.module_from_spec(spec)
spec.loader.exec_module(router)


def cli(*args, payload=None):
    with tempfile.TemporaryDirectory() as tmp:
        argv = list(args)
        if payload is not None:
            p = Path(tmp) / "in.json"
            p.write_text(json.dumps(payload), encoding="utf-8")
            argv += ["--input", str(p)]
        res = subprocess.run([sys.executable, str(SCRIPT), *argv], capture_output=True, text=True)
        return res.returncode, json.loads(res.stdout)


class Qubo(unittest.TestCase):
    Q = [[-2.0, 1.0, 0.0], [1.0, -2.0, 1.0], [0.0, 1.0, -2.0]]

    def test_exact_finds_known_optimum(self):
        r = router.run_qubo({"matrix": self.Q}, "exact", 0, 0, "cpu")
        self.assertEqual(r["best_vector"], [1, 0, 1])
        self.assertEqual(r["best_energy"], -4.0)
        self.assertTrue(r["optimal"])

    def test_anneal_matches_exact_on_random_small_problems(self):
        import random
        rng = random.Random(1)
        for _ in range(5):
            n = 8
            q = [[0.0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i, n):
                    v = rng.uniform(-3, 3)
                    q[i][j] = q[j][i] = v if i != j else v * 2
            exact = router.solve_exact(q)["best_energy"]
            anneal = router.solve_anneal(q)["best_energy"]
            self.assertAlmostEqual(anneal, exact, places=6)

    def test_sb_falls_back_or_reports_baseline(self):
        r = router.run_qubo({"matrix": self.Q}, "sb", 16, 500, "cpu")
        self.assertEqual(r["status"], "ok")
        self.assertIn("classical_baseline_energy", r)

    def test_non_square_matrix_is_an_error(self):
        code, out = cli("qubo", payload={"matrix": [[1, 2], [3]]})
        self.assertEqual(code, 1)
        self.assertEqual(out["status"], "error")


class TestMinimize(unittest.TestCase):
    def test_exact_cover_prefers_cheapest(self):
        r = router.run_test_minimize({
            "tests": {"a": ["r1"], "b": ["r2"], "ab": ["r1", "r2"]},
            "costs": {"ab": 1.5},
        })
        self.assertEqual(r["selected_tests"], ["ab"])
        self.assertTrue(r["optimal"])

    def test_reports_uncoverable_requirements(self):
        r = router.run_test_minimize({"tests": {"a": ["r1"]}, "requirements": ["r1", "r9"]})
        self.assertEqual(r["uncoverable_requirements"], ["r9"])
        self.assertEqual(r["selected_tests"], ["a"])
        self.assertTrue(r["warnings"])

    def test_empty_requirements_list_is_respected(self):
        r = router.run_test_minimize({"tests": {"a": ["r1"]}, "requirements": []})
        self.assertEqual(r["selected_tests"], [])
        self.assertIn("nothing to cover: selection is empty", r["warnings"])

    def test_greedy_used_for_large_suites(self):
        tests = {f"t{i:02d}": [f"r{i}", f"r{i+1}"] for i in range(30)}
        r = router.run_test_minimize({"tests": tests})
        self.assertEqual(r["method"], "greedy")
        covered = set()
        for t in r["selected_tests"]:
            covered |= set(tests[t])
        self.assertEqual(covered, {f"r{i}" for i in range(31)})


class Cli(unittest.TestCase):
    def test_non_object_input_is_a_clean_error(self):
        code, out = cli("qubo", payload=[1, 2])
        self.assertEqual(code, 1)
        self.assertEqual(out["status"], "error")

    def test_self_test_exits_zero(self):
        code, out = cli("self-test")
        self.assertEqual(code, 0)
        self.assertEqual(out["status"], "ok")

    def test_missing_input_is_an_error(self):
        code, out = cli("qubo")
        self.assertEqual(code, 1)
        self.assertIn("--input", out["reason"])


if __name__ == "__main__":
    unittest.main()
