#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["nox>=2025.10.16"]
# ///

import nox

nox.needs_version = ">=2025.10.16"
nox.options.default_venv_backend = "uv|virtualenv"


@nox.session
def check(session: nox.Session) -> None:
    """Check Python files for syntax errors."""
    session.run(
        "python",
        "-m",
        "compileall",
        "-q",
        "Instruments",
        "cryocon.py",
        "gui.py",
    )


if __name__ == "__main__":
    nox.main()