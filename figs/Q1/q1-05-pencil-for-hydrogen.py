"""Q1, Chapter 5, fig:hat-pencil-for-hydrogen, the still picture of interactive/pencil-for-hydrogen: u for three trial energies with steps of 10 pm."""

from _q1_05 import HBAR2, INK, KINETIC, MOST, PLUS, POTENTIAL, PULL, frame, page, text

from chb.figlib import figure

H = 2.7


def pencil(energy, step=0.010, far=0.40, l=0):
    """The rule of the pencil on the line of eq:hat-line-numbers: heights of u at 0, 1, 2 ... steps, with the first height 1."""
    v = lambda r: -PULL / r + HBAR2 * l * (l + 1) / r ** 2
    k = step * step / HBAR2
    out, change = [0.0, 1.0], 1.0
    for i in range(1, round(far / step)):
        change += k * (v(i * step) - energy) * out[-1]
        out.append(out[-1] + change)
    return out


def level(low, high, step):
    for _ in range(60):
        m = (low + high) / 2
        low, high = (m, high) if pencil(m, step, 0.60)[-1] > 0 else (low, m)
    return low


assert round(level(-15, -11, 0.010), 2) == -13.49 and round(level(-15, -11, 0.005), 1) == -13.6
_a, _b = pencil(-14.0), pencil(-13.0)
assert _a.index(max(_a[:15])) in (5, 6) and min(_a[8:]) > 1 and _b[20] > 0 and abs(_b[21]) < 0.02 and _b[22] < 0
LINES = ((-14.0, KINETIC, "dashed", "$-14.0$ eV: up"), (level(-15, -11, 0.010), PLUS, "solid", "$-13.49$ eV"), (-13.0, POTENTIAL, "dotted", "$-13.0$ eV: down"))


@figure("q1-05-pencil-for-hydrogen", size=(MOST, H), kind="graph",
        alt="Three curves of u from the nucleus to 350 picometres. All of them climb to a hill near 55 picometres and come down. The one for minus 14.0 electronvolts turns up at 200, the one for minus 13.0 goes through the axis at 210 and "
            "falls, and the one for minus 13.49 lies down on the axis.")
def three(c):
    page(c, MOST, H)
    f = frame(c, (0, 350), (-1.9, 3.6), (0.9, 0.7, 10.2, 5.9))
    f.axes("r", "u", "pm", "", xticks=(0, 50, 100, 150, 200, 250, 300, 350), yticks=(0,), over=(0.3, 0.3), xat=-1.9)
    c.segment(f(0, 0), f(350, 0), color=INK, width=0.7)
    for e, col, dash, words in LINES:
        pts = [(10 * i, h) for i, h in enumerate(pencil(e)) if -1.9 < h < 3.6 and 10 * i <= 350]
        last = next((i for i in range(1, len(pts)) if pts[i][0] - pts[i - 1][0] > 10), len(pts))
        c.path([f(*p) for p in pts[:last]], color=col, width=1.7, dash=dash)
        if dash == "solid":
            for p in pts[:last]:
                c.point(f(*p), color=col, r=1.2)
    text(c, *f(252, 2.6), LINES[0][3], KINETIC, "left", gap=2)
    text(c, *f(300, 0.0), LINES[1][3], PLUS, "above", gap=6)
    text(c, *f(245, -1.25), LINES[2][3], POTENTIAL, "left", gap=2)
