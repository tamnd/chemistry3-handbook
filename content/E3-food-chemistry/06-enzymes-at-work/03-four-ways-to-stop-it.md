---
title: Four Ways to Stop It
---

A cook puts lemon juice on a fruit salad. A shop sells cut apples in a tight bag. A factory sends beans through steam before it freezes them. At home you put the other half of an avocado into the fridge. All four want the same thing. *What does each of them take away from the enzyme?*

::: figure fig:cut-four-ways {fig=e3-06-four-ways width=1}
Four ways, and what each of them takes away. The first removes a partner. The second takes speed. The third and the fourth reach the enzyme itself.
:::

## Without oxygen {#sec:cut-no-oxygen}

The simplest way is to keep the third partner out. A slice under water gets brown more slowly, because oxygen gets through water far more slowly than through air, and because water holds little of it. A tight film on the cut does the same, and so does a bag with nitrogen in place of air.

Its weakness is clear. The enzyme and the phenols are still there, and they can wait. When air comes back, the brown comes too. And a cell of the fruit is alive after the cut. Without any oxygen it changes to another way of life, and this can spoil the taste.

## Colder {#sec:cut-cold}

In the fridge everything goes on, only more slowly. By how much? This depends on the activation energy, and you have the tool for it (@law:mad-ten-degrees).

::: example ex:cut-fridge (What the fridge buys)
*Question.* The browning of a slice has an activation energy of 50 kJ/mol. How much faster is it at 20 °C than at 4 °C? The slice in the room has a certain brown after 20 minutes. When does the slice in the fridge have it?

*Plan.* The two temperatures are 16 °C apart, so take the general form for two temperatures (@der:fas-arrhenius-two-point): $\ln(k_2/k_1) = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$.

*Work.* $\frac{1}{277.15}-\frac{1}{293.15} = 1.969\times10^{-4}$ per kelvin. Times $50\,000/8.314 = 6014$ K this is 1.184, and $\mathrm{e}^{1.184} = 3.3$. The slice in the fridge needs $20 \times 3.3 = 65$ minutes.

*Check.* For ten degrees near room temperature the same energy gives a factor of 2.0. For sixteen degrees one expects $2.0^{1.6} = 3.0$ or a bit more. It fits.

*What it means.* The fridge buys an hour and not a day. The 50 kJ/mol are a round number that we chose. We found no measured value for slices of apple that we could open and read. So the factor for your own apple is a question for a lab, and @lab:cut-three-places is this lab.
:::

At 30 °C the same energy gives a factor of 2.0 against the room, so the brown is there after about 10 minutes. These are the first two answers to the prediction.

## More acid {#sec:cut-acid}

PPO works best between pH 5 and 7, and below pH 3 it does hardly anything [@moon2020browning]. Lemon juice has a pH a little above 2. So a drop of it stops the enzyme where it goes.

What does the acid do? It puts protons on groups that need to be without them, first of all on the histidines that hold the copper. And it can loosen the fold. The acid of lemons, citric acid, also binds copper, so it may reach the enzyme by two roads.

Lemon juice has a third road, and it belongs to another molecule. Look at it closely, because it works in another way than all the rest.

## Paying the electrons back {#sec:cut-vitamin-c}

Vitamin C is a good giver of electrons (@sec:rdx-ring). When it meets an o-quinone, it gives it two electrons and two hydrogen ions. The quinone is a diphenol again, colourless as before. The vitamin C is used up in this.

::: figure fig:cut-pays-back {fig=e3-06-vitamin-c-pays-back width=1}
A wheel that goes in a circle. The enzyme makes a quinone out of a diphenol. Vitamin C makes a diphenol out of the quinone. As long as there is vitamin C, no colour comes. Oxygen and vitamin C go in, and water and used vitamin C come out.
:::

So vitamin C does *not* stop the enzyme. The enzyme goes on at full speed, and somebody wipes up behind it. When the last vitamin C is gone, the quinones stay, and the brown begins as if nothing had been there. This was measured with the enzyme of potatoes. Without vitamin C the colour grew from the start. With vitamin C it waited, and the wait was longer when there was more of it [@jiang2021ascorbic].

::: example ex:cut-ascorbic (How long does it stay white?)
*Question.* In the wet film on a cut the enzyme makes 0.020 mmol of quinone per litre in each minute. The film has 0.10 mmol/L of vitamin C. When does the colour begin? What if there is twice as much?

*Plan.* One molecule of vitamin C turns one quinone back. So it is used up at the same rate at which the quinone is made. Divide.

*Work.*
$$ t = \frac{\qty{0.10}{}\ \mathrm{mmol/L}}{\qty{0.020}{}\ \mathrm{mmol/(L\,min)}} = \qty{5.0}{}\ \mathrm{min}. $$
With 0.20 mmol/L it is 10 min.

*Check.* The unit is a minute. Twice the store and the same use give twice the time.

*What it means.* The time in which the slice stays white goes in proportion to the vitamin C, as long as the rate of the enzyme does not change. After this time the brown grows as fast as it would have grown before. Vitamin C buys time and changes nothing else. The rate and the amount are round numbers that we chose.
:::

::: figure fig:cut-white-time {fig=e3-06-white-time width=0.95}
Colour against time for four amounts of vitamin C, computed with the numbers of the example. The curves have the same shape, and each one begins later than the one before. The model leaves out that the enzyme itself can get tired.
:::

::: check chk:cut-lemon
::: figure fig:cut-check-lemon {fig=e3-06-check-lemon width=1}
Three slices after an hour. A got nothing. B got lemon juice at once. C was left for half an hour and got the lemon juice then.
:::

1. In @fig:cut-check-lemon, why does C stay browner than B although both have the same juice on them?
2. Somebody puts a powder of pure vitamin C on a slice, and somebody else puts vinegar on another one. Which slice is likely to turn brown *suddenly* after a long wait?
3. The amount of enzyme in the film is twice as large as in @ex:cut-ascorbic. How long does 0.10 mmol/L of vitamin C last now?
:::

## A sulfur compound with a price {#sec:cut-sulfite}

*Sulfite* stops the browning better than most other things. It takes the quinones away and it reaches the enzyme too. For a long time it was used on salads and cut fruit.

It is a danger to some people. *Some people with asthma react to sulfite in food, and they can get too little air.* In one study researchers tested eight people with asthma who were known to react to it. Four of them had weaker breathing after lettuce with sulfite. The others did not react to any of the foods, so the food and the person both count [@taylor1988sulfite]. In 1986 the United States ended the use of sulfite on raw fruit and vegetables [@moon2020browning]. Where it is still allowed, for example in wine, the label must name it from a small amount on. In the United States this is 10 parts in a million [@ttbsulfites2025]. No lab of this book uses sulfite, and it is nothing for a kitchen experiment.

## Break the shape {#sec:cut-heat}

The last way ends the enzyme for good. Its pocket exists only as long as the chain is folded. Heat opens the fold (@def:fld-denaturation), and the six histidines move away from each other. When the slice is cold again, the enzyme does not come back.

::: definition def:cut-blanching (Blanching) {lean="none: a definition"}
**Blanching** is a short heating of a vegetable or a fruit in hot water or steam, with a fast cooling after it. Its first purpose is to take the shape of enzymes away before the food is frozen, dried or canned.
:::

Factories work with 70 to 100 °C and times that depend on the kind and the size of the pieces [@wikipediablanching2026]. The price is that vitamins and other small molecules go into the water. Blanching is no way to keep food. It does not kill all microbes, and it replaces neither the cold nor the can (@sec:hur-ten-times). Here you find the reason for it, and no instruction.

*Why not just a bit warm?* Now it gets interesting. A team warmed cloudy apple juice. At 45 to 55 °C the activity of PPO went *up*, by as much as 65 percent [@buckow2009]. Another team found nearly the same thing at 60 to 70 °C: after ten minutes the activity was 1.8 times that of the fresh juice. Only when the time got longer or the juice got hotter did it fall, and at 80 °C almost nothing was left after a time [@murtaza2018]. A half-warm treatment can wake an enzyme instead of stopping it. Part of the enzyme sits in the fruit in a sleeping form, and some warmth or some pressure opens it.

So the same warmth helps and ruins. How does one compute the place where the two are equal? This is the question of @sec:cut-hill. First comes an enzyme that everybody can catch at work.

| Way | What it takes away | Is the enzyme lost? | What happens later |
| --- | --- | --- | --- |
| no oxygen | a partner | no | brown when air comes back |
| cold | speed | no | brown, only later |
| acid | the right charge in the pocket | partly | stays pale while it is sour enough |
| vitamin C | the product, not the enzyme | no | brown when it is used up |
| heat | the shape | yes | no enzyme brown any more |
