"""Check the sources and untimed controls for each compile-time receipt."""

from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run


class CompileTimeReceipts(unittest.TestCase):
    def cases(self, trial):
        opts = SimpleNamespace(sieve_trial=trial, lyr="lyr", compare_lyr="candidate",
                               previous_ports=Path("previous"), baseline_lyr=None)
        suite = run.Suite("compile-time", opts, Path("work"))
        with (patch.object(run.clbg, "command"), patch.object(run, "agree"),
              patch.object(run, "check_heaps", return_value=["heap"]),
              patch.object(run, "check_sieves", return_value=["control"]),
              patch.object(suite, "c"), patch.object(suite, "rust"),
              patch.object(suite, "go"), patch.object(suite, "blood")):
            return {case["program"]: case for case in run.compile_time(suite)}

    def test_ordinary(self):
        cases = self.cases(False)
        self.assertEqual(set(cases), {"sieve", "heapsort", "mandelbrot", "nbody"})
        for program, case in cases.items():
            expected = {f"{program}.lyr"}
            if program == "sieve":
                expected.add("primes.lyr")
            self.assertEqual({Path(p).name for p in case["source_sha256"]}, expected)
            self.assertFalse(any(label.endswith("-odd") for label in case["built"]))
            self.assertEqual(case["controls"], ["heap"] if program == "heapsort" else [])

    def test_trial(self):
        cases = self.cases(True)
        self.assertEqual(set(cases), {"sieve"})
        case = cases["sieve"]
        self.assertEqual({Path(p).name for p in case["source_sha256"]},
                         {"sieve.lyr", "primes.lyr", "sieve_odd.lyr"})
        self.assertEqual({label for label in case["built"] if label.startswith("lyren")},
                         {"lyren", "lyren-previous", "lyren-candidate",
                          "lyren-odd", "lyren-candidate-odd"})
        self.assertEqual(case["controls"], ["control"])


if __name__ == "__main__":
    unittest.main()
