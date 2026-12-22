"""F2, Chapter 14, fig:emg-two-not-told. Two events before the accident of 2010, what the groups made of them, and what the report found."""

from _f2_14 import BAD, GOOD, SPILL, STEEL, tint, words

from chb.figlib import FULL, figure

COLUMNS = [(0.15, 3.75, "What happened", STEEL), (4.55, 8.05, "What the group took from it", SPILL), (8.85, 13.25, "What the investigators saw", GOOD)]
CELLS = [
    [["Loud bangs. A student", "is frightened and runs.", "Nobody is hurt."], ["``Do not run away: the", "helpers may have", "questions.''"],
     ["no look at the hazard on paper", "advice from another student", "no rule when to ask the leader"]],
    [["30 g by a wrong unit.", "The leader sees it", "in a meeting.", "Nobody is hurt."], ["The 30 g are divided", "at once."], ["no rule on paper", "nobody outside was told"]],
]


@figure("f2-14-two-that-were-not-told", size=(FULL, 2.55), kind="drawing",
        alt="Two rows with three cards each. Row 1: loud bangs, a student runs, nobody is hurt; the group's lesson is not to run away; the investigators saw no look at the hazard on paper, advice from another student, and no rule when to ask the leader. Row 2: 30 grams by a wrong unit; the leader divides them at once; no rule on paper, and nobody outside was told. An arrow of time leads from about 2007 to January 2010, the accident.")
def two(c):
    c.view(0, 13.4, 0, 6.45)
    for x0, x1, head, colour in COLUMNS:
        words(c, (x0 + x1) / 2, 6.15, r"\textbf{" + head + "}", color=colour)
    for r, row in enumerate(CELLS):
        y0 = 3.75 - 2.4 * r
        for (x0, x1, _, colour), lines in zip(COLUMNS, row, strict=True):
            c.rounded_rect(x0, y0, x1, y0 + 2.05, 0.12, fill=tint(colour, 0.9), color=colour, width=1.0)
            y = y0 + 1.02 + 0.2 * (len(lines) - 1)
            for i, line in enumerate(lines):
                if colour == GOOD:
                    c.circle((x0 + 0.25, y - 0.4 * i), 0.07, fill="white", color=BAD, width=1.2)
                    words(c, x0 + 0.45, y - 0.4 * i, line, pos="right")
                else:
                    words(c, (x0 + x1) / 2, y - 0.4 * i, line)
        for a in (3.85, 8.15):
            c.path([(a, y0 + 1.02), (a + 0.6, y0 + 1.02)], width=1.2, arrow="->", color="muted")
    c.path([(0.2, 0.75), (13.2, 0.75)], width=1.6, arrow="->")
    for x, name, colour in ((1.95, "about 2007", STEEL), (12.1, "January 2010: the accident", BAD)):
        c.circle((x, 0.75), 0.13, fill=colour, color=None)
        words(c, x if x < 5 else 13.2, 0.3, name, color=colour, **({} if x < 5 else {"pos": "left"}))
