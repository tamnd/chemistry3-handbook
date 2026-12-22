"""F3, Chapter 11, fig:man-votes. The votes of the six institutes as widths, with and without an extra scatter."""

from _f3_11 import IN, OUT, PCB, join, tint

from chb.figlib import FULL, figure


@figure("f3-11-votes", size=(FULL, 1.35), kind="graph",
        alt="One strip that is cut into six pieces. NIST has 40 of 100 votes, NRC 23, NMIJ 21, KRISS 7, NARL 5 and IRMM 3.")
def votes(c):
    shares = join(PCB)[3]
    width, x, total = 6.6, 0.0, 0
    for k, ((name, _, u), q) in enumerate(sorted(zip(PCB, shares, strict=True), key=lambda p: -p[1])):
        w = width * q
        color = OUT if k < 3 else IN
        c.polygon([(x, 0), (x + w, 0), (x + w, 0.55), (x, 0.55)], fill=tint(color, 0.6), color="white", width=1.2)
        total += round(100 * q)
        if q > 0.1:
            c.text((x + w / 2, 0.37), name, pos="center")
            c.text((x + w / 2, 0.15), f"u = {u:.2f}", pos="center", size="footnotesize")
        else:
            c.text((x + w / 2, 0.55), name, pos="above", gap=4 + 12 * (k % 2), size="footnotesize")
        c.text((x + w / 2, 0), str(round(100 * q)), pos="below", gap=4, color=color)
        x += w
    assert total in (99, 100, 101)
    c.text((width / 2, -0.42), "votes of 100", pos="center")
