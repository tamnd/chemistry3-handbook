"""Q2, Chapter 7, fig:cnf-three-views. Alanine as a powder, as molecules, and as a table of shapes. The energies and shares are the Gibbs energies of barone2023, for four of the twelve shapes."""
from _q2_07 import FULL, GREY, INK, alanine, figure, molecule, np, page, rect, tint, turned, words

ROWS = (("I", 0.0), ("II−", 2.89), ("II", 3.28), ("III−", 4.98))


@figure("q2-07-three-views-alanine", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three pictures side by side. First a small heap of white powder on a dish. Then two molecules of alanine as balls and sticks in two shapes. Then a table with a line for each shape: I with 0.0, II minus with 2.9, II with 3.3 and III minus with 5.0 kJ/mol, and dots for eight more lines.")
def views(c):
    page(c, FULL, 2.6)
    for x, w in ((2.2, "what you see"), (6.7, "the particles"), (11.2, "the table")):
        words(c, x, 6.2, w, color=GREY)
    rng = np.random.default_rng(7)
    c.path([(0.35, 2.35), (4.05, 2.35), (3.7, 1.95), (0.7, 1.95)], closed=True, color=GREY, fill=tint(GREY, 0.85), width=0.9)
    t = np.linspace(0, 1, 40)
    c.path([(0.85 + 2.7 * v, 2.35 + 1.5 * np.sin(np.pi * v) ** 1.3) for v in t], closed=True, color=GREY, fill="#F8FAFC", width=0.9)
    for _ in range(110):
        v = rng.uniform(0.06, 0.94)
        h = 1.4 * np.sin(np.pi * v) ** 1.3 * rng.uniform(0.05, 0.95)
        c.circle((0.85 + 2.7 * v, 2.38 + h), 0.035, color=GREY, fill="#FFFFFF", width=0.35)
    words(c, 2.2, 1.0, "a white powder")
    molecule(c, turned(alanine(4), 0, 2, 3), (5.7, 3.75), scale=0.42, turn=-20, tilt=14)
    molecule(c, turned(alanine(2), 0, 2, 3), (7.75, 3.4), scale=0.42, turn=160, tilt=14)
    words(c, 6.7, 1.0, "13 atoms, many shapes")
    words(c, 9.65, 5.25, "shape", color=GREY)
    words(c, 11.7, 5.25, "energy, kJ/mol", color=GREY)
    c.segment((9.0, 4.9), (13.3, 4.9), color=INK, width=0.8)
    for k, (name, e) in enumerate(ROWS):
        rect(c, 9.0, 4.2 - 0.62 * k, 13.3, 4.82 - 0.62 * k, color=tint(GREY, 0.85), fill=GREY, k=0.95 if k % 2 else 0.88, width=0.3)
        words(c, 9.65, 4.51 - 0.62 * k, name)
        words(c, 11.7, 4.51 - 0.62 * k, f"{e:.1f}")
    words(c, 11.2, 1.85, "and eight more", color=GREY)
    words(c, 11.2, 1.0, "one line for each shape")
