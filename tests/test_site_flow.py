import os
import sys
import tempfile
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))

from init_site_flow import SUBFOLDER_NOTES, init_site_flow


class TestSiteFlow(unittest.TestCase):
    def test_rejects_empty_target_dir(self):
        with self.assertRaises(ValueError):
            init_site_flow("")
        with self.assertRaises(ValueError):
            init_site_flow("   ")

    def test_scaffolds_7_guided_folders_and_regras_md(self):
        expected_folders = {"home", "fontes", "paleta", "menu", "rodape", "404", "componentes"}
        self.assertEqual(set(SUBFOLDER_NOTES.keys()), expected_folders)

        with tempfile.TemporaryDirectory() as tmp:
            res = init_site_flow(tmp)
            self.assertTrue(os.path.isfile(res["regras_path"]))
            for sub in expected_folders:
                sub_path = os.path.join(tmp, "referencias", sub)
                self.assertTrue(os.path.isdir(sub_path), f"Missing folder {sub}")
                self.assertTrue(os.path.isfile(os.path.join(sub_path, "README.txt")))

            with open(res["regras_path"], "r", encoding="utf-8") as f:
                content = f.read()
            for marker in (
                "fontshare.com",
                "realtimecolors.com",
                "navbar.gallery",
                "footer.design",
                "404s.design",
                "21st.dev",
                "Le regras.md, usa a pasta referencias/ e cria a pagina.",
            ):
                self.assertIn(marker, content)

    def test_refuses_overwrite_existing_regras_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            res = init_site_flow(tmp)
            sentinel = "# custom pruned rules\n"
            with open(res["regras_path"], "w", encoding="utf-8") as f:
                f.write(sentinel)

            with self.assertRaises(FileExistsError):
                init_site_flow(tmp, force=False)

            with open(res["regras_path"], "r", encoding="utf-8") as f:
                self.assertEqual(f.read(), sentinel)

            init_site_flow(tmp, force=True)
            with open(res["regras_path"], "r", encoding="utf-8") as f:
                self.assertIn("Gate 1:", f.read())

    def test_zero_em_dashes_across_repo(self):
        paths = [
            "SKILL.md",
            "README.md",
            "DESIGN.md",
            os.path.join("docs", "index.html"),
            os.path.join("docs", "css", "notebook.css"),
            os.path.join("docs", "js", "app.js"),
            os.path.join("docs", "js", "pencil-mascot.js"),
            os.path.join("tools", "init_site_flow.py"),
            os.path.join("doc-motion", "README.md"),
            os.path.join("doc-motion", "templates", "title-card.html"),
            os.path.join("doc-motion", "tools", "render_doc.py"),
        ]
        offending = []
        for rel in paths:
            full = os.path.join(REPO_ROOT, rel)
            with open(full, "r", encoding="utf-8") as f:
                if "\u2014" in f.read():
                    offending.append(rel)
        self.assertEqual(offending, [], f"Em-dash found in: {offending}")

    def test_skill_md_synced_globally(self):
        with open(os.path.join(REPO_ROOT, "SKILL.md"), "r", encoding="utf-8") as f:
            expected = f.read()
        global_paths = [
            r"C:\Users\tharcio\.gemini\config\skills\human-craft-frontend\SKILL.md",
            r"C:\Users\tharcio\.gemini\config\plugins\super-antigravity-tjto\skills\human-craft-frontend\SKILL.md",
        ]
        for gp in global_paths:
            if os.path.isfile(gp):
                with open(gp, "r", encoding="utf-8") as f:
                    self.assertEqual(f.read(), expected, f"Global copy out of sync: {gp}")


if __name__ == "__main__":
    unittest.main()
