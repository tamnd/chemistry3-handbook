"""F6, Chapter 2, fig:alc-elixir-belief. The chain of reasons behind the elixir, with the strength of each link."""

from _f6_02 import FULL, GREY, SLIP, TODAY, figure, math, page, say

LINKS = (("1", ["Gold lasts.", "An apple rots."], ["a good", "observation"], TODAY), ("2", ["A body is more", "like the apple."], ["a good", "observation"], TODAY),
         ("3", ["What we eat gives us", "its own property."], ["here it breaks:", "nobody has tested it"], SLIP), ("4", ["So a thing that lasts", "makes us last."], ["it hangs on", "link 3"], GREY))


@figure("f6-02-elixir-belief", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four links of a chain. Link 1: gold lasts, an apple rots; a good observation. Link 2: a body is more like the apple; a good observation. Link 3 is broken: what we eat gives us its own property; "
            "nobody has tested it. Link 4: so a thing that lasts makes us last; it hangs on link 3.")
def chain(c):
    page(c, FULL, 2.2)
    a, b, y = 1.72, 0.62, 2.75
    for k, (n, words, verdict, colour) in enumerate(LINKS):
        x = 1.8 + 3.36 * k
        gap = 0.22 if n == "3" else 0.0
        for lo, hi in ((gap + 0.02, math.pi - gap - 0.02), (math.pi + gap + 0.02, 2 * math.pi - gap - 0.02)) if gap else ((0, 2 * math.pi),):
            c.path([(x + a * math.cos(lo + (hi - lo) * i / 60), y + b * math.sin(lo + (hi - lo) * i / 60)) for i in range(61)], color=colour, width=4.0)
        c.circle((x, y), 0.26, color=colour, fill="white", width=1.0)
        say(c, x, y, r"\textbf{" + n + "}", color=colour)
        say(c, x, 4.65, words)
        say(c, x, 1.6, verdict, color=colour)
