---
title: Who may pass
---

The oily part of the sheet is 3 nm thick. A molecule that crosses it must leave the water, go through this oil and come out into water again. For some molecules this is nothing. For others it takes years. How large is the difference? Measure it, and you get one of the longest scales in this book.

## Ten powers of ten {#sec:lip-ladder}

Take a sheet with water on both sides. On one side there are more molecules of a kind than on the other. The number that crosses in a second grows with the area and with the difference of the two concentrations. What is left is a property of the molecule and the sheet.

::: definition def:lip-permeability (Permeability) {lean="none: a definition, with nothing to prove"}
The **permeability** $P$ of a sheet for a substance is the factor in
$$ \text{amount that crosses in a second} = P \times \text{area} \times (c_\text{outside} - c_\text{inside}) . $$
Its unit is that of a speed, and tables give it in cm/s.
:::

A speed? Think of the water on one side as a column. Each second the sheet empties a slice of this column, and $P$ is the thickness of the slice. For glucose the slice is thin: $3 \times 10^{-11}$ cm. An atom is several hundred times as thick.

::: figure fig:lip-ladder {fig=b1-11-ladder-of-permeability width=1}
The permeability of a sheet of pure lipids for ten substances. Each line of the scale is a factor of ten. Measured values from [@bionumberspermeability2026], [@walter1986], [@brunner1980] and [@vorobyov2014], for sheets of different lipids at 25 °C, and at 36 °C for the ions.
:::

Read @fig:lip-ladder from the top. Carbon dioxide crosses best. Water is fast. Glycerol and urea are almost a thousand times slower than water, and glucose is a hundred million times slower. At the bottom are the ions. Between water and the sodium ion lies a factor of $2 \times 10^{10}$. This is the answer to the question at the start of the chapter: *water, then glucose, then sodium ions*, and the factor is far more than a million.

Did you guess that the sodium ion is second, because it is so small? It is a good guess, and it is wrong. We come back to it in @sec:lip-ions.

*What can go wrong here?* The numbers are not as sharp as they look. A trace of another substance in the sheet, one small hole, another lipid: each of them can change a value by a factor of ten or more, and for ions much more. Read the powers of ten, and forget the second digit.

## Oil first {#sec:lip-oil}

What decides the place on the ladder? Think of the crossing in two parts. First the molecule must get into the oil. The number $K$ says how much of it is in the oil when there is one part in the water. For hexanoic acid $K$ is 0.14, and for urea it is 0.0000003. Then the molecules in the oil wander to the other side, and here the thickness $l$ and the diffusion coefficient $D$ count. Both parts together give

$$ P = \frac{K D}{l} . $$ {#eq:lip-overton}

Between small molecules $D$ differs by a factor of a few. $K$ differs by a factor of half a million between the two that we just named. So $K$ rules. *What dissolves in oil gets through.* Ernest Overton found this rule, and it has his name [@bionumberspermeability2026]. In @lab:lip-ladder you find it again from a table.

And size? It is the smaller part of the story, but it is there. Compare water with acetic acid in its form without a charge. Water dissolves twelve times less in oil, and yet it is only two times slower. A molecule as small as water slips between the tails.

## How long until it is full? {#sec:lip-filling}

A permeability in cm/s says little to the hand. A time says more. Take a small closed ball of radius $r$ with pure water inside, and put it into a solution. How long does it take until the inside is like the outside?

The ball has the surface $4\pi r^2$ and the volume $\tfrac{4}{3}\pi r^3$. The volume for each piece of surface is $r/3$. The concentration inside grows with

$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{3P}{r}\,(c_\text{outside} - c) . $$

This is a law of first order, like the one for a cup of tea that cools. The gap between inside and outside shrinks by the same share in each second.

::: law law:lip-filling (The filling time) {lean="none: a solution of a first-order law; the calculation is a problem of this chapter"}
A ball of radius $r$ with a sheet of permeability $P$ fills with the time constant
$$ \tau = \frac{r}{3P} . $$ {#eq:lip-filling-time}
After the time $\tau$ the inside has 63 % of the concentration outside, after $3\tau$ 95 %, and after $5\tau$ more than 99 %.
:::

In words: a ball that is ten times as large needs ten times as long, and a sheet that lets through ten times less also needs ten times as long.

::: example ex:lip-filling (Three balls)
**How long does a ball of radius 1 µm need for a substance with $P = 10^{-3}$, with $10^{-8}$ and with $10^{-12}$ cm/s?**

*First bring the units together.* 1 µm is $10^{-4}$ cm.

*Then compute.*
$$ \tau = \frac{10^{-4}}{3 \times 10^{-3}} = \qty{0.033}{s} . $$
For $10^{-8}$ cm/s the time is $10^5$ times as long, 3300 s, a little less than one hour. For $10^{-12}$ cm/s it is again $10^4$ times as long, $3.3 \times 10^7$ s. That is one year.

*Now with real molecules.* Water has $3.4 \times 10^{-3}$ cm/s and needs 0.01 s. Urea needs 8 s, glucose 13 days, and the sodium ion more than six years. Compare with a cell: a fast bacterium divides in less than an hour. Water comes into it by itself. Glucose does not, or far too late.
:::

::: figure fig:lip-filling {fig=b1-11-filling-a-ball interactive=filling-a-ball width=1}
How a ball of radius 1 µm fills. Printed: the curve for one permeability, against the time in units of $\tau$. It is the same curve for each substance, and only the scale of the time changes. On the screen you choose $P$ and read the time in seconds, days or years.
:::

There is one more thing in this ladder. Water is fast and sugar is slow. So the sheet is a wall for the sugar and none for the water, and it does what the wall in @sec:osm-wall did. Put a cell into pure water, and water goes in. Put it into strong sugar water, and water goes out. A cell without a strong wall around it must keep the two sides in balance, or it bursts (@sec:osm-red-cells).

## Why a small ion stays out {#sec:lip-ions}

A potassium ion is smaller than a molecule of glucose, and it crosses even more slowly. What holds it back?

In water an ion is never by itself. Water molecules turn their ends to it, and this lowers its energy a lot. In oil nothing turns to it. The way into the oil costs the price of all this (@fig:lip-ion-out).

::: figure fig:lip-ion-out {fig=b1-11-why-ions-stay-out width=1}
Left: an ion with its water at the edge of the sheet, and an oily molecule that is just going in. Right: what an ion in the middle of the sheet looks like in computed models. Heads and water come with it, and the sheet has a dent. Drawings, not to scale.
:::

How large is the price? A simple sum takes the ion as a charged ball with radius $R$ and oil and water as two smooth materials. They weaken the field of a charge by the factors 2 and 78. The energy of the charge $z$ in a material with the factor $\varepsilon$ is $69.5\, z^2/(\varepsilon R)$ in kJ/mol, with $R$ in nanometres. Take the round number $R = 0.2$ nm. The way from water into oil costs

$$ \frac{\qty{69.5}{}}{\qty{0.2}{}} \left( \frac{1}{2} - \frac{1}{78} \right) \approx \qty{170}{kJ/mol} . $$

This is 68 times $RT$, and $\mathrm{e}^{-68}$ is about $10^{-30}$. Our small ball would wait for its first ion for millions of years.

But some do come, slowly. The measured $P$ for K⁺ is $9 \times 10^{-13}$ cm/s [@vorobyov2014]. So the simple sum is wrong, and it is worth asking where. It thinks of the ion as naked, and of the sheet as a stiff slab. Neither is true. The sheet is soft. An ion that goes in pulls some water and some heads with it, and it never stands naked in the oil. The authors of the measurement call this a defect of the sheet, made by the ion itself. In their computed model of a sheet the way through costs 100 to 110 kJ/mol. That is a lot, and it is much less than 170. It is also nearly the same for the ions that they compared, large and small, plus and minus.

The sum has one more message. The energy goes with $z^2$. A second charge does not double the price. It makes it four times as high.

A molecule that can take up or lose a proton comes in two forms, and the ladder has a place for each. Acetic acid is fast. Its ion, acetate, is slow. In water at pH 7.4 only about 1 molecule in 400 has no charge at a given moment, and this small part is what gets through.

::: check chk:lip-order-of-three
@fig:lip-order-of-three has the filling curves of three substances, X, Y and Z, for the same ball. They are propionic acid in its form without a charge, urea, and glucose.

1. Which curve belongs to which substance?
2. The ball is now ten times as large. What happens to the three curves on this scale?
3. A fourth substance is the chloride ion. Where is its curve?
:::

::: figure fig:lip-order-of-three {fig=b1-11-check-order-of-three width=1}
For @chk:lip-order-of-three. Three substances fill a ball of radius 1 µm. The scale of the time is in powers of ten. The curves are computed from the measured permeabilities.
:::
