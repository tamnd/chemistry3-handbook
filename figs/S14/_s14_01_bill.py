"""The bill of H2 + F2 -> 2 HF for a problem of S14, Chapter 1, and its solution."""

from _s14_01 import MARK, PRICE, PULL, PUSH, steps

BREAK, OUT = 6.17, 5.67                            # 4.52 + 1.65 from the price list, and what comes out
assert f"{PRICE['H-H']:.2f} {PRICE['F-F']:.2f}" == "4.52 1.65"
assert f"{2 * PRICE['H-F'] - PRICE['H-H'] - PRICE['F-F']:.2f}" == "5.67" and f"{(BREAK + OUT) / 2:.2f}" == "5.92"


def bill(c, made, one):
    """The steps with the two words of the gap: what the two new bonds give, and the price of one."""
    y, u, x, w, g = 1.95, 0.34, 2.4, 2.35, 0.4
    lv = steps(c, x, y, (("", BREAK, PUSH), ("", -BREAK - OUT, PULL)), u, w=w, gap=g)
    at = [y + u * v for v in lv]
    c.segment((0.3, y), (x, y), color="ink", width=1.0)
    c.path([(x, y), (9.9, y)], color="muted", width=0.6, dash="dashed")
    c.label((1.4, y), r"\mathrm{H_2 + F_2}", pos="above")
    c.text((x + w / 2, y), "break both", pos="below", color=PUSH)
    c.label((x + w / 2 + 0.1, (at[0] + at[1]) / 2), "+6.17", pos="right", color=PUSH)
    z = x + w + g
    c.text((z + w + 0.1, 3.75), "make 2 H--F", pos="right", color=PULL)
    c.label((z + w + 0.1, 3.2), made, pos="right", color=PULL)
    c.label((z + w + 0.1, 2.6), one, pos="right", color=PULL)
    c.label((z + w + 0.5, at[2]), r"2\ \mathrm{HF}", pos="right")
    c.arrow((z - 0.3, y), (z - 0.3, at[2]), color=MARK, width=1.5)
    c.text((z - 0.45, (y + at[2]) / 2 - 0.15), "5.67 eV come out", pos="left", color=MARK)
