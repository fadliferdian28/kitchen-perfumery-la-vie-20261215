import os

ENTRY = """Belle at the Kitchen Table (30.0 g inspired-by)
Top: pear accord 0.7 g; blackcurrant accord 0.3 g.
Heart: jasmine absolute 0.8 g; orange blossom absolute 0.5 g; iris accord 0.4 g.
Base: praline accord 1.1 g; vanilla absolute 1.0 g; tonka bean absolute 0.8 g; patchouli oil 0.4 g.
Perfumer's alcohol 24.0 g (oils total 6.0 g).
Expect juicy fruit over powdery florals, settling into praline-vanilla warmth.
Method: tare a clean amber bottle on a 0.1 g scale. Weigh in base, then heart, then top, taring between additions. Add alcohol last, cap, and roll slowly for 30 seconds.
Macerate cool and dark for 14 days, rolling daily in week one. Test on a paper strip, then bottle and date-label it.
Patch test: dab inside your elbow, wait 24 hours, and do not wear it if skin reacts.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
