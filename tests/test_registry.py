"""Exercise actual registry utility in disposable repositories."""
import pathlib, tempfile, shutil, subprocess, unittest
SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts/registry.py"
class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=pathlib.Path(self.tmp.name)
        self.reg=self.root/"docs/standards/terminology"
        self.module=self.reg/"biology/terms/TEST-A.md"
        self.module.parent.mkdir(parents=True)
        self.module.write_text("# TEST-A\n- Canonical identifier: TEST-A\n- Formal name: Test Alpha\n- Primary domain: biology\n- Registration status: fixture\n- Entry revision: 1\n- Architecture version: Not independently established\n- Governing parent: Not independently established\n- Source: fixture\n- Scientific validation: not asserted\n")
        self.index=self.reg/"biology/index.md"
        self.index.write_text("- [TEST-A](terms/TEST-A.md)\n")
        (self.reg.parent/"terminology.md").write_text("- [biology](terminology/biology/index.md)\n")
        (self.reg/"legacy-2026-12-12.md").write_text("| TEST-A | Test Alpha |\n")
        self.git("init","-q")
        self.git("add",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","fixture")
    def git(self,*args):
        return subprocess.check_output(["git",*args],cwd=self.root,text=True)
    def run_cli(self,*args,ok=True):
        import sys
        p=subprocess.run([sys.executable,str(SCRIPT),*args],cwd=self.root,text=True,capture_output=True)
        self.assertEqual(p.returncode==0,ok,p.stdout+p.stderr)
        return p
    def register(self,ident="TEST-B",domain="biology",ok=True):
        return self.run_cli("register","--id",ident,"--name","Fixture Beta","--domain",domain,"--source","fixture",ok=ok)
    def test_baseline(self): self.run_cli("validate")
    def test_duplicate(self):
        self.index.write_text(self.index.read_text()*2)
        self.run_cli("validate",ok=False)
    def test_missing(self):
        self.module.unlink()
        self.run_cli("validate",ok=False)
    def test_orphan(self):
        shutil.copy(self.module,self.module.with_name("ORPHAN.md"))
        self.run_cli("validate",ok=False)
    def test_legacy_name(self):
        self.module.write_text(self.module.read_text().replace("Test Alpha","Changed"))
        self.run_cli("validate",ok=False)
    def test_domain_metadata(self):
        self.module.write_text(self.module.read_text().replace("domain: biology","domain: other"))
        self.run_cli("validate",ok=False)
    def test_existing_domain(self):
        self.register()
        self.run_cli("validate")
    def test_new_domain(self):
        self.register(domain="fixture")
        self.run_cli("validate")
    def test_duplicate_registration(self):
        self.register(ident="TEST-A",ok=False)
        self.assertFalse(self.git("status","--porcelain").strip())
    def test_dirty_checkout(self):
        self.module.write_text(self.module.read_text()+"\n")
        self.register(ok=False)
    def test_missing_source(self):
        self.module.write_text(self.module.read_text().replace("- Source: fixture\n",""))
        self.run_cli("validate",ok=False)
    def test_missing_domain(self):
        (self.reg.parent/"terminology.md").write_text("")
        self.run_cli("validate",ok=False)

    def test_empty_source(self):
        self.module.write_text(self.module.read_text().replace("- Source: fixture","- Source: "))
        self.run_cli("validate",ok=False)
    def test_duplicate_metadata(self):
        self.module.write_text(self.module.read_text()+"- Source: other\n")
        self.run_cli("validate",ok=False)
    def test_duplicate_domain(self):
        p=self.reg.parent/"terminology.md"
        p.write_text(p.read_text()*2)
        self.run_cli("validate",ok=False)

    def test_amend_revision_and_preserve_status(self):
        self.module.write_text(self.module.read_text())
        self.git("add",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","--allow-empty","-qm","revision")
        self.run_cli("amend","--id","TEST-A","--source","review fixture")
        self.assertIn("- Entry revision: 2",self.module.read_text())
        self.assertIn("- Scientific validation: not asserted",self.module.read_text())
        self.assertIn("- Registration status: fixture",self.module.read_text())
    def test_amend_rollback_unresolved_reference(self):
        self.module.write_text(self.module.read_text())
        self.git("add",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","--allow-empty","-qm","revision")
        original=self.module.read_text()
        self.run_cli("amend","--id","TEST-A","--source","review fixture","--related","UNKNOWN",ok=False)
        self.assertEqual(self.module.read_text(),original)
        self.assertFalse(self.git("status","--porcelain").strip())
    def test_invalid_revision(self):
        self.module.write_text(self.module.read_text()+"- Entry revision: 0\n")
        self.run_cli("validate",ok=False)
    def test_unresolved_related(self):
        self.module.write_text(self.module.read_text()+"- Related term: UNKNOWN\n")
        self.run_cli("validate",ok=False)

    def test_missing_revision(self):
        self.module.write_text(self.module.read_text().replace("- Entry revision: 1\n",""))
        self.run_cli("validate",ok=False)
    def test_duplicate_revision(self):
        self.module.write_text(self.module.read_text()+"- Entry revision: 2\n")
        self.run_cli("validate",ok=False)
    def test_reviewed_rename_preserves_legacy(self):
        self.run_cli("amend","--id","TEST-A","--source","review","--name","New Alpha")
        self.assertIn("- Historical name: Test Alpha",self.module.read_text())
        self.run_cli("validate")
    def test_self_reference(self):
        self.module.write_text(self.module.read_text()+"- Related term: TEST-A\n")
        self.run_cli("validate",ok=False)
    def test_reconcile_missing_inventory(self):
        p=self.root/"inventory.json"
        p.write_text('["TEST-A","TEST-Z"]')
        result=self.run_cli("reconcile","--inventory",str(p),ok=False)
        self.assertIn("TEST-Z",result.stdout)
    def test_reconcile_read_only(self):
        self.run_cli("reconcile")
        self.assertFalse(self.git("status","--porcelain").strip())

    def test_transition_reviewed(self):
        self.module.write_text(self.module.read_text().replace("Registration status: fixture","Registration status: proposed"))
        self.git("add",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","proposal")
        self.run_cli("transition","--id","TEST-A","--status","under reconciliation","--source","review")
        self.assertIn("- Entry revision: 2",self.module.read_text())
        self.assertIn("- Scientific validation: not asserted",self.module.read_text())
    def test_transition_reject_skip(self):
        self.run_cli("transition","--id","TEST-A","--status","synchronized / verified","--source","review",ok=False)
    def test_secondary_reference(self):
        self.register(domain="other")
        self.git("add",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","other")
        self.run_cli("cross-reference","--id","TEST-A","--domain","other")
        self.assertIn("../biology/terms/TEST-A.md",(self.reg/"other/references.md").read_text())
        self.run_cli("validate")
    def test_secondary_reference_wrong_target(self):
        (self.reg/"biology/references.md").write_text("- [TEST-A](terms/TEST-A.md)\n")
        self.run_cli("validate",ok=False)

    def test_invalid_main_index_link(self):
        p=self.reg.parent/"terminology.md"
        p.write_text(p.read_text()+"- [bad](missing.md)\n")
        self.run_cli("validate",ok=False)
    def test_orphan_secondary_index(self):
        p=self.reg/"other/references.md"
        p.parent.mkdir()
        p.write_text("- [TEST-A](../biology/terms/TEST-A.md)\n")
        self.run_cli("validate",ok=False)
    def test_empty_legacy_inventory(self):
        (self.reg/"legacy-2026-12-12.md").write_text("")
        self.run_cli("validate",ok=False)
    def test_duplicate_legacy_identifier(self):
        p=self.reg/"legacy-2026-12-12.md"
        p.write_text(p.read_text()*2)
        self.run_cli("validate",ok=False)
    def test_symlink_module(self):
        original=self.module.read_text()
        target=self.root/"outside.md"
        target.write_text(original)
        self.module.unlink()
        self.module.symlink_to(target)
        self.run_cli("validate",ok=False)
