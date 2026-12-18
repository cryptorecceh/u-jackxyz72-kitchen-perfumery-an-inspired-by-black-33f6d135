#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (make.fun entry).

Writes one beginner DIY perfume recipe (at most 1000 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set
for local testing. Pure Python standard library, deterministic, offline.

Formula design, and why each number is there:
- The eight publicly known Black Opium notes each get a real material:
  black coffee as coffee CO2 extract, vanilla and the two white flowers
  (jasmine, orange blossom) as absolutes, pear as a pear accord, and
  pink pepper, patchouli and cedar as essential oils. Nothing else is
  added, so no invented note sneaks in.
- Coffee leads (1.3g of the 5.0g oil blend) because the coffee-vanilla
  heart is the signature; vanilla is second (0.9g) for the sweet base.
  Jasmine 0.6g and orange blossom 0.5g keep the white-flower body
  present without turning soapy, pear 0.6g gives the fruity opening,
  and pink pepper 0.3g is only a sparkle on top, never a spice blast.
- Patchouli 0.5g and cedarwood 0.3g anchor the dry-down so the coffee
  does not vanish after an hour on skin.
- Every dose is a multiple of 0.1g, so an ordinary 0.1g kitchen scale
  can weigh the whole batch; there are no 0.01g micro-doses.
- 5.0g of oils plus 20.0g of 96% perfumer's alcohol is a 25.0g batch
  at 20% fragrance concentration (eau de parfum strength), which fills
  a 30ml spray bottle once the alcohol's lower density is counted.
- Three weeks of maceration plus one week of curing is realistic for
  absolutes and CO2 extract to marry into the alcohol; the patch test
  and flammability notes are the beginner safety floor.
"""
import os
import sys

RECIPE = (
    "Black Opium-inspired, coffee-first (25.0g batch, ~30ml, 20% oils): "
    "coffee CO2 extract 1.3g, vanilla absolute 0.9g, jasmine absolute 0.6g, "
    "orange blossom absolute 0.5g, pear accord 0.6g, pink pepper oil 0.3g, "
    "patchouli oil 0.5g, cedarwood oil 0.3g (=5.0g oils), perfumer's "
    "alcohol 96% 20.0g. 1) On a 0.1g scale, weigh oils base-first "
    "(patchouli, cedar, vanilla, coffee), then jasmine/orange blossom, "
    "last pear/pink pepper, into a glass beaker. 2) Add half the alcohol, "
    "swirl 1 minute until no streaks remain; add the rest, swirl again. "
    "It should smell like sweet black coffee with a bright pear-pepper "
    "lift. 3) Funnel into a dark 30ml spray bottle, cap, shake 10s. "
    "Macerate 3 weeks cool/dark, shaking daily in week 1, then weekly; "
    "cure 1 more week untouched. If cloudy, paper-filter, rest 48h. "
    "Patch test first: one dab inside the elbow, wait "
    "24 hours, stop if red or itchy. Keep from eyes, broken skin, "
    "children and flames; do not ingest. Pepper harsh? Finish the cure "
    "before judging."
)
MAX_CHARS = 1000
OIL_GRAMS = {
    "coffee": 1.3,
    "vanilla": 0.9,
    "jasmine": 0.6,
    "orange blossom": 0.5,
    "pear": 0.6,
    "pink pepper": 0.3,
    "patchouli": 0.5,
    "cedarwood": 0.3,
}
ALCOHOL_GRAMS = 20.0
REQUIRED = [
    "coffee", "vanilla", "jasmine", "orange blossom", "pear",
    "pink pepper", "patchouli", "cedar", "Macerate 3 weeks",
    "cure 1 more week", "Patch test", "24 hours",
]


def problems_with(text):
    """Gate problems for a candidate recipe; empty list means valid."""
    found = []
    if not text.strip():
        found.append("empty or whitespace only")
    if len(text) > MAX_CHARS:
        found.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        found.append("control character")
    for token in REQUIRED:
        if token not in text:
            found.append("missing required detail: " + token)
    oils = round(sum(OIL_GRAMS.values()), 1)
    if oils != 5.0:
        found.append("oil grams sum to %.1f, not 5.0" % oils)
    total = oils + ALCOHOL_GRAMS
    if total != 25.0:
        found.append("batch totals %.1fg, not 25.0g" % total)
    if round(oils / total * 100) != 20:
        found.append("concentration is not 20 percent")
    for name, grams in OIL_GRAMS.items():
        if round(grams * 10) != grams * 10:
            found.append(name + " is not weighable on a 0.1g scale")
        if ("%.1fg" % grams) not in text:
            found.append(name + " gram dose missing from text")
    return found


def check():
    print("chars:", len(RECIPE), "(limit %d)" % MAX_CHARS)
    print("oils:", round(sum(OIL_GRAMS.values()), 1), "g")
    print("batch:", round(sum(OIL_GRAMS.values()) + ALCOHOL_GRAMS, 1), "g")
    problems = problems_with(RECIPE)
    for problem in problems:
        print("PROBLEM:", problem)
    print("check:", "OK" if not problems else "FAILED")
    return 0 if not problems else 1


def main(argv):
    if "--check" in argv:
        return check()
    problems = problems_with(RECIPE)
    if problems:
        for problem in problems:
            print("refusing to write invalid entry:", problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE + "\n")
    print("wrote", path, len(RECIPE), "chars")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
