"""I3, Chapter 4, Section 5: ethene on palladium and water. fig:hap-far-side, fig:hap-four-stations, fig:hap-label-table, fig:hap-near-far,
fig:hap-check-label."""

from _i3 import GIFT, METAL, OXYGEN, SHORE, bold, ce, curl, hook, page, panel, say
from _i3_held import ball, bond

from chb.figlib import FULL, figure, tint

COLOURS = "real"
HEAVY_WATER = ce("D2O")
MARKED_WATER = r"$\mathrm{H_2{}^{18}O}$"


def molecule(c, x, y, atoms, bonds, r=0.24, mark=()):
    """atoms: name -> (sign, dx, dy). bonds: (a, b, n). Names in mark have the colour of the first hydrogen atoms."""
    at = {k: (x + a, y + b) for k, (_, a, b) in atoms.items()}
    for a, b, *n in bonds:
        bond(c, at[a], at[b], n[0] if n else 1, width=1.6)
    for k, (sign, _, _) in atoms.items():
        ball(c, *at[k], sign, {"H": 0.2, "Pd": 0.36}.get(sign, r), own=GIFT if k in mark else None)
    return at


def pair(c, x, y, angle=0):
    """The two dots of a free pair."""
    for s in (-1, 1):
        dx, dy = (0.09 * s, 0) if not angle else (0, 0.09 * s)
        c.circle((x + dx, y + dy), 0.05, fill=OXYGEN, color=OXYGEN, width=0.5)


@figure("i3-04-water-from-the-far-side", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Left ethene lies on palladium, which is below. Water stands above. A curved arrow goes from its free pair to the left carbon atom, and one from the double bond "
            "to the palladium. Right the oxygen sits above on the left carbon atom, and the palladium below on the right one.")
def far(c):
    page(c, FULL, 2.5)
    x, y = 3.2, 2.75
    c.segment((x, y - 0.12), (x, 1.25), color=METAL, width=1.8)
    at = molecule(c, x, y, {"a": ("C", -0.75, 0), "b": ("C", 0.75, 0), "h": ("H", -1.45, 0.25), "i": ("H", -1.4, -0.35), "j": ("H", 1.45, 0.25), "k": ("H", 1.4, -0.35)},
                  (("a", "b", 2), ("a", "h"), ("a", "i"), ("b", "j"), ("b", "k")))
    ball(c, x, 1.0, "Pd", 0.36)
    molecule(c, x - 1.3, 5.0, {"o": ("O", 0, 0), "p": ("H", -0.55, 0.35), "q": ("H", 0.55, 0.35)}, (("o", "p"), ("o", "q")))
    pair(c, x - 1.3, 4.64)
    curl(c, (x - 1.25, 4.5), (at["a"][0] - 0.02, at["a"][1] + 0.3), -0.28, OXYGEN, 1.7)
    curl(c, (x + 0.2, y - 0.1), (x + 0.42, 1.15), 0.3, GIFT, 1.7)
    say(c, x + 1.0, 4.6, "the far face", pos="right", color="mutedtext")
    say(c, x + 1.0, 1.35, "the near face", pos="right", color="mutedtext")
    c.arrow((6.6, 2.75), (7.7, 2.75), color="ink", width=1.4)
    x = 10.2
    at = molecule(c, x, y, {"a": ("C", -0.75, 0), "b": ("C", 0.75, 0), "h": ("H", -1.45, -0.05), "i": ("H", -1.0, -0.68), "j": ("H", 1.45, 0.05), "k": ("H", 1.0, 0.68),
                            "o": ("O", -0.55, 1.2), "p": ("H", -1.1, 1.6), "q": ("H", 0.0, 1.6), "Pd": ("Pd", 0.55, -1.4)},
                  (("a", "b"), ("a", "h"), ("a", "i"), ("b", "j"), ("b", "k"), ("a", "o"), ("o", "p"), ("o", "q"), ("b", "Pd")))
    c.label((at["o"][0], at["o"][1] + 0.42), "+", pos="center", gap=0)
    say(c, x + 0.35, 4.55, "one proton leaves", pos="right", color="mutedtext")
    say(c, x + 0.35, 4.12, "the oxygen next", pos="right", color="mutedtext")
    say(c, x + 1.1, 1.35, r"$\eta^1$: a plain bond", pos="right")
    say(c, 3.2, 0.3, r"$\eta^2$: held by its double bond")
    say(c, 10.2, 0.3, "oxygen and palladium on two faces")


@figure("i3-04-four-stations-to-ethanal", size=(FULL, 2.35), aspect="auto", kind="mechanism",
        alt="Four stations. 1: ethene with four coloured hydrogen atoms on palladium. 2: a chain Pd, CH2, CH2, OH. 3: palladium on the carbon atom with OH, beside it CH3, all "
            "four coloured atoms still there. 4: ethanal, with all four on its carbon atoms.")
def stations(c):
    page(c, FULL, 2.35)
    four = ("h", "i", "j", "k")
    x = [1.72 + 3.34 * k for k in range(4)]
    for k, words in enumerate(("held", "water has come", "hydrogen has moved", "ethanal leaves")):
        panel(c, x[k] - 1.58, 0.1, x[k] + 1.58, 5.85, hue=SHORE)
        say(c, x[k], 5.5, words)
        say(c, x[k], 0.92, ("seen in relatives", "foretold", "foretold", "seen")[k], color="mutedtext", size="footnotesize")
    y = 3.4
    c.segment((x[0], y), (x[0], 2.0), color=METAL, width=1.8)
    molecule(c, x[0], y, {"a": ("C", -0.5, 0), "b": ("C", 0.5, 0), "h": ("H", -1.0, 0.45), "i": ("H", -1.0, -0.45), "j": ("H", 1.0, 0.45), "k": ("H", 1.0, -0.45)},
             (("a", "b", 2), ("a", "h"), ("a", "i"), ("b", "j"), ("b", "k")), mark=four)
    ball(c, x[0], 1.75, "Pd", 0.36)
    molecule(c, x[1], y, {"Pd": ("Pd", -0.5, -1.5), "a": ("C", -0.5, -0.1), "b": ("C", 0.5, 0.25), "o": ("O", 0.5, 1.2), "q": ("H", 1.0, 1.55), "h": ("H", -1.15, 0.05),
                          "i": ("H", -0.6, 0.6), "j": ("H", 1.15, 0.1), "k": ("H", 0.65, -0.45)},
             (("Pd", "a"), ("a", "b"), ("b", "o"), ("o", "q"), ("a", "h"), ("a", "i"), ("b", "j"), ("b", "k")), mark=four)
    molecule(c, x[2], y, {"Pd": ("Pd", 0.5, -1.5), "a": ("C", -0.5, -0.1), "b": ("C", 0.5, 0.0), "o": ("O", 0.5, 1.0), "q": ("H", 1.0, 1.4), "h": ("H", -1.15, 0.05),
                          "i": ("H", -0.6, 0.6), "j": ("H", 1.15, 0.0), "k": ("H", -0.65, -0.8)},
             (("Pd", "b"), ("a", "b"), ("b", "o"), ("o", "q"), ("a", "h"), ("a", "i"), ("b", "j"), ("a", "k")), mark=four)
    molecule(c, x[3], y, {"a": ("C", -0.5, -0.1), "b": ("C", 0.5, 0.0), "o": ("O", 0.75, 1.0), "h": ("H", -1.15, 0.05), "i": ("H", -0.6, 0.6), "j": ("H", 1.1, -0.35),
                          "k": ("H", -0.65, -0.8)}, (("a", "b"), ("b", "o", 2), ("a", "h"), ("a", "i"), ("b", "j"), ("a", "k")), mark=four)
    ball(c, x[3], 1.75, "Pd", 0.36)
    for k in range(3):
        c.arrow((x[k] + 1.6, 4.85), (x[k] + 1.76, 4.85), color="ink", width=1.4)
    say(c, x[0], 0.45, r"$\eta^2$")
    say(c, x[1], 0.45, ce("Pd-CH2-CH2-OH"))
    say(c, x[2], 0.45, ce("Pd-CH(OH)-CH3"))
    say(c, x[3], 0.45, ce("CH3-CHO"))


@figure("i3-04-label-in-label-out", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table with two experiments. C2D4 in H2O: the path on the metal foretells CD3CDO, the free enol foretells CHD2CDO, seen was CD3CDO. C2H4 in D2O: the path on "
            "the metal foretells CH3CHO, the free enol CH2DCHO, seen was CH3CHO.")
def labels(c):
    page(c, FULL, 2.1)
    xs = (1.65, 5.35, 8.75, 12.0)
    for x, a, b in zip(xs, ("what goes in", "the path on", "a free enol", "what was"), ("", "the metal foretells", "foretells", "seen"), strict=True):
        say(c, x, 4.95, bold(a))
        if b:
            say(c, x, 4.5, bold(b))
    rows = (("C2D4", "H2O", "CD3CDO", 48, "CHD2CDO", 47), ("C2H4", "D2O", "CH3CHO", 44, "CH2DCHO", 45))
    for k, (gas, water, one, m1, two, m2) in enumerate(rows):
        y = 3.2 - 1.8 * k
        c.segment((0.1, y + 0.9), (13.36, y + 0.9), color=SHORE, width=0.8)
        c.rounded_rect(4.0, y - 0.72, 6.7, y + 0.72, 0.1, color=None, fill=tint(GIFT, 0.9))
        c.rounded_rect(10.7, y - 0.72, 13.3, y + 0.72, 0.1, color=None, fill=tint(GIFT, 0.9))
        say(c, xs[0], y, ce(gas) + " in " + ce(water))
        for x, f, m in ((xs[1], one, m1), (xs[2], two, m2), (xs[3], one, m1)):
            say(c, x, y + 0.2, ce(f))
            say(c, x, y - 0.32, f"mass {m}", size="footnotesize", color="mutedtext")
        hook(c, 6.3, y + 0.22, 0.17)


@figure("i3-04-near-side-far-side", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Two panels. Near side: the water sits on the palladium and goes over to the ethene from below; the reading with little chloride and a little copper. Far side: the "
            "water comes from outside, from above; the reading with much chloride, or with no copper.")
def near(c):
    page(c, FULL, 2.7)
    for x0, title, rows, close in ((0.1, "the near side", ("little chloride and a little copper", "as in the plant"), True),
                                   (6.83, "the far side", ("much chloride", "or no copper at all"), False)):
        panel(c, x0, 0.1, x0 + 6.53, 6.7, title)
        x, y = x0 + 3.0, 3.75
        c.segment((x, y), (x, 2.3), color=METAL, width=1.8)
        if close:
            c.segment((x, 2.1), (x - 1.75, 2.1), color=METAL, width=1.8)
        at = molecule(c, x, y, {"a": ("C", -0.65, 0), "b": ("C", 0.65, 0)}, (("a", "b", 2),))
        ball(c, x, 2.1, "Pd", 0.36)
        w = (x - 1.75, 2.1) if close else (x - 1.5, 5.45)
        c.circle(w, 0.42, fill=tint(OXYGEN, 0.62), color=OXYGEN, width=1.1)
        say(c, *w, ce("H2O"), size="footnotesize")
        if close:
            curl(c, (w[0], w[1] + 0.5), (at["a"][0] - 0.3, at["a"][1] - 0.12), 0.22, OXYGEN, 1.7)
        else:
            curl(c, (w[0] + 0.45, w[1] - 0.15), (at["a"][0], at["a"][1] + 0.32), 0.22, OXYGEN, 1.7)
        say(c, x + 1.15, y, "ethene", pos="right")
        say(c, x0 + 3.26, 1.12, rows[0])
        say(c, x0 + 3.26, 0.6, rows[1], color="ink")


@figure("i3-04-check-follow-the-label", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Three cards. A: C2D4 in H2O. B: C2H4 in D2O. C: C2H4 in water with oxygen 18.")
def check_label(c):
    page(c, FULL, 1.5)
    for k, (word, gas, water, note) in enumerate((("A", "C2D4", ce("H2O"), "the mark is on the ethene"), ("B", "C2H4", HEAVY_WATER, "the mark is on the water"),
                                                  ("C", "C2H4", MARKED_WATER, "the mark is on the oxygen"))):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.15, 0.1, x + 2.15, 3.65)
        say(c, x - 1.85, 3.27, bold(word), pos="right")
        say(c, x, 2.35, ce(gas) + " in " + water, size="normalsize")
        say(c, x, 1.55, note, size="footnotesize", color="mutedtext")
        c.arrow((x - 1.3, 0.75), (x - 0.35, 0.75), color="ink", width=1.2)
        say(c, x + 0.6, 0.75, "ethanal: ?")
