"""F6, Chapter 8, fig:smo-pasteur-list. The three possible arrangements that Pasteur names in his lecture of 1860."""

from _f6_08 import ALL, FULL, GREY, INK, SOURCE, canvas, card, figure, math, say, solid

IRREGULAR = [(0.1, 0.0, 1.05), (-0.95, -0.55, -0.35), (0.35, -0.95, -0.75), (0.75, 0.6, -0.1)]


@figure("f6-08-what-pasteur-cannot-say", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three frames. The first shows a right-handed spiral with atoms along it. The second shows an irregular tetrahedron, with six edges of unlike length. The third is empty with a question mark: some other group without an equal in the mirror.")
def three(c):
    canvas(c, FULL, 1.95)
    for k, words in enumerate(("a right-handed spiral", "an irregular tetrahedron", "or something else")):
        x0 = 0.05 + 4.52 * k
        card(c, x0, 0.75, x0 + 4.32, 4.85, GREY if k == 2 else SOURCE, 0.98)
        say(c, x0 + 2.16, 0.35, words)
    x, y0 = 2.21, 1.1
    helix = [(x + 0.8 * math.sin(t), y0 + 0.5 * t / math.pi + 0.1 * math.cos(t) * -1 + 0.25, math.cos(t)) for t in (6.5 * math.pi * i / 260 for i in range(261))]
    for front in (False, True):
        run = []
        for p in [*helix, None]:
            if p and (p[2] > 0) == front:
                run.append(p[:2])
            elif run:
                c.path(run, color=INK if front else GREY, width=2.2 if front else 1.0)
                run = []
        for i in range(6, 261, 27):
            p = helix[i]
            if (p[2] > 0) == front:
                c.circle(p[:2], 0.14, color=INK, fill="#C9D3E3" if front else "#EEF1F5", width=0.9)
    solid(c, 6.75, 2.8, 1.45, IRREGULAR, ["", "", "", ""], turn=20, tilt=14, r=0.16, edges=ALL, core="", sticks=False)
    say(c, 11.25, 2.85, r"\textbf{?}", size="Large", color=GREY)
    say(c, 11.25, 1.6, ["without an equal", "in the mirror"], color=GREY)
