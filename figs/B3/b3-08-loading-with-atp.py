"""B3, Chapter 8, fig:cdn-loading. The two steps in which an enzyme joins an amino acid to its transfer RNA, with the arrows of the electron pairs."""

from _b3 import EDGE, GREY, RNA, page, tint
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, atom, bond, curl
from _b3_08 import ink
from chb.figlib import FULL, figure

AMP, PP = "#1D4ED8", "#C2410C"


def tag(c, x, y, w, rows, colour):
    h = 0.42 * len(rows) + 0.25
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, fill=tint(colour, 0.85), color=colour, width=1.1)
    lines(c, x, y + 0.21 * (len(rows) - 1), rows, colour=colour)


def acyl(c, x, y):
    """The amino acid from its carboxylate carbon at (x, y) to the left."""
    bond(c, (x, y), (x - 0.85, y - 0.5))
    bond(c, (x - 0.85, y - 0.5), (x - 0.85, y - 1.25))
    bond(c, (x - 0.85, y - 0.5), (x - 1.5, y - 0.12))
    words(c, x - 0.85, y - 1.5, "NH3+" if False else "$\\mathrm{NH_3^+}$")
    words(c, x - 1.72, y, "R", colour=ink("F"))
    for d in (-0.06, 0.06):
        bond(c, (x + d, y + 0.05), (x + d, y + 0.75))
    atom(c, x, y + 0.98, "O")


@figure("b3-08-loading-with-atp", size=(FULL, 3.4), aspect="auto", kind="mechanism",
        alt="Two panels. In the first one the oxygen of the acid group attacks the first phosphorus atom of ATP, and two phosphates leave. In the second one the oxygen at the 3 prime end of the transfer RNA attacks the carbon of the acid group, and AMP leaves.")
def loading(c):
    page(c, FULL, 3.4)
    x0 = 0.06
    panel(c, x0, 0.1, x0 + 6.6, 8.5, GREY, 0.97)
    words(c, x0 + 3.3, 8.1, "step 1: make it active")
    x, y = x0 + 2.05, 5.1
    acyl(c, x, y)
    bond(c, (x, y), (x + 0.62, y - 0.36))
    o = (x + 0.8, y - 0.47)
    atom(c, *o, "O")
    words(c, o[0] + 0.14, o[1] + 0.27, "\u2212", colour=BRANCH)
    p = (x + 2.45, o[1])
    for q, name, side in (((p[0] - 0.45, p[1] + 0.95), "O", 2), ((p[0] + 0.45, p[1] + 0.95), "O", 1)):
        for d in ((-0.05, 0.05) if side == 2 else (0,)):
            bond(c, (p[0] + d, p[1]), (q[0] + d, q[1] - 0.12))
        atom(c, *q, name)
    words(c, p[0] + 0.68, p[1] + 1.15, "\u2212")
    bond(c, p, (p[0], p[1] - 0.85))
    atom(c, p[0], p[1] - 0.98, "O")
    bond(c, (p[0], p[1] - 1.15), (p[0], p[1] - 1.5))
    tag(c, p[0], p[1] - 1.8, 1.7, ["adenosine"], AMP)
    out = (p[0] + 0.85, p[1])
    bond(c, p, out)
    atom(c, *out, "O")
    bond(c, (out[0] + 0.17, out[1]), (out[0] + 0.4, out[1]))
    tag(c, out[0] + 0.68, out[1], 0.6, ["PP"], PP)
    atom(c, *p, "P", colour=PP)
    curl(c, (o[0] + 0.15, o[1] - 0.15), (p[0] - 0.2, p[1] - 0.12), -0.4)
    curl(c, (p[0] + 0.42, p[1] - 0.05), (out[0] + 0.02, out[1] - 0.22), -0.32)
    lines(c, x0 + 3.3, 1.3, ["the amino acid now hangs on AMP,", "and two phosphates (PP) are free"])
    x0 = 6.8
    panel(c, x0, 0.1, x0 + 6.6, 8.5, GREY, 0.97)
    words(c, x0 + 3.3, 8.1, "step 2: hand it over")
    x, y = x0 + 2.75, 5.5
    acyl(c, x, y)
    o = (x + 0.8, y - 0.47)
    bond(c, (x, y), o)
    atom(c, *o, "O")
    bond(c, (o[0] + 0.17, o[1]), (o[0] + 0.55, o[1]))
    tag(c, o[0] + 1.1, o[1], 1.1, ["AMP"], AMP)
    a = (x + 0.45, y - 2.3)
    atom(c, *a, "O")
    bond(c, (a[0] + 0.17, a[1]), (a[0] + 0.5, a[1]))
    atom(c, a[0] + 0.68, a[1], "H")
    bond(c, (a[0], a[1] - 0.17), (a[0], a[1] - 0.45))
    words(c, a[0] - 0.3, a[1] - 0.1, "3\u2032", "left", "mutedtext")
    tag(c, a[0], a[1] - 0.76, 3.6, ["end of the transfer RNA"], RNA)
    curl(c, (a[0] - 0.12, a[1] + 0.2), (x + 0.03, y - 0.14), 0.25)
    curl(c, (x + 0.42, y - 0.2), (o[0] + 0.1, o[1] + 0.24), 0.32)
    lines(c, x0 + 3.3, 1.3, ["the amino acid now hangs on the", "transfer RNA, and AMP is free"])
    _ = EDGE
