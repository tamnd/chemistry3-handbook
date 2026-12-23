"""A1, Chapter 8, fig:rdx-lab-cards. The six cards of the paper lab, with circles for the coins."""

from _a1_08 import ANALYTE, GLASS, GOLD_EDGE, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure

H = 3.3
CARDS = (("oxygen", 4, False, 1, ANALYTE), ("dichromate", 6, False, 1, ANALYTE), ("vitamin C", 2, True, 1, ANALYTE),
         ("manganese", 2, True, 3, GLASS), ("iodide", 2, True, 4, GLASS), ("thiosulfate", 1, True, 8, TITRANT))
FREE = {name: (n, copies) for name, n, _, copies, _ in CARDS}
assert sum(n * k for _, n, full, k, _ in CARDS if full) == 24
assert FREE["oxygen"][0] == 2 * FREE["manganese"][0] == 2 * FREE["iodide"][0] == 4 * FREE["thiosulfate"][0]


@figure("a1-08-lab-electron-cards", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six cards with cut lines. Oxygen has four empty circles and dichromate six, one card each. Vitamin C has two full circles, one card. Manganese has two "
            "full circles, three cards. Iodide has two full circles, four cards. Thiosulfate has one full circle, eight cards.")
def cards(c):
    page(c, FULL, H)
    wide, high = (W - 0.2) / 3, 4.1
    for k, (name, n, full, copies, colour) in enumerate(CARDS):
        x0, y0 = 0.1 + wide * (k % 3), 4.2 - high * (k // 3)
        c.path([(x0 + 0.06, y0 + 0.05), (x0 + wide - 0.06, y0 + 0.05), (x0 + wide - 0.06, y0 + high - 0.05), (x0 + 0.06, y0 + high - 0.05)], closed=True, color=colour, width=1.0,
               dash="dashed")
        c.text((x0 + wide / 2, y0 + 3.55), STRUT + name, color=colour)
        rows = 2 if n > 3 else 1
        per = n // rows
        for j in range(n):
            x = x0 + wide / 2 + (j % per - (per - 1) / 2) * 1.12
            y = y0 + 2.0 + ((rows - 1) / 2 - j // per) * 1.08
            c.circle((x, y), 0.46, n=48, fill="#F9D29A" if full else "white", color=GOLD_EDGE, width=1.1, dash="solid" if full else "dashed")
        c.text((x0 + wide / 2, y0 + 0.5), STRUT + ("make 1 card" if copies == 1 else f"make {copies} cards"), color="mutedtext")
