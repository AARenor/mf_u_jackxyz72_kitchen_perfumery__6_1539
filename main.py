import os
import sys
from pathlib import Path


TEXT = "A perfume is eight small weights and a month of nothing. Coffee 1g, vanillin 2, jasmine .5, orange blossom .5, pear 1, pink pepper .5, patchouli 1.5, cedar 1, into 32g perfumer's alcohol. Four weeks dark, patch test 24h."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) if "MAKEFUN_OUTPUT_DIR" in os.environ else Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
