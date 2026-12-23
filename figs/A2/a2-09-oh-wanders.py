"""A2, Chapter 9, fig:exh-oh-wanders. Where fifteen hydrogens on oxygen stand, beside the OCH3 groups of four of the same substances."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, Sheet, figure, page, shifts, table, tint

ROWS = (("alcohol, in CDCl$_3$", "alcohol", "CDCl3"), ("alcohol, in DMSO", "alcohol", "DMSO"), ("phenol, in DMSO", "phenol", "DMSO"))
METHYL = [max(s for s, n in shifts(r) if n in (3, 6) and s < 5) for r in (585, 586, 597, 602)]
FOUND = table("hydroxyl")
assert len(FOUND) == 15 and len({r["record"] for r in FOUND}) == 10


@figure("a2-09-oh-wanders", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four rows of bars on a scale from 11 to 1 ppm. Alcohols in deuterated chloroform stand at 1.7 and 1.85, alcohols in DMSO between 4.4 and 4.8, "
            "phenols in DMSO between 8.0 and 10.6, two of them as wide bars. In the last row four OCH3 groups stand close together between 3.7 and 3.9.")
def wanders(c):
    page(c, FULL, 2.7)
    s = Sheet(c, (3.6, WIDE - 0.2, 1.15, 6.6), 11.2, 1, "proton", range(1, 12), AXIS, mark=False)
    for k in range(4):
        y = 5.95 - 1.28 * k
        c.segment((3.6, y - 0.55), (WIDE - 0.2, y - 0.55), color="#D1D5DB", width=0.5)
        if k < 3:
            words, carrier, solvent = ROWS[k]
            marks = [(float(r["shift_ppm"]), float(r["width_hz"])) for r in FOUND if (r["carrier"], r["solvent"]) == (carrier, solvent)]
        else:
            words, marks = "OCH$_3$, in DMSO", [(m, 1.0) for m in METHYL]
        c.text((0.2, y), STRUT + words, pos="right", gap=0, color="ink" if k < 3 else "mutedtext")
        ink = PROTON if k < 3 else GREY
        for at, hz in marks:
            w = max(hz / 500 * abs(s.x(1) - s.x(2)), 0.0)
            if w > 0.05:
                c.rounded_rect(s.x(at) - w / 2, y - 0.4, s.x(at) + w / 2, y + 0.4, 0.02, color=ink, width=0.8, fill=tint(ink, 0.6))
            else:
                c.segment((s.x(at), y - 0.4), (s.x(at), y + 0.4), color=ink, width=1.3)
