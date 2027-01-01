from string import Formatter

from promptgen.template import Template


def required_fields(template: Template) -> set:
    """Return the names of all blanks in the template."""
    return {field for _, field, _, _ in Formatter().parse(template.text) if field}


def build_prompt(template: Template, values: dict) -> str:
    """Fill the template's blanks with the given values."""
    missing = required_fields(template) - set(values)
    if missing:
        raise ValueError(f"Missing values: {', '.join(sorted(missing))}")
    return template.text.format(**values)