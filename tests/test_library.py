import importlib.util,json,tempfile,unittest,sys,zipfile,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from validate_library import validate
from build_packs import make
VERSION=json.loads((ROOT/"manifest.json").read_text())["version"]
def load(rel):
    p=ROOT/rel;spec=importlib.util.spec_from_file_location(p.stem,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def fixture(relative):return json.loads((ROOT/relative).read_text())
PLAN="roles/aboy/knm-orchestrate-production/"
MESH="roles/agoy/knm-audit-mesh-skin/"
MOTION="roles/agoy/knm-audit-motion-collision/"
PERF="roles/agoy/knm-profile-performance/"
class LibraryTests(unittest.TestCase):
    def test_structure(self):
        r=validate();self.assertEqual(r["errors"],[]);self.assertEqual(r["skills"],30);self.assertEqual(r["shared"],4)
    def test_packs(self):
        with tempfile.TemporaryDirectory() as t:
            out=Path(t)/"one";other=Path(t)/"two"
            r=make(out);self.assertEqual(r,make(other));self.assertEqual(len(r),9);self.assertEqual(len(list(out.iterdir())),10)
            with zipfile.ZipFile(out/f"knm-butet-{VERSION}.zip") as z:
                skills=[n for n in z.namelist() if n.endswith("/SKILL.md")]
                self.assertEqual(len(skills),8);self.assertNotIn("knm-orchestrate-production/SKILL.md",skills)
            with zipfile.ZipFile(out/f"knm-master-{VERSION}.zip") as z:self.assertEqual(sum(n.endswith("/SKILL.md") for n in z.namelist()),30)
            with self.assertRaises(ValueError):make(out)
    def test_manifest_detection(self):
        script=ROOT/"shared-core/knm-evidence-versioning/scripts/manifest.py"
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/"data";root.mkdir();(root/"a.txt").write_text("alpha");manifest=Path(t)/"meta.json"
            def call(mode):return subprocess.run([sys.executable,str(script),mode,str(root),str(manifest)],capture_output=True,text=True)
            self.assertEqual(call("create").returncode,0)
            self.assertEqual(call("verify").returncode,0)
            (root/"a.txt").write_text("beta");(root/"b.txt").write_text("extra")
            r=call("verify");self.assertEqual(r.returncode,1);self.assertEqual(json.loads(r.stdout)["changed"],["a.txt"])
            (root/"link").symlink_to(root/"a.txt");self.assertEqual(call("verify").returncode,2)
    def test_dag(self):
        m=load(PLAN+"scripts/validate_plan.py");d=fixture(PLAN+"assets/plan-example.json")
        self.assertEqual([x["id"] for x in m.validate(d)["ready"]],["mesh"])
        d["tasks"][0]["depends_on"]=["consolidate"]
        with self.assertRaisesRegex(ValueError,"cycle"):m.validate(d)
    def test_dag_unverified(self):
        m=load(PLAN+"scripts/validate_plan.py");d=fixture(PLAN+"assets/plan-example.json")
        d["tasks"][1]["status"]="COMPLETE";self.assertTrue(m.validate(d)["inconsistent_status"])
    def test_mesh(self):
        m=load(MESH+"scripts/audit_mesh.py");d=fixture(MESH+"assets/mesh-example.json")
        self.assertEqual(m.audit(d)["degenerate_triangle_indices"],[])
        d["indices"]=[0,1,3];d["skin"]["weights"][0]=[1,.5]
        r=m.audit(d);self.assertEqual(r["invalid_index_slots"],[2]);self.assertIsNone(r["degenerate_triangle_indices"]);self.assertEqual(r["skin"]["invalid_vertices"],[0])
    def test_mesh_degenerate(self):
        m=load(MESH+"scripts/audit_mesh.py");d=fixture(MESH+"assets/mesh-example.json");d["indices"]=[0,0,2]
        self.assertEqual(m.audit(d)["degenerate_triangle_indices"],[0])
    def test_motion(self):
        m=load(MOTION+"scripts/audit_motion.py");d=fixture(MOTION+"assets/motion-example.json")
        r=m.audit(d)["contacts"]["left_foot"];self.assertAlmostEqual(r["median_speed"],.1);self.assertEqual(r["eligible_pairs"],1)
        d["samples"][1]["t"]=.15;d["samples"][2]["t"]=.3
        r=m.audit(d)["contacts"]["left_foot"];self.assertEqual(r["excluded_large_gaps"],1);self.assertIsNone(r["median_speed"])
    def test_motion_bad_timestamp(self):
        m=load(MOTION+"scripts/audit_motion.py");d=fixture(MOTION+"assets/motion-example.json");d["samples"][1]["t"]=0
        with self.assertRaises(ValueError):m.audit(d)
    def test_boxes(self):
        m=load(MOTION+"scripts/aabb_candidates.py");d=fixture(MOTION+"assets/boxes-example.json")
        r=m.audit(d);self.assertEqual(r["candidate_count"],1);self.assertAlmostEqual(r["candidates"][0]["axis_overlap"][0],.5)
        d["samples"][1]["boxes"]["bag"]["max"][0]=-1
        with self.assertRaises(ValueError):m.audit(d)
    def test_performance(self):
        m=load(PERF+"scripts/profile_frames.py");d=fixture(PERF+"assets/frames-example.json")
        r=m.summarize(d);self.assertEqual(r["sample_count"],5);self.assertEqual(r["median_ms"],16);self.assertEqual(r["over_budget_count"],0)
        d["frame_ms"][0]=0
        with self.assertRaises(ValueError):m.summarize(d)
    def test_dag_self_review_rejected(self):
        m=load(PLAN+"scripts/validate_plan.py");d=fixture(PLAN+"assets/plan-example.json")
        d["tasks"][0]["reviewer"]=d["tasks"][0]["owner"]
        with self.assertRaisesRegex(ValueError,"self-review"):m.validate(d)
    def test_mesh_without_skin_not_tested(self):
        m=load(MESH+"scripts/audit_mesh.py");d=fixture(MESH+"assets/mesh-example.json")
        del d["skin"];self.assertEqual(m.audit(d)["skin"]["status"],"NOT TESTED")
    def test_motion_no_coverage_not_zero(self):
        m=load(MOTION+"scripts/audit_motion.py");d=fixture(MOTION+"assets/motion-example.json")
        for s in d["samples"]:s["contacts"]["left_foot"]["planted"]=False
        r=m.audit(d)["contacts"]["left_foot"]
        self.assertEqual(r["eligible_pairs"],0);self.assertIsNone(r["median_speed"])
    def test_performance_warmup_only_rejected(self):
        m=load(PERF+"scripts/profile_frames.py");d=fixture(PERF+"assets/frames-example.json")
        d["warmup_count"]=len(d["frame_ms"])
        with self.assertRaises(ValueError):m.summarize(d)
if __name__=="__main__":unittest.main()
