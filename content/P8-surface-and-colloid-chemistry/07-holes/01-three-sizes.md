---
title: Three Sizes
---

A hole has no colour, no weight and no taste. What it has is a width. *How wide is wide, for a molecule?*

## What fits in {#sec:por-what-fits-in}

Take nitrogen as the yardstick. At a narrow door it is 0.36 nm wide [@wikipediakineticdiameter2026]. Now go from hole to hole and ask how many molecules of nitrogen can stand side by side.

In a hole of 1 nm there is room for two or three. Whoever goes in touches a wall, and mostly he feels the wall on the other side too. In a hole of 10 nm there is room for nearly thirty. Those at the wall sit as in Chapter 6, and those in the middle do not know that there is a wall. They can make a small piece of liquid. In a hole of 1 µm there are thousands. There the liquid is as in a glass, and the wall is far away.

So the borders between the classes are not drawn at random. They stand where something new begins.

::: definition def:por-classes (Three classes of holes) {lean="none: a definition"}
Chemists call a narrow hole in a solid a pore. Its class goes by its width, which is the diameter of a round hole or the distance between the walls of a slit [@klobes2006].

- A **micropore** is narrower than 2 nm.
- A **mesopore** is from 2 to 50 nm wide.
- A macropore is wider than 50 nm.
:::

The names are old, and one of them misleads. A *micropore* is not a micrometre wide. It is a thousand times finer. *Meso* means "in the middle".

::: figure fig:por-scale {fig=p8-07-scale-of-holes width=1}
Holes on a line on which each step is a factor of ten. The bars above it say who can fill a hole and at what pressure.
:::

| Hole | Width | Class | Molecules of nitrogen side by side |
| :------------------------ | ------------: | :------------ | ------------: |
| door of zeolite 5A | 0.5 nm | micropore | 1 |
| room of a zeolite Y | 1.2 nm | micropore | 3 |
| drying beads, silica gel | 2.4 nm | mesopore | 6 |
| gap between balls of 13 nm | about 10 to 40 nm | mesopore | 30 to 100 |
| gap between fibres of paper | about 10 µm | macropore | 30 000 |
| hole in a bath sponge | about 1 mm | macropore | millions |

Table: Holes and what fits in. The first three widths are from [@wang2020sieve; @wikipediafaujasite2026; @wikipediasilicagel2026]. The last three are our estimates.

## In the grain, or between the grains {#sec:por-inside-and-between}

Not each hole was made as a hole. The silica of Chapter 6 is a heap of balls about 13 nm wide, and the balls are solid all through (@ex:bet-ball). Still the powder is full of holes. They are the *gaps*.

::: figure fig:por-inside-and-between {fig=p8-07-inside-and-between width=1}
Two solids with the same amount of room. Left, the holes are in the grain. Right, the grains are full and the room lies between them. The gas fills both, and it does not tell you which one it was.
:::

Many solids have both. A bead for drying air is pressed from small grains, and each grain is a crystal with rooms. The wide gaps are the streets, and the narrow rooms are the flats. Without streets the gas would take too long to come to the flats. You will see both on one curve in @sec:por-two-steps-in-one-curve.

A gap has no clear width, because it goes from wide to narrow and back. So "a hole of 20 nm" means in general: a hole that *behaves like* a round tube of 20 nm. Keep this sentence. Half of the trouble in this chapter comes from people who forget it.

## Room and walls {#sec:por-room-and-walls}

What do you buy when you buy a gram of holes: room, or walls? That depends on the width. Think of a round tube with the diameter $d$ and the length $L$. Its room is $\tfrac{\pi}{4}d^2L$ and its wall is $\pi dL$. Divide the two, and the length is gone:

$$ \frac{\text{room}}{\text{wall}} = \frac{v_\mathrm{p}}{A_\mathrm{s}} = \frac{d}{4}, \qquad\text{so}\qquad A_\mathrm{s} = \frac{4\,v_\mathrm{p}}{d}. $$ {#eq:por-room-and-walls}

Here $v_\mathrm{p}$ is the volume of the holes in one gram, in mL/g, and $A_\mathrm{s}$ is the area of their walls. The number of tubes and their length do not matter, so the rule holds for a whole gram.

::: figure fig:por-volume-or-area {fig=p8-07-volume-or-area width=1}
Half a millilitre of holes in one gram. The narrower they are, the more wall you get for the same room. Computed from @eq:por-room-and-walls for round holes.
:::

::: example ex:por-half-a-millilitre (The same room, four times)
*Question.* Four solids each have 0.50 mL of holes in a gram. The holes are 2 nm, 10 nm, 100 nm and 10 µm wide. How much wall do they have?

*Work.* $A_\mathrm{s} = 4\times\qty{0.50e-6}{m^3/g}\,/\,\qty{2e-9}{m} = \qty{1000}{m^2/g}$. The other three follow by the factor of the width: 200, 20 and 0.2 m²/g.

*Check.* For the silica gel of the drying beads one reads a width of 2.4 nm and an area of 750 to 800 m²/g [@wikipediasilicagel2026]. The rule turned round gives $v_\mathrm{p} = A_\mathrm{s}d/4 = 0.45$ to 0.48 mL/g. The beads can take up to 37 percent of their weight of water. So the water would fill about 0.37 of these 0.46 mL. The two numbers fit together, though they come from two different measurements.

*What it means.* If you want seats, for a catalyst or a filter, take narrow holes. If you want to store a liquid, the width does not matter for the room. It matters for how the liquid comes in and goes out.
:::

::: check chk:por-sizes
1. A hole is 15 nm wide. What is its class? How many molecules of nitrogen stand side by side in it?
2. The balls of a powder become ten times larger, and they are packed as before. What happens to the width of the gaps, and what to the room between the balls in one gram?
3. A solid has 0.30 mL/g of round holes and 120 m²/g of walls. How wide are the holes?
4. Which of the holes in the table above can a red blood cell of 7 µm enter?
:::
