"""A1, Chapter 12, fig:elc-check-which. Three samples with their questions, and four electrodes on a shelf."""

from _a1_12 import GREY, RIGHT, SEA, STRUT, W, beaker, page, panel, probe, tint

from chb.figlib import FULL, figure

SAMPLES = (("A", "tap water", SEA, "how much fluoride?", (r"fluoride: $5 \times 10^{-5}$", r"hydroxide: $1 \times 10^{-7}$", "in mol/L")),
           ("B", "salt water", "#1E8C7A", "how much chloride?", ("chloride: 0.50", "bromide: 0.0008", "in mol/L")),
           ("C", "milk", "#B9A98C", "how much calcium?", ("calcium: 30", "free calcium: 2", "free magnesium: 0.8", "in mmol/L")))
SHELF = ("glass (pH)", "lanthanum fluoride", "chloride crystal", "calcium film")


@figure("a1-12-check-which-electrode", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three beakers. A, tap water, with fluoride 0.00005 and hydroxide 0.0000001 mol/L: how much fluoride? B, salt water, with chloride 0.50 and bromide 0.0008 mol/L: how much chloride? C, milk, with "
            "30 mmol/L of calcium of which 2 are free, and 0.8 of free magnesium: how much calcium? Below, four electrodes: glass, lanthanum fluoride, chloride crystal, calcium film.")
def which(c):
    page(c, FULL, 3.1)
    w, gap = 4.25, 0.3
    for k, (name, what, ink, question, inside) in enumerate(SAMPLES):
        x = 0.05 + k * (w + gap)
        panel(c, x, 3.2, x + w, 7.75, "muted")
        c.text((x + 0.35, 7.4), rf"\textbf{{{name}}}")
        c.text((x + w / 2, 7.4), STRUT + what)
        beaker(c, x + 0.62, 4.35, 0.75, 1.5, 0.75, ink)
        c.text((x + w / 2, 6.65), STRUT + question, color=RIGHT)
        for i, words in enumerate(inside):
            c.text((x + 1.25, 5.8 - 0.55 * i), STRUT + words, pos="right", gap=0, size="small", color="mutedtext" if words[:3] == "in " else "ink")
    c.segment((0.3, 0.95), (W - 0.3, 0.95), color="#92703F", width=3.0)
    for k, words in enumerate(SHELF):
        x = 1.75 + k * 3.32
        if k == 0:
            probe(c, x, 2.8, 1.05, 0.15)
        else:
            c.rounded_rect(x - 0.17, 1.05, x + 0.17, 2.8, 0.07, color="ink", width=0.9, fill="#F3F4F6")
            c.polygon([(x - 0.17, 1.03), (x + 0.17, 1.03), (x + 0.17, 1.2), (x - 0.17, 1.2)], fill=tint((SEA, RIGHT, "#B45309")[k - 1], 0.3), color="ink", width=0.8)
        c.segment((x, 2.8), (x, 3.0), color=GREY, width=1.0)
        c.text((x, 0.5), STRUT + words)
