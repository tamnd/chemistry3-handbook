"""O3, Chapter 6: errors lean together."""

from _o3_06 import GREY, IN, NITRO, OUT, PLAIN, Eyring, axes, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-errors-lean-together", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A plane with the enthalpy of activation to the right and the entropy of activation upward. Two long thin ellipses lean to the "
            "right: the nitro ester at 50.0 and minus 89, the plain ester at 58.8 and minus 96. A dashed box stands round each of them, "
            "and most of the box is empty.")
def errors_lean_together(c):
    page(c, FULL, 2.75)
    at = axes(c, (1.6, 9.4, 1.2, 5.95), (47, 62.5), (-105, -80), [48, 52, 56, 60], [-100, -90, -80],
              "$\\Delta H^\\ddagger$, kJ/mol", "$\\Delta S^\\ddagger$, J/(mol K)")
    for data, colour, name, place in ((NITRO, OUT, "nitro ester", (53.6, -87.5)), (PLAIN, IN, "plain ester", (54.8, -97.8))):
        e = Eyring(data)
        pts, (a, b) = e.ellipse()
        c.path([at(e.dh - a, e.ds - b), at(e.dh + a, e.ds - b), at(e.dh + a, e.ds + b), at(e.dh - a, e.ds + b)], closed=True, color=colour, width=0.8, dash="dashed")
        c.path([at(*p) for p in pts], closed=True, fill=tint(colour, 0.6), color=colour, width=1.0)
        words(c, *at(*place), name, colour)
        assert (round(a, 2), round(b, 1)) == (1.05, 3.6), (a, b)
    c.arrow(at(60.7, -103.4), at(62.3, -104.5), color=GREY, width=0.9)
    lines(c, 9.75, 4.6, ["ellipse: nine of ten", "results lie inside"], pos="right")
    lines(c, 9.75, 3.3, ["box: what the two", "errors would allow", "one by one"], "mutedtext", "right")
    lines(c, 9.75, 1.75, ["far out this way:", "plain ester with acid,", "81.0 and $-107$"], "mutedtext", "right")
