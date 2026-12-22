"""F4, Chapter 13, fig:wor-units. The repeating piece of five plastics, drawn by hand."""

from _f4_skel import bonds, ray
from _f4_world import MARK, STRUT, page, triangle

from chb.figlib import FULL, figure

COLOURS = "real"
B = 0.62


def brackets(c, x0, x1, y0, y1):
    for x, s in ((x0, 1), (x1, -1)):
        c.path([(x + 0.13 * s, y0), (x, y0), (x, y1), (x + 0.13 * s, y1)], width=1.1)
    c.label((x1 + 0.18, y0 - 0.02), "n", pos="center")


def letter(c, p, sign):
    colour = {"O": "#B91C1C", "Cl": "#15803D"}[sign]
    c.circle(p, 0.19, n=24, fill="white", color=None)
    c.label(p, rf"\mathrm{{{sign}}}", pos="center", color=colour)


def chain(c, x, y, side):
    """Two carbons of a chain and the bonds that leave the bracket. side: what the second carbon carries."""
    a, b = (x, y), ray((x, y), 30, B)
    c.segment(ray(a, 150, 1.25 * B), a, width=1.1)
    c.segment(a, b, width=1.1)
    c.segment(b, ray(b, -30, (1.5 if side == "ring" else 1.25) * B), width=1.1)
    top = 0.0
    if side:
        t = ray(b, 90, B)
        c.segment(b, t if side != "Cl" else ray(b, 90, B - 0.17), width=1.1)
        top = B
        if side == "Cl":
            letter(c, t, "Cl")
        if side == "ring":
            mid = ray(t, 90, B)
            ring = [ray(mid, -90 + 60 * k, B) for k in range(6)]
            bonds(c, ring, [(k, (k + 1) % 6, 2, 1) if k % 2 == 0 else (k, (k + 1) % 6) for k in range(6)])
            top = 3 * B
    brackets(c, x - 0.36, b[0] + (0.75 if side == "ring" else 0.36), y - 0.28, b[1] + top + 0.28)


@figure("f4-13-repeat-units", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Five pieces in brackets with the letter n. PET, code 1: O, two carbons, O, C with a double line to O, a benzene ring, C with a "
            "double line to O. PE, codes 2 and 4: two carbons. PVC, code 3: two carbons, one with Cl. PP, code 5: two carbons, one with "
            "a third carbon. PS, code 6: two carbons, one with a benzene ring.")
def repeat_units(c):
    page(c, FULL, 2.55)
    # PET: a flat chain with its ring in the middle
    y = 4.9
    triangle(c, 0.8, y, 0.62, "1", "PET", MARK)
    at = [(2.75, y)]
    for k in range(5):
        at.append(ray(at[-1], 30 if k % 2 == 0 else -30, B))
    ring = [at[5]]
    mid = ray(at[5], 0, B)
    # O C C O C(=O) ring
    o2 = ray(at[4], 90 if at[4][1] > y else -90, B)
    hexa = [ray(mid, 180 + 60 * k, B) for k in range(6)]
    del ring
    end = hexa[3]
    last = ray(end, 30, B)
    o3, out = ray(last, 90, B), ray(last, -30, 1.45 * B)
    c.segment(ray(at[0], 150, 1.35 * B), ray(at[0], 150, 0.17), width=1.1)
    for p, q, u, v in ((at[0], at[1], 0.17, 0), (at[1], at[2], 0, 0), (at[2], at[3], 0, 0.17), (at[3], at[4], 0.17, 0), (at[4], at[5], 0, 0),
                       (end, last, 0, 0), (last, out, 0, 0)):
        d = (q[0] - p[0], q[1] - p[1])
        c.segment((p[0] + d[0] * u / B, p[1] + d[1] * u / B), (q[0] - d[0] * v / B, q[1] - d[1] * v / B), width=1.1)
    for p, q in ((at[4], o2), (last, o3)):
        s = 1 if q[1] > p[1] else -1
        for d in (-0.05, 0.05):
            c.segment((p[0] + d, p[1]), (p[0] + d, q[1] - 0.18 * s), width=1.1)
    bonds(c, hexa, [(k, (k + 1) % 6, 2, 1) if k % 2 == 0 else (k, (k + 1) % 6) for k in range(6)])
    for p in (at[0], at[3], o2, o3):
        letter(c, p, "O")
    brackets(c, at[0][0] - 0.4, last[0] + 0.42, y - 0.95, y + 1.25)
    # the four with a chain of two
    for x, codes, name, side in ((1.6, "24", "PE", ""), (5.3, "3", "PVC", "Cl"), (8.55, "5", "PP", "CH3"), (11.55, "6", "PS", "ring")):
        n = len(codes)
        for k, digit in enumerate(codes):
            triangle(c, x - 1.0 + 1.2 * k if n > 1 else x - 0.9, 1.0 if n == 1 else 2.35, 0.5, digit, name if n == 1 else ("PE-HD", "PE-LD")[k], MARK)
        chain(c, x - 0.3 if n > 1 else x + 0.35, 0.55, side)
    c.text((9.9, 5.6), STRUT + "PET, polyethylene", pos="right", gap=0)
    c.text((9.9, 5.15), STRUT + "terephthalate, has", pos="right", gap=0)
    c.text((9.9, 4.7), STRUT + "a long piece with two", pos="right", gap=0)
    c.text((9.9, 4.25), STRUT + "ester groups.", pos="right", gap=0)
