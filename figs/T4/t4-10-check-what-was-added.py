"""T4, Chapter 10, fig:ole-check-what-was-added. Five products without their names."""

from _t4_10 import GREY, W92, figure, molecule, words

H = 2.75


@figure("t4-10-check-what-was-added", size=(W92, H), kind="drawing",
        alt="Five structures. A: two carbon atoms, one with OH. B: two carbon atoms, each with a chlorine atom. C: a benzene ring with a chain of two carbon "
            "atoms. D: two carbon atoms, each with OH. E: three carbon atoms, the middle one with a double bond to oxygen.")
def views(c):
    c.view(0, 2.54 * W92, 0, 2.54 * H)
    two = [("1", "2", 1), ("1", "x", 1), ("2", "y", 1)]
    boxes = [(0.1, 3.7), (4.15, 3.7), (8.2, 3.7), (2.1, 0.2), (6.2, 0.2)]
    for (x, y), name in zip(boxes, "ABCDE", strict=True):
        c.rounded_rect(x, y, x + 3.8, y + 3.1, 0.12, color=GREY, width=0.8)
        words(c, x + 0.35, y + 2.7, name)
    molecule(c, 1.9, 5.05, {"1": ("CH3", -0.6, 0), "2": ("CH2", 0.6, 0), "o": ("OH", 1.25, 1.0)}, [("1", "2", 1), ("2", "o", 1)], s=0.85, gap=0.32)
    molecule(c, 6.05, 5.2, {"1": ("CH2", -0.6, 0), "2": ("CH2", 0.6, 0), "x": ("Cl", -1.2, 1.0), "y": ("Cl", 1.2, -1.0)}, two, s=0.85, gap=0.32)
    r = {str(k): ("", 0.87 * (k in (1, 2)) - 0.87 * (k in (4, 5)), (1, 0.5, -0.5, -1, -0.5, 0.5)[k]) for k in range(6)}
    ring = [(str(k), str((k + 1) % 6), 2 if k % 2 == 0 else 1) for k in range(6)]
    molecule(c, 9.1, 4.95, {**r, "a": ("CH2", 2.0, 1.1), "b": ("CH3", 3.35, 0.4)}, [*ring, ("1", "a", 1), ("a", "b", 1)], s=0.66, gap=0.32)
    molecule(c, 4.0, 1.7, {"1": ("CH2", -0.6, 0), "2": ("CH2", 0.6, 0), "x": ("HO", -1.2, 1.0), "y": ("OH", 1.2, -1.0)}, two, s=0.85, gap=0.32)
    molecule(c, 8.1, 1.4, {"1": ("H3C", -1.15, -0.5), "2": ("C", 0, 0), "3": ("CH3", 1.15, -0.5), "o": ("O", 0, 1.15)}, [("1", "2", 1), ("2", "3", 1), ("2", "o", 2)], s=0.85, gap=0.33)
