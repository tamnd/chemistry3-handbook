---
title: A sheet that flows
---

A drawing of a membrane looks like a fence: heads in two straight rows, tails like combed hair. The drawing is good for counting, and it gives a wrong feeling. So let us look at the atoms.

## A step in a moment, a crossing in days {#sec:lip-flow}

::: figure fig:lip-atoms {fig=b1-11-bilayer-in-atoms interactive=bilayer-in-atoms width=1}
Twelve phospholipids cut out of a computed sheet, without hydrogen atoms and without the water. The places come from a simulation of 128 molecules at 30 °C [@santuz2015]. Beside it the same piece as a cartoon. Turn the model, and look for a straight tail.
:::

In @fig:lip-atoms no tail is straight and no two are alike. Heads stand higher and lower. This is one moment of a computed film, and the next moment would look different again. The middle of the sheet is a liquid, about as thick as olive oil. It is an oil that is 3 nm thin and a million times as wide.

In a liquid the molecules change their places. A lipid changes places with a neighbour some millions of times in a second [@wikipediabilayer2026]. It stays in its layer and wanders (@fig:lip-sea).

::: figure fig:lip-sea {fig=b1-11-sea-of-two-layers width=1}
One marked lipid at five moments. The sheet looks the same each time, and the marked molecule is always somewhere else, but in the same layer. Drawn from the side. Only the upper layer has a marked lipid here. The path is invented for this page.
:::

How far does it get? A wandering molecule covers a mean distance $L$ on a surface in the time $t = L^2/(4D)$. In a fluid sheet $D$ is about 1 µm²/s [@bionumberslateral2026]. For $L = 2$ µm, the length of our bacterium, this gives $t = 1$ s. From one end of the cell to the other in the time of one word!

::: example ex:lip-swap (Sideways and across)
**How often does a lipid change places with a neighbour, and how often does it change its layer?** *Take $D$ = 1 µm²/s and 0.65 nm² for each lipid. For the change of the layer take the measured half-life of a lipid with two short tails in a mixed sheet, 140 hours at 37 °C [@nguyen2019].*

*Sideways.* A step to the next place is $L = \sqrt{0.65} = 0.81$ nm long, so $L^2 = 0.65 \times 10^{-6}$ µm². The time is $0.65 \times 10^{-6}/4 = 1.6 \times 10^{-7}$ s. This is six million steps in each second, and it fits the sentence above.

*Across.* 140 hours are $5.0 \times 10^5$ s, almost six days.

*Compare.* $5.0 \times 10^5/1.6 \times 10^{-7} = 3 \times 10^{12}$. While the molecule changes its layer one time, it makes three million million steps to the side.
:::

::: figure fig:lip-times {fig=b1-11-sideways-and-across width=1}
Times of one lipid on a scale of powers of ten. Each line on the scale is a factor of ten. For the change of the layer the measured values run from hours to more than a month.
:::

Why is it so slow across? The head must go through the oil. A head has two charges and its water, and the oil has nothing to offer for them. You will meet the same reason in @sec:lip-ions. A small molecule can slip through a gap between the tails, but a whole lipid must push the tails away. The numbers depend on the lipid and on the method. For one lipid two groups found 8.5 hours and 140 hours, and for the lipid of @fig:lip-phospholipid one group found more than 1000 hours [@nguyen2019].

This slowness is useful. The two layers of a cell can have different lipids, and it stays so for a long time. In a human red cell the inner and the outer layer are different [@wikipediabilayer2026].

## The stiff guest {#sec:lip-cholesterol}

The sheets of animal cells have much cholesterol in them, and bacteria mostly have none [@wikipediacholesterol2026]. It has a tiny head, one OH group, and it stands between two phospholipids with this head at the water (@fig:lip-cholesterol).

::: figure fig:lip-cholesterol {fig=b1-11-cholesterol-between width=1}
Cholesterol between two phospholipids. The OH group is at the height of the ester groups. The stiff rings lie beside the upper part of the tails, and the short tail reaches into the middle.
:::

What does a stiff guest do among soft tails? Two things, and they sound like opposites.

- *When it is warm*, the tails beside the flat rings have less room to crumple. They stretch, the sheet gets a little thicker and tighter, and fewer small molecules slip through.
- *When it is cold*, straight tails line up as in butter. A guest with another shape stands in the way, and the sheet stays soft.

So cholesterol takes the extremes away on both sides [@wikipediafluidity2026]. Whether cholesterol in food matters for a person is a question for a doctor, and this book gives no advice on it.

## Stiff in the cold {#sec:lip-cold}

Cool a sheet of one pure lipid. At a certain temperature the tails line up, and the sheet turns from a liquid into a stiff layer. Lipids still move sideways in it, but about a thousand times more slowly [@bionumbersgel2026]. The temperature depends on the tails, as with the fats.

| Two equal tails, head as in @fig:lip-phospholipid | Turns stiff at |
| ------------------------------ | ------------ |
| 14 carbon atoms, straight | 23 °C |
| 16 carbon atoms, straight | 41 °C |
| 18 carbon atoms, straight | 55 °C |
| 18 carbon atoms, one *cis* double bond in the middle | −17 °C |
| 18 carbon atoms, two *cis* double bonds | about −53 °C |

Table: Where a sheet of one lipid changes from fluid to stiff. The row with one double bond is measured in [@fosella2025], the others are from [@wikipediabilayerphase2026].

Two more carbon atoms are worth 14 to 18 degrees. One bend in the middle is worth 72 degrees in the other direction, and the second only about 36 more. The first bend does most of the work.

::: figure fig:lip-stiff {fig=b1-11-stiff-in-the-cold width=1}
Order of the tails against temperature, a sketch for this page. The curve with a jump belongs to a sheet of one lipid. The curve without a jump belongs to a mixed sheet with cholesterol. Only the temperature of the jump, 41 °C, is measured.
:::

A cell cannot use a stiff sheet. Its proteins must move and turn in it. A mammal keeps its temperature, so it needs one mixture. A fish, a plant or a bacterium has the temperature of its water or its air. Many of them change their tails when it gets colder: they build in more bends [@wikipediahomeoviscous2026]. The sheet then has the same softness at the new temperature. Compare it with an oil for summer and an oil for winter in an engine.

::: check chk:lip-cold-fish
@fig:lip-cold-fish has the tails of two fish of one kind. One lived in water of 25 °C and the other in water of 5 °C. The numbers are invented for this page.

1. Which of the two is the fish from the cold water?
2. Somebody moves the fish from the warm water into cold water within a minute. What happens to its sheets at first?
3. A meat fat is solid at 20 °C, and a fish oil is liquid in the refrigerator. Say why, in one sentence.
:::

::: figure fig:lip-cold-fish {fig=b1-11-check-cold-fish width=1}
For @chk:lip-cold-fish. Of 100 tails, how many have no bend, one bend, or two and more. The numbers are invented for this page.
:::
