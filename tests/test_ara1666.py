import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1666.core import DEMO, KEYS, analyze, demo_result, grafico_svg, verdict
from ara1666.server import health, make_server
from ara1666.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_known_values(self):
        r = demo_result()
        want = [74.0667, 60.0000, 18.0000]
        for got, exp in zip(r["metrics"], want):
            self.assertAlmostEqual(got, exp, delta=0.01)
        self.assertAlmostEqual(r["score"], 74.0667, delta=0.01)

    def test_verdict_bands(self):
        self.assertEqual(verdict(90), "high")
        self.assertEqual(verdict(50), "mid")
        self.assertEqual(verdict(10), "low")

    def test_invalid_input(self):
        data = dict(zip(KEYS, DEMO))
        data[KEYS[1]] = 0
        with self.assertRaises(ValueError):
            analyze(data)

    def test_chart_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())

    def test_health(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1666", "porta": 16660})


class I18nTest(unittest.TestCase):
    def test_page_trilingual(self):
        for s in ['"en":', '"pt":', '"es":', "localStorage", 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(s, PAGE)
        for key in ["title", "run", "disclaimer", "privacy", "m0", "in2"]:
            self.assertEqual(PAGE.count('"' + key + '":'), 3, key)

    def test_readmes_link_each_other(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt)


class ServerTest(unittest.TestCase):
    def test_endpoints(self):
        srv = make_server(0)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r)["agente"], "ara1666")
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertIn("score", json.load(r))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/analyze",
                data=json.dumps(dict(zip(KEYS, DEMO))).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertIn(json.load(r)["verdict"], ("high", "mid", "low"))
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn("I18N", r.read().decode())
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
