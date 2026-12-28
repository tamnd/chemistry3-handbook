---
title: Borders
---

Two crystals meet. Their rows of atoms run in different directions, and somewhere they must change. What does it look like there?

## Atoms that fit neither side {#sec:spo-fit-neither}

::: figure fig:spo-border-with-atoms {fig=m3-02-border-with-atoms width=1}
Two crystals that lean against each other. The marked atoms touch both sides and have the right number of neighbours on neither. A flat model of balls.
:::

The atoms at the border touch those on the left and those on the right. But they sit at the right distance from only some of them. Here the balls lie a little too close, there a small room stays open. It is not empty, and it is not a crack. Atoms attract each other across it, and the two grains hold together.

::: definition def:spo-boundary (Grain boundary) {lean="none: a definition"}
A **grain boundary** is the thin layer in which one crystal ends and a neighbour of the same kind with another direction begins. It is only some atoms wide.
:::

Long ago people thought that something like a glass lay between the grains, or a frozen liquid. Then electron microscopes showed the rows of atoms on both sides, running nearly up to the line [@wikipediagrainboundary2026]. A border is no filling. It is the place where two orders meet.

Three things are different there, and each of them comes back later in this volume.

- *Atoms at a border are held less well.* Each border costs energy, and a warm solid saves it when large grains eat small ones.
- *There is more room.* Atoms travel along a border more easily than through a grain, and foreign atoms like to stay there. Rust and other attacks often begin at such a place [@wikipediagrainboundary2026].
- *Rows do not go on.* When a metal bends, rows of atoms slide over each other. At a border the row ends, and the slide stops.

::: figure fig:spo-border-as-an-obstacle {fig=m3-02-border-as-an-obstacle width=1}
A row that slides comes to a border. In the next grain no row goes on in the same direction. A drawing of the idea.
:::

The last one explains why a metal with small grains takes a larger force before it stays bent. How much larger is a law of its own, and it stands in Volume M8.

## How many atoms sit there? {#sec:spo-how-many-sit-there}

So a border matters. But does it matter for the spoon as a whole? This depends on how many atoms sit at borders, and here the size of the grains decides.

::: derivation der:spo-border-share (The share at the borders) {lean="none: a cube with a shell, the text says each step"}
1. Take grains that are cubes of the edge $d$, and a border of the width $\delta$ between them.
2. Half of the border belongs to each side. So each cube loses a layer of $\delta/2$ at each of its six faces. A cube of the edge $d-\delta$ stays inside.
3. The share of the inside is $(d-\delta)^3/d^3$. The rest is border:
$$ x = 1-\Bigl(1-\frac{\delta}{d}\Bigr)^{3} . $$ {#eq:spo-border-exact}
4. As long as $\delta$ is much smaller than $d$, only the first term counts:
$$ x \approx \frac{3\delta}{d} . $$ {#eq:spo-border-share}
5. *Test.* For $d = \delta$ the exact form gives 1, all is border. The short form gives 3, which is nonsense. So keep it for small shares.
:::

::: example ex:spo-border-share (Three sizes of grain)
*Given.* A border of 0.6 nm, two to three atoms wide. This width is a round number of ours.

| Width of a grain | Share of the atoms at borders |
| --: | --: |
| 50 µm | 0.0036 percent |
| 1 µm | 0.18 percent |
| 10 nm | 18 percent |

*Look back.* For the last line the exact form gives 17 percent. The short one is good enough.
:::

In an ordinary spoon one atom in 28,000 sits at a border. For everything that each atom does by itself, such as its weight, borders do not matter. They matter for what happens *at* borders and nowhere else: a path for travellers, a stop for sliding rows, a weak place for an attack. One locked door in a wall of a thousand stones decides who gets in.

At 10 nm the picture turns over. About one atom in six belongs to a border, and the solid is a new thing, half crystal and half border. Such solids are the subject of Volume M5.

::: figure fig:spo-share-at-the-border {fig=m3-02-share-at-the-border width=1}
The share of the atoms at borders against the width of the grains, computed for cubes. The two lines part only where the grains are a few atoms wide.
:::

::: figure fig:spo-check-half-the-size {fig=m3-02-check-half-the-size width=0.9}
For the first question below. The same square, once with large and once with small grains.
:::

::: check chk:borders
1. In @fig:spo-check-half-the-size each grain on the right is half as wide as on the left. What happens to the area of the borders in the solid?
2. "Between two grains is a crack, so a metal is full of cracks." Give two facts against it.
3. A single crystal and a piece with many grains, both of pure iron. Name one property that is the same and one that is different.
:::
