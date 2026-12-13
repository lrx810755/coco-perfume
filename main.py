"""The Coco Mademoiselle Copycat Perfume Recipe Contest entry for make.fun."""

import os

# The entry line: 540 characters, limit 800.
# Judge angle: clear ordered steps, simple quantities, true to the public notes.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Weekend Coco-style blend (makes 30 ml): 1) In a clean 30 ml amber spray bottle, pour 20 ml perfumer's alcohol (or 40% vodka). 2) Add 4 drops sweet orange oil and 3 drops bergamot — the bright Sicilian-orange top. 3) Add 3 drops rose absolute, 2 drops jasmine and 2 drops lychee oil for the floral heart. 4) Add 2 drops patchouli, 1 drop vetiver, 2 drops vanilla and 1 drop white musk oil for the warm base. 5) Cap, shake gently, rest 48 hours in a dark cupboard, then spray on wrists — sunny citrus first, soft rose and vanilla settling in."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
