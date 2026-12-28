"""M3, Chapter 11, Section 11.4. The same narrow ditch with a film from one side and with an even film."""

# names
import math

from _m3 import page, says, words

from chb.figlib import FILL, FULL, MAIN, figure
# end

H = 2.95


@figure("m3-11-corner-of-a-trench", size=(FULL, H), kind="drawing",
        alt="Two rows of three cuts through a narrow ditch. Above, the film grows thick at the mouth and thin below, the mouth closes and a hole stays. Below, the film has the same thickness on all walls until the ditch is full, with a thin seam in the middle.")
def draw(c):
    page(c, FULL, H)
    half, deep, w = 0.55, 1.75, 2.9
    for row, name in enumerate((["atoms in", "straight lines"], ["a surface", "that counts"])):
        top = 6.35 - 3.0 * row
        words(c, 1.35, top - 1.1, name)
        for k, t in enumerate((0.16, 0.36, 0.55)):
            mid = 4.6 + 3.55 * k
            floor = top - 0.6 - deep
            up = top - 0.6 + t * (1 if row else 0.98)
            if row:
                film = [(mid - w / 2, up), (mid + w / 2, up), (mid + w / 2, top - 0.6), (mid + half, top - 0.6), (mid + half, floor), (mid - half, floor), (mid - half, top - 0.6), (mid - w / 2, top - 0.6)]
                c.path(film, closed=True, color=None, width=0, fill="#EAC899", layer=FILL)
                if t < half - 0.01:
                    r = min(t, 0.12)
                    c.path([(mid - half + t - 0.0, up + 0.02), (mid - half + t, floor + t), (mid + half - t, floor + t), (mid + half - t, up + 0.02)], color="#8A5A2B", width=1.1, fill="#FFFFFF")
                    c.segment((mid - half + t + 0.02, up + 0.02), (mid + half - t - 0.02, up + 0.02), color="#FFFFFF", width=1.6)
                    c.segment((mid - w / 2, up), (mid - half + t, up), color="#8A5A2B", width=1.1)
                    c.segment((mid + half - t, up), (mid + w / 2, up), color="#8A5A2B", width=1.1)
                else:
                    c.segment((mid - w / 2, up), (mid + w / 2, up), color="#8A5A2B", width=1.1)
                    c.segment((mid, floor + t), (mid, up), color="#8A5A2B", width=0.9, dash="dotted")
            else:
                def wall(y, t=t, top=top, floor=floor):                 # the film on the wall: thick at the mouth and thin near the floor
                    u = max(0.0, min(1.0, (up - y) / (up - floor)))
                    return min(half, t * (1.02 * math.exp(-3.2 * u) + 0.1))

                ys = [up - (up - floor - 0.25 * t) * i / 60 for i in range(61)]
                left, right = [(mid - half + wall(y), y) for y in ys], [(mid + half - wall(y), y) for y in reversed(ys)]
                c.path([(mid - w / 2, up), (mid + w / 2, up), (mid + w / 2, top - 0.6), (mid + half, top - 0.6), (mid + half, floor), (mid - half, floor), (mid - half, top - 0.6), (mid - w / 2, top - 0.6)], closed=True, color=None, width=0, fill="#EAC899", layer=FILL)
                inner = [p for p in left if abs(p[0] - mid) > 0.004] + [p for p in right if abs(p[0] - mid) > 0.004]
                closed = t > 0.5
                c.path(inner, closed=closed, color="#8A5A2B", width=1.1, fill="#FFFFFF")
                if closed:
                    c.segment((mid - w / 2, up), (mid + w / 2, up), color="#8A5A2B", width=1.1)
                else:
                    c.segment((left[0][0] + 0.02, up), (right[-1][0] - 0.02, up), color="#FFFFFF", width=1.6)
                    c.segment((mid - w / 2, up), left[0], color="#8A5A2B", width=1.1)
                    c.segment(right[-1], (mid + w / 2, up), color="#8A5A2B", width=1.1)
            ground = [(mid - w / 2, top - 0.6), (mid - half, top - 0.6), (mid - half, floor), (mid + half, floor), (mid + half, top - 0.6), (mid + w / 2, top - 0.6), (mid + w / 2, floor - 0.3), (mid - w / 2, floor - 0.3)]
            c.path(ground, closed=True, color="#4A566A", width=1.2, fill="#C9D0DA", layer=MAIN)
    says(c, 13.35, 0.3, "drawn, with a chosen form of the film")
