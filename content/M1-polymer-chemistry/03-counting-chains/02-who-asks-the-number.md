---
title: Who Asks the Number?
---

A chain is too small for a ruler and too light for a balance. So nobody looks at one chain after another and writes a list. You do something to the whole crowd and read *one* signal. The question of this section is always the same: when the crowd answers with one voice, did each chain speak, or did each gram?

## One push for each particle {#sec:avg-one-push}

A wall lets the solvent through and holds the chains back. Pure solvent stands on one side, the solution on the other. Solvent moves into the solution until the pressure there is high enough to stop it. This is the [[osmotic-pressure]] (@sec:osm-wall). In a thin solution it follows the rule of @eq:osm-van-t-hoff, $\Pi = cRT$, and $c$ counts *particles*. It does not ask how long they are (@fig:avg-osmometer).

::: figure fig:avg-osmometer {fig=m1-03-osmometer-counts width=0.95}
The same mass of chains in two tubes, on the left in many short chains and on the right in a few long ones. More particles lift the liquid higher. The chains and the heights are drawn, and the right column is still much too high for its few chains.
:::

If you know the mass $\rho$ of polymer in a litre of solution, then the amount of chains in this litre is $\rho/M_\mathrm{n}$, whatever the mixture is. So

$$ \Pi = \frac{\rho R T}{M_\mathrm{n}} . $$ {#eq:avg-osmosis}

The number average falls out by itself. Each chain gives one push, a short one the same as a long one.

::: example ex:avg-push-of-1475 (How hard do they push?)
Take 1.0 g of the chains of our bottle in a litre at 298 K. How high would the liquid rise?

$M_\mathrm{n} = \qty{18.31}{kg/mol}$, $\rho = \qty{1.0}{kg/m^3}$ and $T = \qty{298}{K}$ give
$$ \Pi = \frac{\rho R T}{M_\mathrm{n}} = \qty{1.4e2}{Pa} . $$
That is a column of water 14 mm high. The same gram as table sugar, 342 g/mol, would push the water more than 70 cm up.
:::

(This is a sum on paper. A polyethylene does not dissolve at room temperature, and the laboratory worked far above it.)

The example shows where the method ends. For chains of 500,000 g/mol the same gram gives half a millimetre. And at the other end the wall leaks: the shortest chains slip through it. A chain that has crossed the wall pushes no longer. It has lost its vote. In 1972 J. E. Brown and P. H. Verdier measured ten fractions of polyethylene in this way, from 7730 to 355,300 g/mol, and they watched the pressure for an hour and more. If it had drifted down, chains would have been leaving [@brown1972].

## Two ends for each chain {#sec:avg-two-ends}

There is an even simpler way to count chains: count their ends and divide by two (@fig:avg-ends). It works as soon as an end looks different from the middle.

::: figure fig:avg-ends {fig=m1-03-ends-count-too width=0.95}
However long it is, a chain without branches has two ends. So the number of ends counts the chains.
:::

The certificate of our bottle has a line that is easy to miss: "0.15 methyl groups per 100 carbon atoms", and it takes this as a sign that the chains have next to no branches [@nbs1475]. In a polyethylene the middle of the chain is made of $\ce{CH2}$ groups. A $\ce{CH3}$ sits where a chain or a branch ends. So the line hides a count.

::: example ex:avg-count-the-ends (The chains from the ends)
Suppose that nothing is branched and that both ends of each chain are $\ce{CH3}$. Then 0.15 methyl groups belong to 0.075 chains, and these have 100 carbon atoms. So one chain has $100/0.075 = 1333$ carbon atoms in the mean. A $\ce{CH2}$ weighs 14.027 g/mol, and
$$ M_\mathrm{n} \approx 1333 \times 14.027 = 18{,}700 \text{ in g/mol.} $$
The gel column of @sec:avg-large-ones-first gave 18,310 for the same bottle. The two methods have nothing in common, and they agree within 2 percent.
:::

Do not be too happy. The "0.15" has only two digits, so it can stand for anything from 0.145 to 0.155, and the result for anything from 18,100 to 19,300. Every branch would bring a methyl group of its own, and we would count more ends than there are. A chain that ends in a C=C on one side brings one too few. The agreement says that there is not much of either, and this is just what the bureau wanted to say.

The weak point of the method is its strong point turned round. In long chains the ends are rare. At 18,000 g/mol one carbon atom in 640 is an end. At 200,000 it is one in 7000, and then you look for a needle.

## Light sees the heavy ones {#sec:avg-light}

Now a method that does not count. Send light through a thin solution of chains. A little of it goes off to the sides, as light does in a sunbeam full of dust. How much light does one chain send?

The light shakes the electrons of each unit, and each unit sends out a small wave. The units of one chain sit close together, so their waves run in step and add up. Twice as many units give a wave that is twice as high. But the *brightness* of light goes like the square of the height of the wave. So a chain with twice the mass is *four* times as bright (@fig:avg-light).

::: figure fig:avg-light {fig=m1-03-light-sees-the-heavy-ones width=1}
A chain with twice the mass gives a wave of twice the height, and so four times the light. In a crowd the few long chains outshine the many short ones. Drawn.
:::

Different chains are far from each other and lie without order, so there the brightness simply adds. The whole crowd sends light in proportion to $\sum N_i M_i^2$. You know the mass that you have dissolved, $\sum N_i M_i$. Divide the one by the other, and @eq:avg-mw is there: *light gives the mass average*.

(This is the idea and not the full theory. A long chain is as wide as a good part of the wavelength of the light, and then its own waves are no longer fully in step. One measures at several angles and corrects for it. The laws of this belong to Volume M4.)

For our bottle the light gave 52,000 g/mol, with a standard deviation of the mean of 2000 [@frolen1972]. The certificate prints this number beside the 53,070.

There is a second method that asks the grams. In an ultracentrifuge a solution turns so fast that the chains sink towards the outside, until the sinking and the wandering back are in balance. The certificate of a polystyrene, SRM 706, has both methods for one sample [@nbs706]. The light says 257,800 and the centrifuge 288,100 g/mol. Two careful methods, one average, and 12 percent between them. We will use this pair when we ask how good our own numbers are.

## A thick solution lies between {#sec:avg-thick}

The oldest question that people asked long chains is how thick they make a liquid. Chapter 2 has the story and the [[limiting-viscosity-number>]]. For chains of one kind in one solvent it follows

$$ [\eta] = K M^{a} , $$ {#eq:avg-viscosity}

with an exponent $a$ that lies between about 0.5 and 0.8 for most flexible chains. A crowd gives the mean over its grams, because each gram thickens the liquid in its own way: $[\eta] = K\sum w_i M_i^{a}$.

What molar mass do you read from it? You look which *single* length would give this number. Call it $M_v$. If $a$ were 1, the formula would be the first one of @eq:avg-from-shares, and you would get the mass average. For a smaller $a$ the long chains count a little less, and $M_v$ lies lower. @fig:avg-viscosity shows it for the 57 lines of our bottle. Computed from them, $M_v$ is 38,400 at $a = 0.5$ and 42,700 at $a = 0.7$. The mass average of the same strips is 50,000, and the number average is 16,800.

::: figure fig:avg-viscosity {fig=m1-03-viscosity-lies-between width=0.95}
The average that a thick solution gives, computed from the measured curve of SRM 1475 for each exponent $a$. It lies between the two averages, and always nearer to the mass average.
:::

So a viscosity gives you an average that sits between the two and has no simple meaning of its own. It is quick and it needs only a glass tube and a clock, and factories love it. But somebody must have fixed $K$ and $a$ first with one of the other methods.

## Six methods on one page {#sec:avg-six-methods}

@fig:avg-methods puts the methods side by side. Read it with one question in mind: what does the signal grow with, the number of chains or something else?

::: figure fig:avg-methods {fig=m1-03-methods-and-averages width=1}
Six methods, what each one sees, and which average it gives. The ranges are those of the measurements that we cite in this chapter. They are no limits of the methods.
:::

The last row is of another kind. It gives no average at all. It gives the whole crowd, sorted. That is the next section.

First a small riddle, with real numbers. In 1972 one narrow fraction of polyethylene, called PE40, was given to both kinds of laboratory. The osmotic pressure said $M_\mathrm{n} = 49{,}700$ g/mol, and the light said $M_\mathrm{w} = 49{,}400$. So the mass average came out *smaller* than the number average, and you have a proof that this cannot be. Was it a scandal? No. The first number has a standard deviation of 1350 and the second one of 2000 [@brown1972] [@frolen1972]. The two are equal within what people could measure. It only means that the chains of PE40 are nearly alike.

::: check chk:avg-which-average
*Which average?* For each line of @fig:avg-check-which say: number, mass, or in between. Give the reason in three words.
:::

::: figure fig:avg-check-which {fig=m1-03-check-which-average width=0.95}
Five measurements. What does the signal grow with?
:::
