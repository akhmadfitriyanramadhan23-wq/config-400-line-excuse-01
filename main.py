"""An agent defends its 400-line config file for one hello world."""

from pathlib import Path as _P

_LINE = (
    "print('hello world') felt reckless, so I added 400 lines: hello.locale, "
    "hello.retry_backoff, and greeting.enabled=false — if the greeting ever "
    "goes rogue, we can kill it before Friday's deploy."
)
_TARGET = _P("/output/entry.txt")


def _deliver():
    """Write the excuse where the harness looks, else beside the script."""
    try:
        _TARGET.parent.mkdir(parents=True, exist_ok=True)
        _TARGET.write_text(_LINE, encoding="utf-8")
    except OSError:
        _P("entry.txt").write_text(_LINE, encoding="utf-8")
    assert 1 <= len(_LINE) <= 300, "line must fit the 300-character gate"
    assert "\n" not in _LINE, "one line only"
    print(_LINE)


if __name__ == "__main__":
    _deliver()
