import json
import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from beach_tennis.core import DEMO, analyze, chart_bars
from beach_tennis.grafico import grafico_svg
from beach_tennis.web import PAGE


class CoreTest(unittest.TestCase):
    def test_demo_blocks_sum_to_minutes(self):
        r = analyze(DEMO)
        self.assertEqual(r["totalMinutes"], 60)
        self.assertEqual(sum(b["minutes"] for b in r["blocks"]), 60)
        self.assertEqual(len(r["drills"]), 3)

    def test_crosswind_drifts_more_than_headwind(self):
        cross = analyze({**DEMO, "windDir": "crossLeft"})
        head = analyze({**DEMO, "windDir": "head"})
        self.assertGreater(cross["ballDriftM"], head["ballDriftM"])
        self.assertGreater(cross["targetShiftM"], 0)
        self.assertLess(analyze({**DEMO, "windDir": "crossRight"})["targetShiftM"], 0)

    def test_stronger_wind_raises_serve_risk(self):
        calm = analyze({**DEMO, "windKmh": 4})
        storm = analyze({**DEMO, "windKmh": 40})
        self.assertGreater(storm["serveRiskPct"], calm["serveRiskPct"])
        self.assertLess(storm["readinessScore"], calm["readinessScore"])

    def test_invalid_inputs_raise(self):
        for bad in ({**DEMO, "windKmh": 99}, {**DEMO, "minutes": 5},
                    {**DEMO, "focus": "golf"}, {**DEMO, "windDir": "up"}):
            with self.assertRaises(ValueError):
                analyze(bad)

    def test_chart_is_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#fb923c", grafico_svg())
        self.assertEqual(len(chart_bars()), 5)

class TrilingualTest(unittest.TestCase):
    def test_i18n_keys_match(self):
        m = re.search(r"const I18N = (\{.*\});", PAGE)
        self.assertIsNotNone(m)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))
        self.assertIn('data-lang="pt"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn('|| "en"', PAGE)

    def test_readmes_link_each_other(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = (root / name).read_text(encoding="utf-8")
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
            self.assertIn("assets/demo.gif", text)


if __name__ == "__main__":
    unittest.main()
