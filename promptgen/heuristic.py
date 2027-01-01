from promptgen.template import Template

HEURISTIC = Template(
    name="heuristic_evaluation",
    version="1.0",
    text=(
        "You are a UX evaluator.\n"
        "Inspect {product} using this heuristic: {heuristic}.\n"
        "List each problem with a severity from 0 to 4."
    ),
)