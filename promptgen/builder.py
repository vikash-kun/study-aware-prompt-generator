from promptgen.template import Template


def build_prompt(template: Template, values: dict) -> str:
    """Fill the template's blanks with the given values."""
    return template.text.format(**values)