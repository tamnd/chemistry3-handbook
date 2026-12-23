"""Q1, Chapter 5, fig:hat-computed-over-measured. Four measured lines (NIST) over the four lines of eq:hat-levels with the reduced mass."""

from _q1_05 import FULL, INK, LIGHT, SEEN, page, text, wavelength

from chb.figlib import figure

COLOURS = "real"
H = 2.35
LEFT, RIGHT, LOW, HIGH = 2.7, 13.1, 390.0, 680.0


def at(nm):
    return LEFT + (RIGHT - LEFT) * (nm - LOW) / (HIGH - LOW)


@figure("q1-05-computed-over-measured", size=(FULL, H), kind="spectrum",
        alt="Two dark strips over each other with one scale from 400 to 680 nanometres. The upper one, measured, has lines at 410.29, 434.17, 486.27 and 656.46 nanometres. The lower one, computed, has lines at the same places: 410.29, 434.17, "
            "486.27 and 656.47.")
def strips(c):
    page(c, FULL, H)
    for y, name, lines in ((3.55, "measured", SEEN), (1.95, "computed", {n: wavelength(n) for n in SEEN})):
        c.path([(LEFT, y), (RIGHT, y), (RIGHT, y + 1.0), (LEFT, y + 1.0)], closed=True, color=None, fill="#101010")
        text(c, LEFT, y + 0.5, name, INK, "left", gap=5, size="small")
        for n, nm in lines.items():
            c.segment((at(nm), y + 0.04), (at(nm), y + 0.96), color={3: "#FF4040", 4: "#35D0E0", 5: "#8A80FF", 6: "#B38BFF"}[n], width=1.8)
            text(c, at(nm) + {6: -0.3, 5: 0.3}.get(n, 0), y + 1.24 if name == "measured" else y - 0.25, f"{nm:.2f}", LIGHT[n], gap=0)
    c.arrow((LEFT, 1.05), (RIGHT + 0.15, 1.05), color=INK, width=0.6)
    for t in (400, 450, 500, 550, 600, 650):
        c.segment((at(t), 1.05), (at(t), 0.93), color=INK, width=0.6)
        text(c, at(t), 0.65, str(t), INK, gap=0)
    text(c, 0.1, 0.65, "wavelength (nm)", INK, "right", gap=0)
