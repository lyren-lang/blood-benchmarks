"""Exercise the settings transaction without modifying a live repository."""

import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import repository


class RepositorySettings(unittest.TestCase):
    def setUp(self):
        self.enterContext(redirect_stdout(io.StringIO()))
        self.config = json.loads(repository.CONFIG.read_text())
        self.live = {
            "full_name": self.config["repository"],
            "id": self.config["id"],
            "admin": True,
            **self.config["settings"],
        }

    def test_drift_and_apply(self):
        before = dict(self.live, has_pull_requests=False, allow_squash_merge=True)
        with patch("repository.api", return_value=before) as api:
            self.assertEqual(repository.reconcile(self.config, False), 1)
            api.assert_called_once_with(self.config["repository"])
        with patch("repository.api", side_effect=[before, self.live]) as api:
            self.assertEqual(repository.reconcile(self.config, True), 0)
            api.assert_called_with(self.config["repository"], self.config["settings"])

    def test_no_write_when_current_or_redirected(self):
        with patch("repository.api", return_value=self.live) as api:
            self.assertEqual(repository.reconcile(self.config, True), 0)
            api.assert_called_once()
        for change in ({"id": -1}, {"full_name": "other/repo"}, {"admin": False}):
            before = dict(self.live, allow_merge_commit=True, **change)
            with (
                self.subTest(change=change),
                patch("repository.api", return_value=before) as api,
            ):
                with self.assertRaises(ValueError):
                    repository.reconcile(self.config, True)
                api.assert_called_once()

    def test_incomplete_update_fails(self):
        before = dict(self.live, pull_request_creation_policy="all")
        with (
            patch("repository.api", return_value=before),
            self.assertRaisesRegex(ValueError, "did not apply"),
        ):
            repository.reconcile(self.config, True)


if __name__ == "__main__":
    unittest.main()
