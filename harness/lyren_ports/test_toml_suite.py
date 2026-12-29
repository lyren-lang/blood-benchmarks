"""Every port compared on large tables must refuse the same duplicate keys."""

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import toml_suite


class LargeTables(unittest.TestCase):
    def test_duplicate_key_checks_reach_each_port(self):
        ports = ("lyren", "lyren-previous", "lyren-candidate", "lyren-baseline")
        built = {label: (Path(label), []) for label in (*ports, "go", "rust")}
        with TemporaryDirectory() as folder:
            suite = SimpleNamespace(work=Path(folder))
            agree = Mock()
            with patch.object(toml_suite.subprocess, "run", return_value=SimpleNamespace(
                    returncode=1)) as run:
                samples = toml_suite.large_tables(suite, built, agree)
            self.assertEqual(agree.call_count, len(samples))
            calls = [str(call.args[0][0]) for call in run.call_args_list]
            self.assertEqual(calls, list(ports) * (9 * len(samples)))

    def test_previous_port_accepting_a_duplicate_fails_the_trial(self):
        built = {label: (Path(label), []) for label in ("lyren", "lyren-previous")}

        def parse(args, **kwargs):
            return SimpleNamespace(returncode=int(args[0].name == "lyren"))

        with TemporaryDirectory() as folder, patch.object(toml_suite.subprocess, "run", parse):
            with self.assertRaisesRegex(ValueError, "lyren-previous"):
                toml_suite.large_tables(SimpleNamespace(work=Path(folder)), built, Mock())


if __name__ == "__main__":
    unittest.main()
