import json
from pathlib import Path
from unittest import TestCase
from study import label,panel


class PanelTest(TestCase):
    def test_priority(self):
        row=dict(background_available=False,primary="W",alternate="W",rho=.1,rho_alt=.2)
        self.assertEqual(label(row),("U","missing_background"))
        row["background_available"]=True
        self.assertEqual(label(row),("U","weak_agreement"))
        row.update(rho=.35,rho_alt=.35)
        self.assertEqual(label(row),("W","resolved"))
        row["primary"]="C"
        self.assertEqual(label(row),("U","unstable"))

    def test_gene_substitution(self):
        data=json.loads(Path("inputs/marrow.json").read_text())
        data["measurements"][0]["gene"]="SUBSTITUTE"
        with self.assertRaises(ValueError):
            panel(data,"marrow")

    def test_failure_counts(self):
        data=[panel(json.loads(Path(f"inputs/{t}.json").read_text()),t) for t in ("marrow","blood")]
        self.assertEqual(sum(d["reason_counts"]["weak_agreement"] for d in data),72)
        self.assertEqual(sum(d["any_weak"] for d in data),75)
        self.assertFalse(any(d["gate"] for d in data))
