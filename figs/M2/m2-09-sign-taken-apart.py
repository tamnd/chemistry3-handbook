"""The sign of a defect taken apart: what, where, which charge. Three signs for practice."""

from _m2_defects import *


def frame(c, x0, y0, x1, y1, ink):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(ink, 0.93), color=ink, width=0.9)


@figure("m2-09-sign-taken-apart", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A large sign with the letter V, the lower index Na and the upper index of one stroke. Three boxes explain it: what is there, nothing; on whose place, that of sodium; "
            "which charge against the perfect crystal, one negative. Below, three more signs are read in the same way.")
def sign(c):
    page(c, FULL, 2.55)
    x, y = 3.0, 4.35
    c.text((x, y), r"$\mathrm{V}$", size="Huge")
    c.text((x + 0.42, y - 0.42), r"$\mathrm{Na}$", size="LARGE", pos="right", gap=0, color=POS)
    c.segment((x + 0.5, y + 0.22), (x + 0.62, y + 0.62), width=3.2, color=WRONG)
    for v, ink, head, rest, end in ((5.65, WRONG, "which charge?", "one negative (against perfect)", (x + 0.78, y + 0.48)), (4.35, "ink", "what?", "nothing: a vacancy", None),
                                    (3.05, POS, "on whose place?", "that of sodium", (x + 1.25, y - 0.42))):
        frame(c, 5.1, v - 0.48, 13.3, v + 0.48, "#4B5563" if ink == "ink" else ink)
        words(c, 5.3, v, head, "right", ink)
        words(c, 8.0, v, rest, "right")
        if end:
            c.segment((5.1, v), end, color=ink, width=0.9)
    c.segment((5.1, 4.35), (x + 0.35, 4.35), color="#4B5563", width=0.9)
    c.segment((0.3, 2.2), (13.3, 2.2), color="#D5D9DE", width=0.8)
    for k, (tex, a, b) in enumerate(((r"$\mathrm{Cl_{Cl}^{\times}}$", "a chloride ion at home;", "a cross: no charge"),
                                     (r"$\mathrm{Ag_{i}^{\bullet}}$", "silver between the places;", "a dot: one positive"),
                                     (r"$\mathrm{Ca_{Na}^{\bullet}}$", "calcium on a sodium place;", "a dot: 2 where 1 belongs"))):
        u = 0.3 + 4.42 * k
        c.text((u + 0.05, 1.5), tex, size="Large", pos="right", gap=0)
        words(c, u, 0.78, a, "right")
        words(c, u, 0.32, b, "right")
