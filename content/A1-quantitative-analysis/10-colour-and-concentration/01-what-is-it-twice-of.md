---
title: What Is It Twice of?
---

Take the tea apart into thin slices, like a loaf of bread, and send light through them from below. Each slice has the same number of tea molecules in it. What does each slice do?

## Shared, not subtracted {#sec:bee-share}

A slice cannot know how much light has set out. It gets what the slice before it has left, and it takes the same *part* of that. If the first slice takes half of the light, then 50 of 100 parts are left. The second slice takes half of these 50. It does not take the other 50. So 25 parts are left, then 12.5, and so on (@fig:bee-shared).

::: figure fig:bee-shared {fig=a1-10-light-is-shared-not-subtracted width=1}
Six equal slices, and each lets half of the light through. Above: the light that is left. It falls by half each time and never reaches zero. Below: the absorbance. It grows by the same step each time, 0.301.
:::

This is the first prediction: three filters let an eighth through, $\frac12 \cdot \frac12 \cdot \frac12$. "Nothing" comes from subtracting, and "a sixth" comes from dividing one half by three.

Now the second one. Thin the blue liquid to half. This is the same as taking away half of the slices. We look for a part that gives 50 percent when you use it twice, and this is $\sqrt{0.50} = 0.71$. So 71 percent comes through. If you chose 75, you halved the light that was *missing*, from 50 to 25. It is the most natural mistake in this field, and it has a name in this chapter: *half the dye, half the missing light*. It is only 4 parts in 100 wrong here. For a dark liquid it is wrong by everything.

::: figure fig:bee-slices {fig=a1-10-slices-slider interactive=slices-slider width=1}
Add slices and watch two numbers. The light that is left gets smaller by the same factor, and the absorbance gets larger by the same step. In print you see two, four and eight slices that each let 80 percent through. In the web edition you choose the number of slices and what one slice lets through.
:::

Move the slider in @fig:bee-slices, or go along the three pictures. The light bends down in a curve that gets flat. The absorbance goes up like stairs. If you want to *count* slices, look at the stairs.

## Two names for one light {#sec:bee-two-names}

In the laboratory nobody counts photons at the lamp and at the end. An instrument measures the light that arrives behind the liquid, and divides it by the light that arrives behind the same cell with nothing in it but water. This part has a name.

::: definition def:bee-transmittance (Transmittance) {lean="none: a ratio with a name, with nothing to prove"}
Light with the power $P_0$ goes into a liquid, and light with the power $P$ comes out. The **transmittance** is the part that comes through:
$$ T = \frac{P}{P_0} , \qquad A = -\log_{10} T . $$ {#eq:bee-transmittance}
It is often given in percent.
:::

The second half of @eq:bee-transmittance is the absorbance that you know from @def:sol-absorbance. There we wrote $I$ for the light. In this volume $I$ is the ionic strength of a solution, so the light gets the letter $P$, for its power.

$T$ and $A$ say the same thing. They are two scales on one ruler, and @fig:bee-ruler shows it. Look at the right end. From $A = 2$ to $A = 3$ the liquid gets ten times darker for a photon, and on the scale of the light these are the last 0.9 parts in a hundred. A large difference in the amount lies there in a tiny difference in the light. Keep this in mind for @sec:bee-valley.

::: figure fig:bee-ruler {fig=a1-10-ruler-of-darkness width=1}
One ruler with two scales. Above it stands the absorbance, in equal steps. Below it stands the light that comes through. Each step of 0.301 halves the light, and each step of 1 leaves a tenth.
:::

::: example ex:bee-table (Going along the ruler)
Three liquids have absorbances of 0.3, 0.6 and 0.9. How much light do they let through?

From @eq:bee-transmittance, $T = 10^{-A}$. For $A = 0.3$ this is $10^{-0.3} = 0.501$, so 50 percent. For 0.6 it is $10^{-0.6} = 0.251$, or 25 percent. For 0.9 it is 12.6 percent. Each step of 0.3 halves the light, nearly to the last digit, and it is worth learning by heart: *0.3 is a half.*

The other way: a liquid lets 63 percent through. Then $A = -\log_{10} 0.63 = 0.20$. Is that a sensible size? It must be less than 0.3, because more than half comes through. Yes.
:::

And here is the answer to the title. When you double the tea, you double the *absorbance*. The colour that you see follows the light, and the light follows a power of ten.

## The law, and what is new in it {#sec:bee-law}

In Volume P2 we got $A = \varepsilon c l$ from two assumptions: each molecule acts by itself, and all the light has one colour. An assumption can be wrong, and in @sec:bee-broad and @sec:bee-bends they will be, one after the other. First we say the law in a form that can be tested. It has the name of two people, and most books call it the **Beer-Lambert law**.

::: law law:bee-beer-lambert (The law of Beer and Lambert) {evidence=lab:bee-two-depths lean="none: an empirical law with limits, which are the subject of the chapter; its mathematics is der:sol-absorbance of Volume P2"}
For light of one colour, the absorbance of a clear solution is proportional to the concentration $c$ of the absorbing substance and to the length $l$ of the way through it:
$$ A = \varepsilon c l . $$ {#eq:bee-beer-lambert}
The coefficient $\varepsilon$ belongs to the substance, to the solvent and to the colour of the light.
:::

What does it say about the molecules? @fig:bee-three-views has the tea three times. In the middle picture each molecule is a small target for the light. For a photon it does not matter in which slice the target stands. What counts is how many targets are in its way, and $c \cdot l$ is this number, up to a constant. Twice the tea means twice the targets.

::: figure fig:bee-three-views {fig=a1-10-three-views-tea width=1}
Tea in three views: what you see, what a photon meets, and what the chemist writes. The molecules that catch the light are drawn far too large and far too close.
:::

The coefficient $\varepsilon$ can be huge. This volume will use one yellow dye again and again. It is tartrazine, the food colour with the number E 102. The purity rules of the European Union give its strength for violet light of about 426 nm. A solution with one gram in 100 mL would have an absorbance of 530 in a cell of 1 cm [@eudirective9545]. No instrument could read this 530. If you believe @fig:bee-ruler, no photon of that light comes through. It is computed from a thin solution, and it is only a way to write down a slope. In units for the kitchen,

$$ a = \frac{530}{\qty{10000}{} \text{ mg/L} \cdot 1 \text{ cm}} = \qty{0.053}{} \text{ L/(mg cm)} . $$ {#eq:bee-slope-of-yellow}

So one milligram in a litre has an absorbance of 0.053 in a cell of 1 cm. That is as much as a few grains of sugar, in a full litre of water. The light loses 11 parts in 100, and you would see a pale yellow. With the molar mass of 534.37 g/mol, the molar coefficient is $\varepsilon = 0.053 \cdot 534.37 \cdot 1000 = 28{,}300$ L/(mol cm).

::: example ex:bee-from-epsilon (How much yellow is in the bottle?)
A yellow lemonade is thinned with water, 5.00 mL to 50.0 mL. In a cell of 1.00 cm it has an absorbance of 0.371 at 426 nm. (The number is invented, and we suppose that the yellow comes from tartrazine.) How much of the dye is in a litre of the lemonade?

In the thinned one $c = A/(a l) = 0.371/(0.053 \cdot 1.00) = 7.0$ mg/L. The lemonade has ten times as much, 70 mg/L.

Does this make sense? In a cell of 1 cm the lemonade itself would have $A = 3.7$, and one photon in 5000 would come through. This is why it was thinned.
:::

A number from a table is good for a first look, as here. But the table does not know your instrument. For a result that somebody will rely on, you measure your own slope, with your own instrument and your own dye. That is the subject of Chapter 11.

## Two dyes in one glass {#sec:bee-two-dyes}

Pour a yellow and a blue food colour together. Each molecule takes its own light and does not care about the other sort. So a photon has to pass both crowds. The part that comes through is a product, $T = T_1 T_2$, and the logarithm makes a sum of it:

$$ A = A_1 + A_2 = (\varepsilon_1 c_1 + \varepsilon_2 c_2)\, l . $$ {#eq:bee-sum}

::: figure fig:bee-two-dyes {fig=a1-10-two-dyes-add width=1}
A yellow dye, a blue dye and both in one glass. The upper curve is the sum of the two lower ones at each colour of the light. At 630 nm the yellow dye takes nothing, so there you see only the blue one. The heights are those of the purity rules for 8 mg/L of the yellow and 5 mg/L of the blue dye [@eudirective9545]. The shapes of the bands are drawn, not measured.
:::

*Absorbances add, lights do not.* If one dye lets 50 percent through and the other 40 percent, together they let 20 percent through, and not 90 and not 45. In absorbances it is $0.301 + 0.398 = 0.699$.

Also the glass, the water and the brown colour of a soup add their absorbances. This is good news, because what is added can be taken away (@sec:bee-blank). And it is bad news: at one colour of light you get a single sum, and no instrument can see from it how many things were in it. Two unknown dyes need two measurements, at two colours where they behave differently. @exr:bee-two-dyes does this with a real pair.

::: check chk:bee-fill-the-table
1. @fig:bee-check-table has five gaps. Fill them without a calculator. All you need is "0.3 is a half" and "1 is a tenth".
2. A liquid lets 10 percent of the light through. You thin it to a tenth of its concentration. What does it let through now: 1, 19, 79 or 100 percent?
3. A friend says: "The absorbance is 0, so there is no light." What is right?
:::

::: figure fig:bee-check-table {fig=a1-10-check-fill-the-table width=1}
For the check. Each row is one liquid.
:::
