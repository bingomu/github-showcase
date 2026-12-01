import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/github-showcase"


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


checker = module("checker", SKILL / "scripts/check_readme.py")
renderer = module("renderer", SKILL / "scripts/render_template.py")
installer = module("installer", ROOT / "scripts/install_skill.py")


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.doc = self.root / "README.md"

    def findings(self, text):
        self.doc.write_text(text, encoding="utf-8")
        return checker.check(self.doc, self.root)

    def test_valid_markdown_html_and_reference_links(self):
        (self.root / "image.png").write_bytes(b"isolated fixture")
        (self.root / "guide.md").write_text("# Start\n", encoding="utf-8")
        report = self.findings('# Intro\n![Result](image.png)\n[guide][g]\n[g]: guide.md#start\n<picture><source srcset="image.png"><img src="image.png" alt="Result"></picture>')
        self.assertEqual(report["issues"], [])

    def test_missing_media_and_empty_alt_are_errors(self):
        report = self.findings('![](missing.png)\n<img src="gone.png" alt="">')
        messages = [i["message"] for i in report["issues"]]
        self.assertTrue(any("Missing local target: missing.png" in m for m in messages))
        self.assertTrue(any("alt text" in m for m in messages))

    def test_nested_root_relative_paths(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/guide.md").write_text("# Read me\n", encoding="utf-8")
        report = self.findings("[guide](/docs/guide.md#read-me)\n")
        self.assertEqual(report["issues"], [])

    def test_fences_ignore_urls_but_find_unresolved_variables(self):
        report = self.findings('~~~sh\n[not a link](missing.md)\nhttp://localhost:3000\n~~~\n`[literal](missing.md)`\n')
        self.assertEqual(report["issues"], [])
        report = self.findings('```sh\necho {{NAME}}\n```')
        self.assertTrue(any("Unresolved" in i["message"] for i in report["issues"]))

    def test_unsafe_markup_and_local_url(self):
        report = self.findings('<script>alert(1)</script>\n<p style="color:red">Text</p>\n[x](http://localhost:3000)')
        self.assertEqual(sum(i["level"] == "error" for i in report["issues"]), 3)

    def test_escape_including_symlink(self):
        (self.root / "outside").symlink_to(self.root.parent, target_is_directory=True)
        report = self.findings("[outside](outside/)\n[escape](../)")
        self.assertEqual(sum("escapes" in i["message"] for i in report["issues"]), 2)

    def test_missing_reference_and_anchor(self):
        report = self.findings("# First\n[x][nope]\n[wrong](#missing)\n")
        self.assertTrue(any("Undefined reference" in i["message"] for i in report["issues"]))
        self.assertTrue(any(i["level"] == "warning" for i in report["issues"]))

    def test_remote_urls_are_reported_unchecked(self):
        report = self.findings("[GitHub](https://github.com)\n")
        self.assertEqual(report["issues"], [])
        self.assertEqual(report["remote_links_unchecked"], ["https://github.com"])

    def test_linked_image_checks_destination_and_media(self):
        (self.root / "cover.png").write_bytes(b"isolated fixture")
        report = self.findings("[![Demo](cover.png)](missing-demo.md)\n")
        self.assertTrue(any("Missing local target: missing-demo.md" in i["message"] for i in report["issues"]))


class RenderTests(unittest.TestCase):
    def test_missing_fact_fails(self):
        with self.assertRaisesRegex(ValueError, "Missing facts"):
            renderer.render("# {{NAME}}\n{{UNKNOWN}}", {"NAME": "Tool"})

    def test_substitution_preserves_markdown_without_reprocessing(self):
        self.assertEqual(renderer.render('<!-- editorial -->\n# {{NAME}}\n{{BODY}}',
                         {"NAME": "Tool", "BODY": "`code`\n\n[help](docs.md)"}),
                         '# Tool\n`code`\n\n[help](docs.md)\n')

    def test_all_templates_can_render(self):
        files = sorted((SKILL / "assets/templates").glob("*.md"))
        self.assertEqual(len(files), 12)
        for file in files:
            with self.subTest(file=file.name):
                template = file.read_text(encoding="utf-8")
                facts = {token: f"Reviewed {token.lower()}" for token in renderer.TOKEN.findall(template)}
                self.assertNotIn("{{", renderer.render(template, facts))

    def test_cli_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "README.md"
            out.write_text("original user work", encoding="utf-8")
            result = subprocess.run([sys.executable, str(SKILL / "scripts/render_template.py"),
                str(SKILL / "assets/templates/11-minimal.md"), "--facts", str(ROOT / "examples/minimal/facts.json"),
                "--output", str(out)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(out.read_text(), "original user work")

    def test_cli_missing_fact_does_not_create_partial_output(self):
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            facts, out = directory / "facts.json", directory / "out.md"
            facts.write_text(json.dumps({"NAME": "Test"}), encoding="utf-8")
            result = subprocess.run([sys.executable, str(SKILL / "scripts/render_template.py"),
                str(SKILL / "assets/templates/11-minimal.md"), "--facts", str(facts), "--output", str(out)],
                capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(out.exists())


class PackageTests(unittest.TestCase):
    def test_isolated_install_is_complete_and_existing_is_protected(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "github-showcase"
            installer.install(SKILL, target)
            self.assertTrue((target / "SKILL.md").is_file())
            self.assertEqual(len(list((target / "assets/templates").glob("*.md"))), 12)
            for source in SKILL.rglob("*"):
                if source.is_file() and "__pycache__" not in source.parts:
                    self.assertEqual(source.read_bytes(), (target / source.relative_to(SKILL)).read_bytes())
            with self.assertRaises(FileExistsError):
                installer.install(SKILL, target)

    def test_finished_readmes_have_no_static_findings(self):
        files = [ROOT / "README.md", ROOT / "README.zh-CN.md", *sorted((ROOT / "examples").rglob("README.md"))]
        for file in files:
            with self.subTest(file=file):
                self.assertEqual(checker.check(file, ROOT)["issues"], [])


if __name__ == "__main__":
    unittest.main()
