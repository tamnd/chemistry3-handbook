"""Q1, Chapter 2, fig:box-thicker-wall, the still picture of interactive/thicker-wall. A wave of 1 eV meets a wall of 5 eV that is 0.2 nm thick.

The complete wave has two parts that swing out of step. The picture is the part that one sees at one moment: the real part, chosen so that the hill behind the wall is easy to see."""

from _q1_02 import FULL, HBAR2, INK, POTENTIAL, SQUARE, TOTAL, block, frame, math, np, page, text, wave

from chb.figlib import figure

H = 2.9
E, V, D = 1.0, 5.0, 0.2
K, Q = math.sqrt(E / HBAR2), math.sqrt((V - E) / HBAR2)


def passed(d):
    """The share of the electrons that get through a wall of the thickness d (nm), and the wave as a function of the place."""
    a = np.array([[1, -1, -1, 0], [-1j * K, -Q, Q, 0], [0, np.exp(Q * d), np.exp(-Q * d), -np.exp(1j * K * d)],
                  [0, Q * np.exp(Q * d), -Q * np.exp(-Q * d), -1j * K * np.exp(1j * K * d)]], dtype=complex)
    r, p, m, t = np.linalg.solve(a, np.array([-1, -1j * K, 0, 0], dtype=complex))

    def psi(x):
        if x < 0:
            return np.exp(1j * K * x) + r * np.exp(-1j * K * x)
        return p * np.exp(Q * x) + m * np.exp(-Q * x) if x < d else t * np.exp(1j * K * x)

    return abs(t) ** 2, psi


assert [f"{passed(d)[0]:.2g}" for d in (0.1, 0.2, 0.3, 0.4, 0.5)] == ["0.3", "0.042", "0.0055", "0.00071", "9.1e-05"]


@figure("q1-02-thicker-wall", size=(FULL, H), kind="graph",
        alt="An energy axis with a wall 5 electronvolts high and 0.2 nanometres thick. A line at 1 electronvolt goes straight through. On it a wave comes from the left, falls inside the wall, and goes on behind it with the same "
            "length and about one tenth of the height. Under it: a share of 0.042 gets through.")
def wall(c):
    page(c, FULL, H)
    f = frame(c, (-2.6, 2.6), (-0.9, 5.4), (0.4, 0.9, 13.1, 6.4))
    base = f(0, E)[1]
    block(c, f(0, 0)[0], f(0, -0.9)[1], f(D, 0)[0], f(0, V)[1])
    c.path([f(-2.6, -0.9), f(0, -0.9), f(0, V), f(D, V), f(D, -0.9), f(2.6, -0.9)], color=POTENTIAL, width=1.6)
    c.segment(f(-2.6, E), f(2.6, E), color=TOTAL, width=0.8)
    share, psi = passed(D)
    # the moment: a hill stands at the far side of the wall
    turn = np.exp(-1j * np.angle(psi(D)))
    unit = 0.72
    wave(c, [(f(x, 0)[0], base + unit * (psi(x) * turn).real) for x in np.linspace(-2.6, 2.6, 1200)], base)
    length = 2 * math.pi / K
    assert round(length, 2) == 1.23
    text(c, *f(D / 2, V), "5 eV", INK, "above", gap=3)
    text(c, *f(-1.5, 3.9), "1 eV comes in", INK)
    text(c, *f(1.5, 3.9), "1 eV goes on", INK)
    text(c, *f(1.5, 3.2), f"share {share:.3f}", SQUARE)
    text(c, *f(D / 2, -0.9), "0.2 nm", INK, "below", gap=4)
