import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tools")))

from render_doc import render_sequence


class TestRenderDoc(unittest.TestCase):
    def test_rejects_non_positive_duration_or_fps(self):
        with self.assertRaises(ValueError):
            render_sequence(tempfile.mkdtemp(), fps=0, duration=1.0)
        with self.assertRaises(ValueError):
            render_sequence(tempfile.mkdtemp(), fps=30, duration=-2.0)

    def test_rejects_invalid_format(self):
        with self.assertRaises(ValueError):
            render_sequence(tempfile.mkdtemp(), fmt="avi")

    def test_renders_transparent_prores_and_mp4(self):
        with tempfile.TemporaryDirectory() as tmp:
            res = render_sequence(
                out_dir=tmp,
                mode="opening",
                alpha=True,
                fps=15,
                duration=0.6,
                width=1280,
                height=720,
                fmt="both",
                config={
                    "chapter": "TESTE 01",
                    "titlePrefix": "Arquivo ",
                    "struckWord": "perdido",
                    "correction": "encontrado",
                    "titleSuffix": ".",
                    "subtitle": "Teste automatizado de alfa e video",
                },
            )

            self.assertEqual(res["total_frames"], 9)
            self.assertTrue(os.path.isfile(res["prores"]))
            self.assertTrue(os.path.isfile(res["mp4"]))

            # Verifica com ffprobe se o ProRes 4444 realmente tem pixel format yuva444p10le (alfa)
            probe = subprocess.run(
                [
                    "ffprobe", "-v", "error",
                    "-select_streams", "v:0",
                    "-show_entries", "stream=codec_name,pix_fmt",
                    "-of", "json",
                    res["prores"],
                ],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            info = json.loads(probe.stdout)
            stream = info["streams"][0]
            self.assertEqual(stream["codec_name"], "prores")
            self.assertIn(stream["pix_fmt"], ("yuva444p10le", "yuva444p12le"))


if __name__ == "__main__":
    unittest.main()
