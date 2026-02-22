from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

from orchestrator import AnimationOrchestrator


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract and generate timestamped animation assets from script.")
    parser.add_argument(
        "--script",
        type=Path,
        default=Path("script.txt"),
        help="Path to script.txt file",
    )
    return parser.parse_args()


def main() -> None:
    configure_logging()
    args = parse_args()

    if not args.script.exists():
        raise FileNotFoundError(f"Script not found: {args.script}")

    orchestrator = AnimationOrchestrator(script_path=args.script)
    moments = orchestrator.run()

    print(json.dumps([moment.model_dump() for moment in moments], indent=2))


if __name__ == "__main__":
    main()
