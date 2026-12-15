import os
from pathlib import Path

"""make.fun entry: Kitchen Perfumery, a La Vie Est Belle inspired DIY blend."""

# Formula for a 10 g batch (weights sum to 10.0 g).
INGREDIENTS = (
    "La Vie-inspired kitchen blend (10 g batch): perfumer's alcohol 7.0 g; "
    "blackcurrant accord 0.3 g; pear accord 0.3 g; iris accord 0.4 g; "
    "jasmine accord 0.3 g; orange blossom accord 0.2 g; praline accord 0.5 g; "
    "vanilla tincture 0.4 g; patchouli oil 0.2 g; tonka accord 0.4 g. "
)

# Blending order: base -> heart -> top, then maceration and rest.
STEPS = (
    "Steps: 1) Weigh the alcohol into a clean amber bottle. "
    "2) Add the base notes first (praline, vanilla, patchouli, tonka) and swirl 30 seconds. "
    "3) Add the heart (iris, jasmine, orange blossom), then the top (blackcurrant, pear). "
    "4) Cap, shake gently, and macerate in a cool, dark drawer for 14 days, shaking every 2 days. "
    "5) Rest 2 days, then test on a blotter before skin. "
)

# Safety note; must always close the entry.
PATCH_TEST = (
    "Patch test: dab one drop on your inner elbow, wait 24 hours, "
    "and do not use it if the spot itches or reddens."
)

ENTRY = INGREDIENTS + STEPS + PATCH_TEST
MAX_LEN = 800


def main() -> None:
    # Spec: 1 to 800 characters (also check bytes, since output is UTF-8).
    assert 1 <= len(ENTRY) <= MAX_LEN, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= MAX_LEN, "entry exceeds 800 bytes"
    assert ENTRY.endswith(PATCH_TEST), "patch test must close the entry"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
