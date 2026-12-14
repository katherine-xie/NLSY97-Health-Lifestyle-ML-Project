"""Verify the project environment and install the notebook kernel."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

KERNEL_NAME = "dsm-project"
KERNEL_DISPLAY_NAME = "NLSY97 Health and Lifestyle ML Project"


def main() -> None:
    """Verify the package and register the local notebook kernel."""

    if sys.prefix == sys.base_prefix:
        raise RuntimeError(
            "Run this script through the project environment with "
            "`uv run python scripts/setup_project.py`."
        )

    import dsm_project

    source = Path(dsm_project.__file__).resolve()

    subprocess.run(
        [
            sys.executable,
            "-m",
            "ipykernel",
            "install",
            "--prefix",
            sys.prefix,
            "--name",
            KERNEL_NAME,
            "--display-name",
            KERNEL_DISPLAY_NAME,
        ],
        check=True,
    )

    print(f"Verified package: {source}")
    print(
        "Project setup complete. Open a notebook and select the "
        f"{KERNEL_DISPLAY_NAME!r} kernel."
    )


if __name__ == "__main__":
    main()