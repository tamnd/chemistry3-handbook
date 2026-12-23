"""I1, Chapter 12, Section 2: the price that matched, and what the experiment of 1962 left open."""

import numpy as np
from _i1_12 import GASES, GOLD, MARK, PRICE, PUSH, TONE, WRONG, _data, ball, card, page, say

from chb.figlib import FULL, figure, tint

ROOM = _data.lattice(420) - _data.lattice(441)           # kJ/mol, the crystal with ions 5 % farther apart


@figure("i1-12-sixty-years-of-inert", size=(FULL, 2.35), kind="map",
        alt="A time line from 1890 to 1965. 1894: argon binds nothing. 1933: Pauling expects a fluoride of xenon, and Yost tries "
            "it without a result. 1962: Bartlett makes the first compound of xenon. Between 1933 and 1962 stands: hardly anybody "
            "tries.")
def sixty_years(c):
    page(c, FULL, 2.35)
    x = lambda t: 0.8 + (t - 1890) * 0.158                                                          # noqa: E731
    y = 1.35
    c.arrow((0.4, y), (13.1, y), width=1.6)
    for t in range(1890, 1961, 10):
        c.segment((x(t), y - 0.1), (x(t), y + 0.1), width=0.9)
        c.text((x(t), y - 0.12), str(t), pos="below", gap=2, size="footnotesize", color="muted")
    for t, x0, w, title, words, tone in ((1894, 0.4, 3.6, "1894", ("Rayleigh and Ramsay:", "argon binds nothing"), "#7C3AED"),
                                         (1933, 4.6, 4.5, "1933", ("Pauling expects a fluoride.", "Yost tries: no result"), PUSH),
                                         (1962, 9.6, 3.5, "1962", ("Bartlett: xenon", "forms a compound"), MARK)):
        card(c, x0, 3.35, x0 + w, 5.6, fill=tint(tone, 0.88), color=tone)
        c.text((x0 + 0.2, 5.25), title, pos="right", gap=0, size="small", color=tone)
        say(c, x0 + 0.2, 4.25, words, step=0.45)
        c.path([(x(t), y), (x(t), 2.6), (min(max(x(t), x0 + 0.4), x0 + w - 0.4), 3.35)], color=tone, width=1.1)
        c.circle((x(t), y), 0.14, fill=tone, color="ink", width=0.7)
    c.brace((x(1935), y + 0.25), (x(1960.5), y + 0.25), color="muted")
    c.text((x(1947.5), y + 0.5), "hardly anybody tries", pos="above", gap=2, size="footnotesize", color="muted")
    c.text((6.7, 0.3), "Faces are left out: we have no pictures that we may print.", size="footnotesize", color="muted")


@figure("i1-12-the-red-solid", size=(FULL, 2.55), kind="crystal",
        alt="Left, a flat drawing of a crystal: pairs of oxygen atoms with a plus sign stand between platinum atoms with six fluorine "
            "atoms and a minus sign, in turn like the squares of a chessboard. Right, one electron goes from the oxygen molecule "
            "to the platinum fluoride.")
def red_solid(c):
    page(c, FULL, 2.55)
    c.polygon([(0.35, 0.45), (6.95, 0.45), (6.95, 6.2), (0.35, 6.2)], fill="#F7DDD8", color="muted", width=0.8)

    def big(x, y, k):
        for a in range(4):
            t = np.radians(45 + 90 * a)
            u, v = x + 0.62 * k * np.cos(t), y + 0.62 * k * np.sin(t)
            c.segment((x, y), (u, v), width=1.2, color="muted")
            ball(c, u, v, "F", 0.25 * k, show="none")
        ball(c, x, y, "F", 0.27 * k, show="none")
        ball(c, x + 0.1 * k, y + 0.1 * k, "Pt", 0.3 * k, show="none")

    def small(x, y, k):
        ball(c, x - 0.22 * k, y - 0.08 * k, "O", 0.27 * k, show="none")
        ball(c, x + 0.22 * k, y + 0.08 * k, "O", 0.27 * k, show="none")

    for i in range(4):
        for j in range(4):
            x, y = 1.2 + 1.63 * i, 1.2 + 1.42 * j
            if (i + j) % 2:
                small(x, y, 0.85)
                c.label((x + 0.42, y + 0.42), "+", pos="center", size="small", color=WRONG)
            else:
                big(x, y, 0.85)
                c.label((x, y - 0.62), "-", pos="center", size="small", color="#1D4ED8")
    small(8.9, 4.4, 1.3)
    big(11.6, 4.4, 1.3)
    c.path([(8.95, 5.0), (9.5, 5.55), (10.4, 5.6), (11.0, 5.25)], arrow="->", smooth=True, color=MARK, width=1.8)
    c.text((10.1, 5.65), "one electron", pos="above", gap=3, size="footnotesize", color=MARK)
    c.label((8.9, 3.2), r"\mathrm{O_2^+}", pos="center", size="normalsize")
    c.label((11.6, 3.2), r"\mathrm{PtF_6^-}", pos="center", size="normalsize")
    say(c, 10.2, 1.9, ("The platinum fluoride has paid", "the price of an electron of oxygen:", "12.07 eV"), pos="center", step=0.45)


@figure("i1-12-two-numbers-that-match", size=(FULL, 2.55), kind="graph",
        alt="Seven bars for the price of the first electron in kilojoules per mole: helium 2372, neon 2081, argon 1521, krypton "
            "1351, xenon 1170, radon 1037, and the oxygen molecule 1165. A dashed line at the end of the bar of oxygen meets the "
            "end of the bar of xenon.")
def two_numbers(c):
    page(c, FULL, 2.55)
    k, x0, y0 = 0.00435, 1.9, 5.95
    rows = [(rf"\mathrm{{{s}}}", PRICE[s], TONE[s], "") for s in GASES] + [(r"\mathrm{O_2}", PRICE["O2"], TONE["O2"], "")]
    c.segment((x0, y0 + 0.4), (x0, y0 - 7 * 0.72 + 0.3), width=1.1)
    x = x0 + k * PRICE["O2"]
    for i, (label, value, tone, _) in enumerate(rows):
        y = y0 - 0.72 * i
        c.label((x0 - 0.15, y), label, pos="left", gap=0, size="footnotesize")
        c.polygon([(x0, y - 0.23), (x0 + k * value, y - 0.23), (x0 + k * value, y + 0.23), (x0, y + 0.23)], fill=tint(tone, 0.35), color=tone, width=0.9)
        c.text((max(x0 + k * value, x), y), f"{value:.0f}", pos="right", gap=4, size="footnotesize")
    c.segment((x, y0 + 0.4), (x, 0.95), color=WRONG, width=1.5, dash="dashed")
    c.text((x, 0.9), "already paid by the platinum fluoride", pos="below", gap=1, size="footnotesize", color=WRONG)
    c.text((13.1, 0.95), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
    y = y0 - 4 * 0.72
    card(c, x + 1.15, y - 0.27, x + 5.0, y + 0.27, fill=tint(GOLD, 0.7), color=GOLD)
    c.text((x + 3.08, y), "only 5.8 more than oxygen", size="footnotesize")


@figure("i1-12-what-it-does-not-prove", size=(FULL, 2.4), kind="drawing",
        alt="Three cards. First: xenon forms a compound; two gases became a solid; beyond doubt. Second: the solid is one pure salt of Xe "
            "plus and PtF6 minus; that was the picture of 1962; later work found XeF plus in it. Third: every noble gas forms "
            "compounds; the experiment says nothing about it.")
def not_prove(c):
    page(c, FULL, 2.4)
    rows = (("Xenon forms a compound.", ("Two gases became a solid", "that has both in it."), "beyond doubt", MARK),
            ("The solid is one pure salt.", ("It was the picture of 1962.", "Later, XeF$^+$ was found in it."), "not so", WRONG),
            ("All six form compounds.", ("Only xenon was in the vessel.",), "not asked", "#6B7280"))
    for i, (head, why, end, tone) in enumerate(rows):
        y = 5.05 - 1.95 * i
        card(c, 0.3, y - 0.8, 13.1, y + 0.8, fill=tint(tone, 0.9), color=tone, width=1.1)
        c.text((0.6, y), f"{i + 1}", pos="right", gap=0, size="large", color=tone)
        c.text((1.25, y), head, pos="right", gap=0, size="small")
        say(c, 5.95, y, why, step=0.45)
        card(c, 10.75, y - 0.32, 12.95, y + 0.32, fill="white", color=tone)
        c.text((11.85, y), end, size="footnotesize", color=tone)


def balls_with_shell(c, x, y, s, r, tone):
    c.circle((x, y), r, fill=tint(tone, 0.86), color=tone, width=1.3)
    for a in range(8):
        t = np.radians(22.5 + 45 * a)
        c.circle((x + r * np.cos(t), y + r * np.sin(t)), 0.055, fill="ink", color=None)
    c.label((x, y), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")


@figure("i1-12-misconception-full-so-dead", size=(FULL, 2.6), kind="drawing",
        alt="Left, crossed out: neon, argon, krypton and xenon as four equal closed walls with the words full, so dead. Right: the "
            "same four with the price of an electron as a bar, 2081, 1521, 1351 and 1170 kilojoules per mole, and beside xenon "
            "the oxygen molecule with 1165.")
def full_so_dead(c):
    page(c, FULL, 2.6)
    card(c, 0.25, 0.3, 5.15, 6.35, fill="#FDF2F4", color=WRONG, width=1.1)
    card(c, 5.45, 0.3, 13.2, 6.35, fill="#F0F8F7", color=MARK, width=1.1)
    c.text((2.7, 5.95), "wrong: full, so dead", size="footnotesize", color=WRONG)
    c.text((9.3, 5.95), "right: full, with a price", size="footnotesize", color=MARK)
    for (x, y), s in zip(((1.5, 4.4), (3.9, 4.4), (1.5, 2.0), (3.9, 2.0)), ("Ne", "Ar", "Kr", "Xe"), strict=True):
        balls_with_shell(c, x, y, s, 0.72, "#6B7280")
        c.circle((x, y), 0.88, color="ink", width=2.2)
    for s in (-1, 1):
        c.segment((2.42, 3.2 - 0.28 * s), (2.98, 3.2 + 0.28 * s), color=WRONG, width=3.0)
    k, y0 = 0.00185, 1.15
    c.segment((5.7, y0), (13.0, y0), width=1.0)
    for i, s in enumerate(("Ne", "Ar", "Kr", "Xe", "O2")):
        x = 6.5 + 1.42 * i
        h = k * PRICE[s]
        c.polygon([(x - 0.45, y0), (x + 0.45, y0), (x + 0.45, y0 + h), (x - 0.45, y0 + h)], fill=tint(TONE[s], 0.45), color=TONE[s], width=1.0)
        c.text((x, y0 + h), f"{PRICE[s]:.0f}", pos="above", gap=3, size="footnotesize")
        c.label((x, y0), r"\mathrm{O_2}" if s == "O2" else rf"\mathrm{{{s}}}", pos="below", gap=4, size="footnotesize")
    c.text((13.0, 5.35), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
    c.segment((10.1, y0 + k * PRICE["O2"]), (12.85, y0 + k * PRICE["O2"]), color=WRONG, dash="dashed", width=1.2)


@figure("i1-12-check-bet-with-krypton", size=(0.9 * FULL, 2.1), kind="graph",
        alt="Three bars for how much higher the way with a gas ends than the way with oxygen: xenon 29, krypton 209, argon 379 "
            "kilojoules per mole. Each bar has a small dark part for the wider crystal, 23, and a light part for the electron.")
def check_krypton(c):
    w = 0.9 * FULL
    page(c, w, 2.1)
    x0, k = 1.7, 0.0225
    c.segment((x0, 4.75), (x0, 1.3), width=1.2)
    for i, (s, name, shown) in enumerate((("Xe", "xenon", 29), ("Kr", "krypton", 209), ("Ar", "argon", 379))):
        y = 4.3 - 1.15 * i
        more = PRICE[s] - PRICE["O2"]
        assert abs(more + ROOM - shown) < 0.6
        for a, b, pale in ((0, ROOM, 0.1), (ROOM, ROOM + more, 0.6)):
            c.polygon([(x0 + k * a, y - 0.3), (x0 + k * b, y - 0.3), (x0 + k * b, y + 0.3), (x0 + k * a, y + 0.3)], fill=tint(TONE[s], pale),
                      color=TONE[s], width=0.9)
        c.text((x0 - 0.15, y), name, pos="left", gap=0, size="footnotesize")
        c.text((x0 + k * shown, y), f"+{shown}", pos="right", gap=4, size="footnotesize")
    c.segment((x0, 4.95), (x0, 0.95), color=TONE["O2"], width=1.4)
    c.text((x0 + 0.05, 5.1), "the way with oxygen", pos="right", gap=0, size="footnotesize", color=TONE["O2"])
    c.text((x0 + 0.1, 0.95), "dark: the wider crystal, 23", pos="right", gap=2, size="footnotesize", color="muted")
    c.text((x0 + 0.1, 0.5), "light: the dearer electron", pos="right", gap=2, size="footnotesize", color="muted")
    c.text((11.9, 0.95), "kJ/mol", pos="left", gap=0, size="footnotesize", color="muted")
