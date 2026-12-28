---
title: The Core From a Balance
---

You come home from the market. The bill says 3 kg of fruit. On the table lie 2 kg. The bag is still closed. You know what the bag weighs, and nobody had to open it.

## One unknown {#sec:wtc-one-unknown}

@fig:wtc-one-unknown puts your bag beside the Earth.

::: figure fig:wtc-one-unknown {fig=e4-01-the-balance-with-one-unknown width=1}
A bill, a table and a closed bag. Below, the same with the iron of the Earth. What the whole has, and what is not in the part that we can see, must be in the part that we cannot see.
:::

This is all that we need for the core. It is no guess, and it is no trick. If you know the whole and all parts but one, you know the last part. The only question is how well you know the others.

First a name for the part that we can see. The mantle and the crust together are stone, and their minerals are silicates. The metal is not in it.

::: definition def:wtc-bulk-silicate-earth (Bulk silicate Earth) {lean="none: a definition of words, with nothing to prove"}
The **bulk silicate Earth** is the whole Earth without its core: mantle, crust, sea and air, mixed in thought into one. It holds 67.5 percent of the mass of the Earth.
:::

"Mixed in thought" is the point. The crust by itself is a poor sample, as you have seen. It has less than one percent of the mass of the Earth, and it is what came out of the mantle when a little of it melted. Chapter 4 tells how. To know the bulk silicate Earth you need rocks of the mantle, and some of them come up in mountains and in volcanoes. Their iron oxide is 8.1 percent, nearly the same everywhere [@sossi2025]. As iron without the oxygen that is 6.3 percent.

Now the balance. Let $x$ be the share of the mass in the core, and $w$ the share of an element in each part. The mass of iron in the whole is the sum of both parts:

$$ w_\mathrm{Earth} = x\,w_\mathrm{core} + (1 - x)\,w_\mathrm{mantle} . $$ {#eq:wtc-balance}

You know this equation. It is the balance of @def:mbl-mass-balance, with one flow for the whole and two for the parts. Turn it around for the unknown:

$$ w_\mathrm{core} = \frac{w_\mathrm{Earth} - (1 - x)\,w_\mathrm{mantle}}{x} . $$ {#eq:wtc-core}

## The rest is in the core {#sec:wtc-the-rest}

::: example ex:wtc-iron-in-the-core (The iron of the core)
*The Earth has 32.68 percent iron, the mantle has 6.30 percent, and the core is 32.5 percent of the mass [@sossi2025]. How much iron is in the core?*

Take 1000 kg of Earth, for then you can count in kilograms.

- In the whole there are 326.8 kg of iron.
- 675 kg are mantle and crust. They hold $675 \times 0.0630 = 42.5$ kg of iron.
- So the core holds $326.8 - 42.5 = 284.3$ kg.
- The core weighs 325 kg. Its share of iron is $284.3/325 = 0.875$.

The core is 87.5 percent iron. And it holds $284.3/326.8 = 0.870$ of all iron, or 87 percent.

*Test it with the equation.* $(32.68 - 0.675 \times 6.30)/0.325 = 87.5$ percent.
:::

So this is the answer to the prediction. More than four fifths of all iron lie in the core. In @fig:wtc-where you can count it. What you hold in your hand as iron, all mines, all bridges, and all the red in the soils, is from the small rest. Did you guess less? Most of us think of the iron that we see.

::: figure fig:wtc-where {fig=e4-01-where-the-iron-lies width=1}
Where 100 kg of the iron of the Earth lie. Computed in @ex:wtc-iron-in-the-core. The crust has so little mass that its part cannot be seen.
:::

The same sum works for each element that is known in the whole and in the mantle.

::: example ex:wtc-nickel (And the nickel?)
*The whole Earth has 1.87 percent nickel [@sossi2025]. The mantle has only a little. What does the core have, if we put all nickel into it?*

$$ w_\mathrm{Ni} = \frac{\qty{1.87}{%}}{\qty{0.325}{}} = \qty{5.8}{%} . $$

*Test it with a stone from the sky.* In the core there are $87.5/5.8 = 15$ parts of iron for one of nickel. The CI chondrite has $18.5/1.118 = 16.5$. The two numbers are close, and they should be, because both metals went into the core. And iron meteorites, the cores of small bodies, have 5 percent of nickel or more. Our core would look good in their company.
:::

## Where does the 32.68 come from? {#sec:wtc-where-from}

*Now be strict. Nobody has analysed the whole Earth. Who says that it has 32.68 percent iron?*

This is the weak place of the balance, and it is good that you ask. The number comes from the building material. One takes elements that stay in the stone and do not fly away, such as magnesium and aluminium, measures them in rocks of the mantle, and scales the chondrite until these fit. The rest is refined with more elements.

Do a rough one yourself. In a CI chondrite there are $18.5/9.56 = 1.94$ parts of iron for one of magnesium. Neither of them is a gas. Magnesium does not go into the metal. The Earth has 15.78 percent magnesium [@sossi2025]. So if the ratio is the same, the Earth has $1.94 \times 15.78 = 30.5$ percent iron, and the core has 81 percent.

So: 87.5 percent on one way, 81 on another one. The same paper of 2025 has a second value for the whole Earth, 33.5 percent, in another table. It gives 90. *Which one is right?* We do not know better than this: the core is between 80 and 90 percent iron. All ways say more than four fifths, and no way says a half.

What if the core is larger or smaller than we think? The waves know its size within some kilometres, so $x$ is a good number for the Earth. But for a planet without instruments it is not. Play with it in @fig:wtc-core-from-the-rest.

::: figure fig:wtc-core-from-the-rest {fig=e4-01-core-from-the-rest width=1 interactive=core-from-the-rest}
The iron in the core against the share of the mass in the core, from @eq:wtc-core with the numbers of the Earth. The dot is the Earth with its measured core. On the web you move the share. Left of the dashed line the core would need more than 100 percent.
:::

There is a border in this picture. If the core had only 25 percent of the mass, it would need 112 percent iron. That cannot be. So the balance also tells us which cores are *impossible*. A core that is pure iron needs a share of $(32.68 - 6.30)/(100 - 6.30) = 28.2$ percent. No Earth with this recipe can have a smaller one.

## What is the light part? {#sec:wtc-light-part}

Iron 87.5 and nickel 5.8 make 93.3 percent. There are 6.7 percent left. Is there a hole in the sum, or something else in the core?

The waves answer from another side. The outer core is 5 to 10 percent less dense than iron would be at the same pressure and temperature [@wikipediaoutercore2026]. Iron with nickel is too heavy. Something light is dissolved in it. @fig:wtc-light-part has the candidates.

::: figure fig:wtc-light-part {fig=e4-01-what-is-the-light-part width=1}
Candidates for the light part of the outer core. The shares are values that were found in the literature by 2023, as the source lists them [@wikipediaoutercore2026]. Nothing is decided.
:::

We have several candidates and no verdict. Sulfur binds to iron, as every grain of pyrite shows. But sulfur also flies away easily, and perhaps the Earth never got much. Silicon and oxygen are there in any quantity. But will they go into the metal? That depends on the heat and the pressure on the day when the core was made. People squeeze small samples between two diamonds to find out. Hydrogen and carbon are on the list, too.

Look at what kind of question this is. The balance has given us *how much* is missing. It cannot say *what* it is, because each candidate can fill the same gap. For the "what" we need another measurement.

::: remark rem:wtc-balance-limits (What a balance does not know)
A balance knows how much is in the closed bag. It does not know how the things got in, nor when, nor why. And its answer takes over the mistakes of all other parts: when the bill is wrong, the bag is wrong.
:::

::: check chk:wtc-balance-a-loaf
@fig:wtc-check-loaf shows the same sum with a bread.

1. How much salt is in the crumb, the soft inside?
2. The cook has made a mistake, and there were only 15 g of salt in the dough. What is the answer now? By how many percent did it change?
3. What do you conclude for the core of the Earth?

::: figure fig:wtc-check-loaf {fig=e4-01-check-balance-a-loaf width=1}
A bread with an invented recipe, for the check.
:::
:::

You can now find the composition of a thing that nobody has touched, and you can name what you had to assume. *Does it work for other planets, too?*
