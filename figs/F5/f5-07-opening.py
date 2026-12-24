"""F5, Chapter 7, opening: a wavy line and its spectrum, and the three views of one infrared measurement."""

from _f5_07 import CHOSEN, FINE, FULL, LASER, LOST, RAW, STRUT, Plot, figure, np, page, words

from chb.figlib import chem as ch
from chb.figlib import elements as el

GAPS = ((667.0, 11.0), (2349.0, 13.0))                     # the places are measured (nistco2vib2026), the widths are invented


def lamp(v):
    """A broad glow with two gaps. All invented but the places of the gaps."""
    glow = np.exp(-((v - 1900) / 800) ** 2 / 2) + 0.8 * np.exp(-((v - 800) / 300) ** 2 / 2)
    for place, w in GAPS:
        glow = glow * (1 - 0.9 * np.exp(-((v - place) / w) ** 2 / 2))
    return glow


STEP, N = 2 * LASER, 1024
X = (np.arange(N) - N // 2) * STEP
V = np.arange(0.0, 3950, 4)
RECORD = (np.cos(2 * np.pi * np.outer(X, V)) @ lamp(V))
RECORD = RECORD / RECORD.max()
SOFT = RECORD * (0.5 + 0.5 * np.cos(np.pi * X / X[0]))
AXIS = np.arange(N // 2 + 1) / (N * STEP)
SPECTRUM = np.abs(np.fft.rfft(SOFT))
SPECTRUM = SPECTRUM / SPECTRUM.max()
for _place, _ in GAPS:                                     # the gaps are where they were put, to one step of the axis
    _near = np.abs(AXIS - _place) < 100
    assert abs(AXIS[_near][np.argmin(SPECTRUM[_near])] - _place) < 9


@figure("f5-07-opening-wavy-line", size=(FULL, 3.3), kind="graph",
        alt="Above, a record of 1024 readings against the path difference from minus 648 to 648 micrometres: a high burst in the middle, and on both sides, drawn 40 times as high, ripples that die away. "
            "Below, the computed spectrum from 400 to 3900 waves per centimetre: a broad glow with two sharp gaps at 667 and 2349.")
def opening(c):
    page(c, FULL, 3.3)
    um = X * 1e4
    p = Plot(c, (0.3, 5.25, 13.2, 7.7), (-650, 650), (-0.65, 1.02))
    middle = np.abs(um) < 60
    p.points(um[middle], RECORD[middle], width=0.8)
    for side in (um <= -60, um >= 60):
        p.points(um[side], 40 * RECORD[side], color=CHOSEN, width=0.6)
    for x in (-60, 60):
        p.upright(x, color=RAW, width=0.6)
    p.axes((-600, -400, -200, 0, 200, 400, 600), xlabel=r"path difference in $\mu$m", left=False)
    words(c, 0.3, 7.95, "what the detector wrote", pos="right")
    p.text(400, 0.75, "the ripples, drawn 40 times as high", CHOSEN)
    q = Plot(c, (0.3, 1.1, 13.2, 3.35), (400, 3900), (0, 1.08))
    keep = (AXIS > 400) & (AXIS < 3900)
    q.points(AXIS[keep], SPECTRUM[keep], width=1.1)
    q.axes((500, 1000, 1500, 2000, 2500, 3000, 3500), xlabel="waves per centimetre", left=False)
    words(c, 0.3, 3.72, "what the program made of it", pos="right")
    q.text(735, 0.12, "667", pos="right", color=LOST)
    q.text(2440, 0.12, "2349", pos="right", color=LOST)
    q.text(3250, 0.8, "computed")


@figure("f5-07-three-views-infrared", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of one measurement. What you see: a closed box with a screen. What the particles do: two carbon dioxide molecules, one whose oxygen atoms move down while the carbon atom moves up, "
            "and one whose carbon atom moves along the line. What the symbols say: a record with a burst in the middle, and some of its numbers.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.rounded_rect(0.8, 2.0, 9.2, 5.4, 0.4, color="ink", width=1.1, fill="#E9ECEF")
    see.rounded_rect(1.3, 5.4, 4.6, 5.9, 0.15, color="ink", width=1.0, fill="#94A3B8")
    see.rounded_rect(5.4, 3.0, 8.6, 4.7, 0.15, color="muted", width=0.8, fill="white")
    see.path([(5.6 + 0.0275 * k, 3.35 + 0.95 * (0.9 - 0.75 * np.exp(-((k - 30) / 5) ** 2) - 0.6 * np.exp(-((k - 72) / 7) ** 2))) for k in range(101)], color=CHOSEN, width=1.0)
    for x in (1.5, 8.5):
        see.segment((x, 2.0), (x, 1.6), color="ink", width=2.0)
    see.text((5, 0.75), STRUT + "nothing seems to move", size=FINE)
    for y, bend in ((6.1, True), (2.35, False)):
        for x, s in ((2.7, "O"), (5.0, "C"), (7.3, "O")):
            el.atom(do, (x, y), s, r=0.68 if s == "O" else 0.6, size=FINE)
            if bend:
                up = 1 if s == "C" else -1
                do.arrow((x, y + 0.75 * up), (x, y + 1.6 * up), color=LOST, width=1.5)
    do.arrow((4.2, 3.4), (5.9, 3.4), color=LOST, width=1.5)
    do.text((5, 0.75), STRUT + "stretching, 2349", size=FINE)
    do.text((5, 8.4), STRUT + "bending, 667", size=FINE)
    near = np.abs(X * 1e4) < 45
    x, y = X[near] * 1e4, RECORD[near]
    symbols.path([(5 + 4.4 * a / 45, 5.6 + 2.6 * b) for a, b in zip(x, y, strict=True)], color="ink", width=0.8)
    mid = N // 2
    for k, value in enumerate(RECORD[mid:mid + 3]):
        symbols.text((5, 3.75 - 0.95 * k), STRUT + f"{value:.3f}".replace("-", "$-$"), size=FINE)
    symbols.text((5, 0.75), STRUT + "and 1021 more numbers", size=FINE)
