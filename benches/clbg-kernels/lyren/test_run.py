"""Check what a CLBG receipt says was built and run."""

import argparse
import io
import json
import os
import subprocess
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import run as clbg


class Sources(unittest.TestCase):
    def test_joint_runs_build_each_port_once_and_only_one_baseline(self):
        opts = SimpleNamespace(lyr="current", compare_lyr="candidate",
                               previous_ports=None, baseline_lyr="old",
                               baseline_sources=Path("old"), include_variants=True)
        for name in clbg.CASES:
            with self.subTest(kernel=name):
                builds = list(clbg.implementations(name, opts))
                labels = [label for label, _, _ in builds]
                expected = ["lyren", "lyren-candidate", "lyren-baseline"]
                for family in ("tuned", "simd"):
                    if name in clbg.VARIANTS[family]:
                        expected.extend([f"lyren-{family}", f"lyren-candidate-{family}"])
                self.assertEqual(labels, expected)
                originals = [p for _, compiler, p in builds if compiler == "current"]
                self.assertEqual(originals[0], clbg.HERE / clbg.port_name(name))
                self.assertEqual(len({p.read_bytes() for p in originals}), len(originals))
                self.assertEqual(originals, [p for _, compiler, p in builds if compiler == "candidate"])
                self.assertTrue(all(p.parent == clbg.HERE / "variants" for p in originals[1:]))

    def test_one_family_trial_uses_the_matching_previous_port(self):
        opts = SimpleNamespace(lyr="current", compare_lyr=None, previous_ports=Path("previous"),
                               baseline_lyr=None, include_variants=False, variant="simd")
        path = Path("variants/spectral_norm_simd.lyr")
        self.assertEqual(list(clbg.implementations("spectral-norm", opts)), [
            ("lyren-simd", "current", clbg.HERE / path),
            ("lyren-previous-simd", "current", Path("previous/benches/clbg-kernels/lyren") / path),
        ])

    def test_port_comparison_uses_one_driver_and_requires_both_builds(self):
        parser = argparse.ArgumentParser()
        clbg.add_baseline(parser)
        path = str(clbg.HERE)
        revision = "a" * 40
        opts = parser.parse_args(["--previous-ports", path, "--previous-revision", revision,
                                  "--baseline-lyr", "old", "--baseline-revision", "rev",
                                  "--baseline-sources", "old", "--baseline-ports", "ports"])
        opts.lyr = Path("current")
        opts.compare_lyr = None
        clbg.take_baseline(parser, opts)
        self.assertEqual(clbg.lyren_drivers(opts),
                         {"lyren": opts.lyr, "lyren-previous": opts.lyr})
        source = Path("elsewhere/variants/nbody.lyr")
        relative = Path("variants/nbody.lyr")
        self.assertEqual(clbg.lyren_source("lyren", opts, source, relative), source)
        self.assertEqual(clbg.lyren_source("lyren-previous", opts, source, relative),
                         clbg.HERE / relative)
        with self.assertRaises(FileNotFoundError):
            clbg.build_lyren("lyren-previous", "example", Mock(side_effect=FileNotFoundError))

    def test_incomplete_source_comparison_is_refused(self):
        parser = argparse.ArgumentParser()
        clbg.add_baseline(parser)
        for flag in ("--previous-ports", "--previous-revision"):
            with self.subTest(flag=flag), patch.object(sys, "stderr", io.StringIO()):
                with self.assertRaises(SystemExit):
                    clbg.take_baseline(parser, parser.parse_args([flag, "invalid"]))

    def test_runner_metadata(self):
        for label, system, machine in (("ubuntu-24.04", "Linux", "x86_64"),
                                       ("macos-15", "Darwin", "arm64")):
            with (self.subTest(label=label), patch.dict(os.environ, BENCHMARK_RUNNER=label),
                  patch("platform.system", return_value=system),
                  patch("platform.machine", return_value=machine), patch("os.cpu_count", return_value=4)):
                self.assertEqual(clbg.runner_info(), {"runner": label, "logical_cpus": 4})
                with patch("platform.machine", return_value="other"), self.assertRaises(ValueError):
                    clbg.runner_info()
                with patch("platform.system", return_value="other"), self.assertRaises(ValueError):
                    clbg.runner_info()
        with patch.dict(os.environ, BENCHMARK_RUNNER=""):
            self.assertEqual(clbg.runner_info(), {})
        with patch.dict(os.environ, BENCHMARK_RUNNER="a host name"):
            with self.assertRaises(ValueError):
                clbg.runner_info()

    def test_experiments_only_record_their_own_sources(self):
        root = clbg.HERE / "variants"
        for family, kernels in clbg.VARIANTS.items():
            if family == "strict":
                continue
            for kernel in kernels:
                with self.subTest(kernel=kernel):
                    path = root / clbg.port_name(kernel, family)
                    imports = {line.split(".")[1] for line in path.read_text().splitlines()
                               if line.startswith("let env.")}
                    expected = {f"variants/{path.name}", "variants/cli.lyr"}
                    if "decimal" in imports:
                        expected.add("variants/decimal.lyr")
                    actual = clbg.port_hashes(root, kernel, family)
                    self.assertEqual(set(actual), expected)

    def test_spectral_ports_are_distinct(self):
        root = clbg.HERE / "variants"
        for variant, file in (("simd", "spectral_norm_simd.lyr"),
                              ("tuned", "spectral_norm.lyr")):
            hashes = clbg.port_hashes(root, "spectral-norm", variant)
            self.assertEqual(set(hashes), {f"variants/{file}", "variants/cli.lyr",
                                           "variants/decimal.lyr"})
            self.assertEqual(hashes[f"variants/{file}"], clbg.digest((root / file).read_bytes()))


class Warmup(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.calls = self.root / "calls"
        self.perf = self.root / "perf"
        self.perf.write_text(f"#!{sys.executable}\n" + """
import os, sys
from pathlib import Path

target = sys.argv[sys.argv.index('--') + 1:]
mode = os.environ['FAKE_COUNTER']
if mode == 'denied':
    sys.exit('Permission denied')
report = Path(sys.argv[sys.argv.index('-o') + 1])
probe = target[1:3] == ['-I', '-S']
if mode == 'absent' or mode == 'lost' and not probe:
    report.write_text('<not supported>;;instructions:u\\n')
elif mode == 'stuck':
    report.write_text('40;;instructions:u\\n')
elif mode == 'zero' or mode == 'lost_zero' and not probe:
    report.write_text('0;;instructions:u\\n')
else:
    report.write_text('20000;;instructions:u\\n' if probe else '714;;instructions:u\\n')
if not probe:
    os.environ['WRAPPED'] = 'yes'
os.execvp(target[0], target)
""")
        self.perf.chmod(0o700)
        self.enterContext(patch.object(clbg, "DARWIN", False))
        self.enterContext(patch.dict(os.environ, PATH=f"{self.root}:{os.environ['PATH']}"))
        os.environ.pop("WRAPPED", None)
        clbg.can_count.cache_clear()
        self.addCleanup(clbg.can_count.cache_clear)

    def measure(self, mode, action=""):
        os.environ["FAKE_COUNTER"] = mode
        command = f"""
import os
with open({str(self.calls)!r}, 'a') as log:
    print(os.environ.get('WRAPPED', 'no'), file=log)
print('matched')
if os.environ.get('WRAPPED'):
    {action or 'pass'}
"""
        log = io.StringIO()
        opts = SimpleNamespace(warmup=1, runs=1, budget=1)
        summary, runs = clbg.measure({"test": Path(sys.executable)}, ["-c", command],
                                     b"matched\n", opts, log)
        self.assertEqual(runs, 1)
        records = [json.loads(line) for line in log.getvalue().splitlines()]
        self.assertEqual([r["round"] for r in records], [-1, 0])
        self.assertEqual([r["stdout_sha256"] for r in records], [clbg.digest(b"matched\n")] * 2)
        return summary["test"]

    def test_no_permission_still_warms_up(self):
        self.assertNotIn("instructions", self.measure("denied"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_broken_counter_still_warms_up(self):
        self.perf.write_text("#!/missing/perf-interpreter\n")
        self.assertNotIn("instructions", self.measure("enabled"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_stalled_probe_still_warms_up(self):
        with patch.object(clbg, "perf_stat", side_effect=subprocess.TimeoutExpired("perf", 180)):
            self.assertNotIn("instructions", self.measure("enabled"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_no_event_still_warms_up(self):
        self.assertNotIn("instructions", self.measure("absent"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_zero_counter_still_warms_up(self):
        self.assertNotIn("instructions", self.measure("zero"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_stuck_counter_still_warms_up(self):
        self.assertNotIn("instructions", self.measure("stuck"))
        self.assertEqual(self.calls.read_text().splitlines(), ["no", "no"])

    def test_zero_after_a_good_probe_keeps_the_checked_warmup(self):
        self.assertNotIn("instructions", self.measure("lost_zero"))
        self.assertEqual(self.calls.read_text().splitlines(), ["yes", "no"])

    def test_lost_event_keeps_the_checked_warmup(self):
        self.assertNotIn("instructions", self.measure("lost"))
        self.assertEqual(self.calls.read_text().splitlines(), ["yes", "no"])

    def test_lost_event_does_not_skip_output_check(self):
        with self.assertRaises(ValueError):
            self.measure("lost", "print('unexpected')")

    def test_count_only_the_warmup(self):
        self.assertEqual(self.measure("enabled")["instructions"], 714)
        self.assertEqual(self.calls.read_text().splitlines(), ["yes", "no"])

    def test_counter_cannot_hide_bad_output(self):
        with self.assertRaises(ValueError):
            self.measure("enabled", "print('unexpected')")

    def test_counter_cannot_hide_failed_process(self):
        with self.assertRaises(ValueError):
            self.measure("enabled", "raise SystemExit(1)")


if __name__ == "__main__":
    unittest.main()
