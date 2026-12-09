"""One command for the whole pipeline: python -m pipeline.run  (or: make pipeline)."""
import sys
import platform

from pipeline import ingest, validate


def main() -> int:
    print(f"CivicPulse pipeline stub running on Python {platform.python_version()}")
    for step in (ingest.main, validate.main):
        code = step()
        if code != 0:
            return code
    print("CivicPulse pipeline stub finished OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
