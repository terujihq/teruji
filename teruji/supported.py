"""What Teruji can test. supported.json has the place where each name was tried, or null for what is only planned."""

import json
from pathlib import Path

TRIED = json.loads(Path(__file__).with_name("supported.json").read_text())


def state(layer: str, name: str) -> str:
    if name not in TRIED[layer]:
        return "not supported"
    return "supported" if TRIED[layer][name] else "planned"


def supported(layer: str) -> list[str]:
    return sorted(name for name, place in TRIED[layer].items() if place)
