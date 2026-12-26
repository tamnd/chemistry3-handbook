"""F7, Chapter 12, fig:brk-distances. Three distances from metal to oxygen in six crystals of one family, from data/F7/six-distances."""

from _f7_12 import DARK, TURN, WRONG, crystals, page

from chb.figlib import FULL, figure


@figure("f7-12-long-and-short-bonds", size=(FULL, 3.4), kind="graph",
        alt="Six columns for Mn, Fe, Co, Ni, Cu and Zn with 5 to 10 d electrons, over a scale from 195 to 222 picometers. Each column has three filled marks and a hollow one for the mean. Mn: 215.0, 219.3, 220.0. Fe: 208.7, 213.5, 215.5. Co: 206.4, 210.0, 210.4. Ni: 204.0, 206.6, 206.7. Cu: 196.6, 208.6, 220.0. Zn: 206.0, 210.8, 211.0. The marks of Cu are spread much more than the others.")
def distances(c):
    page(c, FULL, 3.4)

    def y(pm):
        return 1.75 + (7.9 - 1.75) * (pm - 194) / 28
    for pm in range(195, 221, 5):
        c.segment((1.75, y(pm)), (13.2, y(pm)), color="#E2E8F0", width=0.8)
        c.text((1.6, y(pm)), str(pm), pos="left", gap=0, size="small", color="mutedtext")
    c.text((0.75, 8.35), "pm", size="small", color="mutedtext")
    for k, (m, d, pm) in enumerate(crystals()):
        x = 2.75 + 1.9 * k
        color = WRONG if max(pm) - min(pm) > 20 else TURN
        c.segment((x, y(min(pm))), (x, y(max(pm))), color=color, width=1.2)
        for v in pm:
            c.circle((x, y(v)), 0.13, fill=color, color="white", width=0.7)
        for i, v in enumerate(pm):
            up = 0.17 if i == 2 and pm[2] - pm[1] < 2 else -0.17 if i == 1 and pm[2] - pm[1] < 2 else 0
            c.text((x + 0.24, y(v) + up), f"{v:.1f}", pos="right", gap=0, size="footnotesize", color=color)
        mean = sum(pm) / 3
        c.circle((x - 0.42, y(mean)), 0.12, fill="white", color=DARK, width=1.4)
        c.label((x, 1.15), rf"\mathrm{{{m}}}", pos="center")
        c.label((x, 0.55), rf"\mathrm{{d}}^{{{d}}}", pos="center", size="small", color="mutedtext")
