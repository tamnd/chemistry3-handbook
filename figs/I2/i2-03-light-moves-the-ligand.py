"""I2, Chapter 3, fig:cis-light-moves. The nitrite of records 2100829 and 2100830, in the plane of the nitro group."""

from _i2_03 import ELEMENT, bond, metal, page, panel, rows, tint

from chb.figlib import FULL, figure

SCALE = 0.0125
R = 0.25


@figure("i2-03-light-moves-the-ligand", size=(FULL, 2.95), aspect="auto", kind="crystal",
        alt="Two panels. Before the lamp there is a cobalt with a nitrogen above it and two oxygen atoms further up, left and right. After 40 minutes the same picture "
            "stands there, and on top of it a second one in broken lines: an oxygen at the place of the nitrogen, a nitrogen bent to the left, and an oxygen "
            "high above.")
def light_moves_the_ligand(c):
    page(c, FULL, 2.95)
    old = {name: p for _, name, _, p in rows("2100829")}
    o1 = max((p for e, name, _, p in rows("2100829") if name == "O(1)"), key=lambda p: p[0])
    s = (o1[0] ** 2 + o1[2] ** 2) ** 0.5
    u = (o1[0] / s, o1[2] / s)

    def flat(o, p):
        return o[0] + SCALE * (p[0] * u[0] + p[2] * u[1]), o[1] + SCALE * p[1]

    for k, (record, words) in enumerate((("2100829", "before the lamp"), ("2100830", "after 40 minutes of light"))):
        x, o = 3.4 + 6.66 * k, (3.4 + 6.66 * k - (0.0 if k == 0 else 1.0), 1.65)
        panel(c, x - 3.27, 0.1, x + 3.27, 7.4)
        c.text((x, 0.6), r"\strut " + words, gap=0)
        parts = [(e, name, flat(o, p)) for e, name, part, p in rows(record) if part in ("nitro", "nitrito")]
        hold = next(p for e, name, p in parts if name == "N(4)")
        bond(c, o, hold, 0.36, R, width=2.0)
        for e, name, p in parts:
            if name == "O(1)":
                bond(c, hold, p, R, R, width=1.5)
                c.circle(p, R, fill=tint(ELEMENT[e], 0.7), color=ELEMENT[e], width=1.1)
                c.text(p, r"\strut O", gap=0, size="footnotesize")
        if k:
            n5, o3 = (next(p for _, name, p in parts if name == z) for z in ("N(5)", "O(3)"))
            for p, q in ((hold, n5), (n5, o3)):
                bond(c, p, q, R, R, width=1.4, dash="dashed", colour="#B91C1C")
            for p, e in ((n5, "N"), (o3, "O")):
                c.circle(p, R, fill="white", color="#B91C1C", width=1.3, dash="dashed")
                c.text(p, r"\strut " + e, gap=0, size="footnotesize")
            c.circle(hold, R, fill="white", color="#B91C1C", width=1.3)
            c.text((hold[0] + 0.42, hold[1] - 0.1), r"\strut N or O", pos="right", gap=0)
            c.segment((o[0] + 1.75, 5.55), (o[0] + 2.35, 5.55), color="ink", width=1.5)
            c.text((o[0] + 2.45, 5.55), r"\strut most ions", pos="right", gap=0)
            c.segment((o[0] + 1.75, 6.15), (o[0] + 2.35, 6.15), color="#B91C1C", width=1.4, dash="dashed")
            c.text((o[0] + 2.45, 6.15), r"\strut some ions", pos="right", gap=0)
        else:
            c.circle(hold, R, fill=tint(ELEMENT["N"], 0.7), color=ELEMENT["N"], width=1.1)
            c.text(hold, r"\strut N", gap=0, size="footnotesize")
        metal(c, o, "Co", r=0.36)
    assert old["N(4)"][1] == 192.6
