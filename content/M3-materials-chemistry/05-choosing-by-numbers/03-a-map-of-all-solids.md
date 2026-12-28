---
title: A map of all solids
---

A table of materials is long, and you read it from top to bottom. That is a poor way to find something. When you look for a village, you do not read a list of all villages. You take a map.

## Two numbers make a place {#sec:idx-place}

The index has two numbers of the material in it, the modulus and the density. Two numbers are a place on a sheet of paper. So let us give the density the way to the right and the modulus the way up, and put a dot for each solid.

There is one difficulty. A foam has a modulus of 0.001 GPa, and diamond has 1220. On a common scale all foams, rubbers and plastics would sit in one thick dot at the bottom. So we take paper with powers of ten on both sides, where each step multiplies by ten (@sec:plt-ticks-log).

::: figure fig:idx-map {fig=m3-05-a-map-of-stiffness width=1}
Modulus and density of 22 solids. St steel, Al, Ti and Mg alloys of these metals, Cu copper, Ao alumina, Gl window glass, Co concrete, Di diamond, Ba balsa, Pi pine, Oa oak, CF and GF fibres of carbon and of glass in resin, PE polyethylene, PC polycarbonate, Ny nylon, PS polystyrene, Ru rubber, F1 and F2 foams of polystyrene, F3 foam of aluminium. The sources stand in the data folder and in the notes.
:::

Look at it for a minute before you read on. Do you see that the dots do not lie about anywhere? They sit in families. Each family has its own corner, and it is a small one.

::: definition def:idx-map (Property map) {concept=property-map lean="none: a definition of a picture, with nothing to prove"}
A **property map** is a plot of one property of materials against another one, both on scales with powers of ten. Each material is a dot or a small field, and each family of materials covers a region.
:::

Many people call such a map an *Ashby plot*, after the engineer Michael Ashby [@wikipediamaterialselection2026].

The families show you something that a list hides. Metals lie on the right, and even the lightest of them, magnesium, is heavier than each solid plastic. No solid polymer is stiffer than 4 GPa on our map, and all of them have a density near 1. Woods are as stiff as good plastics or stiffer, and they are lighter than water. Between the foams and the ceramics lie six powers of ten in the modulus, but only a little more than two in the density. *Bonds differ far more than atoms do.*

## A line for a job {#sec:idx-line}

Now we lay the job on the map. All materials that make an equally light pole have the same value of $M_2$. Where do they lie? Solve the index for the modulus, and take the logarithm on both sides:

$$
M_2 = \frac{E^{1/2}}{\rho} \quad\Rightarrow\quad E = M_2^2\,\rho^2 \quad\Rightarrow\quad \log E = 2\log\rho + 2\log M_2
$$ {#eq:idx-line}

On this paper it is a straight line, and its slope is 2. Another value of $M_2$ gives another line, parallel to the first. So one ruler, held at one angle, does the whole work. Push it up and to the left, and the index grows.

::: figure fig:idx-guide {fig=m3-05-pole-on-a-map width=1 interactive=pole-on-a-map}
Three positions of the ruler for a pole. At the end of each line stands the value of $M_2$. In the moving figure you push the line yourself, and it counts what is left above it.
:::

Follow it in @fig:idx-guide. Begin with the line through steel, 1.80. A crowd lies above it: every solid on this sheet that lies above the line would make a lighter pole. Push the ruler until it passes through the aluminium alloy, 3.05. Window glass lies almost on the same line, and we shall come back to this odd pair. Push further, to pine, 6.59. Three dots are left above the line: carbon fibre in resin, balsa and diamond. They are the answer of the map.

Would you make a tent pole of diamond? No, and the map does not care. It answers the one question that you asked.

::: example ex:idx-ruler (A ruler through steel)
*Draw the line of the pole through steel 1025, and say on which side nylon 66 lies ($E = 2.93$ GPa, $\rho = 1.15$ g/cm³ [@wikipediayoungsmodulus2026]).*

*What you know.* The slope is 2. One point is $\rho = 7.86$, $E = 200$.

*Plan.* A line needs a second point. Take a density at which the modulus is easy to compute.

*Do.* From steel, $M_2^2 = 200/7.86^2 = 3.24$. So at $\rho = 1$ the line stands at $E = 3.24$ GPa, and at $\rho = 10$ it stands at 324 GPa. Join the two points. At the density of nylon the line has $3.24 \times 1.15^2 = 4.3$ GPa. Nylon has only 2.93 GPa. It lies below.

*Look back.* A pole of nylon would be heavier than the pole of steel. "Plastic is light" is true for a cubic centimetre, and it is false for this job. The index says the same: 1.49 against 1.80.
:::

## Three jobs, three slopes {#sec:idx-slopes}

For a rod in a pull $E = M_1\rho$, and the slope is 1. For a plate $E = M_3^3\rho^3$, and the slope is 3. The rule fits in one sentence: *the root in the index is the slope on the map.*

::: figure fig:idx-three-lines {fig=m3-05-three-slopes-on-a-map width=1}
Three lines through steel. What lies above a line is better than steel for its job.
:::

@fig:idx-three-lines shows the whole of @sec:idx-no-list in one picture. The flat line is the pull. Three light metals lie on it, and the woods lie a little below. Turn the line steeper about the dot of steel, and one light solid after the other passes from the right side to the left. First the woods come over, then, for the plate, the plastics too. On the slope 3 only copper is worse than steel in this picture. (Rubber is worse too, and we left it out here.)

So the steeper line favours the light ones. It is one good reason why a shelf is made of wood, and why nobody misses the shelf of steel.

## The empty corners {#sec:idx-empty}

Two corners of the map have no dots at all. Did nobody look there?

::: figure fig:idx-empty {fig=m3-05-empty-corners width=1}
The same map without dots. A dashed frame shows where no solid of our table lies.
:::

*Upper left: light and stiff.* A small density needs light atoms, or few of them in the space. A large modulus needs many strong bonds, in all directions, so that a push from any side meets one. The two wishes fight for the same room. Diamond is the best attempt. It has light atoms and four strong bonds on each of them, and it already stands at 3.53 g/cm³, because those bonds pull the atoms close together. To get further to the left you must leave holes, and holes cost stiffness. We come to that in @sec:idx-foam.

*Lower right: heavy and yielding.* Heavy atoms that hold each other weakly are easy to imagine. Mercury is made like that. But it is a liquid in your room, and a liquid is not on our map. When bonds are weak enough for such a small modulus, the warmth of a room is enough to shake most such solids apart. Rubber escapes from this, because its weak forces only join chains that are strong inside.

Is an empty corner a law? No. It is a place where we have a good reason to expect nothing. Fibres of carbon in resin already stand further out than any metal here. They do it with a trick: strong bonds in *one* direction only. Across the fibres the same piece is far less stiff, and our map does not tell you.

## What a dot hides {#sec:idx-dot}

Each dot is a mean. The modulus of window glass is given from 47.7 to 83.6 GPa, and we put the dot in the middle on the scale of powers of ten. On this paper it hardly shows. In a real choice it can turn two neighbours round.

And each dot has a *state*. "Aluminium" is no dot. Our dot is one alloy after one treatment, called 6061-T6. For the modulus this hardly matters. For the strength it matters a lot, as you will see on the next page.

::: check chk:idx-map
::: figure fig:idx-check-map {fig=m3-05-check-read-the-map width=1}
Five solids that we invented. The full line has the slope 2, the dashed one the slope 1.
:::

1. Which two solids are equally good for a pole? Which three are equally good for a rod in a pull?
2. Which one is the best for a rod in a pull?
3. Which one is the best for a plate? You may compute, or you may hold a ruler with the slope 3 against the paper.
4. A friend says: "Z lies highest, so it is the best." For which job would this be right, if there is one?
:::
