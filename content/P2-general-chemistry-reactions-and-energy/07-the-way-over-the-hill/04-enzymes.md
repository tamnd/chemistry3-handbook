---
title: Enzymes
---

Dissolve cane sugar in clean water, keep out all living things, and wait. Each sugar molecule can react with water and split into two smaller sugars. At 25 °C half of them do so within 440 years [@wolfenden2008].

In 1913 Leonor Michaelis and Maud Menten added an enzyme from yeast to such a solution, in a laboratory in Berlin. With [invertase]{.idx} in the water, half of the sugar in a thin solution was split after half an hour, also at 25 °C [@johnson2011]. That is about eight million times as fast.

::: reaction rxn:cat-sugar (Cane sugar splits)
$$ \ce{C12H22O11 + H2O -> C6H12O6 + C6H12O6} $$
:::

The two products have the same formula and different shapes: glucose and fructose (@fig:cat-sugar-splits). What does an enzyme have that a bare iodide ion does not have? And if you give it more sugar, does it work faster?

::: figure fig:cat-sugar-splits {fig=p2-07-sugar-splits width=1}
One molecule of water goes in where the two halves meet. The six-sided and the five-sided shape are only signs for the halves. Each stands for a ring with more atoms on it.
:::

## A pocket {#sec:cat-pocket}

Look at an enzyme from close by. @fig:cat-enzyme-pocket shows human catalase, which does the same work as the catalase of yeast. It is a protein: one long chain of small links, the amino acids, folded many times. Four such chains with more than 500 links each make one molecule of the enzyme. In this picture everything is there to hold one small place.

::: figure fig:cat-enzyme-pocket {fig=p2-07-enzyme-pocket width=1}
Human catalase, entry 1DGB of the Protein Data Bank [@putnam2000]. (a) One of the four chains, light at the back and dark in front, with the flat heme in red. (b) The place where the work is done. Carbon is black, nitrogen blue, oxygen red. The dashed outline shows where peroxide has room; the crystal had none. The picture has 498 links, because the two ends of the chain could not be seen in the crystal.
:::

Inside the folded chain lies a flat group of atoms, the [heme]{.idx}, with one iron atom in the middle. The heme of your blood is the same. A tyrosine, one link of the chain, holds the iron from below. Above it is a gap, and a histidine and an asparagine reach into it. A molecule of peroxide gets there through a narrow channel, 25 Å long. That is the length of 17 $\ce{O-O}$ bonds. This place is the [active site]{.idx}. A substance that an enzyme works on is its [substrate]{.idx}.

The cycle has two steps, and you know its shape. The iron takes an oxygen atom from a first peroxide, and water is left over. A second peroxide takes the oxygen atom away again as $\ce{O2}$, and leaves water. Then the iron is as before [@anwar2024]. Put $\ce{I-}$ in the place of the iron, and you have @mech:cat-iodide-cycle.

So the circle is not new. The surroundings are. An iodide ion in water has to be hit in the right way, and most hits are wrong. In the pocket the peroxide has little choice how to lie. The groups around it are already in place. The histidine, for example, can take a proton at one end of the molecule and hand it over at the other. Each group helps a little, and all of them help at the same moment.

The pocket also chooses. Invertase does nothing with peroxide, and catalase leaves sugar as it is. A cell holds thousands of substances in the same water, and its enzymes keep their reactions apart.

## Five glasses of sugar {#sec:cat-five-runs}

Now to the second question. Michaelis and Menten made solutions with the same amount of enzyme and different amounts of sugar, and followed each one for hours. Cane sugar turns the plane of polarised light one way, and the mixture of the products turns it the other way. So the light tells how much has reacted.

But there is a trap. Fresh glucose changes its shape for some time after it is made, and with it the angle of the light. Who reads the angle in the running mixture gets a false rate. So they took a small sample at each time and put it into soda, which stopped the enzyme at once. They read the angle half an hour later, when the glucose had come to rest. @fig:cat-invertase-time has five of their runs.

Each run begins steep and gets flatter, because the sugar is used up and the products are in the way. That tells us little about the enzyme. So look at the start only, where nearly all the sugar is still there. How steep is each curve at the time zero?

::: figure fig:cat-invertase-time {fig=p2-07-invertase-time width=1}
Sugar split by invertase, Michaelis and Menten 1913. The numbers at the curves are the concentrations at the start, in mmol/L. The curves are the law of this section, computed in small steps, with one thing more: the two products get into the pocket too.
:::

The run with 41.6 mmol/L starts faster than the one with 20.8, but not twice as fast. And from 83 mmol/L on the start hardly changes. After about 50 minutes the runs with 83, 166.7 and 333 mmol/L have split 29, 33 and 31 mmol/L. Four times the sugar, and almost no gain! @fig:cat-invertase-rate shows the rates at the start. Up to here you have met rates that grow with a concentration, and rates that ignore it. Here one reaction does both.

::: figure fig:cat-invertase-rate {fig=p2-07-invertase-rate width=1}
The rate at the start of each run against the sugar, and below it the distance of each point from the curve. A rate is the slope at zero of a parabola through the points of the run up to 80 percent split. Each bar is one standard error of this slope.
:::

## Busy or free {#sec:cat-busy}

Think of a barber's shop with one chair. While a sugar molecule sits in the pocket, no second one gets in. With little sugar most pockets are empty most of the time, and each new molecule finds a place. Twice the sugar means twice the work. With much sugar nearly all pockets are full. More sugar only makes the crowd outside larger (@fig:cat-enzyme-busy).

::: figure fig:cat-enzyme-busy {fig=p2-07-enzyme-busy width=1}
Ten enzymes, each with one pocket, and sugar molecules in blue. The free sugar goes as 1 to 4 to 36, the busy enzymes as 2 to 5 to 9. The places are random.
:::

Now make a law out of the picture. We write E for the enzyme with an empty pocket, S for the substrate, ES for the enzyme with the substrate in its pocket, and P for the products.

::: model mod:cat-one-pocket (One pocket)
A substrate goes in with the rate constant $k_1$. It comes out unchanged with $k_{-1}$, or as products with $k_\mathrm{cat}$ ("cat" for catalysis):
$$ \ce{E + S <=>[k_1][k_{-1}] ES ->[k_\mathrm{cat}] E + P}. $$

- Each enzyme has one pocket, and all pockets are the same.
- There is far more substrate than enzyme, so $[\ce{S}]$ is the same whether we count the bound part or not.
- We look at the start, where no product is in the way.
:::

The pocket has one way in and two ways out (@fig:cat-two-states). While as many go in as come out, the number of busy enzymes stays the same.

::: figure fig:cat-two-states {fig=p2-07-two-states width=1}
The two states of the enzyme. The numbers are an example for one moment: five sugar molecules go in, and two and three come out.
:::

::: derivation der:cat-saturation (The rate of an enzyme)
The products come from the busy enzymes, so
$$ r = k_\mathrm{cat}\,[\ce{ES}]. $$
How many are busy? Soon after the start as many pockets fill in a second as become empty. They fill at the rate $k_1[\ce{E}][\ce{S}]$. They empty in two ways, with $k_{-1}[\ce{ES}]$ and $k_\mathrm{cat}[\ce{ES}]$. So
$$ k_1\,[\ce{E}]\,[\ce{S}] = (k_{-1} + k_\mathrm{cat})\,[\ce{ES}]. $$
Put the three constants together into one, the [Michaelis constant]{.idx}:
$$ K_\mathrm{M} = \frac{k_{-1} + k_\mathrm{cat}}{k_1}, \qquad\text{so that}\qquad [\ce{E}] = \frac{K_\mathrm{M}\,[\ce{ES}]}{[\ce{S}]}. $$
Each enzyme is either free or busy. Their sum is the enzyme that you put in:
$$ [\ce{E}]_0 = [\ce{E}] + [\ce{ES}] = [\ce{ES}]\,\frac{K_\mathrm{M} + [\ce{S}]}{[\ce{S}]}. $$
Solve for $[\ce{ES}]$ and put it into the first line. With $r_\mathrm{max} = k_\mathrm{cat}\,[\ce{E}]_0$ this is
$$ r = r_\mathrm{max}\,\frac{[\ce{S}]}{K_\mathrm{M} + [\ce{S}]}. $$ {#eq:cat-saturation}
In $K_\mathrm{M}$ the unit is s⁻¹ divided by L/(mol s), which is mol/L. So the fraction has no unit, and $r$ has that of $r_\mathrm{max}$.
:::

This is the [Michaelis-Menten equation]{.idx}. The way through three constants came later, from Briggs and Haldane in 1925. Michaelis and Menten themselves took $K_\mathrm{M}$ for the constant of the bond between sugar and enzyme, and left $k_\mathrm{cat}$ out of it [@johnson2011]. Read the law as a sentence: the rate is the highest rate times the part of the enzymes that are busy. Its two numbers say two different things.

- $r_\mathrm{max}$ is the rate when all pockets are full. Take twice the enzyme, and it is twice as large.
- $K_\mathrm{M}$ is a concentration. When $[\ce{S}] = K_\mathrm{M}$, the fraction is one half: half of the enzymes are busy (@fig:cat-half-at-km). It does not depend on how much enzyme you took. An enzyme with a small $K_\mathrm{M}$ is busy even when there is little substrate.

::: figure fig:cat-half-at-km {fig=p2-07-half-at-km width=0.8}
The law on axes without units. One $K_\mathrm{M}$ of substrate gives half of the highest rate. For nine tenths you need nine times as much.
:::

You know both ends of @fig:cat-half-at-km from Chapter 6. When $[\ce{S}]$ is much smaller than $K_\mathrm{M}$, you may drop it in the sum under the line. Then $r = (r_\mathrm{max}/K_\mathrm{M})\,[\ce{S}]$, a rate of order one. When $[\ce{S}]$ is much larger, the fraction is nearly 1, and $r$ no longer depends on $[\ce{S}]$: order zero. In between the reaction has no order at all.

::: lean der:cat-saturation
**A computer checked this.** Lean took the balance of the free and the busy enzymes and checked that @eq:cat-saturation follows. It also checked three things that you can see in @fig:cat-half-at-km. More substrate always gives a higher rate. The rate never reaches $r_\mathrm{max}$. And it is one half of $r_\mathrm{max}$ at $[\ce{S}] = K_\mathrm{M}$ and nowhere else. Lean took it as exact that as many pockets fill in a second as become empty. The text says this only for the time soon after the start.
:::

::: example ex:cat-invertase (Sixteen times the sugar)
For their invertase Michaelis and Menten found $K_\mathrm{M}$ = 16.7 mmol/L and $r_\mathrm{max}$ = 0.76 mmol/(L min) [@johnson2011]. In the thinnest of the five solutions, with 20.8 mmol/L of sugar, the start has the rate
$$ \qty{0.76}{mmol/(L min)} \times \frac{\qty{20.8}{mmol/L}}{\qty{16.7}{mmol/L} + \qty{20.8}{mmol/L}} = \qty{0.42}{mmol/(L min)}. $$
In the same way 83 mmol/L gives 0.63, and 333 mmol/L gives 0.72 mmol/(L min). The last solution has 16 times the sugar of the first. Its rate is only
$$ \qty{0.724}{} / \qty{0.422}{} = \qty{1.72}{} $$
times as large.
:::

Now be hard on the law, as in Chapter 6. The curve of @fig:cat-invertase-rate was not fitted to our five points. It has the two numbers of 1913. The authors took $K_\mathrm{M}$ from rates at the start that they read themselves, and $r_\mathrm{max}$ from all points of the five runs, with the products counted. No point is further away than 0.06. But the misses have a pattern: the three at the left are above the curve and the two at the right are below it. And some misses are three times their bar. Chance seldom does that.

The law may be a little wrong here, or our slopes may be. The first point of a run comes after 7 minutes or later, up to 50 minutes, and we need the slope at zero. @fig:cat-invertase-time has a hint too: in the run with 333 mmol/L the last points lie 10 percent below the curve. The authors saw that above about 400 mmol/L the rate falls again, and they had a guess: so much sugar makes the water a different solvent. Perhaps this begins at 333 already. We leave it open here. In @lab:cat-invertase you take the numbers into your own hands.

::: pitfall pit:cat-km-is-not-speed (A small K is not a slow enzyme)
$K_\mathrm{M}$ does not say how fast an enzyme is. It says how much substrate it needs to be half busy. The speed of a full pocket is $k_\mathrm{cat}$. An enzyme can have a small $K_\mathrm{M}$ and be slow, or a large one and be fast.
:::

::: simulation sim:cat-busy-enzymes (Count the conversions) {sim=busy-enzymes}
The derivation speaks of a great crowd of enzymes. This program has ten, and each one binds, lets go and converts by chance. The program does not know @eq:cat-saturation. It only counts the conversions. With 200 substrate molecules in the box, one $K_\mathrm{M}$, it counts 4.8 in a second, and the law says 5. With 3200 molecules it counts 9.6. The highest rate is 10.

- Take 20 enzymes with `-enzymes 20`. Which of the two numbers of the law changes?
- Let the pockets hold less firmly with `-off 9`. Now which one changes, and by what factor?
- Look at the first lines of the table, where ten enzymes share 25 or 50 molecules. The count is far below the law. Compare with `-enzymes 1`, where it is not. Which assumption of @mod:cat-one-pocket has failed?
:::

## Too warm {#sec:cat-too-warm}

Yeast that was boiled for a minute and has cooled again does nothing in peroxide. No foam comes. The iodide ion has no such trouble. What did the heat do?

The chain of a protein is held in its fold by many weak attractions, most of them weaker than any bond along the chain. Warmth shakes them, and when enough of them give way at once, the fold opens. The atoms are all still there, but the pocket is gone (@fig:cat-fold-lost). You see the same in a pan when the white of an egg sets.

::: figure fig:cat-fold-lost {fig=p2-07-fold-lost width=1}
A chain of 44 links in its fold, held by weak attractions (dotted), and the same chain after the heat. No link is cut. It is only a sign: the chain of a real enzyme has hundreds of links and folds in space.
:::

So warmth does two things to an enzyme. It helps each molecule over the hill, and it spoils the enzyme. Miłek measured both for the catalase of a mould [@milek2018]. The hill of the reaction is low, 12.9 kJ/mol. The loss of the enzyme has a hill of 158.7 kJ/mol. In this experiment the peroxide itself helps to spoil the enzyme, so the loss is faster when there is more of it.

You know from Chapter 6 what that means. The process with the high hill feels the temperature more. From 35 to 50 °C the reaction gets 1.3 times as fast, and the loss 15 times (@fig:cat-enzyme-too-warm).

::: figure fig:cat-enzyme-too-warm {fig=p2-07-enzyme-too-warm width=1}
Catalase of a mould. (a) The two rate constants, each as a multiple of its value at 35 °C. The points are measured and the red line is fitted. (b) Computed from the two: the rate that is left after 1, 5 and 20 minutes in peroxide kept at 0.015 mol/L. The fresh enzyme at 25 °C has the rate 1. Below 35 °C the loss was not measured, and the line of (a) goes on.
:::

Which temperature is best for this enzyme? Look at (b). If you need it for one minute, take 48 °C. For five minutes 39 °C is best, and for twenty minutes 32 °C. A table that gives one "best temperature" for an enzyme leaves out half of the answer. You must ask: for how long?

A living cell loses enzyme at 37 °C too, and makes new enzyme all the time. Cooking makes use of the loss. It spoils the enzymes of the food, and those of most germs in it.

The pocket was the idea of this section. A place that a molecule can sit in, a limited number of such places, and a rate that stops growing when all are taken: none of this needs a protein. In the exhaust pipe of a car the places are atoms at the surface of a metal.

::: check chk:enzymes
1. An enzyme has $K_\mathrm{M}$ = 2 mmol/L. Which part of $r_\mathrm{max}$ does it reach with 2, 6 and 18 mmol/L of substrate?
2. You use twice the enzyme. What happens to $r_\mathrm{max}$, to $K_\mathrm{M}$, and to the final amount of products?
3. A second molecule fits into the pocket of invertase but does not react there. Say in words what it does to the rate, with little sugar and with a hundred times $K_\mathrm{M}$.
4. A washing powder has enzymes in it and says "30 °C". Your friend washes at 60 °C to make the enzymes faster. What do you tell her?
:::
