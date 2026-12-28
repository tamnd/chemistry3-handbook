"""M2, Chapter 5, opening and Section 5.1: two white powders, spots and rings, and what stands on the axis."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_05 import (
    GOLD,
    KIND,
    MARK,
    POTASH,
    RECORD,
    SALT,
    WRONG,
    angle,
    bell,
    draw,
    frame,
    lines,
    page,
    spots,
    trace,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import physics as ph


@figure("m2-05-opening-two-white-powders", size=(FULL, 2.7), kind="graph",
        alt="Two patterns one above the other, from 20 to 60 degrees. The first powder has peaks at 27.4, 31.7, 45.4, 53.9 and 56.5 "
            "degrees. The second has four peaks at 28.3, 40.5, 50.2 and 58.6 degrees and dashed rings at two empty places.")
def opening(c):
    page(c, FULL, 2.7)
    for y, solid, color, words in ((3.65, "NaCl", SALT, "powder A"), (0.75, "KCl", POTASH, "powder B")):
        f = frame(c, (2.0, y, 12.1, y + 2.6), 20, 60, range(20, 61, 10), numbers=y < 1, axis=y < 1)
        rows = [r for r in lines(solid, 20, 60) if solid == "NaCl" or sum(r[0]) % 2 == 0]
        draw(c, f, rows, color)
        c.text((0.05, y + 1.2), words, pos="right", gap=0, color=color)
        if solid == "KCl":
            for n in (3, 11):
                at = angle(RECORD[solid] / math.sqrt(n))
                c.circle(f(at, 0.17), 0.36, color=WRONG, width=1.0, dash="dashed")
                c.text(f(at - 0.9, 0.32), "nothing", pos="above", gap=3, color=WRONG, size="footnotesize")


@figure("m2-05-three-views-a-pattern", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three panels. A dish with a white powder. Six grains with rows of planes at different slopes, one of them struck by a ray "
            "that leaves at an angle. A list of angles and distances, 31.7 degrees and 282 pm in the first row.")
def views(a, b, s):
    ch.three_views(a, b, s, height=9)
    a.polygon([(2.0, 3.0), (8.0, 3.0), (8.6, 4.2), (1.4, 4.2)], fill="light", color="ink")
    x = np.linspace(1.9, 8.1, 60)
    a.polygon([(1.9, 4.2), *zip(x, 4.2 + 2.0 * np.sin(np.pi * (x - 1.9) / 6.2) ** 1.5, strict=True), (8.1, 4.2)], fill="white", color="ink")
    for px, py in np.random.default_rng(5).uniform((3.2, 4.4), (6.8, 5.3), (28, 2)):
        a.point((px, py), color="muted", r=0.45)
    a.text((5, 1.7), "a white powder")
    for k, (cx, cy, turn) in enumerate(((2.3, 6.9, 70), (5.4, 7.2, 20), (8.2, 6.4, 125), (2.1, 3.4, 150), (5.2, 3.9, -15.85), (8.1, 3.0, 95))):
        r, t = 1.35, math.radians(turn)
        edge = [(cx + r * math.cos(t + q), cy + r * math.sin(t + q)) for q in (0.3, 1.3, 2.5, 3.6, 4.6, 5.5)]
        b.polygon(edge, fill=tint(GOLD, 0.75) if k == 4 else "light", color="ink", width=0.6)
        for j in (-2, -1, 0, 1, 2):
            u = (math.cos(t), math.sin(t))
            m = (cx - 0.36 * j * u[1], cy + 0.36 * j * u[0])
            h = 0.95 - 0.14 * abs(j)
            b.segment((m[0] - h * u[0], m[1] - h * u[1]), (m[0] + h * u[0], m[1] + h * u[1]), color="muted", width=0.6)
    t = math.radians(-31.7)
    b.arrow((0.2, 3.9), (5.2, 3.9), color=MARK, width=1.1)
    b.arrow((5.2, 3.9), (5.2 + 4.0 * math.cos(t), 3.9 + 4.0 * math.sin(t)), color=MARK, width=1.1)
    b.text((3.5, 0.9), "one grain answers", color=MARK)
    s.label((2.8, 7.9), r"2\theta", pos="center")
    s.label((7.2, 7.9), r"d", pos="center")
    s.segment((0.8, 7.2), (9.2, 7.2), width=0.5)
    for k, n in enumerate((4, 8, 12, 16)):
        d = RECORD["NaCl"] / math.sqrt(n)
        s.text((2.8, 6.2 - 1.25 * k), rf"{angle(d):.1f}$^\circ$", pos="center")
        s.text((7.2, 6.2 - 1.25 * k), f"{d:.0f} pm", pos="center")


@figure("m2-05-spots-become-rings", size=(FULL, 2.25), panels=3, kind="drawing",
        alt="Three square screens. One crystal gives a few spots. Ten crystals give many spots at five distances from the middle. "
            "A thousand crystals fill five rings round the middle.")
def rings(*cs):
    for c, count, words in zip(cs, (1, 10, 1000), ("one crystal", "ten crystals", "1000 crystals"), strict=True):
        c.view(-1.75, 1.75, -1.75, 1.75)
        c.caption = words
        c.polygon([(-1.7, -1.7), (1.7, -1.7), (1.7, 1.7), (-1.7, 1.7)], fill="white", color="ink", width=0.6)
        c.circle((0, 0), 0.07, fill="ink", color="ink")
        seen = set()
        for _, x, y in spots(count):
            key = (round(x, 2), round(y, 2))
            if key not in seen and max(abs(x), abs(y)) < 1.66:
                seen.add(key)
                c.point((x, y), color=MARK, r=1.7 if count < 100 else 0.5)


@figure("m2-05-ring-to-line", size=(FULL, 2.9), kind="drawing",
        alt="From above: a ray runs from the left to a powder. Beams leave at five angles. A detector walks along an arc from the "
            "straight direction to 90 degrees. Below, the count of the detector against the angle, with a peak for each beam.")
def ring_to_line(c):
    page(c, FULL, 2.9)
    o, r = np.array([3.6, 3.2]), 3.3
    c.arrow((0.3, 3.2), (3.3, 3.2), color="ink", width=1.1)
    c.text((0.3, 3.2), "one wavelength", pos="above right", gap=4)
    c.arc(o, r, 0, 90, color="muted", width=0.6, dash="dashed")
    c.segment(o, o + (r + 0.5, 0), color="muted", width=0.5, dash="dashed")
    rows = [q for q in lines("NaCl", 20, 60)]
    for _, at, _s in rows:
        t = math.radians(at)
        c.arrow(o + 0.25 * np.array([math.cos(t), math.sin(t)]), o + (r - 0.12) * np.array([math.cos(t), math.sin(t)]), color=SALT, width=0.9)
    c.circle(o, 0.22, fill="light", color="ink")
    c.text(o + (0, -0.25), "powder", pos="below", gap=2)
    t = math.radians(74)
    u = np.array([math.cos(t), math.sin(t)])
    n = np.array([-u[1], u[0]])
    p = o + (r + 0.05) * u
    c.polygon([p - 0.28 * n, p + 0.28 * n, p + 0.28 * n + 0.42 * u, p - 0.28 * n + 0.42 * u], fill=tint(GOLD, 0.4), color="ink")
    c.text(p - 0.3 * n + 0.2 * u, "detector", pos="right", gap=3)
    c.angle(o, o + (1, 0), o + (math.cos(math.radians(27.4)), math.sin(math.radians(27.4))), r"2\theta", r=34)
    c.text(o + (r + 0.5, 0), r"$0^\circ$", pos="right", gap=2, size="footnotesize")
    f = frame(c, (7.9, 0.75, 12.35, 6.3), 20, 60, range(20, 61, 10), axis=True)
    draw(c, f, rows, SALT)
    c.text((8.0, 6.75), "counts at each angle", pos="right", gap=0)
    c.text((3.4, 0.9), "It walks along the arc and counts.", pos="center")


HYDROGEN = ((434.0, "#3B2FC9"), (486.1, "#0E8FA8"), (656.3, "#D11A2A"))


@figure("m2-05-what-is-on-the-axis", size=(FULL, 3.3), kind="graph",
        alt="Two rows. Above, light of three colours leaves a lamp, and the graph has lines at 434, 486 and 656 nanometres. Below, rays "
            "of one wavelength leave a powder at several angles, and the graph has lines at angles between 20 and 60 degrees.")
def axis(c):
    page(c, FULL, 3.3)
    c.text((0.1, 7.95), "spectrum: one direction, many wavelengths", pos="right", gap=0)
    c.circle((0.7, 6.1), 0.38, fill=tint(GOLD, 0.5), color="ink")
    for k, (w, color) in enumerate(HYDROGEN):
        y = 6.32 - 0.22 * k
        x = np.linspace(1.15, 3.9, 160)
        c.path(np.stack([x, y + 0.07 * np.sin(2 * math.pi * (x - 1.15) / (w / 1500))], axis=1), color=color, width=0.9)
    c.text((0.7, 5.6), "lamp", pos="below", gap=1)
    f = ph.Frame(c, (400, 700), (0, 1.1), box=(5.2, 5.0, 11.8, 7.4))
    c.path([f(400, 0), f(700, 0)], width=0.5)
    for t in (400, 500, 600, 700):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((11.8, 5.0), r"\lambda\,/\,\mathrm{nm}", pos="right", gap=3, size="footnotesize")
    x = np.linspace(400, 700, 1500)
    for w, color in HYDROGEN:
        h = {434.0: 0.45, 486.1: 0.65, 656.3: 1.0}[w]
        near = abs(x - w) < 8
        c.path(f.pts(x[near], h * bell(x[near], w, 3)), color=color, width=1.2)
    c.text((0.1, 3.75), "pattern: one wavelength, many directions", pos="right", gap=0)
    o = np.array([1.9, 1.05])
    c.arrow((0.2, 1.05), (1.7, 1.05), width=1.1)
    rows = lines("NaCl", 20, 60)
    for _, at, _s in rows:
        t = math.radians(at)
        c.arrow(o + 0.2 * np.array([math.cos(t), math.sin(t)]), o + 2.1 * np.array([math.cos(t), math.sin(t)]), color=SALT, width=0.8)
    c.segment(o, o + (2.2, 0), color="muted", width=0.5, dash="dashed")
    c.circle(o, 0.18, fill="light", color="ink")
    c.text(o + (0, -0.2), "powder", pos="below", gap=1)
    f = frame(c, (5.2, 0.75, 11.8, 3.2), 20, 60, range(20, 61, 10))
    draw(c, f, rows, SALT)


@figure("m2-05-check-which-axis", size=(FULL, 1.6), panels=3, share=False, kind="graph",
        alt="Three graphs with peaks. The axis of the first is the time in minutes, of the second the angle in degrees from 20 to 60, "
            "of the third the wavelength in nanometres from 400 to 700.")
def which(*cs):
    peaks = (((2.1, 0.5, 0.3), (4.6, 1.0, 0.45), (7.4, 0.35, 0.6)), None, ((450, 0.9, 40), (590, 0.6, 70)))
    axes = ((0, 10, (0, 5, 10), r"t\,/\,\mathrm{min}"), (20, 60, (20, 40, 60), r"2\theta\,/\,{}^\circ"), (400, 700, (400, 550, 700), r"\lambda\,/\,\mathrm{nm}"))
    for c, rows, (x0, x1, ticks, words) in zip(cs, peaks, axes, strict=True):
        c.view(-0.35, 4.05, -1.1, 2.45)
        f = ph.Frame(c, (x0, x1), (0, 1.1), box=(0.1, 0, 3.6, 2.3))
        c.path([f(x0, 0), f(x1, 0)], width=0.5)
        for t in ticks:
            c.tick(f(t, 0), (0, 1))
            c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
        c.label((1.85, -0.85), words, pos="center", size="footnotesize")
        x = np.linspace(x0, x1, 900)
        y = trace(lines("KBr", 20, 60), 20, 60, 0.7, 900)[1] if rows is None else sum(h * bell(x, a, w) for a, h, w in rows)
        c.path(f.pts(x, y), color=MARK, width=1.1)


assert [round(angle(RECORD["NaCl"] / math.sqrt(sum(i * i for i in k))), 1) for k in KIND] == [27.4, 31.7, 45.4, 53.9, 56.5]
