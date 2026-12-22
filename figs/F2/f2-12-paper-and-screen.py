"""F2, Chapter 12, fig:nbk-paper-and-screen. A paper book and an electronic one: what each of them does without help."""

from _f2_12 import ASK, OK, said, title

from chb.figlib import FULL, figure, tint

ROWS = [("write with a wet glove", 2, 1), ("draw a set-up in one minute", 2, 1), ("find a word in 300 pages", 0, 2), ("hold 5000 values of an instrument", 0, 2), ("survive a fire", 0, 1),
        ("show that a line was changed", 2, 1), ("open in twenty years", 2, 1)]
WORDS = ["no", "only if set up", "yes"]
HIGH = 0.75 + 0.52 * len(ROWS)


@figure("f2-12-paper-and-screen", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A table with seven tasks for a bound paper book and an electronic one. " + " ".join(f"To {s}: paper {WORDS[a]}, screen {WORDS[b]}." for s, a, b in ROWS))
def paper_and_screen(c):
    c.view(0, 13.46, 0, HIGH)
    title(c, 8.0, HIGH - 0.3, "bound paper book")
    title(c, 11.7, HIGH - 0.3, "electronic book")
    for i, (s, a, b) in enumerate(ROWS):
        y = HIGH - 0.88 - 0.52 * i
        said(c, 0.1, y, s)
        for x, v in ((8.0, a), (11.7, b)):
            colour = (ASK, "#9A7418", OK)[v]
            c.polygon([(x - 1.75, y - 0.22), (x + 1.65, y - 0.22), (x + 1.65, y + 0.22), (x - 1.75, y + 0.22)], fill=tint(colour, 0.85), color=None)
            c.circle((x - 1.45, y), 0.12, fill=(None, None, colour)[v] or "white", color=colour, width=1.0)
            if v == 1:
                c.polygon([(x - 1.57, y - 0.0), (x - 1.33, y), (x - 1.36, y - 0.08), (x - 1.45, y - 0.12), (x - 1.54, y - 0.08)], fill=colour, color=None)
            said(c, x - 1.15, y, WORDS[v])
