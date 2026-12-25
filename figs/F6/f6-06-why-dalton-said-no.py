"""F6, Chapter 6, fig:atw-dalton-no. Three gases, measured by Dalton and by Gay-Lussac: the volume that goes with 100 of the other gas."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, box, figure, page, say, tint


GASES = (("water", ["hydrogen", "with 100 of oxygen"], 197, 200), ("ammonia", ["hydrogen", "with 100 of azote"], 250, 300), ("nitrous gas", ["oxygen", "with 100 of azote"], 120, 100))


@figure("f6-06-why-dalton-said-no", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three pairs of bars over a scale from 0 to 300 parts by volume. Water, hydrogen with 100 of oxygen: Dalton 197, "
            "Gay-Lussac 200. Ammonia, hydrogen with 100 of azote: Dalton 250, Gay-Lussac 300. Nitrous gas, oxygen with 100 of "
            "azote: Dalton 120, Gay-Lussac 100. Dashed lines stand at 100, 200 and 300.")
def why_dalton_said_no(c):
    page(c, FULL, 2.7)
    X = lambda v: 4.2 + v * 0.0268
    for v in range(0, 301, 100):
        c.segment((X(v), 0.95), (X(v), 6.65), color=GREY, width=1.0, dash="solid" if v == 0 else "dashed")
        say(c, X(v), 0.62, str(v), color=GREY)
    for k, (name, words, dalton, gay) in enumerate(GASES):
        y = 5.75 - 1.85 * k
        say(c, 0.1, y + 0.42, rf"\textbf{{{name}}}", pos="right")
        say(c, 0.1, y - 0.05, words, pos="right")
        for v, dy, ink, who in ((dalton, 0.28, SLIP, "Dalton"), (gay, -0.36, SOURCE, "Gay-Lussac")):
            box(c, X(0), y + dy - 0.25, X(v), y + dy + 0.25, tint(ink, 0.6), ink, 1.0)
            say(c, X(0) + 0.15, y + dy, who, pos="right", color=INK)
            say(c, X(v) - 0.12, y + dy, rf"\textbf{{{v}}}", pos="left", color=INK)
    say(c, X(150), 0.2, "parts by volume", color=GREY)
