from dataclasses import dataclass


@dataclass(frozen=True)
class Template:
    """A prompt for one UX method. Text in {braces} is filled in later."""

    name: str
    version: str
    text: str