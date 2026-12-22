"""F2, Chapter 1, fig:rsk-strong-in-a-box. The bench of the prediction: sulfuric acid, closed, at the back, and salt water that leaks over a cable."""

from _f2_01 import HOT, STEEL, WATER, flask, frame, puddle, table, tint, words

from chb.figlib import FULL, figure


@figure("f2-01-strong-in-a-box", size=(FULL, 2.45), kind="drawing",
        alt="A bench. On the left, in a closed cabinet and in a tray, stands a small closed bottle of sulfuric acid. On the right, at the edge of the bench, a canister "
            "with five litres of salt water leaks, and the water drips on a plug on the floor.")
def strong_in_a_box(c):
    c.view(0, 13.4, 0, 6.2)
    c.segment((0, 0.15), (13.4, 0.15), width=0.8)
    table(c, 1.2, 10.6, 2.55, floor=0.15)
    frame(c, 2.0, 2.58, 5.0, 5.9, STEEL, 1.4, tint(STEEL, 0.88))
    c.rounded_rect(2.25, 2.8, 4.55, 5.65, 0.06, fill="white", color=STEEL, width=0.8)
    c.circle((4.78, 4.2), 0.09, fill="ink", color=None)
    c.path([(2.55, 3.1), (2.65, 2.88), (4.15, 2.88), (4.25, 3.1)], width=1.3, color=STEEL)
    flask(c, 3.4, 2.93, 0.75, 1.15, colour=HOT, fill=0.5, k=0.75)
    words(c, 3.4, 5.2, ("sulfuric acid", "10 mL"), size="small", step=0.42)
    w = 2.5
    x = 9.35
    c.rounded_rect(x - w / 2, 2.55, x + w / 2, 5.3, 0.2, fill="white", width=1.1)
    c.polygon([(x - w / 2 + 0.05, 2.62), (x + w / 2 - 0.05, 2.62), (x + w / 2 - 0.05, 4.5), (x - w / 2 + 0.05, 4.5)], fill=tint(WATER, 0.6), color=None)
    c.rounded_rect(x - 0.95, 5.3, x - 0.4, 5.6, 0.05, fill=STEEL, color=None)
    c.path([(x + 0.1, 5.3), (x + 0.15, 5.75), (x + 0.95, 5.75), (x + 1.0, 5.3)], width=2.2)
    words(c, x, 3.9, ("salt water", "5 L"), size="small", step=0.42)
    c.path([(10.6, 2.72), (10.72, 2.6), (10.75, 2.2)], color=WATER, width=1.6)
    for y in (1.9, 1.45, 1.0, 0.65):
        c.circle((10.76, y), 0.07, fill=WATER, color=None)
    puddle(c, 10.7, 0.2, 2.6, 0.3)
    c.path([(13.4, 0.75), (12.3, 0.35), (11.5, 0.42)], smooth=True, width=2.4)
    c.rounded_rect(10.35, 0.24, 11.5, 0.62, 0.08, fill="white", width=1.0)
    for u in (10.6, 10.95, 11.25):
        c.circle((u, 0.43), 0.06, fill="ink", color=None)
