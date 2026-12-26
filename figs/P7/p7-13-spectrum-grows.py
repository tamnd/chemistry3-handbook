"""P7, Chapter 13, fig:pwr-spectrum-grows. Four spectra from the life of one cell. Data: Zhang and others, 2020, CC BY 4.0."""

from _p7_13 import graph, measured, page, rows, say

from chb.figlib import FULL, figure

TIMES = ((1, "#0F766E", "1"), (110, "#1D4ED8", "110"), (219, "#7C3AED", "219"), (327, "#C2410C", "327"))


def spectrum(n):
    """(frequency, Z', -Z'') of one cycle, from the crossing of the axis to the lowest frequency."""
    pts = [(float(r["frequency_Hz"]), float(r["z_real_ohm"]), -float(r["z_imag_ohm"])) for r in rows("growing-spectrum", "spectra-35C01") if r["cycle"] == str(n)]
    return [p for p in pts if p[2] >= 0]


@figure("p7-13-spectrum-grows", size=(FULL, 2.8), kind="spectrum",
        alt="Impedance plane, Z prime from 0.2 to 1.8 ohm and minus Z double prime from 0 to 0.55 ohm. Four rows of dots, for cycles 1, 110, 219 and 327. All begin near 0.3 on the axis. Each has a flat arc and then a rising tail. The arc grows from 0.4 to 1 ohm in width, and its top moves from "
            "45 to 4 hertz.")
def grows(c):
    page(c, FULL, 2.8)
    unit = 7.0
    f = graph(c, (0.2, 1.8), (0, 0.6), (1.3, 1.25, 1.3 + 1.6 * unit, 1.25 + 0.6 * unit), (0.2, 0.6, 1.0, 1.4, 1.8), (0, 0.2, 0.4, 0.6), "$Z'$, ohm", "$-Z''$, ohm", xl=["0.2", "0.6", "1.0", "1.4", "1.8"], yl=["0", "0.2", "0.4", "0.6"])
    for n, colour, words in TIMES:
        pts = spectrum(n)
        c.path([f(x, y) for _, x, y in pts], color=colour, width=0.8)
        measured(c, [f(x, y) for _, x, y in pts], colour=colour, r=0.055)
        x, y = pts[-1][1:]
        if n == 327:
            say(c, f(x, y), words, gap=5, color=colour)
        else:
            c.segment(f(x, y + 0.015), f(x, 0.44), color=colour, width=0.6)
            say(c, f(x, 0.44), words, pos="above", gap=2, color=colour)
        arc = [p for p in pts if p[0] > 1.5]
        nu, x, y = max(arc, key=lambda p: p[2])
        if n in (1, 327):
            say(c, f(x, y) if n == 1 else f(0.76, 0.34), f"{nu:.0f} Hz" if nu > 10 else f"{nu:.1f} Hz", pos="below" if n == 1 else "center", gap=5, color=colour)
