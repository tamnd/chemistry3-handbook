---
title: Many small portions
---

Back to the prediction at the start of this chapter. 100 mL of water hold a substance that you want, and you have 90 mL of a solvent. All at once, or 30 mL three times? The solvent is the same, the water is the same, and at the end the same 90 mL stand on the bench. Many people say that it cannot matter. Did you?

To decide it we need one fact about the way in which a substance shares itself between two layers. Two chemists measured it a hundred and fifty years ago, and it is not what most people expect.

## An acid with two places to go {#sec:dis-two-places}

::: experiment xp:dis-partage (What does an acid do between water and ether?)
Marcellin Berthelot and Émile Jungfleisch shook succinic acid with water and diethyl ether at 15 °C, and then measured how much acid was in 10 mL of each layer [@berthelot1872]. They changed the volumes. Once there was more than twice as much water as ether, once there was the same of both, once half as much.

What would you expect? With more ether, more acid should go there. So the ether should become stronger.

It did not. In all three cases 10 mL of water held 6.0 times as much acid as 10 mL of ether. Then they took a thinner solution, and the ratio was 5.5 and 5.4. With iodine between water and carbon disulfide the ratio lay near 410 on the side of the carbon disulfide, while the amount of iodine changed by a factor of more than twenty.
:::

So the two layers do not share the *amount* in a fixed way. They share the *concentration*. @fig:dis-partage shows their numbers: each point is one pair of layers, and the points lie on a line through zero.

::: figure fig:dis-partage {fig=f2-08-partage-1872 width=1}
The numbers of Berthelot and Jungfleisch, each for 10 mL of the layer. (a) Succinic acid, computed from the base that it used up. (b) Iodine. The lines have a slope of 1 to 5.9 and of 413 to 1.
:::

Why should it be the concentration? At the border the substance goes both ways all the time. The more crowded it is in the water, the more particles leave the water in each second, and the same holds for the solvent. After enough shaking the two streams are equal. Then nothing changes any more, although nothing stands still. How large the layers are does not come into it, because at the border nobody knows how much liquid there is behind it.

We call this ratio $K$, the concentration in the solvent divided by the concentration in the water:
$$ K = \frac{c_\text{solvent}}{c_\text{water}}. $$ {#eq:dis-ratio}

A substance with $K = 3$ is three times as concentrated in the solvent. Volume E2 gives the ratio its full name and says where it comes from. Here we use it as a number that somebody measured. And we keep in mind what the two found on the pages after this one: for some acids, vinegar among them, the ratio changes when the solution gets thinner. $K$ is a good servant for thin solutions and for substances that do not change when they cross the border.

::: definition def:dis-extraction (Extraction) {lean="none: a definition, with nothing to prove"}
An **extraction** takes a substance out of one liquid with a second liquid that does not mix with the first one, and in which the substance dissolves better.
:::

## One hundred dots {#sec:dis-hundred-dots}

Take $K = 3$ and two layers of the same volume. @fig:dis-shares counts for you. Before the shaking all 100 dots are in the water. Afterwards three quarters are above and one quarter below, because that is the only way to make the upper layer three times as crowded.

::: figure fig:dis-shares {fig=f2-08-shares-in-two-layers width=1}
A substance with $K = 3$ between equal volumes. (a) 100 dots in the water. (b) After the shaking there are 75 above and 25 below. (c) The solvent was taken away, fresh solvent came, and the 25 have shared themselves again: 19 and 6.
:::

Now comes the trick, and it is in picture (c). The 25 that stayed do not know that there have been others. Give them a fresh, empty layer, and three quarters of *them* go up. If you had shaken the first layer for another hour, not one more dot would have moved. An empty layer pulls nothing by force. It is only that nobody comes back out of it yet.

@fig:dis-three-views puts the three ways to look at this side by side.

::: figure fig:dis-three-views {fig=f2-08-three-views-extraction width=1}
One extraction in three views. In the glass you see two layers and no motion. The particles cross the border both ways. The symbols say where it ends.
:::

## Once or thrice {#sec:dis-once-or-thrice}

Now the numbers of the prediction. Let $m$ be what is in the water at the start, $W$ the volume of the water and $V$ the volume of the solvent. After the shaking the mass $x$ is left in the water, and $m - x$ is in the solvent. The ratio of the concentrations is $K$:
$$ \frac{(m - x)/V}{x/W} = K, \qquad\text{so}\qquad \frac{x}{m} = \frac{1}{1 + KV/W}. $$

If the solvent is cut into $n$ equal portions, each one has the volume $V/n$, and each one leaves the same share of what it found.

::: law law:dis-many-portions (What an extraction leaves) {evidence=xp:dis-partage}
A substance is taken out of the volume $W$ of water with the volume $V$ of a solvent in $n$ equal portions, and its ratio $K$ is the same in each step. Then the share that stays in the water is
$$ \left( 1 + \frac{KV}{nW} \right)^{-n} $$ {#eq:dis-many-portions}
of what was in it at the start.
:::

You have met this law in another coat. When a beaker is rinsed, the rest on its wall is thinned again and again by the same factor (@law:mak-rinse). There, too, two small rinses beat a large one.

::: example ex:dis-once-or-thrice (90 mL, two ways)
$K = 3$, 100 mL of water with 5.00 g of the substance, and 90 mL of solvent. How much stays in the water after one portion of 90 mL, and after three of 30 mL? @fig:dis-three-funnels has both ways.

At once, $KV/W = 3 \times 0.90 = 2.7$:
$$ \frac{1}{1 + \qty{2.7}{}} = \qty{0.270}{}, \qquad \qty{0.270}{} \times \qty{5.00}{g} = \qty{1.35}{g}. $$
In three portions, each with $KV/(nW) = 3 \times 0.30 = 0.90$:
$$ \left( \frac{1}{1 + \qty{0.90}{}} \right)^3 = \qty{0.526}{}^3 = \qty{0.146}{}, \qquad \qty{0.146}{} \times \qty{5.00}{g} = \qty{0.73}{g}. $$
Three small portions leave about half as much behind, 0.73 g and not 1.35 g. The factor between them is 1.85.
:::

::: figure fig:dis-three-funnels {fig=f2-08-three-funnels width=1}
The same 90 mL. (a) One portion takes 3.65 g. (b) to (d) Three portions take 2.37 g, 1.25 g and 0.66 g, together 4.27 g. The number beside the water is what stays in it.
:::

How near was your number? The factor of the prediction is 1.85. The four funnels show where the gain comes from. The first small portion takes less than the large one would. But it takes 2.37 g with a third of the solvent, and the next two portions start empty.

## Where it stops {#sec:dis-where-it-stops}

If three are better than one, are thirty better than three? They are, and @fig:dis-limit shows by how little. Two parts save much. From five to ten parts the rest only goes from 11.5 to 9.2 percent, and for this somebody has to shake ten times and wait ten times. With endless parts there would still be 6.7 percent in the water. That is $e^{-2.7}$, and no skill gets below it with 90 mL.

::: lean law:dis-many-portions
**A computer checked this.** Lean checked @eq:dis-many-portions, and three things about it for each $K$, $V$ and $W$ above zero. One portion more, with the same solvent, always leaves less. What stays is always more than the share $e^{-KV/W}$. And with more and more portions it comes as near to this floor as you like. Three things went in as they are: $K$ is the same in each step, the layers come to rest each time, and the two liquids keep their volumes. Real layers dissolve a little in each other, and no proof sees that.
:::

::: figure fig:dis-limit {fig=f2-08-limit-of-portions width=0.8 interactive=once-or-thrice}
What stays in the water when 90 mL of solvent are used in equal parts, with $K = 3$ and 100 mL of water.
:::

So two or three portions are the custom in most laboratories, and it is a good one. If the floor is still too much, the way out is more solvent, or a better one.

::: example ex:dis-ten (A better solvent)
Another solvent has $K = 10$ for the same substance. What do 90 mL leave behind, once and in three portions?

At once $KV/W = 9.0$, and $1/(1 + 9.0) = 0.100$. In three portions each one has 3.0, and $(1/4.0)^3 = 0.0156$. So 10.0 percent stay, or 1.6 percent. The better the solvent, the more the cutting brings: here it is a factor of 6.4 and not 1.85.
:::

@fig:dis-once-or-thrice holds both examples and all the others. On its horizontal axis there is only one number, $KV/W$, because it is the only one that counts. A doubled volume does the same as a doubled $K$.

::: figure fig:dis-once-or-thrice {fig=f2-08-once-or-thrice width=0.8}
What stays in the water, for one portion, three portions and endless portions. Each step on the vertical axis is a factor of ten. The points are the two examples.
:::

There is a second way to ask the question. You have no fixed 90 mL, but a bottle, and after each portion you decide whether to take another one. @fig:dis-each-portion shows what each portion of 30 mL brings. The first one brings 2.37 g, and the sixth 0.10 g. All of them cost the same solvent, the same time, and the same waste. Somewhere in this row stands the portion that is not worth it, and where it stands depends on what a gram is worth to you.

::: figure fig:dis-each-portion {fig=f2-08-each-portion width=0.8}
What each portion of 30 mL brings over, from 5.00 g in 100 mL of water with $K = 3$. Each bar is 0.53 times as high as the one before it.
:::

::: check chk:dis-portions
1. A substance has $K = 4$. 100 mL of its solution in water are shaken with 50 mL of the solvent. Which share stays in the water? Which share stays after two portions of 25 mL?
2. After the first portion a colleague shakes the same funnel for ten more minutes "to get the rest". How much does she gain?
3. In the experiment of 1872 the ratio was 6 on the side of the water. Would you use ether to take succinic acid out of water? Compute what stays when equal volumes are shaken once.
4. Look at @fig:dis-limit. Why does the row of points not go down to zero?
5. For which $K$ does it make no difference in how many portions you cut the solvent? Is there one?
:::

All of this holds if the two layers part when you ask them to. Sometimes they do not. Somebody shakes, and waits, and between the water and the solvent stands a white foam that has no border at all.
