"""Stage 2 remediation fixtures; never run Muse, Three.js or production assets."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
B=ROOT/"roles/butet/knm-model-characters"
C=ROOT/"roles/cipet/knm-plan-cinematic-shots"
O=ROOT/"roles/opet/knm-research-technical-feasibility"

def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

geometry=load(B/"scripts/check_character_geometry.py")
continuity=load(C/"scripts/check_shot_continuity.py")
bundle=load(O/"scripts/check_pinned_bundle.py")

class CharacterTests(unittest.TestCase):
    def sample(self):
        return read(B/"assets/geometry-example.json")
    def test_exact_bounds_and_closed_shell(self):
        r=geometry.check(self.sample())
        self.assertEqual(r["findings"],[])
        self.assertEqual(r["height"],2)
        self.assertEqual(r["parts"][0]["boundary_edges"],0)
        self.assertTrue(r["not_tested"])
    def test_below_ground_and_height_drift(self):
        d=self.sample()
        d["parts"][0]["positions"][0][1]=-.2
        r=geometry.check(d)
        self.assertIn("character ground mismatch",r["findings"])
        self.assertIn("character height mismatch",r["findings"])
        self.assertTrue(any("part bounds" in f for f in r["findings"]))
    def test_open_required_shell(self):
        d=self.sample()
        d["parts"][0]["triangles"].pop()
        self.assertEqual(geometry.check(d)["parts"][0]["boundary_edges"],3)
        self.assertTrue(any("closed shell" in f for f in geometry.check(d)["findings"]))
        d["parts"][0]["closure"]="open"
        self.assertFalse(any("closed shell" in f for f in geometry.check(d)["findings"]))
    def test_bad_winding(self):
        d=self.sample();d["parts"][0]["triangles"][0].reverse()
        self.assertGreater(geometry.check(d)["parts"][0]["inconsistent_winding_edges"],0)
    def test_invalid_geometry(self):
        d=self.sample();d["parts"][0]["triangles"][0][0]=99
        with self.assertRaises(ValueError):geometry.check(d)
        d=self.sample();d["parts"][0]["positions"][0][0]=float("nan")
        with self.assertRaises(ValueError):geometry.check(d)
    def test_cli_findings(self):
        d=self.sample();d["expected_height"]=1
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"input.json";p.write_text(json.dumps(d))
            run=subprocess.run([sys.executable,str(B/"scripts/check_character_geometry.py"),str(p)],capture_output=True,text=True)
            self.assertEqual(run.returncode,1)
            self.assertIn("character height mismatch",json.loads(run.stdout)["findings"])

class ShotTests(unittest.TestCase):
    def sample(self):
        return read(C/"assets/continuity-example.json")
    def test_contract_fixture(self):
        r=continuity.check(self.sample())
        self.assertEqual(r["findings"],[])
        self.assertEqual(r["duration_frames"],48)
        self.assertEqual(r["direction_checks"],2)
    def test_missing_release_or_transfer(self):
        d=self.sample();d["shots"][0]["events"]=[]
        self.assertTrue(any("without a matching event" in f for f in continuity.check(d)["findings"]))
    def test_wrong_starting_holder_at_transfer(self):
        d=self.sample();d["shots"][0]["events"][0]["from"]={"actor":"A","hand":"L"}
        self.assertTrue(any("wrong holder" in f for f in continuity.check(d)["findings"]))
    def test_cut_teleport_and_timing_drift(self):
        d=self.sample();d["shots"][1]["before"]["cube"]["position"]=[2,1,0]
        d["shots"][1]["start_frame"]=25
        d["shots"][1]["end_frame"]=49
        findings=continuity.check(d)["findings"]
        self.assertTrue(any("cut state mismatch" in f for f in findings))
        self.assertTrue(any("gap or overlap" in f for f in findings))
        self.assertTrue(any("declared total" in f for f in findings))
    def test_wrong_screen_direction(self):
        d=self.sample();d["shots"][0]["screen_motion"]["cube"]="left"
        self.assertTrue(any("projected endpoint direction right" in f for f in continuity.check(d)["findings"]))
    def test_direction_unknown_is_not_tested(self):
        d=self.sample();d["shots"][0]["screen_motion"]["cube"]="NOT TESTED"
        d["shots"][0]["screen_right_world"]=None
        r=continuity.check(d)
        self.assertEqual(r["status"],"CHECKS_MATCH_WITH_UNTESTED")
        self.assertEqual(len(r["unchecked_direction"]),1)
    def test_events_outside_frame_rejected(self):
        d=self.sample();d["shots"][0]["events"][0]["frame"]=24
        with self.assertRaises(ValueError):continuity.check(d)
    def test_same_hand_double_ownership(self):
        d=self.sample()
        d["props"].append("other")
        for shot in d["shots"]:
            shot["before"]["other"]={"position":[0,1,0],"holder":{"actor":"A","hand":"R"}}
            shot["after"]["other"]=copy.deepcopy(shot["before"]["other"])
            shot["screen_motion"]["other"]="still"
        self.assertTrue(any("simultaneous hand ownership" in f for f in continuity.check(d)["findings"]))

class BundleTests(unittest.TestCase):
    pin="a"*40
    def setup(self,root):
        path=root/"SKILL.md";path.write_text("synthetic skill")
        b=path.read_bytes()
        return {"commit":self.pin,"files":{"SKILL.md":{"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}}}
    def test_exact_receipt_no_native_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);receipt=self.setup(root);r=bundle.check(root,receipt,self.pin)
            self.assertTrue(r["integrity_match"])
            self.assertIn("native discovery/trigger/rollback",r["not_tested"])
    def test_extra_descriptor_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);receipt=self.setup(root)
            (root/"skill.yaml").write_text("unapproved synthetic descriptor")
            r=bundle.check(root,receipt,self.pin)
            self.assertFalse(r["integrity_match"]);self.assertEqual(r["extra"],["skill.yaml"])
    def test_changed_missing_and_wrong_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);receipt=self.setup(root)
            (root/"SKILL.md").write_text("changed")
            self.assertEqual(bundle.check(root,receipt,self.pin)["changed"],["SKILL.md"])
            (root/"SKILL.md").unlink()
            self.assertEqual(bundle.check(root,receipt,self.pin)["missing"],["SKILL.md"])
            with self.assertRaises(ValueError):bundle.check(root,receipt,"b"*40)
    def test_symlink_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);receipt=self.setup(root)
            (root/"link").symlink_to(root/"SKILL.md")
            with self.assertRaisesRegex(ValueError,"symlink"):bundle.check(root,receipt,self.pin)
    def test_traversal_receipt_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);receipt=self.setup(root)
            receipt["files"]["../x"]=receipt["files"]["SKILL.md"]
            with self.assertRaisesRegex(ValueError,"unsafe"):bundle.check(root,receipt,self.pin)
    def test_cli_receipt_outside_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"candidate";root.mkdir();receipt=self.setup(root)
            p=Path(tmp)/"receipt.json";p.write_text(json.dumps(receipt))
            cmd=[sys.executable,str(O/"scripts/check_pinned_bundle.py"),str(root),str(p),self.pin]
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            (root/"skill.yaml").write_text("extra")
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,1)

if __name__=="__main__":
    unittest.main()
