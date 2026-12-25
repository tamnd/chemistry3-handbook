"""O2, Chapter 8, fig:mic-three-views. A thiol catches propenal: what you see, what the molecules do, what we write."""

from _o2_08 import FULL, FAR, figure, math, np, page, panel, say

from chb.figlib import elements as el

COLOURS = "real"
H = 2.5
R = {"C": 0.27, "O": 0.26, "H": 0.15, "S": 0.33}
ENAL = [("H", -1.22, -0.28), ("H", -0.92, 0.55), ("H", -0.02, -0.62), ("H", 0.62, 0.62), ("O", 1.08, -0.2), ("C", -0.8, 0.05), ("C", -0.1, -0.12), ("C", 0.55, 0.14)]


@figure("o2-08-three-views-thiol", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a red eye with a tear, an arrow down, and a clear eye. What the molecules do: a chain R with a yellow ball of sulfur and a ball of hydrogen beside a model of propenal, an arrow down, and one model in which the sulfur ball sits on the carbon atom farthest from oxygen. "
            "What we write: RSH and CH2=CH-CHO, an arrow, and RS-CH2-CH2-CHO, with the same count of atoms above and below.")
def views(c):
    page(c, FULL, H)
    for x0, x1, words in ((0.05, 3.45, "What you see"), (3.6, 8.9, "What the molecules do"), (9.05, 13.41, "What we write")):
        panel(c, x0, 0.65, x1, 6.3)
        say(c, (x0 + x1) / 2, 0.3, words)
    eye(c, 1.75, 5.05, True)
    eye(c, 1.75, 1.9, False)
    for x in (1.75, 6.25):
        c.path([(x, 3.85), (x, 3.15)], color="ink", width=1.0, arrow="->")
    stub(c, 4.3, 4.95)
    model(c, 4.95, 4.95, [("S", 0, 0), ("H", 0.42, 0.18)])
    model(c, 7.35, 4.95, ENAL)
    x, y = 6.75, 1.85
    c.segment((x - 1.65, y - 0.12), (x - 0.8, y + 0.05), color=FAR, width=9)
    stub(c, x - 2.3, y - 0.12)
    model(c, x, y, [("S", -1.65, -0.12), ("H", -0.62, 0.52), *ENAL[2:5], ("H", -0.3, 0.42), ("H", -1.0, 0.5), *ENAL[5:]])
    m = 11.23
    say(c, m, 5.3, r"$\mathrm{R{-}SH}$")
    say(c, m, 4.7, r"$\mathrm{CH_2{=}CH{-}CHO}$")
    say(c, m, 4.15, "R, S, 3 C, 5 H, O", "mutedtext")
    c.path([(m, 3.75), (m, 3.05)], color="ink", width=1.0, arrow="->")
    say(c, m, 2.35, r"$\mathrm{R{-}S{-}CH_2{-}CH_2{-}CHO}$")
    say(c, m, 1.75, "R, S, 3 C, 5 H, O", "mutedtext")


def stub(c, x, y):
    """The rest of the thiol."""
    c.segment((x, y), (x + 0.6, y), color="ink", width=2)
    c.rounded_rect(x - 0.33, y - 0.27, x + 0.33, y + 0.27, 0.1, fill="#E5E7EB", color="ink", width=0.9)
    say(c, x, y, "R")


def model(c, x, y, atoms):
    for s, u, v in atoms:
        el.atom(c, (x + u, y + v), s, r=R[s], show="none")


def eye(c, x, y, sore):
    """An eye, red with a tear or clear."""
    t = np.linspace(0, math.pi, 40)
    up = [(x - 1.15 * math.cos(a), y + 0.62 * math.sin(a)) for a in t]
    down = [(x + 1.15 * math.cos(a), y - 0.5 * math.sin(a)) for a in t]
    c.path(up + down, closed=True, fill="#F9D5D2" if sore else "white", color="ink", width=1.1)
    if sore:
        for s in (-1, 1):
            for b in (-0.12, 0.1):
                c.path([(x + 1.0 * s, y + b), (x + 0.75 * s, y + 1.6 * b), (x + 0.55 * s, y + 0.9 * b)], color="#C0392B", width=0.8)
        c.path([(x + 0.75, y - 0.45), (x + 0.6, y - 0.95), (x + 0.75, y - 1.12), (x + 0.9, y - 0.95)], closed=True, fill="#A9CDE8", color="#4A86B4", width=0.8)
    c.circle((x, y + 0.03), 0.4, fill="#8A6A4A", color="ink", width=0.8)
    c.circle((x, y + 0.03), 0.18, fill="ink", color=None)
    c.circle((x + 0.1, y + 0.16), 0.06, fill="white", color=None)
