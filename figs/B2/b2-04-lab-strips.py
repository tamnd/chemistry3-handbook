"""B2, Chapter 4, fig:nad-lab-strips. The line of 15 cm with ten pairs, and three strips below it."""

from _b2_04 import ELECTRON, LADDER, SMALL, page, rect, say, tint
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-04-lab-strips", size=(FULL, H), kind="drawing",
        alt="A line from minus 0.60 to plus 0.90 volt with a mark at each centimetre. Ten thin strokes are on it: acetate, hydrogen, NADH, FAD, "
            "lactate, malate, succinate, ubiquinone, cytochrome c and oxygen. Below lie three paper strips end to end, from NADH to ubiquinone, 3.9 "
            "centimetres, from there to cytochrome c, 1.8, and from there to oxygen, 5.7.")
def draw(c):
    page(c, FULL, H)
    k = 12.4 / 1.5
    u = lambda e: 0.55 + (e + 0.6) * k
    y = 4.1
    c.segment((u(-0.6), y), (u(0.9), y), width=1.2)
    for n in range(16):
        e = -0.6 + 0.1 * n
        c.segment((u(e), y), (u(e), y - (0.2 if n % 2 == 0 else 0.12)), width=0.7)
        if n % 2 == 0:
            say(c, u(e), y - 0.42, f"$-${-e:.1f}" if e < -0.05 else f"{abs(e):.1f}", color="mutedtext", size=SMALL)
    pairs = [("acetate / acetaldehyde", "acetate", 0), ("H+ / H2", "hydrogen", 0), ("NAD+ / NADH", "NADH", -0.12), ("FAD / FADH2", "FAD", -0.02),
             ("pyruvate / lactate", "lactate", 0.17), ("oxaloacetate / malate", "malate", 0.42),
             ("fumarate / succinate", "succinate", -0.12), ("ubiquinone / QH2", "ubiquinone", 0.12), ("cytochrome c", "cytochrome c", 0), ("O2 / H2O", "oxygen", 0)]
    for key, words, off in pairs:
        x = u(LADDER[key][0])
        c.segment((x, y - 0.08), (x, y + 0.45), color=ELECTRON, width=1.1)
        c.segment((x, y + 0.45), (x + off, y + 0.75), color=ELECTRON, width=0.7)
        c.text((x + off, y + 0.82), r"\rotatebox{90}{" + words + "}", pos="above", gap=0, box=(0.36, 0.17 * len(words) + 0.1))
    for a, b, ink, name in (("NAD+ / NADH", "ubiquinone / QH2", "#1D4ED8", "NADH to ubiquinone"),
                            ("ubiquinone / QH2", "cytochrome c", "#0F6868", ""), ("cytochrome c", "O2 / H2O", "#C2410C", "cytochrome c to oxygen")):
        x0, x1 = u(LADDER[a][0]), u(LADDER[b][0])
        rect(c, x0 + 0.02, 1.6, x1 - 0.02, 2.7, tint(ink, 0.85), ink, 1.0)
        long = 10 * (LADDER[b][0] - LADDER[a][0])
        say(c, (x0 + x1) / 2, 2.35 if name else 2.15, f"{long:.1f} cm")
        if name:
            say(c, (x0 + x1) / 2, 1.93, name, size=SMALL)
        for x in (x0, x1):
            c.segment((x, 2.75), (x, y - 0.68), color="light", width=0.7, dash="dashed")
    x = (u(0.07) + u(0.25)) / 2
    c.segment((x, 1.55), (x, 1.2), color="light", width=0.7)
    say(c, x, 0.95, "ubiquinone to cytochrome c", size=SMALL)
    say(c, 0.55, 0.45, "a tenth of a volt is a centimetre on your paper", "right", "mutedtext")
