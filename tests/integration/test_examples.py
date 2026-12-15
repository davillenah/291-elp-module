"""Invented example projects: what the harness can do for each is stated here (rule 19)."""
import shutil
import tempfile
import unittest
from pathlib import Path

from earthinglightningharness.core.pipeline import Pipeline
from earthinglightningharness.core.project import Project
from earthinglightningharness.core.registry import Registry
from tests.support import EXAMPLES, MODULES

EXPECTED = {"industrial-site": set(MODULES)}  # example: modules calculated


def run(name, language, directory):
    target = Path(directory) / name
    shutil.copytree(EXAMPLES / name, target, ignore=shutil.ignore_patterns(".earthinglightningharness", "simulations"))
    pipeline = Pipeline(Project.load(target), Registry.discover(), draw_figures=False, report_language=language)
    return pipeline, pipeline.run()


class ExampleTest(unittest.TestCase):
    def test_every_example_is_listed(self):
        self.assertEqual({p.name for p in EXAMPLES.iterdir() if p.is_dir()}, set(EXPECTED))

    def test_every_example_runs_the_whole_pipeline_in_both_languages(self):
        for name, modules in EXPECTED.items():
            for language in ("es", "en"):
                with self.subTest(example=name, language=language), tempfile.TemporaryDirectory() as temp:
                    pipeline, reports = run(name, language, temp)
                    self.assertEqual({r.module_id for r in reports}, modules)
                    for r in reports:
                        text = (pipeline.build / r.module_id / "report.md").read_text(encoding="utf-8")
                        self.assertNotIn("@@", text)
                        self.assertNotIn("{'", text)


if __name__ == "__main__":
    unittest.main()
