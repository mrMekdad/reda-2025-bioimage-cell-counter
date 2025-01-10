"""Core workflow for Bioimage Cell Counter by Red@."""

PROJECT_NAME = "Bioimage Cell Counter"
DOMAIN_THEME = "bioinformatics"


def build_snapshot() -> dict[str, str]:
    return {"project": PROJECT_NAME, "author": "Red@", "theme": DOMAIN_THEME}
