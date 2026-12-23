"""Q1, Chapter 2, fig:box-lab-led-curves. Current against voltage for three lamps from a simple model: the voltage of the photon, and an exponential law with twice the voltage of the heat."""

from _q1_02 import HC, MOST, frame, math, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.9
SOURCE, HEAT, FULL_AT = 3.0, 0.0257, 0.02                         # V, V, A: the model is no measurement


def volt(nm, amp):
    return HC / nm + 2 * HEAT * math.log(amp / FULL_AT)


def circuit(nm, n):
    """Voltage and current with n resistors of 100 ohms."""
    lo, hi = 0.0, SOURCE
    for _ in range(80):
        u = (lo + hi) / 2
        lo, hi = (u, hi) if volt(nm, (SOURCE - u) / (100 * n)) > u else (lo, u)
    return u, (SOURCE - u) / (100 * n) * 1000


LAMPS = ((630, "red"), (525, "green"), (465, "blue"))
assert [round(circuit(w, 5)[0], 2) for w, _ in LAMPS] == [1.86, 2.23, 2.51]


@figure("q1-02-lab-led-curves", size=(MOST, H), kind="graph",
        alt="Current in milliamperes against the voltage of the LED from 1.6 to 2.8 volts. Three steep curves, red near 1.9, green near 2.25 and blue near 2.55, each with five open rings. A dashed line stands a little to the "
            "right of each curve, at 1.97, 2.36 and 2.67 volts, the energy of the photon divided by e.")
def curves(c):
    page(c, MOST, H)
    f = frame(c, (1.6, 2.8), (0, 12), (1.0, 0.95, 10.9, 5.7))
    f.axes("U", "I", r"\mathrm{V}", r"\mathrm{mA}", xticks=(1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8), yticks=(0, 2, 4, 6, 8, 10, 12), over=0.3)
    for w, name in LAMPS:
        col = {"red": "#C62828", "green": "#2E7D32", "blue": "#1F4FD1"}[name]
        c.path([f(volt(w, a / 1e4), a / 10) for a in range(1, 121)], color=col, width=1.7)
        c.segment(f(HC / w, 0), f(HC / w, 12), color=col, width=0.9, dash="dashed")
        for n in range(1, 6):
            c.point(f(*circuit(w, n)), color=col, r=2.6, hollow=True)
        text(c, *f(HC / w, 12), rf"\strut {name}", col, "above", gap=3)
