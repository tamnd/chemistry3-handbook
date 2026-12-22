"""P2, Chapter 3, fig:hea-problem-copper-cups. Two cups with copper sulfate, dry and with water, before and after."""

from _p2_03 import WATER, dh, hf, thermometer

from chb.figlib import BACK, FULL, figure, tint

N = 5.00 / 159.60        # mol
IONS = {"Cu^2+(aq)": 1, "SO4^2-(aq)": 1}
DRY, WET = dh({"CuSO4(cr)": 1}, IONS), dh({"CuSO4.5H2O(cr)": 1}, {**IONS, "H2O(l)": 5})
assert (round(DRY, 2), round(WET, 2), round(DRY - WET, 2), round(N * 249.68, 2)) == (-73.14, 6.0, -79.14, 7.82)
START = 20.0
END = [round(START - 1000 * N * h / 418, 1) for h in (DRY, WET)]
assert END == [25.5, 19.6] and hf("H2O(l)") == -285.83


def cup(c, x, value):
    c.path([(x - 1.2, 0.3), (x + 1.2, 0.3), (x + 1.45, 2.4), (x - 1.45, 2.4)], closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x - 1.6, 3.6), (x - 1.2, 0.3), (x + 1.2, 0.3), (x + 1.6, 3.6)], width=1.2)
    thermometer(c, x, 1.2, 4.0, 15, 30, value, ticks=(20, 25), words=False)
    c.label((x, 5.45), rf"{value:.1f}\,\mathrm{{^\circ C}}", pos="above", gap=2, size="footnotesize")


@figure("p2-03-problem-copper-cups", size=(FULL, 2.5), kind="apparatus",
        alt="Four pictures of a cup with a thermometer. The dry copper sulfate goes from 20.0 to 25.5 degrees. The copper sulfate "
            "with water in the crystal goes from 20.0 to 19.6 degrees.")
def copper_cups(c):
    for x, words, end in ((0, "5.00 g dry, and 95.0 g water", END[0]), (10.4, "7.82 g blue, and 92.2 g water", END[1])):
        for dx, value in ((0, START), (4.6, end)):
            cup(c, x + dx, value)
        c.arrow((x + 1.95, 1.4), (x + 2.75, 1.4), width=1.2)
        c.text((x + 2.3, -0.4), words, pos="center")
