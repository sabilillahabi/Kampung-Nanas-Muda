import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"infrastructure"))
from check_history import check,base_from_event

class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.git("init","-q")
        self.git("config","user.email","fixture@example.invalid")
        self.git("config","user.name","Fixture")
        self.write("manifest.json",json.dumps({"version":"0.1.0-draft"}))
        self.write("roles/example/SKILL.md","baseline")
        self.write("distribution/v0.1.0-draft/pack.zip","synthetic")
        self.base=self.commit()
    def git(self,*args):
        return subprocess.run(["git","-C",str(self.root),*args],capture_output=True,check=True,text=True).stdout.strip()
    def write(self,name,content):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content)
    def commit(self):
        self.git("add",".");self.git("commit","-qm","fixture change");return self.git("rev-parse","HEAD")
    def test_infra_only(self):
        self.write("infrastructure/qc.py","new");self.commit()
        self.assertEqual(check(self.root,self.base)["status"],"PASS")
    def test_same_version_skill_change(self):
        self.write("roles/example/SKILL.md","updated");self.commit()
        self.assertIn("packaged source changed",check(self.root,self.base)["findings"][0])
    def test_immutable_archive(self):
        self.write("distribution/v0.1.0-draft/pack.zip","changed")
        self.write("distribution/v0.1.0-draft/extra.txt","added")
        self.commit();self.assertEqual(len(check(self.root,self.base)["findings"]),2)
    def test_archive_deletion(self):
        (self.root/"distribution/v0.1.0-draft/pack.zip").unlink()
        self.commit();self.assertIn("immutable",check(self.root,self.base)["findings"][0])
    def test_distinct_version(self):
        self.write("manifest.json",json.dumps({"version":"0.2.0-draft"}))
        self.write("roles/example/SKILL.md","updated")
        self.write("distribution/v0.2.0-draft/pack.zip","new")
        self.commit();self.assertEqual(check(self.root,self.base)["status"],"PASS")
    def test_uncommitted_version_does_not_bypass(self):
        self.write("roles/example/SKILL.md","updated");self.commit()
        self.write("manifest.json",json.dumps({"version":"0.2.0-draft"}))
        self.assertEqual(check(self.root,self.base)["status"],"FAIL")
    def test_invalid_base(self):
        with self.assertRaises(ValueError):check(self.root,"--help")
    def test_event_base(self):
        p=self.root/"event.json";p.write_text(json.dumps({"before":"a"*40,"pull_request":{"base":{"sha":"b"*40}}}))
        self.assertEqual(base_from_event(p,"push"),"a"*40)
        self.assertEqual(base_from_event(p,"pull_request"),"b"*40)
        self.assertIsNone(base_from_event(p,"workflow_dispatch"))

if __name__=="__main__":unittest.main()
