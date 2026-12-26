"""Q1, Chapter 4, fig:vib-problem-greenhouse. The glow of a black surface at 15 degrees Celsius against the wavenumber, and the three vibrations of CO2."""

from _q1_04 import C, FILL, INK, KB, KINETIC, MOST, H as PLANCK, frame, math, np, page, text, tint

from chb.figlib import figure

H = 2.8
T = 288.15
A = PLANCK * C * 100 / (KB * T)
raw = lambda v: v ** 3 / (math.exp(A * v) - 1) if v > 0 else 0.0
TOP = max(raw(v) for v in range(1, 3000))
glow = lambda v: raw(v) / TOP
LINES = ((667, "667, bends"), (1333, "1333"), (2349, "2349"))
assert max(range(1, 3000), key=raw) == 565 and round(glow(667), 2) == 0.96 and glow(2349) < 0.03


@figure("q1-04-problem-greenhouse", size=(MOST, H), kind="graph",
        alt="The glow against the wavenumber from 0 to 2,600 per centimetre: a hill with its top at 565 and a long slope to the right. Three upright lines mark 667, close to the top, 1333, on the slope at about 0.4, and 2349, where "
            "the glow is almost zero.")
def glowing(c):
    page(c, MOST, H)
    f = frame(c, (0, 2600), (0, 1.25), (0.9, 0.95, 10.5, 6.0))
    f.axes(r"\mathrm{wavenumber}", r"\mathrm{glow}", r"\mathrm{cm^{-1}}", xticks=(0, 500, 1000, 1500, 2000, 2500), xticklabels=["0", "500", "1{,}000", "1{,}500", "2{,}000", "2{,}500"], yticks=(), over=(0.05, 0.25))
    xs = np.linspace(1, 2600, 260)
    c.path([f(0, 0), *[f(v, glow(v)) for v in xs], f(2600, 0)], closed=True, color=None, fill=tint("#C2410C", 0.85), layer=FILL)
    c.path([f(v, glow(v)) for v in xs], color="#C2410C", width=1.8)
    for v, words in LINES:
        c.segment(f(v, 0), f(v, 1.1), color=KINETIC, width=1.5, dash="dashed")
        text(c, *f(v, 1.1), words, KINETIC, "above", gap=3)
    text(c, *f(1400, 0.75), "ground at 15 °C", INK, "right", gap=0)
