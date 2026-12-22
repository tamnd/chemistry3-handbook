---
title: The tool for the job
---

Find a measuring jug in the kitchen and look at one of its lines. The line itself is about a millimetre thick. How much water is hidden under it?

A jug is about 100 mm wide. A layer of water 1 mm high in it is a disc, and the disc holds 7.85 mL. That is more than a teaspoon, under one printed line. Before anybody has read anything wrongly, the jug does not know its own volume better than to a teaspoon.

Now pour 25 mL into the jug. It is a puddle, 3 mm deep. Pour the same 25 mL into other vessels, as in @fig:wei-five-tools. In a cylinder they stand 14 cm high. In a burette they fill 24 cm. It is the same water, drawn out until you can see small parts of it.

::: figure fig:wei-five-tools {fig=f2-04-five-tools width=1}
25 mL of water in five tools, all in one scale. The burette is drawn with a piece cut out of its lower half.
:::

## What a millimetre costs {#sec:wei-one-millimetre}

How much does it help to draw the water out? This is the whole secret of measuring glass, and it takes two lines.

::: derivation der:wei-one-millimetre (What a millimetre costs) {lean="none: the volume of a cylinder, as in school geometry"}
Take a round tube that is $D$ wide inside, and let the liquid stand too high by $\Delta h$. The extra liquid is a disc. Its floor is a circle with the area $\pi D^2/4$, and its height is $\Delta h$. So the error in the volume is
$$ \Delta V = \frac{\pi D^2}{4}\,\Delta h. $$ {#eq:wei-one-millimetre}
:::

The width comes in as a square. Make the tube half as wide, and the same slip of the eye costs a quarter.

::: example ex:wei-one-millimetre (One millimetre in four tools)
What does an error of 1 mm cost in a jug, two cylinders and a burette? For a cylinder of 25 mL, which is 15 mm wide:
$$ \Delta V = \frac{\pi \times (\qty{15}{mm})^2}{4} \times \qty{1}{mm} = \qty{177}{mm^3} = \qty{0.18}{mL}. $$
In the same way a jug of 100 mm gives 7.85 mL, a cylinder of 28 mm gives 0.62 mL, and a burette of 11.5 mm gives 0.10 mL. From the jug to the burette the cost falls by a factor of 76. @fig:wei-one-millimetre shows the four discs.
:::

::: figure fig:wei-one-millimetre {fig=f2-04-one-millimetre width=1}
The same millimetre in four tools, and above each one the water of its disc as a cube. All in one scale.
:::

The widths here are those of common glass, so measure yours. You can hold the rule against a list. The national laboratory in the United States gives what an error of 1 mm costs in the neck of a flask: 0.078 mL for a width of 10 mm, and 0.314 mL for 20 mm [@lembeck1974]. @eq:wei-one-millimetre gives the same.

So why is a volumetric flask fat below and thin above? The belly holds the volume, and nobody reads it. The ring is on the neck, where a millimetre is cheap. A pipette with one mark is built in the same way, with a belly in the middle. Such a tool knows one volume and no other. That is the price.

## What the maker allows {#sec:wei-maker-allows}

A careful eye is no help if the line itself is in the wrong place. No maker can put it exactly right. So the maker promises that it is not wrong by more than a certain amount, which is called the [tolerance]{.idx} of the glass. For 25 mL a list from 1959 allowed a cylinder 0.14 mL [@hughes1959]. A flask, a pipette or a burette got 0.03 mL. @fig:wei-tool-and-share has the other sizes. The number is often printed on the glass, after the sign ±. What you should do with it, F3, Chapter 5, will tell you.

::: figure fig:wei-tool-and-share {fig=f2-04-tool-and-share width=0.8 interactive=cylinder-too-large}
What the list of 1959 allows, as a share of the volume [@hughes1959]. Each mark on an axis is ten times the one before. Dots are cylinders and flasks, and rings are pipettes. From 10 mL on, flask and pipette have the same limits.
:::

@fig:wei-tool-and-share says three things. A cylinder is good to about half a percent, a flask or a pipette to about a tenth of a percent. Every kind of tool gets better when it gets larger. And so a small volume in a large tool is a bad idea. A cylinder of 100 mL may be wrong by 0.35 mL. If you measure 10 mL in it, that is 3.5 percent.

How do you choose, then? Ask first how wrong the volume may be.

- To wash a glass or to cover a solid with water, a beaker will do. Its lines are only a hint.
- To dissolve something that will be made up to a ring afterwards, or to measure a solvent, take a cylinder.
- For a known volume of a solution on which the result depends, take a pipette.
- To make up a solution to a known volume, take a volumetric flask.
- For a volume that you do not know beforehand, take a burette.

It is not good practice to use the best tool for everything. A pipette for the washing water costs you ten minutes and gains you nothing.

## Into it, or out of it {#sec:wei-in-and-out}

Pour water out of a glass and look at the glass. It is still wet. For a drink this does not matter. For a measuring tool you have to ask: does the ring count the water that is in it, or the water that comes out? @fig:wei-in-and-out shows that both kinds exist.

::: definition def:wei-to-contain (To contain) {lean="none: a definition, with nothing to prove"}
A tool made **to contain** holds the volume of its ring as long as the liquid is in it. The glass is marked "In" or "TC". A volumetric flask is made in this way.
:::

::: definition def:wei-to-deliver (To deliver) {lean="none: a definition, with nothing to prove"}
A tool made **to deliver** lets the volume of its ring run out. The film that stays on the wall is counted already. The glass is marked "Ex" or "TD". Pipettes and burettes are made in this way.
:::

::: figure fig:wei-in-and-out {fig=f2-04-in-and-out width=1}
Two promises. The flask promises what is in it, and what you pour out is a little less. The pipette promises what comes out, and a little more was in it.
:::

This has two consequences that beginners get wrong. If you make up a solution in a flask to 100 mL and pour it into a beaker, there are less than 100 mL in the beaker. And if you rinse out a pipette with water into your beaker, to be tidy, there is more in it than the ring says. The film had been counted.

## The pipette and its last drop {#sec:wei-pipette}

A pipette is filled from below, by a pull from above. People used to pull with the mouth. But as soon as the tip is no longer in the liquid, air rushes in, and what was in the pipette shoots up into the mouth. It takes no carelessness, only a moment. So a pipette is filled with a [pipette filler]{.idx} and never by mouth, not even with water [@lembeck1974]. A habit does not ask what is in the beaker. @fig:wei-filler shows the simplest filler.

::: figure fig:wei-filler {fig=f2-04-filler-never-the-mouth width=1}
A rubber bulb pulls in place of the mouth. It is pressed before it touches the pipette, so that no air is blown into the solution.
:::

Watch somebody who does it every day. @fig:wei-pipette-in-five has the five steps.

::: figure fig:wei-pipette-in-five {fig=f2-04-pipette-in-five width=1}
A pipette in a trained hand. In (b) the bulb is on. In (c) to (e) a finger lies on the top end, and it is not drawn.
:::

1. A little of the solution runs round inside and goes to the waste. Now what is left on the wall is solution, and no longer water that would thin it.
2. The tip stands well below the surface of the solution, and the bulb pulls the liquid a little above the ring.
3. The bulb comes off, and a dry finger closes the top. A paper towel takes the drops off the outside.
4. The tip touches the wall of a waste beaker, with the ring at the height of the eye. The finger lets a little air in, until the lowest point sits on the ring.
5. The tip touches the wall of the clean flask, the pipette stands upright, and the finger lets go. @fig:wei-last-drop shows the tip.

::: figure fig:wei-last-drop {fig=f2-04-last-drop width=1}
The tip of a pipette, enlarged. In the air a drop hangs from it. On the wet wall this drop runs off. A little stays inside in any case, and it was counted.
:::

Why does the tip touch the wall? In the air a last drop clings to the tip, sometimes a large one and sometimes a small one. The wall pulls it off, each time in the same way, as in @fig:wei-last-drop. This is the climbing water of the last section once more, and here it works for you.

And the bit that stays in the tip at the end? Leave it there. The maker has let it stay when he set the ring. The one exception is a pipette with a special band near its top, which is made to be blown out with the bulb [@hughes1959].

Done like this, a pipette is a wonder of repetition. When trained people test a pipette of 25 mL twice, the two volumes differ by 0.005 mL at most [@lembeck1974]. That is a tenth of a drop.

## A millilitre at home {#sec:wei-syringe}

You will not have a pipette at home. For small volumes a plastic syringe from the pharmacy is a good tool, one without a needle, and only for water and for the harmless solutions of the home labs. It is narrow, so a millimetre costs little. A syringe for 1 mL is less than 5 mm wide inside. How much is a millimetre in it? Less than 0.02 mL. The place to read it is marked in @fig:wei-syringe.

::: figure fig:wei-syringe {fig=f2-04-syringe-for-a-millilitre width=0.8}
Read the edge of the plunger that touches the water. Here it stands at 3.0 mL.
:::

Two things go wrong with a syringe. People read the back edge of the plunger, or its middle. The edge that counts is the one that touches the water. And a bubble of air takes the place of water. Point the tip upward, tap until the bubble has risen, and push it out.

::: check chk:the-tool-for-the-job
1. The neck of a flask is 12 mm wide inside. How much water is in 1 mm of its height?
2. You need 50 mL of water to dissolve some salt, and later you will make up the solution to 250.0 mL. Which tool do you take for the 50 mL, and which for the 250.0 mL?
3. Your partner lets 25 mL run out of a pipette and then blows the last bit into the flask, "so that nothing is lost". Is there now too much or too little in the flask?
4. You have a cylinder of 25 mL and one of 100 mL. The list allows errors of 0.14 mL and 0.35 mL. What is this in percent, if you measure 20 mL in each of them?
:::

A flask knows one volume, and so does a pipette. But what if you do not know beforehand how much you need? In a titration that is the question, and it needs a tube with a tap.
