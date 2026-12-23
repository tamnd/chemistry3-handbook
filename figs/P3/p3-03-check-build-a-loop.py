"""P3, Chapter 3, fig:tab-check-loop. A loop with one empty side."""

from _p3_03 import HEAT, STRUT, WORK, level, page, step, words

from chb.figlib import FULL, figure

W = 0.85 * FULL
CO, CO2, H2O, MEOH = -110.53, -393.51, -285.83, -726.51
ENDS = CO2 + 2 * H2O - CO


@figure("p3-03-check-build-a-loop", size=(W, 2.8), aspect="auto", kind="graph",
        alt="Three levels to scale. At the top carbon monoxide with two hydrogen and oxygen, in the middle liquid methanol with oxygen, below carbon dioxide and water. "
            "The fire from the top is minus 854.64, the fire of methanol minus 726.51, and the arrow from the top to methanol has a question mark.")
def loop(c):
    page(c, W, 2.8)
    assert round(ENDS, 2) == -854.64 and round(ENDS - MEOH, 2) == -128.13
    y = lambda h: 6.1 + 5.1 * h / 854.64
    level(c, 0.5, 11.0, y(0))
    words(c, 0.5, y(0) + 0.42, r"$\mathrm{CO(g)} + 2\,\mathrm{H_2(g)} + \frac{3}{2}\,\mathrm{O_2(g)}$", pos="right")
    level(c, 6.1, 11.0, y(ENDS - MEOH))
    words(c, 11.0, y(ENDS - MEOH) - 0.42, r"$\mathrm{CH_3OH(l)} + \frac{3}{2}\,\mathrm{O_2(g)}$", pos="left")
    level(c, 0.5, 11.0, y(ENDS))
    words(c, 5.7, y(ENDS) - 0.42, r"$\mathrm{CO_2(g)} + 2\,\mathrm{H_2O(l)}$")
    step(c, 2.2, y(0), y(ENDS), "$-854.64$", colour=HEAT)
    step(c, 6.9, y(ENDS - MEOH), y(ENDS), "$-726.51$", colour=HEAT)
    c.arrow((9.4, y(0)), (9.4, y(ENDS - MEOH)), color=WORK, width=1.8, dash="dashed")
    c.text((9.6, y((ENDS - MEOH) / 2)), STRUT + "?", color=WORK, pos="right", gap=0, size="large")
