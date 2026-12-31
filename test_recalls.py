"""The recall tool must never make an unknown brand sound safe. Run: python -m unittest"""
import contextlib
import io
import json
import unittest

import main
from tools.web_scout_tools import check_pet_food_recalls


class RecallAnswers(unittest.TestCase):
    def test_unknown_brand_is_not_checked(self):
        for brand in ["Purina", "Hill's Science Diet", "A brand nobody made", ""]:
            answer = json.loads(check_pet_food_recalls(brand))
            self.assertEqual(answer["result"], "not checked")
            self.assertNotIn("details", answer)

    def test_known_recall_is_found(self):
        for brand in ["Sportmix", "SPORTMIX dry dog food", "Darwin's"]:
            answer = json.loads(check_pet_food_recalls(brand))
            self.assertEqual(answer["result"], "recall found")
            self.assertTrue(answer["details"][0]["reason"])

    def test_practice_run_does_not_call_a_brand_safe(self):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            report = main.run_dry_run_simulation("Food for my senior dog")
        self.assertIn("Not checked", report)
        self.assertNotIn("no active recalls", (report + log.getvalue()).lower())


if __name__ == "__main__":
    unittest.main()
