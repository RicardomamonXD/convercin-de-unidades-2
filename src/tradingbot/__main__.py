"""Command line entrypoint for the trading bot service."""

from __future__ import annotations

import logging
import sys


def configure_logging() -> None:
    """Setup a basic logging configuration."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        stream=sys.stdout,
    )


def main() -> int:
    """Main CLI entrypoint.

    Returns the exit status so that integration tests can invoke this module
    without spawning a new process.
    """

    configure_logging()
    logging.getLogger(__name__).info(
        "Trading bot service bootstrap placeholder. Replace with real startup logic."
    )
    return 0


if __name__ == "__main__":  # pragma: no cover - direct script execution
    sys.exit(main())
