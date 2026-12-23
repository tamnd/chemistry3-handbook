"""A1, Chapter 9, fig:grv-filter-size. The holes of three papers and grains of 40, 10 and 1 micrometres, at one scale."""

from _a1_09 import RIM, STRUT, W, go, head, lines, page

from chb.figlib import FULL, figure

H = 2.75
CM = 1 / 20                              # centimetres on the page for one micrometre
PAPERS = (("fast paper", 22.5), ("medium paper", 8.0), ("slow paper", 2.5))
GRAINS = (40, 10, 1)


@figure("a1-09-filter-and-size", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three papers with holes at one scale, and on each of them grains of 40, 10 and 1 micrometres. The fast paper with holes of 20 to 25 micrometres holds only the largest grain. The medium paper with "
            "8 micrometres holds the two larger ones. The slow paper with 2 to 3 micrometres holds them too, and the smallest grain runs through all three.")
def papers(c):
    page(c, FULL, H)
    s, y, d = W / 3, 3.0, 0.42
    head(c, [(i + 0.5) * s for i in range(3)], 6.6, [p[0] for p in PAPERS])
    for i, (_, hole) in enumerate(PAPERS):
        x0, h = i * s + 0.25, hole * CM
        wide = s - 0.5
        n = 3
        middles = [x0 + wide * k for k in (0.24, 0.62, 0.88)]
        cuts = [x0] + [m + e * h / 2 for m in middles for e in (-1, 1)] + [x0 + wide]
        for a, b in zip(cuts[::2], cuts[1::2], strict=True):
            c.polygon([(a, y - d), (b, y - d), (b, y), (a, y)], fill="#D6D3D1", color="#78716C", width=0.8)
        assert len(cuts) == 2 * n + 2
        for m, g in zip(middles, GRAINS, strict=True):
            a = g * CM
            held = g > hole
            yy = y + a / 2 + 0.03 if held else y - d - 0.75
            c.polygon([(m - a / 2, yy - a / 2), (m + a / 2, yy - a / 2), (m + a / 2, yy + a / 2), (m - a / 2, yy + a / 2)], fill="white" if g > 1 else RIM, color="#334155", width=1.0)
            if not held:
                go(c, (m, y + 0.55), (m, yy + a / 2 + 0.1), width=1.1)
        c.text(((i + 0.5) * s, 6.05), STRUT + ("holds 20 to 25 µm", "holds 8 µm", "holds 2 to 3 µm")[i], color="mutedtext")
        lines(c, (i + 0.5) * s, 0.95, (("two of three run through",), ("one of three runs through",), ("one of three runs through",))[i], color="mutedtext")
    c.segment((0.5, 0.35), (1.5, 0.35), color="ink", width=1.8)
    c.text((1.65, 0.35), STRUT + "20 µm. The grains are 40, 10 and 1 µm wide.", pos="right")
