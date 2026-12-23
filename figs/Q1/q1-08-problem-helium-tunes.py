"""Q1, Chapter 8, fig:hli-problem-helium-tunes. The strong lines of helium that we see, in two sets, and one line of the ion."""

from _q1_08 import INK, NEXT, NIGHT, SECOND, frame, light, page, read, text

from chb.figlib import figure

COLOURS = "real"
H = 3.0
HC = 1239.842                                                     # eV nm
LEVELS = {(r["configuration"], r["term"], int(r["J"])): float(r["level_eV"]) for r in read("helium-levels")}


def line(up, low):
    return HC / (LEVELS[up] - LEVELS[low])


T2S, T2P = ("1s.2s", "3S", 1), ("1s.2p", "3P*", 2)
S2S, S2P = ("1s.2s", "1S", 0), ("1s.2p", "1P*", 1)
FIRST_SET = [line(("1s.3p", "3P*", 2), T2S), line(("1s.4d", "3D", 3), T2P), line(("1s.4s", "3S", 1), T2P), line(("1s.3d", "3D", 3), T2P), line(("1s.3s", "3S", 1), T2P)]
SECOND_SET = [line(("1s.4d", "1D", 2), S2P), line(("1s.3p", "1P*", 1), S2S), line(("1s.3d", "1D", 2), S2P)]
ION = [HC / (SECOND * (1 / 9 - 1 / 16))]
ROWS = (("first set", FIRST_SET), ("second set", SECOND_SET), ("one more", ION))
assert [round(w) for _, ws in ROWS for w in ws] == [389, 447, 471, 588, 707, 492, 502, 668, 469]


@figure("q1-08-problem-helium-tunes", size=(NEXT, H), kind="spectrum",
        alt="Three dark strips with bright lines over an axis of wavelength from 380 to 720 nanometres. First set: 389, 447, 471, 588 and 707. Second set: 492, 502 and 668. One more line in the third strip: 469.")
def tunes(c):
    page(c, NEXT, H)
    f = frame(c, (380, 720), (0, 3), (2.0, 0.95, 12.3, 7.1))
    for i, (name, lines) in enumerate(ROWS):
        y = 2.62 - i
        c.path([f(380, y - 0.38), f(720, y - 0.38), f(720, y + 0.12), f(380, y + 0.12)], closed=True, color=None, fill=NIGHT, layer=0)
        text(c, *f(380, y - 0.13), name, INK, "left", gap=5)
        for w in lines:
            c.segment(f(w, y - 0.38), f(w, y + 0.12), color=light(w), width=2.4)
            near = {492: -6, 502: 6}.get(round(w), 0)
            text(c, *f(w + near, y + 0.12), f"{w:.0f}", INK, "above", gap=2)
    c.path([f(380, 0), f(720, 0)], color=INK, width=0.6)
    for t in (400, 450, 500, 550, 600, 650, 700):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    text(c, *f(720, 0), "nm", INK, "right", gap=4)
