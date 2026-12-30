"""Synthetic regressions for the infrastructure, not actual Muse tests."""
import hashlib
import json
import shutil
import stat
import sys
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"infrastructure"))
sys.path.insert(0,str(ROOT/"tools"))
from audit_library import audit
from public_guard import scan, APPROVED_OS
from verify_distribution import safe_entries, verify, compare_contents
from build_packs import make
VERSION=json.loads((ROOT/"manifest.json").read_text())["version"]

class AuditTests(unittest.TestCase):
    def mini(self,root, name="knm-foo", description="Use for representative task."):
        path=root/"roles"/"aboy"/name
        path.mkdir(parents=True)
        (path/"SKILL.md").write_text(f'---\nname: {name}\ndescription: "{description}"\n---\n\nA sample.\n',encoding="utf-8")
        return {"name":name,"role":"aboy","path":path.relative_to(root).as_posix()},path
    def save(self,root,entries):
        (root/"manifest.json").write_text(json.dumps({"skills":entries}),encoding="utf-8")
    def test_actual_skill_catalog(self):
        r=audit(ROOT)
        self.assertEqual(r["skills_audited"],30)
        self.assertEqual(r["python_scripts"],6)
        self.assertEqual(r["errors"],[])
    def test_external_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);entry,folder=self.mini(root);self.save(root,[entry])
            (folder/"scripts").mkdir()
            (folder/"scripts"/"tool.py").write_text("import fictional_knm_external_dependency\n")
            self.assertIn("external/unresolved static imports",audit(root)["errors"][0])
    def test_bad_python(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);entry,folder=self.mini(root);self.save(root,[entry])
            (folder/"scripts").mkdir()
            (folder/"scripts"/"tool.py").write_text("def broken(\n")
            self.assertIn("invalid Python",audit(root)["errors"][0])
    def test_missing_resource(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);entry,folder=self.mini(root);self.save(root,[entry])
            p=folder/"SKILL.md";p.write_text(p.read_text()+"Use scripts/not-here.py\n")
            self.assertIn("unresolved resource",audit(root)["errors"][0])
    def test_duplicate_trigger(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);a,_=self.mini(root);b,_=self.mini(root,"knm-bar");self.save(root,[a,b])
            self.assertTrue(any("duplicate trigger" in e for e in audit(root)["errors"]))
    def test_public_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"note.md").write_text("Safe public note")
            self.assertEqual(scan(root)["findings"],[])
            (root/".env").write_text("not-a-real-secret")
            (root/"bad.txt").write_text("gh"+"p_"+"x"*40)
            r=scan(root)
            self.assertEqual(len(r["findings"]),2)
            self.assertFalse("x"*40 in json.dumps(r))
    def test_binary_outside_distribution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"x.zip").write_bytes(b"not an archive")
            self.assertIn("archive outside",scan(root)["findings"][0]["rule"])
    def test_public_guard_private_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"scene.glb").write_bytes(b"synthetic")
            self.assertEqual(len(scan(root)["findings"]),1)

class ZipTests(unittest.TestCase):
    def test_safe_regular_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"ok.zip"
            with zipfile.ZipFile(path,"w") as z:z.writestr("skill/SKILL.md","example")
            self.assertEqual(safe_entries(path),{"skill/SKILL.md":b"example"})
    def test_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"bad.zip"
            with zipfile.ZipFile(path,"w") as z:z.writestr("../escape.txt","x")
            with self.assertRaisesRegex(ValueError,"unsafe"):safe_entries(path)
    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"bad.zip"
            with warnings.catch_warnings():
                warnings.simplefilter("ignore",UserWarning)
                with zipfile.ZipFile(path,"w") as z:z.writestr("x","a");z.writestr("x","b")
            with self.assertRaisesRegex(ValueError,"duplicate"):safe_entries(path)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"bad.zip"
            info=zipfile.ZipInfo("link");info.create_system=3;info.external_attr=(stat.S_IFLNK|0o777)<<16
            with zipfile.ZipFile(path,"w") as z:z.writestr(info,"outside")
            with self.assertRaisesRegex(ValueError,"unsafe"):safe_entries(path)
    def test_member_parity(self):
        findings=[];compare_contents({"a":b"x","extra":b""},{"a":b"y","missing":b""},"pack",findings)
        self.assertEqual(len(findings),3)
    def test_current_distribution(self):
        r=verify(ROOT)
        self.assertEqual(r["findings"],[])
        self.assertEqual(r["archives_inspected"],9)
    def test_rebuilt_parity(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/"rebuilt";make(output,ROOT)
            r=verify(ROOT,rebuilt=output)
            self.assertEqual(r["findings"],[])
            self.assertTrue(r["rebuilt_content_compared"])
    def test_changed_committed_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            distribution=Path(tmp)/"distribution"
            shutil.copytree(ROOT/"distribution"/f"v{VERSION}",distribution)
            f=distribution/f"knm-aboy-{VERSION}.zip"
            with zipfile.ZipFile(f,"a") as z:z.writestr("extra/private.txt","synthetic")
            r=verify(ROOT,distribution=distribution)
            self.assertTrue(any("SHA-256" in x for x in r["findings"]))
            self.assertTrue(any("unexpected member" in x for x in r["findings"]))
    def test_content_drift_with_rehashed_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            distribution=Path(tmp)/"distribution"
            shutil.copytree(ROOT/"distribution"/f"v{VERSION}",distribution)
            path=distribution/f"knm-aboy-{VERSION}.zip"
            contents=safe_entries(path)
            contents["knm-work-contract/SKILL.md"]+=b"\nchanged"
            with zipfile.ZipFile(path,"w") as z:
                for name,b in contents.items():z.writestr(name,b)
            receipt=distribution/f"knm-checksums-{VERSION}.json"
            m=json.loads(receipt.read_text());m["archives"][path.name]={"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size,"members":len(contents)}
            receipt.write_text(json.dumps(m))
            r=verify(ROOT,distribution=distribution)
            self.assertTrue(any("content mismatch" in x for x in r["findings"]))
            self.assertFalse(any("SHA-256" in x for x in r["findings"]))

if __name__=="__main__":
    unittest.main()
