"""I1, Chapter 12, Section 6 and the summary: the page of the bet, the bars of the prices, and the family on one page."""

from _i1_12 import GOLD, MARK, PRICE, TONE, WRONG, ball, card, page, say

from chb.figlib import FULL, figure, tint


@figure("i1-12-milestone-paper-of-1962", size=(FULL, 2.7), kind="drawing",
        alt="A drawn card with the title of the note of 1962 and its argument in four lines: oxygen gives an electron to platinum "
            "fluoride; this costs 12.07 electron volts; xenon asks 12.13; so xenon should give one too. At the right a stamp: June "
            "1962, one page.")
def paper(c):
    page(c, FULL, 2.7)
    c.polygon([(0.75, 0.2), (12.95, 0.2), (12.95, 6.35), (0.75, 6.35)], fill="#E5DCC8", color=None)
    c.polygon([(0.5, 0.4), (12.7, 0.4), (12.7, 6.55), (0.5, 6.55)], fill="#FDF8EC", color="ink", width=1.1)
    c.text((1.0, 6.0), "Neil Bartlett, 1962", pos="right", gap=0, size="small")
    c.text((1.0, 5.45), "Xenon and a fluoride of platinum", pos="right", gap=0, size="footnotesize", color="muted")
    c.segment((1.0, 5.1), (12.2, 5.1), width=0.8)
    rows = ("Oxygen gives an electron to this fluoride. A red solid shows it.", "To take an electron from oxygen costs 12.07 eV.",
            "To take one from xenon costs 12.13 eV. That is nearly the same.", "So xenon should do it too. It did: a yellow solid.")
    for i, w in enumerate(rows):
        y = 4.45 - 1.05 * i
        c.circle((1.35, y), 0.3, fill=tint(GOLD, 0.5), color=GOLD, width=1.0)
        c.text((1.35, y), str(i + 1), size="footnotesize")
        c.text((1.95, y), w, pos="right", gap=0, size="footnotesize")
    card(c, 9.9, 5.3, 12.2, 6.3, fill="white", color=MARK, width=1.3)
    say(c, 11.05, 5.8, ("June 1962", "a short note"), pos="center", color=MARK, step=0.4)


@figure("i1-12-data-seven-numbers", size=(FULL, 2.7), kind="graph",
        alt="Seven upright bars of the ionization energies in kilojoules per mole, in order of height: helium 2372, neon 2081, "
            "argon 1521, krypton 1351, xenon 1170, the oxygen molecule 1165, radon 1037. A dashed line runs across at the height of oxygen, and "
            "the bar of xenon ends 5.8 above it.")
def seven(c):
    page(c, FULL, 2.7)
    k, y0 = 0.0021, 0.95
    c.arrow((1.5, y0), (1.5, 6.6), width=1.1)
    c.segment((1.5, y0), (13.1, y0), width=1.1)
    for v in (0, 500, 1000, 1500, 2000, 2500):
        c.segment((1.4, y0 + k * v), (1.5, y0 + k * v), width=0.9)
        c.text((1.38, y0 + k * v), f"{v:,}" if v >= 10000 else str(v), pos="left", gap=1, size="footnotesize")
    c.text((13.1, 6.55), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
    for i, s in enumerate(("He", "Ne", "Ar", "Kr", "Xe", "O2", "Rn")):
        x = 2.5 + 1.55 * i
        h = k * PRICE[s]
        c.polygon([(x - 0.48, y0), (x + 0.48, y0), (x + 0.48, y0 + h), (x - 0.48, y0 + h)], fill=tint(TONE[s], 0.45), color=TONE[s], width=1.0)
        c.text((x, y0 + h), f"{PRICE[s]:.0f}", pos="below" if s == "Rn" else "above", gap=3, size="footnotesize")
        c.label((x, y0), r"\mathrm{O_2}" if s == "O2" else rf"\mathrm{{{s}}}", pos="below", gap=4, size="small")
    y = y0 + k * PRICE["O2"]
    c.segment((1.5, y), (13.1, y), color=WRONG, dash="dashed", width=1.4)
    card(c, 7.75, 4.75, 12.1, 5.35, fill=tint(GOLD, 0.7), color=GOLD)
    c.text((9.92, 5.05), "xenon: 5.8 above oxygen", size="footnotesize")
    c.segment((9.0, 4.75), (8.72, 4.0), color=GOLD, width=1.2)


@figure("i1-12-summary-noble-gases", size=(FULL, 3.0), kind="drawing",
        alt="A table of the six noble gases with the price of the first electron as a bar, compounds with fluorine, source and use. Helium: "
            "none, from uranium and thorium in rock, cold magnets. Neon: none, from the air, red lamps. Argon: HArF in frozen argon, "
            "from potassium in rock, welding. Krypton: KrF2, from the air, windows. Xenon: XeF2, XeF4, XeF6, from the air, white "
            "lamps. Radon: a fluoride, from radium in the ground, no job.")
def summary(c):
    page(c, FULL, 3.0)
    rows = (("He", "none", "uranium, thorium", "cold magnets"), ("Ne", "none", "the air", "red lamps"),
            ("Ar", "HArF", "potassium in rock", "welding"), ("Kr", "KrF$_2$", "the air", "windows"),
            ("Xe", "XeF$_2$, XeF$_4$, XeF$_6$", "the air", "white lamps"), ("Rn", "one was reported", "radium in the ground", "no job"))
    y0, h, k = 6.05, 0.98, 0.00093
    for x, w in ((1.45, "price (kJ/mol)"), (4.75, "with fluorine"), (7.55, "comes from"), (10.85, "good for")):
        c.text((x, 6.95), w, pos="right", gap=0, size="footnotesize", color="muted")
    for i, (s, found, source, use) in enumerate(rows):
        y = y0 - h * i
        if i % 2 == 0:
            c.polygon([(0.2, y - h / 2), (13.25, y - h / 2), (13.25, y + h / 2), (0.2, y + h / 2)], fill="#F5F6F8", color=None)
        ball(c, 0.8, y, s, 0.36)
        c.polygon([(1.45, y - 0.2), (1.45 + k * PRICE[s], y - 0.2), (1.45 + k * PRICE[s], y + 0.2), (1.45, y + 0.2)], fill=tint(TONE[s], 0.35),
                  color=TONE[s], width=0.8)
        c.text((1.45 + k * max(PRICE[s], PRICE["O2"]), y), f"{PRICE[s]:.0f}", pos="right", gap=3, size="footnotesize")
        for x, w in ((4.75, found), (7.55, source), (10.85, use)):
            c.text((x, y), w, pos="right", gap=0, size="footnotesize")
    x = 1.45 + k * PRICE["O2"]
    c.segment((x, 6.6), (x, 0.6), color=WRONG, dash="dashed", width=1.2)
    c.text((x, 0.55), "oxygen molecule", pos="below", gap=1, size="scriptsize", color=WRONG)
