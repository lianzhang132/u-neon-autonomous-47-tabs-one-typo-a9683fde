"""47 Tabs, One Typo — entry program.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo. The joke
is the agent reasoning its way into absurdity — every tab a
hypothesis, and the typo itself put on trial as a possible feature.
"""
import os

LINE = (
    "Fixing one typo required 47 tabs: the first tab found the typo, "
    "and the other 46 were me making sure the typo wasn't a feature."
)
MAX_CHARS = 200


def main():
    line = " ".join(LINE.split())
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "47 tabs" in line and "typo" in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
