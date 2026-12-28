---
title: The Sorption Curve
---

## A biscuit takes a bath in the air {#sec:jam-biscuit}

A packet of biscuits stands open on the table for two rainy days. The biscuits look the same. They do not break any more, they bend. Nobody poured water on them.

The water came from the air. Remember what a water activity is: a balance with the air above. A dry biscuit has a low one. The damp air of the kitchen has a relative humidity of 70 percent, so it belongs to an activity of 0.70. The two are not in balance. Water goes into the biscuit until its activity is 0.70 as well.

How many grams are that? This is a new question. The activity says when the water stops coming, and it does not say how much came. For a syrup you could compute it. A biscuit is a solid, with starch, protein, sugar and small holes, and nobody can count its molecules in a formula. One has to measure. You put pieces of biscuit into boxes with air of known humidity, wait until they change no more, and weigh them.

::: definition def:jam-sorption-isotherm (Sorption isotherm) {lean="none: a definition"}
The **sorption isotherm** of a food is the curve that shows how much water it holds at each water activity, at one temperature. We write $w$ for the water in grams per 100 g of *dry matter*.
:::

*Isotherm* means "the same warmth". The curve moves when the temperature does, so each curve has its temperature beside it. *Sorption* you know from the soils of E2 (@sec:mvl-grain): molecules settle on a solid or go into it. And take care with $w$. The food table gives grams of water in 100 g of *food*. Here it is grams of water for 100 g of food *without* its water. For dry things the two are nearly the same. For a cucumber they are 95 and 2000.

::: figure fig:jam-damp-biscuit {fig=e3-01-damp-biscuit width=1}
A sorption curve for a biscuit, computed from @eq:jam-gab with chosen numbers. In a kitchen that goes from 40 to 70 percent humidity it takes up 5.2 g of water per 100 g of dry matter. The crunch line is a published value for breakfast flakes [@wikipediawateractivity2026].
:::

With 5 g of water on 100 g nobody sees a drop, and the crunch is gone (@fig:jam-damp-biscuit). Section 1.6 tells why so little does so much.

## Three pieces of a curve {#sec:jam-three-pieces}

Most foods give a curve of the same kind. It is steep, then flatter, then steep again. Each piece has its own story (@fig:jam-pieces).

::: figure fig:jam-pieces {fig=e3-01-three-pieces width=1}
What the three pieces of the curve stand for. In a real food the three run into each other, and the borders at 0.25 and 0.7 are only roughly there. The curve is the model of @fig:jam-damp-biscuit.
:::

*The first layer.* The starch and the protein have places that hold water well, OH groups above all. The first molecules find these places free, and they stay. So the curve climbs at once.

*More layers.* The good places are taken. The next molecules sit on other molecules of water, and these hold them hardly better than liquid water would. The curve gets flat.

*Water in pores.* At a high activity water begins to fill narrow gaps, and sugar and salt begin to dissolve. Now a small step in the activity brings many grams.

The three pieces are a picture that helps to think, and no line between three kinds of water. The same molecule can sit on a wall in one second and in a gap in the next.

## One equation, three constants {#sec:jam-gab}

In P8 you will meet an equation for layers of gas on a solid, by Brunauer, Emmett and Teller. For food one uses a form of it with one more constant. It carries the names of three people who found it one after the other.

::: law law:jam-gab (The equation of Guggenheim, Anderson and de Boer) {lean="none: a model with fitted constants"}
At one temperature a food at the water activity $a_\mathrm{w}$ holds
$$ w = \frac{w_0\,C_\mathrm{G}\,K_\mathrm{G}\,a_\mathrm{w}}{(1 - K_\mathrm{G}\,a_\mathrm{w})(1 - K_\mathrm{G}\,a_\mathrm{w} + C_\mathrm{G}\,K_\mathrm{G}\,a_\mathrm{w})} $$ {#eq:jam-gab}
grams of water per 100 g of dry matter. Here $w_0$ is the water of a full first layer, $C_\mathrm{G}$ says how much better the first layer holds than the next ones, and $K_\mathrm{G}$ compares the next layers with liquid water.
:::

It looks heavy, and three small pictures make it light (@fig:jam-constants). The constant $w_0$ stretches the whole curve upward. A large $C_\mathrm{G}$ gives the early bend, and with a small one the bend is gone. And $K_\mathrm{G}$ rules the end: the nearer it comes to 1, the steeper the curve climbs.

::: figure fig:jam-constants {fig=e3-01-three-constants width=1 interactive=isotherm-three-sliders}
What each constant does. The broken curve has $w_0 = 7$, $C_\mathrm{G} = 15$ and $K_\mathrm{G} = 0.75$ in all three pictures. The full curve has one of them changed. Upward: water in g per 100 g of dry matter. Model.
:::

::: example ex:jam-biscuit (A biscuit from the desert to the bathroom)
Take $w_0 = 7$ g per 100 g, $C_\mathrm{G} = 15$ and $K_\mathrm{G} = 0.75$. How much water does the biscuit hold at the activities 0.1, 0.2, 0.4, 0.6, 0.8 and 0.9?

A guess first: the first layer is full at 7 g. This should be somewhere in the middle.

The sum for 0.6: $K_\mathrm{G}\,a_\mathrm{w} = 0.45$. Above the line stands $7 \times 15 \times 0.45 = 47.25$. Below stands $0.55 \times (0.55 + 6.75) = 4.015$. The quotient is 11.8. In the same way you get

| $a_\mathrm{w}$ | 0.1 | 0.2 | 0.4 | 0.6 | 0.8 | 0.9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $w$, g per 100 g | 4.2 | 6.0 | 8.7 | 11.8 | 16.8 | 20.9 |

*What this means:* the first layer is "full" already near 0.28. From the driest room to the dampest the biscuit takes up 17 g per 100 g. These are model values. The constants are chosen so that the curve looks like that of many starchy foods, and nobody weighed this biscuit.
:::

## Two measured curves {#sec:jam-two-curves}

Real foods differ much. A group in Japan dried several things over the years, put them into air of known humidity at 25 °C and fitted @eq:jam-gab to each result. Kashiwakura and colleagues have the constants in one table [@kashiwakura2024]. @fig:jam-two-curves is computed from two rows of it.

::: figure fig:jam-two-curves {fig=e3-01-two-curves width=1}
Two dry powders at 25 °C: maltodextrin, which is starch cut into short pieces, and the soluble part of dried mango, which is mostly sugar. The curves are computed from published constants [@kashiwakura2024]. The numbers at 0.5 are grams per 100 g of dry matter.
:::

At an activity of 0.5 the maltodextrin holds 7.7 g and the mango 17.6 g. The small sugars of the fruit take up more than twice as much. There are more of them, they move more easily, and at a higher activity they dissolve in the water that they catch. So a fruit powder clumps in a kitchen in which flour runs freely. A clever packer uses this. Put a tight bag around the mango, and let the flour have paper.

One thing is strange about the constants. The first layer of the mango has 16.1 g and that of the maltodextrin 4.3 g. Taken as a picture, the mango would have four times as many places on its walls. But a powder of sugar has no walls that wait for water. Its molecules let the water in between. The equation fits well, and its story of layers is not true here. This happens often. A good fit does not show that the picture behind it is true.

## The map of the changes {#sec:jam-map}

A food can spoil without any microbe. Fat goes rancid, and milk powder turns brown. These changes need no life, but water has a say in them, too. @fig:jam-map draws them over the same scale.

::: figure fig:jam-map {fig=e3-01-stability-map width=1}
How the water activity steers four changes. Each curve has its own scale, and only its shape counts. The low place for fat follows [@lavelli2022]. The curve of browning is a rough shape, and we did not find an open measurement for it. A drawing of the idea.
:::

The curve for fat has a surprise in it. You would think: the drier, the better. For the fat in dried foods it is not so. It keeps longest at an activity between about 0.2 and 0.4, near a full first layer [@lavelli2022]. Drier than that, it goes rancid faster again. One reason that people give is that the thin layer of water covers metal ions, which would otherwise help the oxygen. Chapter 7 comes back to this with a packet of crisps, and Chapter 5 with the browning.

::: check chk:jam-curve
Use @fig:jam-damp-biscuit.

1. How much water does the biscuit hold in air with 40 percent humidity, and how much with 80 percent?
2. A biscuit holds 6 g of water per 100 g of dry matter. What is the humidity of the air with which it is in balance?
3. You close the biscuit of question 2 into a tin with a slice of fresh bread. What happens to each of them?
:::
