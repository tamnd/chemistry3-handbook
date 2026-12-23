"""F3, Tables, fig:f3-which-test. From the question to the tool and its chapter."""

from _f3_05 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

ROWS = [("How far do I trust one result?", "budget, combine, report", "5, 6, 7"),
        ("Does it agree with a known value?", "gap over its uncertainty", "4, 8"),
        ("Do two means differ? In pairs:", "the mean of the differences", "8"),
        ("Do two means differ? Two groups:", "gap over its uncertainty, $t$", "8"),
        ("Is one scatter larger?", "ratio of the squares, $F$", "8"),
        ("Do the points follow a line?", "residuals, then $u$ of the slope", "9"),
        ("Is one reading too far away?", "first the cause, then $G$", "10"),
        ("Do many laboratories agree?", r"$\chi^2$, Birge ratio, score $z$", "11, 13")]
DY = 1.0


@figure("f3-99-which-test", size=(FULL, 3.0), aspect="auto", kind="map",
        alt="A tree. From the box, what do I want to know, lines go to eight questions, and an arrow leads from each to a tool and its chapter. "
            + " ".join(f"{a} {b.replace('$', '').replace(chr(92) + 'chi^2', 'chi squared')}, Chapter {n}." for a, b, n in ROWS))
def which(c):
    mid = -(len(ROWS) - 1) / 2 * DY
    c.rounded_rect(-3.35, mid - 1.0, -0.95, mid + 1.0, 0.2, fill=tint(MEAN, 0.9), color=MEAN, width=1.1)
    for dy, w in ((0.5, "What do"), (0, "I want"), (-0.5, "to know?")):
        c.text((-2.15, mid + dy), w, pos="center", size="small")
    c.text((13.6, 0.75), "chapter", size="small", color="muted")
    for i, (question, tool, chapter) in enumerate(ROWS):
        y = -i * DY
        c.path([(-0.95, mid), (-0.45, mid), (-0.45, y), (-0.1, y)], color="muted", width=0.7)
        c.rounded_rect(-0.1, y - 0.36, 6.6, y + 0.36, 0.12, fill=tint(READ, 0.88), color=READ, width=0.8)
        c.text((0.1, y), question, pos="right", size="small", gap=0)
        c.arrow((6.65, y), (7.25, y), width=0.9)
        c.rounded_rect(7.3, y - 0.36, 12.85, y + 0.36, 0.12, fill=tint(SPREAD, 0.9), color=SPREAD, width=0.8)
        c.text((7.5, y), tool, pos="right", size="small", gap=0)
        c.text((13.6, y), chapter, pos="center", size="small")
    c.view(-3.5, 14.3, -(len(ROWS) - 1) * DY - 0.6, 1.1)
