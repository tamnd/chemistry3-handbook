"""I3, Chapter 6, Section 3: a cone round a phosphine. fig:tol-cone, fig:tol-measured, fig:tol-mixed, fig:tol-share, fig:tol-mesh, fig:tol-gear,
fig:tol-check-cone, and the net of the paper lab, fig:tol-net."""

import math

from _i3 import (
    CARBON,
    CHLORINE,
    EDGE,
    GIFT,
    HYDROGEN,
    METAL,
    OTHER,
    PHOSPHINE,
    SHORE,
    SOFT,
    bold,
    page,
    panel,
    say,
)
from _i3_complex import HUE, SIZE, Mol, draw, laid
from _i3_phosphines import CONE, FAR, cone, name, on_metal, phosphine, record, share
from chb.figlib import FULL, figure, tint

COLOURS = "real"


def fan(c, o, a, b, r, **kw):
    """A sector with its tip at o, from a to b degrees."""
    pts = [o] + [(o[0] + r * math.cos(math.radians(a + (b - a) * k / 40)), o[1] + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)]
    c.polygon(pts, **kw)


@figure("i3-06-cone-in-space", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Two phosphines on a metal with their cones. Left trimethylphosphine in a cone of 118 degrees, right triphenylphosphine in a flatter cone of 145 degrees. The tip "
            "of each cone is the metal, and the cone opens round the phosphine.")
def in_space(c):
    page(c, FULL, 2.75)
    k, turn, tilt = 0.6, 20, 14
    for x, which, long in ((3.3, "PMe3", 5.2), (10.0, "PPh3", 5.6)):
        o = (x, 1.75)
        half = CONE[which] / 2
        cone(c, o, (0, 0, 1), half, long, turn, tilt, k, light=0.85)
        draw(c, o, on_metal(which, "M", hydrogen=True, spin=15), turn, tilt, k)
        cone(c, o, (0, 0, 1), half, long, turn, tilt, k, front=True)
        c.label(o, r"\mathrm{M}", pos="center", gap=0, size="scriptsize", tick=True)
        say(c, x, 0.85, name(which))
        say(c, x, 0.35, bold(f"{CONE[which]:.0f}°"), color=PHOSPHINE)


@figure("i3-06-how-the-angle-is-measured", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A slice through a metal and trimethylphosphine. From the metal a line goes straight up through phosphorus at 228 picometres. A second line touches the ball of the "
            "outermost hydrogen atom. The angle between them is half the cone angle.")
def measured(c):
    page(c, FULL, 2.75)
    o, k = (4.45, 0.75), 1.25
    p = phosphine("PMe3")
    put = lambda q: (o[0] + k * q[0], o[1] + k * (q[2] + FAR))
    h = p.atoms[2][1]                                                  # the hydrogen of the first arm that lies in the plane and points outward and down
    d = math.hypot(h[0], h[2] + FAR)
    half = math.degrees(math.atan2(h[0], h[2] + FAR) + math.asin(1.0 / d))
    fan(c, o, 90 - half, 90 + half, 4.95, fill=tint(PHOSPHINE, 0.9), color=None)
    c.segment(o, (o[0], 5.75), color=SHORE, width=1.0, dash="dashed")
    for s in (1, -1):
        arm = lambda q, s=s: (o[0] + s * k * q[0], o[1] + k * (q[2] + FAR))
        c.segment(o, (o[0] + s * 4.95 * math.sin(math.radians(half)), o[1] + 4.95 * math.cos(math.radians(half))), color=PHOSPHINE, width=1.6)
        for i, r, hue in ((1, 1.7, CARBON), (2, 1.0, HYDROGEN)):
            c.circle(arm(p.atoms[i][1]), k * r if i == 2 else 0.9, fill=tint(hue, 0.85), color=hue, width=1.0, opacity=0.75)
        c.segment(put((0, 0, 0)), arm(p.atoms[1][1]), color=EDGE, width=2.0)
        c.segment(arm(p.atoms[1][1]), arm(h), color=EDGE, width=1.6)
        for q, w in ((p.atoms[1][1], "C"), (h, "H")):
            c.label(arm(q), rf"\mathrm{{{w}}}", pos="center", gap=0, halo=True)
    c.circle(put((0, 0, 0)), 0.36, fill=tint(PHOSPHINE, 0.62), color=PHOSPHINE, width=1.2)
    c.label(put((0, 0, 0)), r"\mathrm{P}", pos="center", gap=0)
    c.circle(o, 0.33, fill="#CBD5E1", color=EDGE, width=1.1)
    c.label(o, r"\mathrm{M}", pos="center", gap=0)
    say(c, o[0] + 0.12, 2.75, "228 pm", pos="right", color=METAL)
    c.arc(o, 1.45, 90 - half, 90, color=PHOSPHINE, width=1.1)
    c.label((o[0] + 0.55, o[1] + 0.95), r"\theta/2", pos="center", gap=0, color=PHOSPHINE)
    for k2, w in enumerate((bold("1") + " Put the metal 228 pm from P.", bold("2") + " Turn the groups inward,", "    as small as they get.", bold("3") + " Lay a line from the metal",
                            "    along the last hydrogen.", bold("4") + r" Its angle to the axis is $\theta/2$.")):
        say(c, 8.95 if not w.startswith(" ") else 9.22, 5.6 - 0.62 * k2, w.strip(), pos="right")
    say(c, 8.95, 1.2, "A slice. The third group stands", pos="right", size="footnotesize", color="mutedtext")
    say(c, 8.95, 0.78, "in front of the page.", pos="right", size="footnotesize", color="mutedtext")


def halves(c, y, rows, r=1.45, answer=True, x0=1.55, step=2.95):
    for k, (word, half) in enumerate(rows):
        o = (x0 + step * k, y)
        c.segment(o, (o[0], y + r + 0.15), color=SHORE, width=1.0, dash="dashed")
        fan(c, o, 90 - half, 90, r, fill=tint(PHOSPHINE, 0.72), color=PHOSPHINE, width=1.1)
        c.circle(o, 0.12, fill="#CBD5E1", color=EDGE, width=1.0)
        say(c, o[0] + 0.3, y - 0.42, word)
        if answer:
            say(c, o[0] + 0.42, y + 0.72, f"{half:g}°")


@figure("i3-06-mixed-cone", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three half angles side by side: methyl 59 degrees, phenyl 72.5, phenyl 72.5. Then the mean of the three, 68 degrees, drawn to both sides as a cone of 136 degrees.")
def mixed(c):
    page(c, FULL, 1.75)
    halves(c, 1.6, (("methyl", 59.0), ("phenyl", 72.5), ("phenyl", 72.5)))
    c.arrow((9.35, 2.2), (10.0, 2.2), color="ink", width=1.4)
    say(c, 9.67, 2.6, "mean", size="footnotesize")
    o = (11.7, 1.6)
    fan(c, o, 22, 158, 1.45, fill=tint(PHOSPHINE, 0.72), color=PHOSPHINE, width=1.1)
    c.segment(o, (o[0], 3.2), color=SHORE, width=1.0, dash="dashed")
    c.circle(o, 0.12, fill="#CBD5E1", color=EDGE, width=1.0)
    say(c, 11.7, 3.65, r"$2 \times 68° = 136°$")
    say(c, 11.7, 1.18, name("PMePh2") if "PMePh2" in CONE else r"$\mathrm{PMePh_2}$")
    say(c, 4.5, 0.35, r"$(59 + 72.5 + 72.5)/3 = 68$")


@figure("i3-06-check-compute-a-cone", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three phosphines with mixed groups, A with two ethyl and one phenyl, B with one tert-butyl and two phenyl, C with two methyl and one phenyl. Below a small list of cone "
            "angles: methyl 118, ethyl 132, phenyl 145, tert-butyl 182.")
def check_cone(c):
    page(c, FULL, 1.6)
    for x, w, groups in ((2.3, "A", ("Et", "Et", "Ph")), (6.7, "B", (r"{}^{t}Bu", "Ph", "Ph")), (11.1, "C", ("Me", "Me", "Ph"))):
        panel(c, x - 2.1, 1.05, x + 2.1, 3.95)
        say(c, x - 1.8, 3.6, bold(w))
        o = (x, 1.95)
        for a, g in zip((150, 90, 30), groups, strict=True):
            q = (o[0] + 1.15 * math.cos(math.radians(a)), o[1] + 1.15 * math.sin(math.radians(a)))
            c.segment(o, q, color=EDGE, width=1.8)
            c.circle(q, 0.38, fill=tint(CARBON, 0.8), color=CARBON, width=1.0)
            c.label(q, rf"\mathrm{{{g}}}", pos="center", gap=0)
        c.segment(o, (x, 1.2), color=SHORE, width=1.2, dash="dashed")
        c.circle(o, 0.3, fill=tint(PHOSPHINE, 0.62), color=PHOSPHINE, width=1.1)
        c.label(o, r"\mathrm{P}", pos="center", gap=0)
    say(c, 6.7, 0.5, r"PMe$_3$ 118°\quad PEt$_3$ 132°\quad PPh$_3$ 145°\quad P\,$^t$Bu$_3$ 182°")


@figure("i3-06-share-of-the-sphere", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph of the covered part of the sphere against the cone angle from 60 to 200 degrees. The curve rises from 7 to 59 percent. Marked: hydrogen 14 percent, methyl 24, "
            "phenyl 35, cyclohexyl 46, tert-butyl 51, ortho-tolyl 56. Two small spheres show a cap of 24 and of 51 percent.")
def share_graph(c):
    page(c, FULL, 2.75)
    X, Y = lambda a: 1.7 + (a - 60) * 7.6 / 140, lambda s: 1.0 + s * 5.2 / 0.65
    c.arrow((X(60), Y(0)), (X(204), Y(0)), color="ink", width=1.0)
    c.arrow((X(60), Y(0)), (X(60), Y(0.66)), color="ink", width=1.0)
    for s in range(1, 7):
        c.segment((X(60), Y(s / 10)), (X(200), Y(s / 10)), color="light", width=0.6)
        say(c, X(60) - 0.15, Y(s / 10), f"{10 * s} \\%", pos="left", size="footnotesize")
    for a in range(60, 201, 20):
        c.segment((X(a), Y(0) - 0.07), (X(a), Y(0)), color="ink", width=0.9)
        say(c, X(a), Y(0) - 0.33, f"{a}°", size="footnotesize")
    c.segment((X(180), Y(0)), (X(180), Y(0.5)), color=GIFT, width=0.9, dash="dashed")
    c.segment((X(60), Y(0.5)), (X(180), Y(0.5)), color=GIFT, width=0.9, dash="dashed")
    c.path([(X(a), Y(share(a))) for a in range(60, 201, 2)], color=PHOSPHINE, width=1.8)
    for p, dx, dy, side in (("PH3", 0.15, -0.3, "right"), ("PMe3", 0.15, -0.3, "right"), ("PPh3", 0.18, -0.28, "right"), ("PCy3", 0.68, -0.22, "right"),
                            ("PtBu3", -0.15, 0.32, "left"), ("P(o-Tol)3", -0.1, 0.36, "left")):
        a = CONE[p]
        c.circle((X(a), Y(share(a))), 0.1, fill=PHOSPHINE, color="white", width=0.8)
        say(c, X(a) + dx, Y(share(a)) + dy, name(p), pos=side)
    say(c, X(60) + 0.15, Y(0.65), "part of the sphere that the cone covers", pos="right")
    say(c, X(200), Y(0) - 0.75, r"cone angle $\theta$", pos="left")
    for y, a in ((4.85, 118), (1.95, 182)):
        o, r = (11.7, y), 1.05
        c.circle(o, r, fill=SOFT, color=SHORE, width=1.0)
        pts = [(o[0] + r * math.sin(math.radians(t)), o[1] + r * math.cos(math.radians(t))) for t in range(-a // 2, a // 2 + 1)]
        w, h = r * math.sin(math.radians(a / 2)), o[1] + r * math.cos(math.radians(a / 2))
        low = [(o[0] + w * math.cos(math.radians(t)), h - 0.18 * w * math.sin(math.radians(t))) for t in range(0, 181, 6)]
        c.polygon(pts + low, fill=tint(PHOSPHINE, 0.6), color=PHOSPHINE, width=1.0)
        for s in (1, -1):
            c.segment(o, (o[0] + s * w, h), color=EDGE, width=0.9)
        c.circle(o, 0.07, fill=METAL, color=METAL)
        say(c, 11.7, y - 1.4, f"{a}°: {100 * share(a):.0f} \\%")


THREE = {"P1": ("a", PHOSPHINE), "P2": ("b", GIFT), "P3": ("e", HYDROGEN)}


def tinted():
    """IrCl(PPh3)3 without hydrogen, each phosphine in its own tone. Turned so that the flat square is seen from its corner with chlorine."""
    mol, labels = record(4102955, hydrogen=False)
    owner = {}
    for w in THREE:
        todo = [labels.index(w)]
        while todo:
            k = todo.pop()
            owner[k] = w
            todo += [b if a == k else a for a, b in mol.bonds if k in (a, b) and 0 not in (a, b) and (b if a == k else a) not in owner]
    atoms = []
    for k, (kind, p) in enumerate(mol.atoms):
        if k in owner:
            tag, hue = THREE[owner[k]]
            kind_ = f"{kind}{tag}"
            HUE[kind_], SIZE[kind_] = hue, SIZE[kind]
            kind = kind_
        atoms.append((kind, p))
    return Mol(atoms, mol.bonds), labels


@figure("i3-06-cones-that-mesh", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="A crystal structure of an iridium atom with one chlorine and three triphenylphosphines, each phosphine in its own tone. The benzene rings of one stand in the gaps of the "
            "next. Beside it the sum: 35 and 35 and 35 is 105 percent of a sphere, and still all three are there.")
def mesh(c):
    page(c, FULL, 3.1)
    mol, labels = tinted()
    at = lambda w: mol.atoms[labels.index(w)][1]
    view = laid((mol.atoms, mol.bonds), (0, 0, 0), at("P2"), [-t for t in at("Cl1")])
    draw(c, (4.0, 3.7), view, 25, 18, 0.62)
    say(c, 9.0, 6.9, bold("The sum of the cones"), pos="right")
    for k, (w, (_, hue)) in enumerate(THREE.items()):
        y = 6.2 - 0.62 * k
        c.circle((9.2, y), 0.16, fill=tint(hue, 0.62), color=hue, width=1.0)
        say(c, 9.55, y, f"phosphine {k + 1}: 35 \\%", pos="right")
    c.segment((9.0, 4.55), (12.6, 4.55), color="ink", width=0.9)
    say(c, 9.55, 4.15, bold("together 105 \\%"), pos="right")
    say(c, 9.0, 3.2, "More than the whole sphere,", pos="right")
    say(c, 9.0, 2.75, "and there is a chlorine too.", pos="right")
    say(c, 9.0, 1.95, "The crystal does not mind.", pos="right")
    say(c, 9.0, 1.5, "The rings stand in the gaps", pos="right")
    say(c, 9.0, 1.05, "of their neighbours.", pos="right")
    say(c, 4.0, 0.2, "from a crystal at 293 K, hydrogen atoms left out", size="footnotesize", color="mutedtext")


def rotor(c, o, r, start, hue):
    """Three blades seen from above."""
    pts = []
    for k in range(180):
        a = 2 * math.pi * k / 180
        s = 0.55 + 0.45 * math.cos(3 * (a - math.radians(start)))
        pts.append((o[0] + r * s * math.cos(a), o[1] + r * s * math.sin(a)))
    c.polygon(pts, fill=tint(hue, 0.7), color=hue, width=1.2)
    c.circle(o, 0.12, fill=hue, color=hue)


@figure("i3-06-cone-or-gear", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two phosphines side by side, seen from above. Left as two round cones that overlap, so that there seems to be no room. Right as two wheels with three blades each: a blade of "
            "the one stands in the gap of the other, at the same distance.")
def gear(c):
    page(c, FULL, 1.95)
    panel(c, 0.1, 0.1, 6.6, 4.85, "as two cones")
    panel(c, 6.8, 0.1, 13.3, 4.85, "as two gears")
    r, apart = 1.35, 2.1
    for s, hue in ((-1, PHOSPHINE), (1, GIFT)):
        c.circle((3.35 + s * apart / 2, 2.6), r, fill=tint(hue, 0.7), color=hue, width=1.2, opacity=0.6)
        c.circle((3.35 + s * apart / 2, 2.6), 0.12, fill=hue, color=hue)
        rotor(c, (10.05 + s * apart / 2, 2.6), r, 0, hue)
        c.circle((10.05 + s * apart / 2, 2.6), r, color=SHORE, width=0.8, dash="dashed")
    say(c, 3.35, 0.65, "They overlap: no room.", color=OTHER)
    say(c, 10.05, 0.65, "A blade stands in a gap: room.", color=CHLORINE)


NETS = (60, 90, 109, 120, 145)


@figure("i3-06-net-of-a-cone", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left the net of a cone: a sector of a circle with radius s and the angle alpha. Right the rolled cone with the cone angle theta at the tip and "
            "the same length s along the wall. Below, a table with the angle of the sector for five cones.")
def net(c):
    page(c, FULL, 2.7)
    o, r = (2.75, 4.15), 2.35
    al = 360 * math.sin(math.radians(145 / 2))
    c.circle(o, r, color=SHORE, width=0.8, dash="dashed")
    fan(c, o, 90 + (360 - al) / 2, 90 + (360 - al) / 2 + al, r, fill=tint(PHOSPHINE, 0.85), color=PHOSPHINE, width=1.4)
    c.arrow(o, (o[0] - 0.985 * r * math.cos(math.radians(20)), o[1] - 0.985 * r * math.sin(math.radians(20))), color="ink", width=0.9)
    c.label((o[0] - 1.1, o[1] - 0.12), "s", pos="center", gap=0)
    c.arc(o, 0.5, 90 + (360 - al) / 2, 90 + (360 - al) / 2 + al, color="ink", width=0.9)
    c.label((o[0] + 0.55, o[1] - 0.62), r"\alpha", pos="center", gap=0)
    say(c, 2.75, 1.45, "the sheet, with a gap", size="footnotesize")
    c.arrow((5.4, 4.1), (6.2, 4.1), color="ink", width=1.6)
    say(c, 5.8, 4.45, "roll", size="footnotesize")
    t, half = (8.9, 3.1), 72.5
    k = 2.35
    w, h = k * math.sin(math.radians(half)), k * math.cos(math.radians(half))
    ring = [(t[0] + w * math.cos(math.radians(a)), t[1] + h + 0.3 * w * math.sin(math.radians(a))) for a in range(0, 360, 5)]
    c.polygon([(t[0], t[1])] + [q for q in ring if q[1] <= t[1] + h + 1e-9], fill=tint(PHOSPHINE, 0.8), color=None)
    c.polygon(ring, fill=tint(PHOSPHINE, 0.92), color=PHOSPHINE, width=1.2)
    for s in (1, -1):
        c.segment(t, (t[0] + s * w * 0.995, t[1] + h - 0.06), color=PHOSPHINE, width=1.4)
    c.label((t[0] + 1.5, t[1] + 0.05), "s", pos="center", gap=0)
    c.label((t[0], t[1] + 0.33), r"\theta", pos="center", gap=0)
    say(c, 8.9, 2.55, "the cone stands on its tip", size="footnotesize")
    c.label((12.1, 4.5), r"\alpha = 360° \cdot \sin\frac{\theta}{2}", pos="center", gap=0)
    for j, word in enumerate((r"cone angle $\theta$", r"sector $\alpha$")):
        say(c, 0.2, 0.85 - 0.55 * j, word, pos="right")
    for j, a in enumerate(NETS):
        x = 4.4 + 1.85 * j
        say(c, x, 0.85, f"{a}°")
        say(c, x, 0.3, bold(f"{360 * math.sin(math.radians(a / 2)):.0f}°"), color=PHOSPHINE)
    c.segment((0.1, 0.57), (13.3, 0.57), color="light", width=0.8)


