"""O3, Chapter 4, fig:sup-three-views. Hydrogen chloride in water and in dimethyl sulfoxide: the vial, the particles, the symbols."""

from _o3_04 import GREY, IN, UNDER, around, ball, body, charge, cluster, np, page, pka, sulfoxide, tint, water_to_minus, words

from chb.figlib import FULL, figure

H = 2.8


def vial(c, x, y, label):
    c.path([(x - 0.55, y + 0.95), (x - 0.55, y - 0.75), (x + 0.55, y - 0.75), (x + 0.55, y + 0.95)], color="ink", width=1.0)
    c.polygon([(x - 0.55, y - 0.75), (x + 0.55, y - 0.75), (x + 0.55, y + 0.45), (x - 0.55, y + 0.45)], fill=tint(IN, 0.9), color=None, layer=UNDER)
    c.segment((x - 0.55, y + 0.45), (x + 0.55, y + 0.45), color=IN, width=0.8)
    for k, t in enumerate(label):
        words(c, x + 0.8, y + 0.1 - 0.42 * k, t, pos="right")


@figure("o3-04-three-views-acid-in-solvent", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side, each with water above and dimethyl sulfoxide below. Two vials with a clear liquid. In water an ion H3O+ and a chloride ion with "
            "three water molecules; in dimethyl sulfoxide a proton on the oxygen atom of the solvent and a chloride ion alone. The equations with their two numbers.")
def views(c):
    page(c, FULL, H)
    for (x0, x1), t in zip(((0.1, 3.35), (3.5, 8.75), (8.9, 13.36)), ("what you see", "what the particles do", "what the symbols say"), strict=True):
        c.rounded_rect(x0, 0.2, x1, 6.35, 0.12, color=GREY, width=0.8)
        words(c, (x0 + x1) / 2, 6.72, t)
        c.segment((x0 + 0.2, 3.27), (x1 - 0.2, 3.27), color=tint(GREY, 0.5), width=0.6, dash="dashed")
    vial(c, 0.95, 4.8, ("HCl in", "water"))
    vial(c, 0.95, 1.65, ("HCl in", "DMSO"))
    s = 0.4
    oh = [(np.cos(np.radians(a)), np.sin(np.radians(a)), 0) for a in (90, 210, 330)]
    cluster(c, [body("[OH3+]", [(0, 0, 0)] + [(0.98 * x, 0.98 * y, 0) for x, y, _ in oh])], (4.6, 4.8), s)
    charge(c, 5.2, 5.4, plus=True)
    three = around(3, 90)
    waters = [water_to_minus((0, 0, 0), u, 2.2, spin=90) for u in three]
    cluster(c, [ball("Cl-"), *waters], (7.1, 4.6), s, bonds=[(0.36 * np.array(u), 1.95 * np.array(u)) for u in three])
    charge(c, 7.55, 4.95)
    mol, xyz = sulfoxide((0, 0, 0), (0, -1, 0), 0.98)
    cluster(c, [(mol, xyz), ball("H")], (4.75, 2.55), s, bonds=())
    c.segment((4.75, 2.47), (4.75, 2.29), color="ink", width=1.1)
    charge(c, 5.2, 2.6, plus=True)
    cluster(c, [ball("Cl-")], (7.1, 1.7), s)
    charge(c, 7.45, 2.0)
    words(c, 7.1, 1.05, "no water around it", "mutedtext")
    words(c, 11.13, 5.65, r"$\mathrm{HCl + H_2O}$")
    words(c, 11.13, 4.95, r"$\longrightarrow\ \mathrm{H_3O^+ + Cl^-}$")
    words(c, 11.13, 4.05, f"$\\mathrm{{p}}K_\\mathrm{{a}} = {pka('hydrogen chloride'):.1f}$")
    words(c, 11.13, 2.65, r"$\mathrm{HCl + (CH_3)_2SO}$")
    words(c, 11.13, 1.95, r"$\rightleftharpoons\ \mathrm{(CH_3)_2SOH^+ + Cl^-}$")
    words(c, 11.13, 1.0, f"$\\mathrm{{p}}K_\\mathrm{{a}}\\mathrm{{(DMSO)}} = {pka('hydrogen chloride', 'dmso'):.1f}$")
