---
title: How much is in it?
---

Stir 100 g of sugar into 100 g of water until the liquid is clear. In P2 you did this sum on paper and found that the syrup fills 162 mL [@cra2018, p. 166]. Now ask four people how strong the syrup is.

- The cook says 100 percent, because there is as much sugar as water.
- The shop says 50 percent, because half of what is in the bottle is sugar.
- The pharmacist says 62 percent, because there are 62 g in each 100 mL.
- The chemist says 5 percent, because one molecule in twenty is a sugar molecule.

Nobody has made a mistake in the sum, and all four mean the same bottle. So who is right? Each of them has divided. On top they all put the sugar. The difference is below the line, where each has put something else, and nobody has said what.

## Look below the line {#sec:usi-below-the-line}

Write each answer as a fraction with its units, and the quarrel is over. @fig:usi-below-the-line has six fractions for the same syrup, the four from above and two more that chemists use.

::: figure fig:usi-below-the-line {fig=f3-02-below-the-line width=1}
One syrup of 100 g of sugar and 100 g of water, and six correct answers. The sugar is always on top, in grams or in moles. What stands below the line is the question that somebody asked.
:::

The answer of the shop is the easiest to make, because a scale is all that you need.

::: definition def:usi-mass-fraction (Mass fraction) {lean="none: a definition, with nothing to prove"}
A mixture with the mass $m$ has the mass $m_{\mathrm{B}}$ of a substance B in it. The **mass fraction** of B is
$$ w_{\mathrm{B}} = \frac{m_{\mathrm{B}}}{m}. $$ {#eq:usi-mass-fraction}
Below the line stands the *whole* mixture, with B in it.
:::

The mass fraction has grams on top and grams below, so no unit is left. The syrup has $w = 100/200 = 0.500$, and 50.0 percent is another way to write this number. For percent means "times 0.01" and nothing more. It is not a unit of sugar, and it does not say what was divided by what.

Now look at the other tiles. The cook has divided by the water and not by the whole, and that number can go above 100 percent. The pharmacist has divided grams by millilitres, so the percent sign is not even allowed there. What is left is a unit, and the honest answer is 62 g in 100 mL, or \qty{617}{g/L}. This is a [mass concentration]{.idx}. The habit is old, and you still meet it: a drip bag with "0.9 % sodium chloride" has 900 mg in each 100 mL [@dailymed2024]. The chemist has counted, with moles on top and moles below. This is the [mole fraction]{.idx}, and it is small because a sugar molecule is 19 times as heavy as a water molecule. The last two tiles have moles on top as well. One has the litre of solution below, and it is the amount concentration of P2, @eq:sol-concentration. The other has the kilogram of *water*. It is called [molality]{.idx}, and you will need it when a solution freezes or boils.

On a bottle of wine you find a fifth way, "12 % vol". The three letters say what stands above and below: 12 mL of alcohol, measured by itself, in 100 mL of wine. This is a [volume fraction]{.idx}. With these three letters the percent sign has all that it needs.

## From one to the other {#sec:usi-from-one-to-the-other}

Which of the six is the best? That depends on what you do with it. A mass fraction is made on a scale, and a concentration is what a pipette takes. So you often have the one and need the other. No new rule is necessary. Between grams and litres of the solution stands the density, between grams and moles stands the molar mass, and both are factors of the second sort from @sec:usi-two-sorts.

::: derivation der:usi-fraction-to-concentration (From the mass fraction to the concentration) {lean="none: three factors in one line, in which the units cancel"}
Take one litre of the solution. Its density $\rho$ says what this litre weighs. The mass fraction says which part of the weight is B. The molar mass $M$ says how many moles that is. In one line, with the name of each thing beside its unit:
$$ \frac{\rho\ \text{g of solution}}{\text{1 L of solution}}\times\frac{w\ \text{g of B}}{\text{1 g of solution}}\times\frac{\text{1 mol of B}}{M\ \text{g of B}} = \frac{w\rho}{M}\ \frac{\text{mol of B}}{\text{L of solution}}. $$
The solution leaves in grams, and then B leaves in grams. What is left is the unit of a concentration, so
$$ c = \frac{w\,\rho}{M}. $$ {#eq:usi-fraction-to-concentration}
:::

::: example ex:usi-syrup (The syrup, from the scale to the pipette)
The syrup weighs 200 g and fills 162 mL, so its density is $\qty{200}{g}/\qty{0.162}{L} = \qty{1235}{g/L}$. Sugar has 342.3 g/mol. Then
$$ c = \frac{\qty{0.500}{}\times\qty{1235}{g/L}}{\qty{342.3}{g/mol}} = \qty{1.80}{mol/L}. $$
@fig:usi-one-litre-of-syrup goes the same way in steps.

**Test, the direct way.** 100 g of sugar are $100/342.3 = 0.292$ mol. In 0.162 L this gives $0.292/0.162 = 1.80$ mol/L.
:::

::: figure fig:usi-one-litre-of-syrup {fig=f3-02-one-litre-of-syrup width=1}
One litre of the syrup, from its volume to its moles of sugar. Each arrow is one factor. The unit below its line is the unit of the box before it.
:::

What happens if you put the bottle in the sun? The liquid gets warmer and swells. No sugar leaves and no water leaves, so the mass fraction stays. But one litre now holds a little less sugar, and the two concentrations go down. For a thin solution the water decides how much: from 20 to 40 °C one litre of water becomes 1.006 L [@nistfluid2026]. A solution that was made with 1000 mg in a litre has 994 mg in a litre when it is warm (@fig:usi-bottle-in-the-sun). Whoever writes a concentration should add the temperature, and whoever has to be free of it uses a scale.

::: figure fig:usi-bottle-in-the-sun {fig=f3-02-bottle-in-the-sun width=0.8}
The same solution, cool and warm. Nothing has left the vessel, but the mark for one litre now has less of the solute below it. The swelling is drawn 20 times too large. Data for water: [@nistfluid2026].
:::

## Parts in a million {#sec:usi-parts-in-a-million}

A trace in water would have many zeros as a fraction. So people multiply by a million instead of by a hundred and write [ppm]{.idx}, parts per million. For a billion they write [ppb]{.idx}. The idea is the same as for the percent, and so is the weak point: parts of *what* in a million of *what*?

In water with only traces in it there is a comfortable answer. One litre weighs about a kilogram, and a kilogram has a million milligrams:
$$ \qty{1}{mg/L} \approx \frac{\qty{1}{mg}}{\qty{1}{kg}} = \frac{\qty{1}{mg}}{\qty{1000000}{mg}} = 1\ \text{ppm by mass}. $$
So a report on drinking water may say "mg/L" or "ppm", and both have the same number. Remember where the sign ≈ comes from. In the syrup a litre weighs 1235 g, and there 1 mg/L is only 0.81 ppm.

How little is it? @fig:usi-ppm-ladder puts one cube of sugar into larger and larger amounts of water.

::: figure fig:usi-ppm-ladder {fig=f3-02-ppm-ladder width=1 interactive=ppm-ladder}
A cube of 4 g of sugar in five amounts of water, and the mass fraction that comes out. Each step on the ruler is a factor of ten. The pool is 50 m long, 25 m wide and 2 m deep.
:::

One part in a million is a sugar cube in a tank of four tonnes. That sounds like nothing. But a tablespoon of this water, 15 g, still has 15 µg of sugar, and these are $2.6\times10^{16}$ molecules. Whether a ppm is little or much depends on the substance and on the question, and never on the zeros.

In air the comfortable answer breaks down. The carbon dioxide of the air is given as 420 ppm [@williams2024], and here the parts are *molecules*: 420 in a million molecules of dry air, as in P2, @sec:eqp-per-meg. A molecule of $\ce{CO2}$ has 44.01 g/mol, and the mean of the air is 28.97 g/mol. So by mass the part is larger:
$$ 420\times\frac{\qty{44.01}{}}{\qty{28.97}{}} = 638\ \text{millionths of the mass}. $$
For helium it goes in the other direction, because helium is light. @fig:usi-ppm-in-two-directions has both. Somebody who mixes up the two kinds of ppm is wrong by half for the one gas, and by a factor of seven for the other.

::: figure fig:usi-ppm-in-two-directions {fig=f3-02-ppm-in-two-directions width=1}
Two gases of the air in parts per million, once by count and once by mass. (a) Carbon dioxide is heavier than the air. (b) Helium is lighter. The two pictures have different scales. Data: [@williams2024].
:::

::: pitfall
The letters ppm, ppb and ppt depend on the language. A "billion" is $10^9$ in English, and in German or French the same word means $10^{12}$. And ppt is read as parts per trillion by some and as parts per thousand by others. The guide of NIST does not accept the three for this reason [@thompson2008, Section 7.10.3]. If you write µg/kg or µmol/mol, everybody knows what is on top and what is below.
:::

Now back to the four people. "50 percent" was not wrong, and neither were the other three. They were unfinished. A share has three parts: a number, the thing on top, and the thing below. When you read a share, ask for the missing part. When you write one, give it, even if it seems too plain to say.

::: check chk:how-much-is-in-it
1. You stir 25 g of salt into 100 g of water. What is the mass fraction of the salt? Which wrong answer do you get if you divide by the water?
2. A bottle says "vinegar, 5 % acid". Write two questions that you would ask the maker.
3. A river has 12 mg/L of chloride. How many ppm by mass is that? Would you give the same answer for the sea, where a litre weighs 1.025 kg?
4. Syrup is poured from a full bottle into two half bottles. Which of the six numbers in @fig:usi-below-the-line change?
5. You leave the open bottle on the table for a week, and some water goes into the air. Which of the six numbers change now?
:::
