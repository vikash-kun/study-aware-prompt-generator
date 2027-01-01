import unittest

from promptgen.builder import build_prompt
from promptgen.heuristic import HEURISTIC


class BuildPromptTest(unittest.TestCase):
    def test_fills_values(self):
        prompt = build_prompt(HEURISTIC, {"product": "MyApp", "heuristic": "visibility"})
        self.assertIn("MyApp", prompt)

    def test_missing_value_fails(self):
        with self.assertRaises(ValueError):
            build_prompt(HEURISTIC, {"product": "MyApp"})


if __name__ == "__main__":
    unittest.main()