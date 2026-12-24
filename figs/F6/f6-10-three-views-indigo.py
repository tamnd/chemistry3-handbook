"""F6, Chapter 10, fig:dye-three-views. Indigo as a cloth, as a flat molecule and as a formula."""

from _f6_10 import BLUE, FULL, GREY, INK, SOURCE, cloth, figure, page, say, tint

from chb.figlib import molecules

INDIGO = molecules.structure("structures/indigo.yaml")
BALL = {"C": ("#4B5563", 0.17), "N": (SOURCE, 0.17), "O": ("#DC2626", 0.17)}


@figure("f6-10-three-views-indigo", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a piece of blue cloth. What we think is there: a flat molecule of balls, two equal halves joined in the middle by a double bond, each half with a ring of six carbon atoms, a nitrogen and an oxygen. What we write: "
            "the skeletal formula of the same molecule and C16H10N2O2.")
def three_views(c):
    page(c, FULL, 2.3)
    frames = ((0.05, 2.9, "(a) What you see"), (3.15, 8.2, "(b) What we think is there"), (8.45, 13.4, "(c) What we write"))
    for x0, x1, words in frames:
        c.rounded_rect(x0, 0.05, x1, 5.1, 0.15, color=GREY, width=0.8, fill="white")
        say(c, (x0 + x1) / 2, 5.5, words, size="small")
    cloth(c, 0.4, 1.0, 2.55, 4.6, BLUE, 0.25)
    say(c, 1.47, 0.55, "a blue cloth")
    s, mx, my = 0.58, 5.67, 2.95
    at = [(mx + s * x, my + s * y) for x, y in INDIGO.xy]
    for b in INDIGO.bonds:
        c.segment(at[b.a], at[b.b], color="#9AA5B4", width=3.0)
    for a, p in zip(INDIGO.atoms, at, strict=True):
        colour, r = BALL[a.symbol]
        c.circle(p, r, n=36, color=INK, fill=tint(colour, 0.25), width=0.7)
    x = 3.45
    for symbol, name in (("C", "carbon"), ("N", "nitrogen"), ("O", "oxygen")):
        c.circle((x, 0.95), 0.12, n=30, color=INK, fill=tint(BALL[symbol][0], 0.25), width=0.7)
        say(c, x + 0.2, 0.95, name, pos="right")
        x += 1.62
    say(c, 5.67, 0.45, "hydrogen atoms are left out", color=GREY)
    s, mx = 0.6, 10.92
    first = INDIGO.xy[0]
    molecules.skeletal(c, INDIGO, at=(mx + s * first[0], my + s * first[1]), bond=s)
    say(c, mx, 0.65, r"$\mathrm{C_{16}H_{10}N_2O_2}$", size="normalsize")
