"""I3, Chapter 5, one carbon with two lines. fig:mca-fischer, fig:mca-halfway, fig:mca-base-goes, fig:mca-schrock, fig:mca-families, fig:mca-two-counts,
fig:mca-leans, fig:mca-check-family."""

from _i3 import EDGE, GIFT, METAL, OTHER, OXYGEN, PHOSPHINE, SHORE, bold, curl, page, panel, say
from _i3_alkyl import STICK, at, carbon, group, hs, hydrogen, line, metal, polar

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def phenyl(c, a, angle, r=0.5):
    """A ring of benzene that hangs with one corner on a, in the direction angle. Draw the word at a afterwards."""
    o = polar(a, angle, 0.62 + r)
    pts = [polar(o, angle + 180 + 60 * n, r) for n in range(6)]
    line(c, a, pts[0])
    for n in range(6):
        line(c, pts[n], pts[(n + 1) % 6], width=1.6)
    c.circle(o, 0.58 * r, fill=None, color=STICK, width=1.2)


def fischer(c, m, left="Cr", double=True, charge=False, five=True, r=0.4):
    """Chromium, the carbene carbon, the methoxy group and the ring. Gives the carbon and the oxygen."""
    a = at(m, 1.5, 0)
    o = polar(a, 55, 0.95)
    end = at(o, 0.95, 0.2)
    line(c, m, a, 2 if double else 1)
    line(c, a, o, 1 if double else 2)
    line(c, o, end)
    phenyl(c, a, -55)
    metal(c, m, left, r=r)
    group(c, a, "C", w=0.36)
    group(c, o, "O", OXYGEN, w=0.38)
    group(c, end, "CH_3")
    if five:
        c.label(at(m, -0.5, 0), r"\mathrm{(CO)_5}", pos="left", gap=0)
    return a, o


@figure("i3-05-fischer-carbene", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Two drawings of one molecule with a double arrow between them. Left Cr(CO)5 has a double line to a carbon with OCH3 and a ring of benzene. Right the line to chromium is "
            "single, the line to oxygen is double, chromium has a minus and oxygen a plus.")
def fischer_two(c):
    page(c, FULL, 2.3)
    for k in range(2):
        x = 0.1 + 6.95 * k
        m = (x + 1.75, 3.25)
        a, o = fischer(c, m, double=k == 0)
        if k:
            c.circle(at(m, 0.02, 0.68), 0.17, fill="white", color=GIFT, width=1.1)
            c.label(at(m, 0.02, 0.68), "-", pos="center", gap=0, size="small", color=GIFT)
            c.circle(at(o, -0.12, 0.42), 0.17, fill="white", color=OTHER, width=1.1)
            c.label(at(o, -0.12, 0.42), "+", pos="center", gap=0, size="small", color=OTHER)
        say(c, x + 3.05, 0.95, ("the metal shares two pairs", "the oxygen shares its second pair")[k], size="small")
        say(c, x + 3.05, 0.5, ("with the carbon", "with the carbon")[k], size="small")
    c.arrow((6.7, 3.25), (7.25, 3.25), color="ink", width=1.4)
    c.arrow((6.7, 3.25), (6.15, 3.25), color="ink", width=1.4)


@figure("i3-05-halfway-distances", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two rulers in pm. Upper one, chromium to carbon: 221 for a single bond, foretold, 204 in the carbene, 187 to carbon monoxide. Lower one, carbon to oxygen: 143 in ether, "
            "133 in the carbene, 123 in acetone. In both the carbene stands in the middle.")
def halfway(c):
    page(c, FULL, 2.6)
    for y, name, big, mid, low, words in ((4.3, "Cr to C", 221, 204, 187, ("a single bond", "the carbene", "carbon monoxide")),
                                          (1.55, "C to O", 143, 133, 123, ("single, in ether", "the carbene", "double, in acetone"))):
        x = lambda v, big=big, low=low: 3.4 + (big - v) * 8.2 / (big - low)
        say(c, 0.2, y + 0.2, bold(name), pos="right")
        say(c, 0.2, y - 0.25, "in pm", pos="right", size="small", color="mutedtext")
        c.segment((x(big) - 0.5, y), (x(low) + 0.5, y), color="ink", width=1.1)
        for v, w in zip((big, mid, low), words, strict=True):
            on = v == mid
            c.circle((x(v), y), 0.17 if on else 0.13, fill=OTHER if on else "white" if v == 221 else tint(METAL, 0.4), color=OTHER if on else METAL, width=1.3)
            say(c, x(v), y + 0.5, bold(str(v)) if on else str(v))
            say(c, x(v), y - 0.5, w, size="small", color=OTHER if on else "ink")
        if big == 221:
            say(c, x(big), y - 0.92, "foretold", size="small", color="mutedtext")
        c.segment((7.5, y + 0.85), (7.5, y + 1.25), color=OTHER, width=1.0)
        say(c, 7.5, y + 1.5, "halfway", size="small", color=OTHER)


@figure("i3-05-where-a-base-goes", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Left, the carbene of chromium with a partner that has a free pair; a bent arrow goes from the pair to the carbon, and a second one from the double line to chromium. "
            "Right, the same picture with an oxygen atom in the place of chromium with its five carbon monoxide: an ester.")
def base(c):
    page(c, FULL, 2.5)
    panel(c, 0.1, 0.1, 6.6, 6.25, "a Fischer carbene")
    panel(c, 6.85, 0.1, 13.35, 6.25, "an ester")
    for k in range(2):
        x = 0.1 + 6.75 * k
        m = (x + 1.95, 2.55)
        if k:
            a = at(m, 1.5, 0)
            o = polar(a, 55, 0.95)
            line(c, m, a, 2)
            line(c, a, o)
            line(c, o, at(o, 0.95, 0.2))
            phenyl(c, a, -55)
            c.circle(m, 0.32, fill=tint(OXYGEN, 0.65), color=OXYGEN, width=1.2)
            c.label(m, r"\mathrm{O}", pos="center", gap=0)
            group(c, a, "C", w=0.36)
            group(c, o, "O", OXYGEN, w=0.38)
            group(c, at(o, 0.95, 0.2), "CH_3")
        else:
            a, o = fischer(c, m)
        n = at(a, -0.75, 2.05)
        c.circle(n, 0.3, fill=tint(GIFT, 0.8), color=GIFT, width=1.2)
        c.label(n, r"\mathrm{N}", pos="center", gap=0)
        for s in (-0.09, 0.09):
            c.circle(at(n, 0.2 + s, -0.42 + 0.4 * s), 0.05, fill=GIFT, color=GIFT, width=0.6)
        curl(c, at(n, 0.28, -0.52), at(a, -0.12, 0.3), 0.18, OTHER, 1.6)
        curl(c, at(a, -0.65, -0.16), at(m, 0.3, -0.42), 0.28, OTHER, 1.6)
        say(c, n[0] - 0.45, n[1], "an amine", pos="left", size="small", color=GIFT)


@figure("i3-05-schrock-carbene", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="A tantalum atom with Cp in front and behind, a single line to CH3 with 224 pm and a double line to CH2 with 203 pm. Beside it two bars for the lengths, and the "
            "difference of 21 pm.")
def schrock(c):
    page(c, FULL, 2.35)
    m = (2.6, 3.0)
    p, q = at(m, 1.75, 1.35), at(m, 1.55, -1.2)
    line(c, m, at(m, -1.25, 1.0))
    line(c, m, at(m, -1.25, -1.0), dash="dashed")
    line(c, m, p)
    line(c, m, q, 2)
    group(c, at(m, -1.35, 1.1), "Cp")
    group(c, at(m, -1.35, -1.1), "Cp")
    hs(c, p, (100, 35, -30), 0.5)
    hs(c, q, (10, -110), 0.5)
    carbon(c, p)
    carbon(c, q)
    metal(c, m, "Ta", r=0.45)
    k = 5.0 / 224
    for y, v, name, n in ((4.3, 224, "CH_3", 1), (2.6, 203, "CH_2", 2)):
        line(c, (7.0, y), (7.0 + k * v, y), n)
        metal(c, (7.0, y), "Ta", r=0.33, size="footnotesize")
        group(c, (7.0 + k * v + 0.15, y), name)
        say(c, 7.0 + k * v / 2, y + 0.4, f"{v} pm")
    say(c, 9.5, 1.3, "21 pm shorter, in one and the same molecule")


@figure("i3-05-two-families", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A table with two columns, Fischer and Schrock. The metal: from the middle or the right, with many d electrons, against from the left in a high oxidation state. On the "
            "carbon: O or N, against H or alkyl. The other neighbours: carbon monoxide, against Cp and alkyls. The carbon: plus end, against minus end. It meets a base, or it is one.")
def families(c):
    page(c, FULL, 2.95)
    c.rounded_rect(3.1, 0.05, 8.15, 7.4, 0.12, color=GIFT, width=1.1, fill=tint(GIFT, 0.94))
    c.rounded_rect(8.3, 0.05, 13.35, 7.4, 0.12, color=PHOSPHINE, width=1.1, fill=tint(PHOSPHINE, 0.94))
    say(c, 5.62, 6.95, bold("Fischer"), color=GIFT)
    say(c, 10.82, 6.95, bold("Schrock"), color=PHOSPHINE)
    rows = (("the metal", ("middle or right,", "low oxidation state"), ("left,", "high oxidation state")), ("on the carbon", ("O or N",), ("H or alkyl",)),
            ("other neighbours", ("carbon monoxide",), ("Cp, alkyls",)), ("the carbon is", ("the positive end",), ("the negative end",)),
            ("a base", ("comes to the carbon",), ("the carbon is one",)))
    ys = (5.85, 4.55, 3.4, 2.25, 1.1)
    for (name, a, b), y in zip(rows, ys, strict=True):
        say(c, 0.1, y, bold(name), pos="right", size="small")
        for x, words in ((5.62, a), (10.82, b)):
            for n, w in enumerate(words):
                say(c, x, y + (0.24 - 0.48 * n if len(words) == 2 else 0), w)
    for y in (5.15, 3.98, 2.83, 1.68):
        c.segment((0.1, y), (13.3, y), color="light", width=0.8)


@figure("i3-05-two-counts-of-a-carbene", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table for two complexes. Fischer's chromium: neutral pieces 6 + 10 + 2 = 18; ions Cr(0) 6 + 10 + 2 = 18. Schrock's tantalum with two rings: neutral pieces "
            "5 + 10 + 1 + 2 = 18; ions Ta(V) 0 + 12 + 2 + 4 = 18.")
def counts(c):
    page(c, FULL, 2.75)
    cols = ((0.1, 6.6, "Fischer", r"\mathrm{(CO)_5Cr{=}C(OCH_3)C_6H_5}", GIFT), (6.85, 13.35, "Schrock", r"\mathrm{Cp_2Ta(CH_3)({=}CH_2)}", PHOSPHINE))
    body = ((("neutral pieces", "$6 + 10 + 2 = 18$", "carbene: one piece that brings 2"), ("ions", "$6 + 10 + 2 = 18$", "carbene: neutral, one pair; Cr(0)")),
            (("neutral pieces", "$5 + 10 + 1 + 2 = 18$", "carbene: one piece that brings 2"), ("ions", "$0 + 12 + 2 + 4 = 18$", r"$\mathrm{CH_2^{2-}}$: two pairs; Ta(V)")))
    for (x0, x1, name, f, hue), rows in zip(cols, body, strict=True):
        panel(c, x0, 0.1, x1, 6.88, hue=hue)
        m = (x0 + x1) / 2
        say(c, m, 6.45, bold(name), color=hue)
        c.label((m, 5.75), f, pos="center", gap=0)
        for n, (way, total, words) in enumerate(rows):
            y = 4.75 - 2.45 * n
            c.segment((x0 + 0.2, y + 0.5), (x1 - 0.2, y + 0.5), color="light", width=0.8)
            say(c, x0 + 0.3, y, way, pos="right", size="small", color="mutedtext")
            say(c, m, y - 0.6, total)
            say(c, m, y - 1.25, words, size="small")


@figure("i3-05-bond-that-leans", size=(FULL, 2.65), aspect="auto", kind="structure",
        alt="A metal with an ethyl group that leans over: the hydrogen of the beta carbon touches the empty side of the metal. A tinted three-sided field joins beta carbon, hydrogen "
            "and metal, with two dots in it. Beside it: M to H 180 to 230 pm, angle at hydrogen 90 to 140 degrees, splitting 70 to 100 Hz against 125.")
def leans(c):
    page(c, FULL, 2.65)
    m = (1.7, 1.8)
    a, b, h = at(m, 0.3, 2.25), at(m, 2.35, 2.55), at(m, 1.95, 1.15)
    c.polygon([m, b, h], fill=tint(OTHER, 0.85), color=None)
    c.polygon([m, b, at(h, 0.5, -0.3)], fill=tint(OTHER, 0.85), color=None)
    line(c, m, a)
    line(c, a, b)
    line(c, b, h)
    line(c, m, h, dash="dashed", colour=OTHER)
    hs(c, a, (175, 100), 0.55)
    hs(c, b, (75, 0), 0.55)
    metal(c, m, r=0.48)
    carbon(c, a, 0.29, r"\alpha", "small")
    carbon(c, b, 0.29, r"\beta", "small")
    hydrogen(c, h, True, 0.24, "small")
    for s in (-0.1, 0.1):
        c.circle(at(m, 1.6 + 0.6 * s, 1.5 + 0.8 * s), 0.07, fill=OTHER, color=OTHER, width=0.8)
    c.path([at(m, 1.45, 1.55), (3.2, 5.6), (3.45, 5.9)], color=SHORE, width=0.9)
    say(c, 3.55, 6.05, "one pair for three atoms", pos="right", size="small", color=OTHER)
    say(c, 3.05, 1.75, "180 to 230 pm", pos="right", size="small", color=OTHER)
    rows = (("M to H", "180 to 230 pm", "in a hydride: about 160 pm"), ("angle C$-$H$-$M", "90 to 140°", "the bond leans on its side"), ("splitting C to H", "70 to 100 Hz", "a free bond: 125 Hz"))
    say(c, 7.0, 5.3, bold("what tells it"), pos="right")
    for n, (what, value, other) in enumerate(rows):
        y = 4.5 - 1.45 * n
        c.segment((7.0, y + 0.42), (13.3, y + 0.42), color="light", width=0.8)
        say(c, 7.0, y, what, pos="right")
        say(c, 10.1, y, bold(value), pos="right")
        say(c, 10.1, y - 0.5, other, pos="right", size="small", color="mutedtext")


@figure("i3-05-check-which-family", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="1: tungsten with five carbon monoxide and a double line to a carbon with OCH3 and a ring of benzene. 2: titanium with two Cp and a double line to CH2. 3: osmium with "
            "two PPh3, NO, Cl and a double line to CH2.")
def which(c):
    page(c, FULL, 2.35)
    xs = ((0.05, 5.35), (5.45, 9.05), (9.15, 13.4))
    for k, (x0, x1) in enumerate(xs):
        panel(c, x0, 0.05, x1, 5.87)
        c.circle((x0 + 0.38, 5.47), 0.22, fill="white", color=EDGE, width=1.0)
        c.label((x0 + 0.38, 5.47), str(k + 1), pos="center", gap=0, size="small")
    fischer(c, (1.75, 2.9), "W")
    m = (6.75, 2.9)
    for s in (1, -1):
        line(c, m, at(m, -0.75, 0.95 * s))
        group(c, at(m, -0.75, 1.0 * s), "Cp")
    q = at(m, 1.4, 0)
    line(c, m, q, 2)
    metal(c, m, "Ti", r=0.4)
    group(c, q, "CH_2")
    m = (11.0, 2.9)
    for way, w, hue in (((0, 1.35), "PPh_3", PHOSPHINE), ((0, -1.35), "PPh_3", PHOSPHINE), ((-1.05, 0.55), "ON", EDGE), ((-1.05, -0.55), "Cl", EDGE)):
        line(c, m, at(m, *way))
        group(c, at(m, *way), w, hue)
    q = at(m, 1.5, 0)
    line(c, m, q, 2)
    metal(c, m, "Os", r=0.4)
    group(c, q, "CH_2")
