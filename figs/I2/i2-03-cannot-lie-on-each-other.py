"""I2, Chapter 3, fig:cis-cannot-lie. The left hand laid on the right hand in two ways."""

from _i2_03 import LEFT, RIGHTHAND, bond, bow, metal, page, panel, polar, tint

from chb.figlib import FULL, figure

R = 1.75


def lay(c, o, left, right):
    """Six corners, seen along the axis: near ones N0, N1, N2 at 90, 210, 330 and far ones F0, F1, F2 at 150, 270, 30."""
    at = {**{f"N{k}": polar(o, R, 90 + 120 * k) for k in range(3)}, **{f"F{k}": polar(o, R, 150 + 120 * k) for k in range(3)}}
    for name, p in at.items():
        bond(c, o, p, 0.2, 0.2, width=2.0 if name[0] == "N" else 1.0, colour="ink" if name[0] == "N" else "#94A3B8")
    for pairs, hue, out, dash in ((left, LEFT, 0.5, "solid"), (right, RIGHTHAND, 0.26, "dashed")):
        for p, q in pairs:
            bow(c, at[p], at[q], o, out=out if abs(at[p][0] - at[q][0]) + abs(at[p][1] - at[q][1]) < 2.6 else out * 0.5, colour=hue, width=2.6, dash=dash,
                a=0.2, b=0.2)
    for name, p in at.items():
        c.circle(p, 0.21, fill="#94A3B8" if name[0] == "N" else tint("#94A3B8", 0.75), color="#475569", width=1.0)
    metal(c, o, "Co", r=0.28)


@figure("i2-03-cannot-lie-on-each-other", size=(FULL, 3.0), aspect="auto", kind="molecule-3d",
        alt="Two trials. In both the full blue blades of the left hand and the dashed amber blades of the right hand are drawn on the same six corners. In "
            "the first trial all atoms fit, but no blade lies on another. In the second trial one blade fits and the two others do not.")
def cannot_lie_on_each_other(c):
    page(c, FULL, 3.0)
    left = [("N0", "F0"), ("N1", "F1"), ("N2", "F2")]
    trials = (([("N0", "F2"), ("N1", "F0"), ("N2", "F1")], "the near atoms on the near atoms", "0 of 3 blades fit"),
              ([("N0", "F0"), ("N1", "N2"), ("F1", "F2")], "one blade on one blade", "1 of 3 blades fits"))
    for k, (right, words, result) in enumerate(trials):
        assert len(set(left) & set(right)) == k and sorted(sum(right, ())) == sorted(sum(left, ()))
        x = 3.4 + 6.66 * k
        panel(c, x - 3.27, 0.85, x + 3.27, 7.5, words)
        lay(c, (x, 4.45), left, right)
        c.text((x, 1.28), r"\strut " + result, gap=0)
    c.segment((1.9, 0.35), (2.8, 0.35), color=LEFT, width=2.6)
    c.text((2.95, 0.35), r"\strut blades of the left hand", pos="right", gap=0, color="mutedtext")
    c.segment((7.6, 0.35), (8.5, 0.35), color=RIGHTHAND, width=2.6, dash="dashed")
    c.text((8.65, 0.35), r"\strut blades of the right hand", pos="right", gap=0, color="mutedtext")
