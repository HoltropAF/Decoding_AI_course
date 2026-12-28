"""The optional pathway script: input handling, validation and its template copy.

Run from the repository root with python -m unittest discover -s course/tests.
"""
from importlib.util import find_spec
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(find_spec("requests") and find_spec("pydantic"), "install requests and pydantic")
class PathwayScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from course.local_models import extract_deg_pathways
        cls.script = extract_deg_pathways

    def load(self, text: str, name: str = "degs.csv"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / name
            path.write_text(text, encoding="utf-8")
            return self.script.load_degs(path)

    def test_template_copy_matches_the_one_learners_read(self):
        module = next(ROOT.glob("module_*_prompting_and_context/templates/structured_bio_prompt.json"))
        self.assertEqual(module.read_bytes(), self.script.TEMPLATE_PATH.read_bytes())

    def test_host_in_ollama_form_is_normalised(self):
        self.assertEqual(self.script.normalise_host("127.0.0.1:11434"), "http://127.0.0.1:11434")
        self.assertEqual(self.script.normalise_host("0.0.0.0"), "http://127.0.0.1:11434")
        self.assertTrue(self.script.is_local("http://localhost:11434"))
        self.assertFalse(self.script.is_local("https://example.org:11434"))
        self.assertTrue(self.script.looks_like_cloud_model("gpt-oss:120b-cloud"))

    def test_common_table_shapes_load(self):
        deseq = "gene,baseMean,log2FoldChange,padj\nCcr7,100,4.1,1e-28\nXyz,5,0.3,NA\nIl6,50,7,1e-48\n"
        self.assertEqual(self.load(deseq), [("Ccr7", 4.1, 1e-28), ("Il6", 7.0, 1e-48)])
        limma = "symbol\tlogFC\tadj.P.Val\nCcr7\t4.1\t1e-28\n"
        self.assertEqual(self.load(limma, "degs.tsv"), [("Ccr7", 4.1, 1e-28)])
        r_write_csv = '"","log2FoldChange","padj"\n"Ccr7",4.1,1e-28\n'
        self.assertEqual(self.load(r_write_csv), [("Ccr7", 4.1, 1e-28)])
        excel_utf8 = "\ufeffgene,log2FoldChange,padj\nCcr7,4.1,1e-28\n"
        self.assertEqual(self.load(excel_utf8), [("Ccr7", 4.1, 1e-28)])

    def test_missing_values_and_duplicates_are_dropped(self):
        rows = self.load("gene,log2FoldChange,padj\nA,1,nan\nB,2,1e-5\nB,3,1e-2\nD,-1,1e-9\n")
        self.assertEqual(rows, [("B", 2.0, 1e-5), ("D", -1.0, 1e-9)])
        with self.assertRaisesRegex(SystemExit, "decimal point"):
            self.load("gene;log2FoldChange;padj\nCcr7;4,1;1e-28\n")

    def test_semantic_check_catches_invented_genes_and_wrong_direction(self):
        report = self.script.PathwayReport.model_validate({
            "pathways": [{"name": "Made up", "database": "KEGG", "genes": ["Il6", "Foxp3", "Ldlr"],
                          "direction": "up", "confidence": "high", "rationale": "x"}],
            "unassigned_genes": [], "summary": "s"})
        problems = "\n".join(self.script.semantic_check(report, {"Il6": 7.2, "Ldlr": -1.3, "Tnf": 3.9}))
        self.assertIn("'Foxp3' that is not in the input", problems)
        self.assertIn("say 'mixed'", problems)
        self.assertIn("Tnf", problems)

    def test_prompt_builds_from_the_template(self):
        import json
        template = json.loads(self.script.TEMPLATE_PATH.read_text(encoding="utf-8"))
        system, user = self.script.build_prompt(template, "gene\tlog2FoldChange\tpadj\nCcr7\t4.10\t1e-28", {})
        self.assertIn("<deg_table>", user)
        self.assertNotIn("{", system)


if __name__ == "__main__":
    unittest.main()
