import re
from pathlib import Path

import pytest

from teruji.profile.detect import SPELLED
from teruji.supported import TRIED, state, supported


@pytest.mark.parametrize(
    ("layer", "name", "expected"),
    [
        ("database", "postgresql", "supported"),
        ("database", "mysql", "planned"),
        ("database", "mongodb", "not supported"),
    ],
)
def test_a_name_is_supported_only_where_it_was_tried(layer, name, expected):
    assert state(layer, name) == expected and (name in supported(layer)) == (expected == "supported")


def test_the_readme_promises_what_the_file_says():
    readme = (Path(__file__).parents[1] / "README.md").read_text()
    for layer in ("language", "database", "service"):
        for name in TRIED[layer]:
            lines = [line for line in readme.splitlines() if re.search(rf"\b{SPELLED.get(name, name)}\b", line, re.I)]
            if state(layer, name) == "supported":
                assert lines, f"{name} is supported, and the README does not say so"
            else:
                assert all("planned" in line.lower() for line in lines), f"{name} is only planned: {lines}"
