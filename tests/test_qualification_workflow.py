"""Regression checks for qualification workflow transport and fail-closed gates."""
import pathlib
import re
import subprocess
import unittest

class WorkflowTests(unittest.TestCase):
    def test_transport_blocks_identical_and_shell_syntax(self):
        text=pathlib.Path(".github/workflows/registry-validation.yml").read_text()
        blocks=re.findall(r"          set -euo pipefail\n[\s\S]*?          printf 'Verified checkout:.*\n",text)
        self.assertEqual(len(blocks),4)
        blocks=blocks[:3]
        self.assertEqual(len(set(blocks)),1)
        for block in blocks:
            subprocess.run(["bash","-n"],input=block,text=True,check=True)
            for required in ('git init --object-format="$format"', 'git rev-parse FETCH_HEAD', 'git rev-parse HEAD^{tree}', 'git fsck --full', 'git status --porcelain', '[[ "$resolved" == "$EXPECTED" ]]'):
                self.assertIn(required,block)
    def test_dependency_gate_and_retry_artifact(self):
        text=pathlib.Path(".github/workflows/registry-validation.yml").read_text()
        for required in ('needs: transport','needs: functional','needs: [transport, functional, operational-fixtures, failure-injection]','if: always()','test "$TRANSPORT" = success && test "$FUNCTIONAL" = success && test "$OPERATIONAL" = success','github.run_attempt','if-no-files-found: error'):
            self.assertIn(required,text)
