import hashlib

from promptgen.template import Template


def fingerprint(template: Template) -> str:
    """Short ID that changes whenever the template text changes."""
    return hashlib.sha256(template.text.encode("utf-8")).hexdigest()[:12]