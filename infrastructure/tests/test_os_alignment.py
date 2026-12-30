"""Bound the approved binary exception and verify immutable r5 source/receipt."""
import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"infrastructure"))
from public_guard import APPROVED_OS,scan
from verify_distribution import safe_entries

class ApprovedOSTests(unittest.TestCase):
    def test_four_pinned_artifacts(self):
        self.assertEqual(len(APPROVED_OS),4)
        for name,(size,sha) in APPROVED_OS.items():
            with self.subTest(name=name):
                data=(ROOT/name).read_bytes()
                self.assertEqual((len(data),hashlib.sha256(data).hexdigest()),(size,sha))
    def test_r5_receipt_all_members(self):
        pack=next(ROOT/p for p in APPROVED_OS if p.endswith(".zip"))
        files=safe_entries(pack)
        self.assertEqual(len(files),46)
        receipt=files.pop("CHECKSUM_RECEIPT.md")
        self.assertEqual(hashlib.sha256(receipt).hexdigest(),"d292586ffd9ff7970e1f41d8228b400ff42ce50b4d26a4107f2a8f460b416dff")
        rows=re.findall(r"^\| ([^|]+) \| (\d+) B \| `([0-9a-f]{64})` \|$",receipt.decode(),re.M)
        self.assertEqual(len(rows),45)
        self.assertEqual(set(files),{n for n,_,_ in rows})
        for n,size,sha in rows:
            self.assertEqual((len(files[n]),hashlib.sha256(files[n]).hexdigest()),(int(size),sha),n)
    def test_approved_path_tamper_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);name=next(iter(APPROVED_OS));p=root/name;p.parent.mkdir(parents=True)
            p.write_bytes((ROOT/name).read_bytes())
            self.assertEqual(scan(root)["findings"],[])
            data=p.read_bytes();p.write_bytes(bytes([data[0]^1])+data[1:])
            self.assertIn("size/hash mismatch",scan(root)["findings"][0]["rule"])
    def test_other_binary_in_approved_dir_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);p=root/"operating-system/v1-approved/other.pdf";p.parent.mkdir(parents=True);p.write_bytes(b"\xff")
            self.assertEqual(len(scan(root)["findings"]),1)
    def test_all_skills_mapped(self):
        m=json.loads((ROOT/"manifest.json").read_text())
        doc=(ROOT/"docs/SOP_SKILL_ALIGNMENT.md").read_text()
        for entry in m["skills"]:
            with self.subTest(skill=entry["name"]):
                self.assertIn("| "+entry["name"]+" |",doc)
                self.assertIn("Source:",(ROOT/entry["path"]/"SKILL.md").read_text())
        self.assertEqual(m["status"],"draft-not-installed")

if __name__=="__main__":unittest.main()
