"""M3, Chapter 13. Six solids on the scale of temperature divided by the melting point."""

from _m3 import BACK, CRACK, MAIN, MARK, METAL, PULL, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-how-hot-is-hot", size=(FULL, 2.7), kind="graph",
        alt="A horizontal scale from 0 to 1. The part from 0.35 to 1 is shaded and has the words: metals creep here. Six points: "
            "iron at 20 degrees Celsius at 0.16, aluminium at 100 degrees at 0.40, lead at 20 degrees at 0.49, nickel at 750 "
            "degrees at 0.59, a tungsten wire at 2500 degrees at 0.75 and ice at minus 10 degrees at 0.96.")
def views(c):
    page(c, FULL, 2.7)
    x0, w, y = 0.9, 11.6, 3.35
    S = lambda u: x0 + w * u
    rect(c, S(0.35), y - 0.45, S(1), y + 0.45, colour=None, width=0, fill=tint(CRACK, 0.8), layer=BACK)
    rect(c, S(0), y - 0.45, S(0.35), y + 0.45, colour=None, width=0, fill=tint(PULL, 0.88), layer=BACK)
    c.segment((S(0), y - 0.45), (S(1), y - 0.45), width=1.2)
    for k in range(11):
        c.segment((S(k / 10), y - 0.57), (S(k / 10), y - 0.45), width=0.9)
        if k % 2 == 0:
            words(c, S(k / 10), y - 0.85, f"{k / 10:g}")
    rows = (("iron", 293.15, 1811, "20 °C", 1), ("aluminium", 373.15, 933, "100 °C", 1), ("lead", 293.15, 601, "20 °C", -1), ("nickel", 1023.15, 1728, "750 °C", 1), ("tungsten", 2773.15, 3695, "2500 °C", -1), ("ice", 263.15, 273.15, "−10 °C", 1))
    want = (0.16, 0.40, 0.49, 0.59, 0.75, 0.96)
    for (n, t, m, s, up), v in zip(rows, want):
        assert round(t / m, 2) == v
        col = {"ice": PULL}.get(n, METAL)
        c.segment((S(t / m), y), (S(t / m), y + 0.75 if up > 0 else y - 1.3), color=col, width=1.0, layer=MAIN)
        c.circle((S(t / m), y), 0.13, fill=col, color="#ffffff", width=0.8, layer=MARK)
        words(c, S(t / m), y + 1.2 if up > 0 else y - 1.7, [rf"\textbf{{{n}}}", s])
    words(c, S(0.62), y + 2.35, "the shaded part, from 0.35: metals creep here", colour=CRACK)
    words(c, S(0.0), 0.35, "temperature divided by the melting point, both in kelvin", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
