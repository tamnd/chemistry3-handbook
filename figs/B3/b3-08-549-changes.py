"""B3, Chapter 8, fig:cdn-changes. All 549 changes of one letter in the 61 words with an amino acid, by the place of the letter. Counted in data/B3/genetic-code."""

from collections import Counter

from _b3 import note, page, tint
from _b3_01 import plot, words
from _b3_08 import changes
from chb.figlib import FULL, figure

SORTS = (("same", "the same amino acid", "#15803D"), ("other", "another amino acid", "#B45309"), ("stop", "a stop word", "#1F2937"))


@figure("b3-08-549-changes", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three bars of 183 changes each. First letter: 8 the same, 166 another amino acid, 9 a stop word. Second letter: 0, 176 and 7. Third letter: 126, 50 and 7. All together: 134 the same, 392 another one, 23 a stop word.")
def all_changes(c):
    page(c, FULL, 3.0)
    count = Counter((k, "stop" if b == "*" else "same" if a == b else "other") for k, _, a, b in changes())
    at = plot(c, 1.2, 1.15, 7.2, 5.6, (0, 3), (0, 200), [], [0, 50, 100, 150, 200], "", "changes")
    for k in range(3):
        base = 0
        for sort, _, colour in SORTS:
            n = count[k, sort]
            if not n:
                continue
            p, q = at(k + 0.2, base), at(k + 0.8, base + n)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(colour, 0.55), color=colour, width=1.0)
            words(c, (p[0] + q[0]) / 2 if n > 20 else q[0] + 0.15, (p[1] + q[1]) / 2, str(n), "center" if n > 20 else "right")
            base += n
        words(c, at(k + 0.5, 0)[0], 0.75, ("first letter", "second letter", "third letter")[k])
    words(c, 9.1, 6.2, "all three places", "right")
    for j, (sort, label, colour) in enumerate(SORTS):
        n, y = sum(count[k, sort] for k in range(3)), 5.3 - 1.25 * j
        c.polygon([(9.1, y - 0.2), (9.5, y - 0.2), (9.5, y + 0.2), (9.1, y + 0.2)], fill=tint(colour, 0.55), color=colour, width=1.0)
        words(c, 9.7, y, label, "right")
        words(c, 9.7, y - 0.45, f"{n} of 549, {100 * n / 549:.0f} \\%", "right", "mutedtext")
    note(c, 13.3, 0.5, "counted in the table")
