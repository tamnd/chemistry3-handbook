"""P5, Chapter 14, fig:unk-case-e. The teeth of bottle E on the plate of 1929, traced."""

import csv

from _p5_14 import BLUE, DATA, FULL, RED, Frame, base, figure, page, rasetti, say, says

H = 2.9


@figure("p5-14-case-e", size=(FULL, H), kind="graph",
        alt="The darkness of a photographic plate against the Raman shift, from minus 170 to 170. A broad dark place in the middle is the lamp. On both sides stand teeth in turn strong and weak. Marks show five strong teeth on each side, at 59, 75, 91, 107 and 122.")
def draw(c):
    page(c, FULL, H)
    with open(DATA / "rasetti-1929" / "extract" / "darkness.csv", encoding="utf-8") as f:
        plate = [(int(r["px"]), float(r["grey"])) for r in csv.DictReader(f) if r["gas"] == "N2"]
    pairs = rasetti("N2")
    mid = 296.6
    f = Frame(c, (-175, 175), (0, 58), (0.6, 1.1, 12.9, 6.2))
    say(c, *f(0, 12), "the lamp", pos="center", color="mutedtext")
    c.path([f(1.728 * (p - mid), 60 - g) for p, g in plate if abs(1.728 * (p - mid)) < 172], width=0.9)
    for s in pairs:
        for v in (-s, s):
            near = 60 - min(plate, key=lambda q, v=v: abs(1.728 * (q[0] - mid) - v))[1]
            c.segment(f(v, near + 2), f(v, near + 5), color=BLUE, width=1.4)
            if v > 0:
                say(c, *(f(v, near + 5) + (0, 0.28)), f"{v:.0f}", pos="center", color=BLUE)
    base(c, f, "Raman shift, cm⁻¹", range(-150, 151, 50))
    say(c, 0.6, 6.9, "darkness of the plate", color="mutedtext")
    says(c, 0.1, 0.45, "measured on the print", pos="right")
