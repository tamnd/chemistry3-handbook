"""O3, Chapter 4, fig:sup-build. From one mixture in a trap to a chain that is fastened at one end. The heights are a drawing without numbers."""

from _o3_04 import GAS, GREY, IN, OUT, charge, gas, page, tint, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o3-04-how-the-gas-ladder-is-built", size=(FULL, H), kind="graph",
        alt="Three steps. In a trap an anion A and an acid HB pass a proton back and forth. Two bars show how much of each anion is there in the end. A chain of rungs with "
            "arrows from pair to pair ends in a rung that is fastened: HCl, 1395 kJ/mol.")
def build(c):
    page(c, FULL, H)
    for x, n, t in ((2.2, 1, "one trap, one proton"), (6.55, 2, "who is there in the end?"), (11.1, 3, "a chain of pairs")):
        words(c, x, 6.55, f"{n}. {t}")
    c.rounded_rect(0.35, 1.7, 4.05, 5.9, 0.5, color=GREY, width=1.6)
    for x, y, t, ink, minus in ((1.25, 4.9, r"$\mathrm{A}$", IN, True), (3.05, 4.9, r"$\mathrm{HB}$", OUT, False), (1.25, 2.6, r"$\mathrm{HA}$", IN, False),
                                (3.05, 2.6, r"$\mathrm{B}$", OUT, True)):
        c.circle((x, y), 0.42, fill=tint(ink, 0.82), color=ink, width=0.9)
        words(c, x, y, t)
        if minus:
            charge(c, x + 0.42, y + 0.4)
    words(c, 2.15, 4.9, "$+$")
    words(c, 2.15, 2.6, "$+$")
    c.arrow((2.05, 4.3), (2.05, 3.2), color="ink", width=1.0)
    c.arrow((2.25, 3.2), (2.25, 4.3), color="ink", width=1.0)
    words(c, 2.2, 1.2, "low pressure, no solvent", "mutedtext")
    c.segment((5.0, 1.7), (8.1, 1.7), color="ink", width=0.9)
    for x, h, t, ink in ((5.7, 3.4, r"$\mathrm{A}$", IN), (7.3, 1.1, r"$\mathrm{B}$", OUT)):
        c.polygon([(x - 0.4, 1.7), (x + 0.4, 1.7), (x + 0.4, 1.7 + h), (x - 0.4, 1.7 + h)], fill=tint(ink, 0.6), color=ink, width=0.8)
        words(c, x - 0.12, 1.25, t)
        charge(c, x + 0.2, 1.38, r=0.12, width=0.8)
    words(c, 6.55, 0.7, "HA is the better acid", "mutedtext")
    x0, ys = 9.5, (1.6, 2.45, 3.05, 4.1, 4.85, 5.75)
    for k, y in enumerate(ys):
        c.segment((x0, y), (x0 + 1.5, y), color=GAS, width=1.6)
        if k:
            x = x0 + (0.45 if k % 2 else 1.05)
            c.arrow((x, ys[k - 1] + 0.04), (x, y - 0.04), both=True, color="ink", width=0.8)
    c.polygon([(x0 - 0.35, 1.25), (x0 + 1.85, 1.25), (x0 + 1.85, 1.55), (x0 - 0.35, 1.55)], fill=tint(GREY, 0.6), color=None)
    words(c, x0 + 2.0, 1.8, "HCl", pos="right")
    words(c, x0 + 2.0, 1.35, f"{gas('hydrogen chloride')[0]:.0f}", pos="right")
    words(c, x0 + 0.75, 0.85, "fastened here", "mutedtext")
    words(c, x0 + 1.7, 4.45, "difference", "mutedtext", "right")
    words(c, x0 + 1.7, 4.0, "by difference", "mutedtext", "right")
