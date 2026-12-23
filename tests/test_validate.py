import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "python"))
from validate_dashboards import validate
class TestValidate(unittest.TestCase):
    def test_repo_is_valid(self):
        self.assertEqual(validate(), [])
    def test_bad_json_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d); (p / "x.json").write_text("{bad")
            self.assertTrue(validate(p))
    def test_unscoped_spl_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d); (p / "q.spl").write_text("stats count")
            self.assertTrue(validate(p))
if __name__ == "__main__":
    unittest.main()
