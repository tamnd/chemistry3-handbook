"""Q1, Chapter 13, fig:scf-three-views. A glowing cloud in the sky, the two electrons of the ion, and a card with a few numbers."""
from _q1_13 import BACK, FILL, FULL, HEH, MAIN, SQUARE, R, card, dots, hf, lines, math, nucleus, np, num, page, tint

from chb.figlib import figure


@figure("q1-13-three-views-heh", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left, a dark sky with stars and a glowing ring of gas, and under it a spectrum with one narrow line at a wavelength of 0.149 millimetres. "
            "Middle, two nuclei, He and H, in a cloud of dots; most dots are around He. "
            "Right, a card with the title HeH plus and the numbers S 0.4508, H eleven minus 2.6527, H twelve minus 1.3472, H twenty-two minus 1.7318 and six more numbers.")
def views(c):
    page(c, FULL, 2.6)
    for x, words in ((2.15, "what you see"), (6.7, "what the particles do"), (11.2, "what the symbols say")):
        c.text((x, 6.25), words, color="muted")
    for x in (4.35, 9.05):
        c.segment((x, 0.3), (x, 6.45), color="light", width=0.6)
    # the sky
    c.polygon([(0.15, 2.6), (4.1, 2.6), (4.1, 5.85), (0.15, 5.85)], color=None, fill="#0B1220", layer=BACK)
    rng = np.random.default_rng(5)
    for x, y in rng.random((34, 2)) * (3.75, 3.05) + (0.25, 2.7):
        c.circle((x, y), 0.022, color=None, fill="#E2E8F0", layer=FILL)
    at = (2.12, 4.22)
    for r, colour in ((1.12, "#16304A"), (1.0, "#1F5673"), (0.86, "#3FA7A0"), (0.72, "#8FE0C8"), (0.58, "#3FA7A0"), (0.46, "#1F5673"), (0.36, "#16304A")):
        c.path([(at[0] + 1.15 * r * math.cos(t), at[1] + 0.9 * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], closed=True, color=None, fill=colour, layer=FILL)
    c.circle(at, 0.05, color=None, fill="white", layer=MAIN)
    # its light, taken apart: one narrow line
    x = np.linspace(0.35, 3.9, 180)
    c.path(np.c_[x, 1.15 + 1.0 * np.exp(-((x - 2.12) / 0.06) ** 2) + 0.025 * np.sin(31 * x) * np.cos(17 * x)], color=SQUARE, width=1.1)
    c.segment((0.35, 1.0), (3.9, 1.0), color="ink", width=0.7)
    c.text((2.12, 0.62), "one line, at 0.149 mm")
    # the cloud
    k, x0, y0 = 1.25, 5.85, 3.55
    p = dots(700)
    kept = [(a, b) for a, b in p if -1.4 < a < 2.55 and -1.9 < b < 1.9]
    assert len(kept) > 660
    for a, b in kept:
        c.circle((x0 + k * a, y0 + k * b), 0.022, color=None, fill=SQUARE, layer=FILL)
    nucleus(c, (x0, y0), "He", r=0.22)
    nucleus(c, (x0 + k * R, y0), "H", r=0.17)
    c.path([(x0, 1.05), (x0 + k * R, 1.05)], color="muted", width=0.8, arrow="<->")
    for a in (0, k * R):
        c.segment((x0 + a, 0.95), (x0 + a, 1.25), color="muted", width=0.7)
    c.text((x0 + k * R / 2, 0.62), "77 pm", color="muted")
    # the card
    card(c, 9.35, 0.55, 13.25, 5.85, color="ink", fill=tint("#D97706", 0.92))
    c.label((11.3, 5.45), r"\mathrm{HeH}^+", pos="center")
    c.segment((9.6, 5.13), (13.0, 5.13), color="muted", width=0.6)
    for i, (name, key) in enumerate((("S", "S"), ("H_{11}", "H11"), ("H_{12}", "H12"), ("H_{22}", "H22"), ("(11|11)", "11|11"), ("(22|22)", "22|22"))):
        y = 4.75 - 0.5 * i
        c.label((10.35, y), name, pos="center")
        c.label((12.85, y), num(HEH[key]), pos="left")
    lines(c, 11.3, 1.55, "and four", "more", step=0.4, color="muted")
    assert round(HEH["S"], 4) == 0.4508 and len(hf.BELLS) == 3
