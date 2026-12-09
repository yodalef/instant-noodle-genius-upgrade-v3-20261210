"""One Instant Noodle Pack, One Genius Upgrade.

A tiny program that writes a single-sentence noodle upgrade to /output/entry.txt.
"""

import os

# One topping only: the crunch against the soft noodles is the whole trick.
# The upgrade: one crunchy, savoury topping that wakes the whole bowl up.
UPGRADE_LINE = (
    "Scatter a handful of crispy fried shallots over the noodles and let them "
    "soften just enough to turn every spoonful sweet, savoury and crackling."
)
MAX_CHARS = 180


def check_length(text, limit):
    """Make sure the line fits inside the competition's character limit."""
    if not 1 <= len(text) <= limit:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (limit, len(text))
        )
    return text


def main():
    line = check_length(UPGRADE_LINE, MAX_CHARS)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("wrote %d characters" % len(line))


if __name__ == "__main__":
    main()
