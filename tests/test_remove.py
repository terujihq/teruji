import pytest

from teruji import kit
from teruji.kit import SetupError, remove

DOCKER = """#!/bin/sh
cd "$(dirname "$0")"
case "$1 $2" in
  "ps -aq") cat containers ;;
  "network ls") cat networks ;;
  "rm -f") echo "removal of container c1 is already in progress" >&2; $OTHER containers; exit 1 ;;
  "network rm") echo "network n1 not found" >&2; $OTHER networks; exit 1 ;;
esac
"""


@pytest.fixture
def left(tmp_path, monkeypatch):
    (tmp_path / "docker").write_text(DOCKER)
    (tmp_path / "docker").chmod(0o755)
    (tmp_path / "containers").write_text("c1\n")
    (tmp_path / "networks").write_text("n1\nn2\n")
    monkeypatch.setenv("PATH", str(tmp_path), prepend=":")
    return tmp_path


def test_what_another_teruji_removes_at_the_same_moment_is_no_error(left, monkeypatch):
    monkeypatch.setenv("OTHER", "cp /dev/null")
    remove("teruji-left")
    assert (left / "containers").read_text() == (left / "networks").read_text() == ""


@pytest.mark.parametrize(("stays", "gone"), [("containers", "networks"), ("networks", "containers")])
def test_what_stays_is_an_error_with_the_words_of_docker(left, monkeypatch, stays, gone):
    monkeypatch.setenv("OTHER", "true")
    monkeypatch.setattr(kit, "GONE_SECONDS", 0.5)
    (left / gone).write_text("")
    with pytest.raises(SetupError, match="in progress$|not found$"):
        remove("teruji-left")
