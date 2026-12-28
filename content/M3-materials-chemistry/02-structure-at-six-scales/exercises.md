---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Take grains as cubes unless a problem says otherwise. All numbers without a source are invented.

## First steps

::: exercise exr:spo-grains-in-a-coin {level=1 kind=estimation}
A coin is 20 mm wide and 1.6 mm thick. Its grains are 20 µm wide.

- *(a)* How many grains does it have? Guess the power of ten first.
- *(b)* How many grains lie one above the other between its two faces?
- *(c)* How large is the area of all borders? Compare it with the two faces of the coin.
:::

::: exercise exr:spo-a-dry-and-a-wet-brick {level=1 kind=computation}
A brick has the edges 24.0 cm, 11.5 cm and 7.1 cm. Dry it weighs 3.20 kg, and after a long bath 3.59 kg. Without pores its solid has 2.60 g/cm³.

- *(a)* What is its porosity?
- *(b)* Which part of the volume is open pores, and which is closed ones?
- *(c)* The brick stands outside in winter. Water needs 9 percent more room as ice. Which pores can harm the brick, and when do they not?
:::

::: exercise exr:spo-ten-lengths {level=1 kind=context views=true}
Ten things: the edge of the iron cell, a sheet of paper across its thickness, a spoon, a grain in steel, a grain of table salt, the wavelength of red light, a border between two grains, a fingernail, a plate of cementite in pearlite, a molecule of sugar.

- *(a)* Put them in order, from large to small, without looking at @fig:spo-ladder.
- *(b)* Draw a line of powers of ten from 10 cm to 0.1 nm and mark them. Look only now.
- *(c)* Which of the ten belong to the microstructure?
- *(d)* Between which two neighbours on your line is the widest empty step?
:::

::: exercise exr:spo-atoms-along-a-grain {level=1 kind=computation}
A grain of iron is a cube of 20 µm. The edge of the cell is 286.6 pm, and two atoms belong to it.

- *(a)* How many cells lie along one edge of the grain?
- *(b)* How many atoms has the grain?
- *(c)* How much does it weigh? One atom weighs $\qty{9.27e-23}{g}$.
- *(d)* Could you see the grain, when it lies by itself on white paper?
:::

## A little further

::: exercise exr:spo-half-the-width {level=2 kind=derivation}
Take a cube of steel with the edge $L$, made of small cubes of the edge $d$.

- *(a)* Show that the borders have the area $3L^3/d$, when $L$ is much larger than $d$.
- *(b)* Cut each grain in thought into eight equal cubes. By what factor do the number of grains, the area of the borders and the number of starts change?
- *(c)* The borders on the outside of the piece were counted wrongly in (a). How large is this mistake for $L = \qty{1}{cm}$ and $d = \qty{50}{\micro m}$?
- *(d)* Each square metre of border costs 1 J, a chosen number. How much energy sits in the borders of 5 cm³ at 50 µm and at 50 nm? Which of the two solids has more reason to change when it gets warm?
:::

::: exercise exr:spo-three-counts-of-a-steel {level=2 kind=data views=true}
Three people lay a net of 100 points on @fig:spo-pearlite, each in another place. They count the points that lie on striped fields, and find 71, 80 and 70. Our program made these counts.

- *(a)* Compute the mean and say how sure it is. Use the scatter of the three and @eq:spo-count-error.
- *(b)* Try it yourself with 25 points. How far are you from the mean, and how far may you be?
- *(c)* The striped fields are pearlite: one gram of cementite, $\ce{Fe3C}$, for seven grams of iron. The smooth fields hold hardly any carbon. How many percent of carbon has this steel, by mass? Take the densities as equal.
- *(d)* Name two reasons why this number could be wrong, though each count was right.
:::

::: exercise exr:spo-sponge-brick-filter {level=2 kind=context}
Four parts have a job: (1) a sponge for the table, (2) a brick for the outer wall of a house, (3) a filter that holds back sand from water, (4) the cup for your tea.

- *(a)* For each part say whether it needs pores, which kind, and about how large. Compare with a grain of sand of 0.2 mm.
- *(b)* Which of the four fails if its pores change from open to closed, and which if they change the other way?
- *(c)* A shop praises a brick: "With 40 percent of pores!" Write down two questions to the shop.
- *(d)* Give the sponge the pores of the filter. What does it do less well?
:::

::: exercise exr:spo-two-tiles {level=2 kind=derivation views=true}
@fig:spo-problem-two-tiles shows cuts through two tiles. Both have the same porosity. In P the pores are few and wide, in Q many and narrow, and each pore is a straight tube through the tile.

- *What you see:* which tile lets water through faster? Give a reason before you compute.
- *Numbers:* the tubes of P are 0.40 mm wide, those of Q are 0.10 mm wide. How many tubes has Q for each tube of P?
- *Particles:* the water that touches the wall of a tube does not move. In which tile is more of the water near a wall, and by what factor?
- *Symbols:* one tube lets through an amount that goes with the fourth power of its width. Show that at equal porosity the flow through a tile goes with the square of the width, and give the factor for P and Q.
- *The job:* the tiles are to hold back grains of 0.2 mm. Which one do you take, and what do you pay for it?
:::

::: figure fig:spo-problem-two-tiles {fig=m3-02-problem-two-tiles width=0.9}
Two tiles from above. White is empty. The white parts have the same area on both.
:::

::: exercise exr:spo-size-from-a-line {level=2 kind=data}
On a picture of a metal somebody drew five lines of 500 µm each. They cut 11, 14, 9, 12 and 13 borders.

- *(a)* What is the mean cut length?
- *(b)* How much border is in one cubic millimetre, in square millimetres?
- *(c)* If the grains were cubes, how wide would they be, and how many would be in one cubic millimetre?
- *(d)* All five lines ran from left to right. The metal was rolled, and its grains are long in this direction. What is wrong with the answers to (a) to (c), and how should the lines lie?
:::

::: exercise exr:spo-pure-crystal {level=2 kind=context}
*Check a sentence.* A shop on the internet sells a water bottle with these words: "Made of pure crystal steel. Its perfect atomic structure without gaps or borders keeps your drink cold for 24 hours."

- *(a)* What is true in "crystal"?
- *(b)* How many grains would a steel bottle with 40 cm³ of steel have, at 30 µm? What about "without borders"?
- *(c)* Suppose the bottle was one single crystal. Would your drink stay cold for longer? Which part of such a bottle has this job?
- *(d)* Write the sentence again, so that it is true and still sells the bottle.
:::

## A long evening

::: exercise exr:spo-where-the-rule-fails {level=3 kind=derivation}
The rule $x \approx 3\delta/d$ came from cubes.

- *(a)* Derive @eq:spo-border-exact again without looking, and find the next term after $3\delta/d$.
- *(b)* From which width $d$ on is the short form too large by less than one tenth of the exact value, for $\delta = \qty{0.6}{nm}$?
- *(c)* Do the same for grains that are balls of the width $d$, each with a shell of $\delta/2$. What do you notice?
- *(d)* Real grains are neither. Let $S$ be the area of the borders in each unit of volume. Explain why $x\approx S\delta$ holds for every form of grain, and check it with the cubes.
:::

::: exercise exr:spo-one-atom-in-ten {level=3 kind=computation views=true}
From which grain size on is each tenth atom at a border? Take $\delta = \qty{0.6}{nm}$.

- *Symbols and numbers:* solve @eq:spo-border-exact for $d$. Compare with the short form.
- *Particles:* how many atoms lie along the edge of such a grain, and how many atoms has it in all? Iron has 85 atoms in each cubic nanometre.
- *Curve:* find the point in @fig:spo-share-at-the-border.
- *What you see:* somebody shows you two shining plates of iron, one with grains of 50 µm and one with grains of this size. Both have the same colour. Which of these would differ between them: the mass, the melting of the whole plate, the force that dents it, the way of a foreign atom through it?
- Would the grains stay as small as that in a warm place? Use what the borders cost.
:::

::: exercise exr:spo-a-ball-is-cut {level=3 kind=derivation views=true}
A ball of the radius $R$ is cut by a plane at the distance $h$ from its middle. All distances from 0 to $R$ are equally likely, once the plane hits the ball.

- *(a)* Show that the circle has the radius $r = \sqrt{R^2-h^2}$, and draw $r/R$ against $h/R$.
- *(b)* Find the mean of $r$ as an area under your curve. You need no integral: look at the form of the curve.
- *(c)* Which share of the circles is larger than $0.9R$, and which is smaller than $0.5R$?
- *(d)* On a cut the largest circle among fifty has a radius of 12 µm. What do you say about the balls, if they all have one size? And what, if you do not know this?
- *(e)* A solid has large and small balls, equally many of each in every cubic millimetre. Which kind does a plane hit more often? Why does this make the count of circles a bad count of balls?
:::

::: exercise exr:spo-points-for-one-percent {level=3 kind=estimation}
A buyer wants the share of the dark phase with an error of one percent. It is about 30 percent.

- *(a)* How many points thrown at random does this take? And for which share would you need most?
- *(b)* One point takes two seconds. How long do you sit there?
- *(c)* The picture shows only 200 grains, and each is dark or not by chance. How sure is the share of the *piece*, even when you measure this one picture perfectly?
- *(d)* So how do you spend one hour best: many points on one picture, or few points on many? Make a plan with numbers.
- *(e)* A program counts all the millions of points of a photograph and prints "31.0417 percent". Which digits do you believe, and what must the program decide that you decided with your eye?
:::

::: exercise exr:spo-too-dense {level=3 kind=data}
A block of alumina was measured with care. Its density is $4.06 \pm 0.01$ g/cm³. Alumina without pores has 3.987 g/cm³.

- *(a)* Why can the block not simply have fewer pores than others?
- *(b)* Give three explanations. For each of them say what you would measure next.
- *(c)* On a cut one sees two phases, and 104 of 1000 points lie on the second one. This one has 6.00 g/cm³, a chosen number. What would the density be without pores?
- *(d)* So what is the porosity? How sure is it, when the error of the count is taken along?
- *(e)* Another block of the same shop has exactly 3.987 g/cm³. A friend says: "So this one is pure and full." What do you answer?
:::
