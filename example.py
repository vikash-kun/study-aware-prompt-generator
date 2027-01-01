from promptgen.builder import build_prompt
from promptgen.heuristic import HEURISTIC

values = {"product": "a food delivery app", "heuristic": "error prevention"}
print(build_prompt(HEURISTIC, values))