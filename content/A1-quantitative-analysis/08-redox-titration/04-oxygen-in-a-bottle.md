---
title: Oxygen in a Bottle
---

Winkler's idea fits into one sentence: *lock the oxygen up in a solid before the air can mix with it.*

Until then, chemists had boiled the water, caught the gases over mercury and analysed them [@wikipediawinkler2026]. Mercury is poisonous, and a gas is a slippery thing. Winkler put everything into the bottle itself.

## Five stations {#sec:rdx-stations}

Why not add iodide and be done? By the ladder, oxygen takes electrons from it (@fig:rdx-ladder). But it does so slowly, and a chemist does not want to wait for days while the air comes in. Manganese(II) in a base is fast. So manganese is the porter who takes the electrons to the door, and iodide waits at the door. It goes into the bottle together with the base, and nothing happens to it until the acid comes.

@fig:rdx-winkler shows what one sees, station by station.

::: figure fig:rdx-winkler {fig=a1-08-winkler-chain width=1}
The five stations of the method: white flakes, brown flakes, a clear brown liquid, blue with starch, and clear at the end. Real colours, in a drawing. The first three happen in the closed bottle.
:::

**White.** Manganese(II) meets the base, and white manganese(II) hydroxide falls out.

**Brown.** Where there is oxygen, it takes electrons from the manganese, and the flakes turn brown:
$$ \ce{2Mn(OH)2 + O2 -> 2MnO2 + 2H2O} $$ {#eq:rdx-fixed}
Oxygen is now part of a solid. It is *fixed*. From this moment on it cannot leave.

**Dissolved.** Acid goes in. The brown solid takes electrons from the iodide that has been waiting in the base, and the liquid has the brown of iodine:
$$ \ce{MnO2 + 3I- + 4H+ -> Mn^2+ + I3- + 2H2O} $$ {#eq:rdx-freed}

**Blue, and clear.** Thiosulfate counts the iodine, as in @sec:rdx-starch.

A chemist will stop you at the brown solid. Is it really $\ce{MnO2}$, with manganese at +4? Some books write $\ce{Mn(OH)3}$, with +3, and the matter is not settled [@wikipediawinklertest2026]. Now see how little it changes. At +3, four manganese atoms carry one electron each. At +4, two of them carry two each. The oxygen took four electrons both times. The account does not care who the porters are!

::: example ex:rdx-winkler (From a volume to a river)
The iodine from 200 mL of river water takes 8.00 mL of thiosulfate with 0.0250 mol/L.

The thiosulfate gave $8.00 \times 0.0250 = \qty{0.200}{mmol}$ of electrons. Each oxygen molecule took four, so there were $0.200/4 = \qty{0.0500}{mmol}$ of oxygen. With 32.00 g/mol this is 1.60 mg, in 0.200 L of water. The river has **8.0 mg/L**.
:::

Look at the two numbers: 8.00 mL and 8.0 mg/L. This is no accident. With 200 mL of water and 0.0250 mol/L, each millilitre of the burette stands for one milligram in a litre. Somebody chose the concentration so that nobody has to compute at the river. (The liquids that go into the bottle push out a little water, and a laboratory corrects for it. We leave it out.)

## How much could there be? {#sec:rdx-most}

Is 8.0 mg/L much? Water in contact with air takes up oxygen until it is saturated, and cold water takes up more (@fig:rdx-temperature). At 0 °C it is 14.62 mg/L, at 20 °C 9.09 mg/L and at 30 °C only 7.56 mg/L [@rounds2020].

::: figure fig:rdx-temperature {fig=a1-08-oxygen-against-temperature width=1}
The most oxygen that fresh water takes up from air at a pressure of 760 mmHg (101.3 kPa). Data of the US Geological Survey.
:::

So the river has 88 percent of what it could have at 20 °C. In water of 30 °C a fish finds about half of what it had at 0 °C, and a warm body uses more. This is why fish die on hot days, and why they do it at the end of the night. All night long everything in the water breathes, and no plant makes new oxygen.

Below a town there is a second reason. Bacteria eat what comes from the drains, and they breathe while they eat. @fig:rdx-river shows an invented river. The lowest point lies not at the town but many kilometres below it, because the bacteria need time.

::: figure fig:rdx-river {fig=a1-08-river-below-a-town width=1}
Oxygen along a river. A drain comes in at the town, and the lowest point is far below it. The river is invented, and the curve is computed with a simple model of using up and taking in.
:::

## The step where the air can cheat {#sec:rdx-bubble}

A litre of air holds much more oxygen than a litre of water. At 20 °C there is 279 mg in it, and in the water 9 mg. That is a factor of thirty. So a bubble under the stopper is a store of oxygen, and the manganese cannot know where its oxygen came from.

::: figure fig:rdx-brim {fig=a1-08-bottle-to-the-brim width=1}
A bottle filled to the brim, and one with a bubble. The squares count the oxygen, each for 0.05 mg. The bottle holds 300 mL of water with 2.0 mg/L, and the bubble has 1 mL.
:::

@fig:rdx-bubble has the sum for a bottle of 300 mL. One millilitre of air can add up to 0.93 mg/L. For the bottle from above the town this is a tenth of the result. For the one from below it can be half, so the worse the river, the better the bubble makes it look.

::: figure fig:rdx-bubble {fig=a1-08-one-bubble-cheats width=1}
The most that a bubble of air at 20 °C can add to the result, if all its oxygen reacts, in a bottle of 300 mL.
:::

This is why the bottle is filled to the brim and closed under water, and why the first liquids go in below the surface. After the brown station the danger is *not* over. There is more white hydroxide in the bottle than the oxygen of the water can use, and the rest would catch the oxygen of new air as well. So the bottle may wait for the acid, but it waits closed. Once the acid is in, manganese(II) takes no more oxygen, and a bubble can no longer make it brown. From then on the other hole is open, for now there is iodine (@sec:rdx-leaks).

The water itself can cheat as well. Nitrite takes part in the iodine reaction, so laboratories remove it with sodium azide, which is a strong poison [@harvey94; @wikipediaazide2026]. Iron(II) gives electrons and has to be removed, too. The strip of the seven verbs knows this: before you measure, you separate.

Is it still done? Seldom at the river. The US Geological Survey uses optical sensors in the field and no longer allows its people the titration there. In the laboratory it is still an accepted way to check a sensor [@rounds2020]. A sensor drifts, and four electrons for each molecule do not.

::: check chk:rdx-mg-per-litre
@fig:rdx-check-mg has the line of @ex:rdx-winkler and three bottles.

1. Read the oxygen in bottles A and B.
2. Bottle C was half as large, 100 mL, with the same thiosulfate. How much oxygen did its water have?
3. The water of bottle A had 25 °C. What is its share of the saturation, 8.26 mg/L?
4. Bottle D gives 11.5 mL at 25 °C. Which two reasons can you think of?
:::

::: figure fig:rdx-check-mg {fig=a1-08-check-mg-per-litre width=1}
For the check. The volume of thiosulfate against the oxygen in the water, for a bottle of 200 mL and 0.0250 mol/L. The bottles are invented.
:::
