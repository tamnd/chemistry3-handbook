"""F4, Chapter 9, fig:grp-wall. Twelve groups on one page: drawing, name, ending, and a thing where you meet it."""

from _f4_groups import KINDS, ORDER, bonds, page, ray, tint

from chb.figlib import FULL, figure

WHERE = {"acid": "vinegar", "ester": "scent of fruit", "amide": "paracetamol", "nitrile": "nitrile gloves", "aldehyde": "cinnamon",
         "ketone": "nail polish remover", "alcohol": "hand gel", "amine": "smell of old fish", "double": "gas of ripe fruit", "triple": "gas of a welder",
         "ether": "vanilla", "halogen": "PVC pipes"}
ENDING = {"acid": "-oic acid", "ester": "-yl \\dots\\ -oate", "amide": "-amide", "nitrile": "-nitrile", "aldehyde": "-al", "ketone": "-one",
          "alcohol": "-ol", "amine": "-amine", "double": "-ene", "triple": "-yne", "ether": "prefix: -oxy-", "halogen": "prefix: chloro-"}


@figure("f4-09-group-wall", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Twelve cards in three rows of four. Each has a small drawing of a group with a grey R for the rest of the molecule, the name of the "
            "group, its ending, and a thing where you meet it. Acid, ester, amide, nitrile; aldehyde, ketone, alcohol, amine; double "
            "bond, triple bond, ether, halogen. The last two have only a prefix.")
def group_wall(c):
    page(c, FULL, 3.6)
    w, h = 3.2, 2.92
    for k, kind in enumerate(ORDER):
        x, y = 0.17 + (w + 0.1) * (k % 4), 9.05 - h - (h + 0.1) * (k // 4)
        colour = KINDS[kind].colour
        c.rounded_rect(x, y, x + w, y + h, 0.12, fill="white", color=colour, width=0.9)
        c.rounded_rect(x, y + h - 0.55, x + w, y + h, 0.12, fill=tint(colour, 0.85), color=colour, width=0.9)
        c.text((x + w / 2, y + h - 0.275), rf"\strut {KINDS[kind].name}", color=colour)
        group(c, kind, (x + w / 2, y + 1.62))
        c.text((x + w / 2, y + 0.68), rf"\strut {ENDING[kind]}")
        c.text((x + w / 2, y + 0.27), rf"\strut {WHERE[kind]}", color="mutedtext")


def group(c, kind, p):
    """A small drawing by hand, about the point p: R is the rest of the molecule."""
    b = 0.72
    x, y = p
    rest = {"color": "mutedtext"}
    if kind in ("acid", "ester", "amide", "aldehyde", "ketone"):
        mid = (x, y - 0.12)
        o, left, right = ray(mid, 90, 0.62), ray(mid, 210, b), ray(mid, -30, b)
        bonds(c, (mid, near(mid, o, 0.4), near(mid, left, 0.52), near(mid, right, 0.5)), ((0, 1, 2, 0), (0, 2), (0, 3)))
        letter(c, o, "O")
        c.text((left[0] - 0.02, left[1]), "R", **rest)
        far = {"acid": "OH", "ester": "O", "amide": "$\\mathrm{NH_2}$", "aldehyde": "H", "ketone": "R"}[kind]
        c.text((right[0] + (0.12 if kind in ("acid", "amide") else 0.0), right[1]), far, color="mutedtext" if far == "R" else "ink")
        if kind == "ester":
            end = ray(right, 30, b)
            c.segment(near(right, end, 0.18), near(right, end, 0.52), width=0.8)
            c.text(end, "R", **rest)
        return
    if kind in ("double", "triple"):
        a, e = (x - 0.36, y), (x + 0.36, y)
        if kind == "double":
            bonds(c, (a, e), ((0, 1, 2, 0),))
            for q, degs in ((a, (120, 240)), (e, (60, -60))):
                for t in degs:
                    c.segment(q, near(q, ray(q, t, 0.62), 0.4), width=0.8)
                    c.text(ray(q, t, 0.6), "R" if t in (240, 60) else "H", color="mutedtext")
        else:
            for s in (-0.08, 0, 0.08):
                c.segment((a[0], y + s), (e[0], y + s), width=0.8)
            c.segment(a, (a[0] - 0.45, y), width=0.8)
            c.segment(e, (e[0] + 0.45, y), width=0.8)
            c.text((a[0] - 0.62, y), "R", **rest)
            c.text((e[0] + 0.62, y), "H", **rest)
        return
    if kind == "nitrile":
        c.text((x - 0.95, y), "R", **rest)
        c.segment((x - 0.78, y), (x - 0.2, y), width=0.8)
        for s in (-0.08, 0, 0.08):
            c.segment((x - 0.2, y + s), (x + 0.35, y + s), width=0.8)
        letter(c, (x + 0.53, y), "N")
        return
    if kind == "ether":
        left, right = ray(p, 210, b), ray(p, -30, b)
        for q in (left, right):
            c.segment(near(p, q, 0.18), near(p, q, 0.52), width=0.8)
            c.text(q, "R", **rest)
        letter(c, p, "O")
        return
    c.text((x - 0.6, y), "R", **rest)
    c.segment((x - 0.43, y), (x + 0.1, y), width=0.8)
    c.text((x + 0.42, y), {"alcohol": "OH", "amine": "$\\mathrm{NH_2}$", "halogen": "Cl"}[kind])


def near(p, q, d):
    """The point at the distance d from p on the way to q."""
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    return (p[0] + d * (q[0] - p[0]) / n, p[1] + d * (q[1] - p[1]) / n)


def letter(c, p, s):
    c.text(p, s)
