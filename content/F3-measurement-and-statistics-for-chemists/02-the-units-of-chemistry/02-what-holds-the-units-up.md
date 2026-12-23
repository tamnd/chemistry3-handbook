---
title: What holds the units up?
---

How heavy is a kilogram? For 130 years there was only one good answer: as heavy as one certain piece of metal. It is a small polished cylinder of platinum and iridium, cast in 1879, and it stands in a vault with three locks near Paris [@nistkilogram2026]. It did not *have* a mass of one kilogram, as a bag of sugar has. It *was* the kilogram.

That is a clear definition, and it has a strange side. Suppose that somebody touches the cylinder and leaves a trace of fat on it. Now it is heavier, but it cannot be, because it is the kilogram. So all the other things in the world have become lighter.

This is not only a joke. Forty copies were made at about the same time, and countries took them home. In 1946, and again around 1990, the copies came back and were compared with the original. After a hundred years the typical copy was about 25 µg away from it [@sibrochure2019, Appendix 4]. Had the copies gained, or had the original lost? Nobody could say. There was no third thing to ask (@fig:usi-who-has-changed).

::: figure fig:usi-who-has-changed {fig=f3-02-who-has-changed width=1}
Two stories and one picture. On the left stand the original and a copy after a hundred years, first if the copy has gained, and then if the original has lost. The balance on the right shows the same in both cases. The change is drawn far too large.
:::

## Fix the number, not the thing {#sec:usi-fix-the-number}

What else could a kilogram be? Look first at how the metre got away from its own piece of metal, because there it is easier to see.

Light in empty space travels at the same speed for everybody. For a long time people measured this speed, in metres for each second, with better and better clocks and rulers. In 1983 they turned the question over. They said that the speed of light *is* 299,792,458 metres in a second, and that this number will never be measured again. How can you decide the result of a measurement? You can, if you give up something else for it. Now the metre is no longer free. It must be the length that light travels in 1/299,792,458 of a second, for only then does the number come out.

So the old way was: here is a thing, it is the unit, and now measure nature with it. The new way is: here is a number for something in nature, and the unit must be such that the number is right. Since 20 May 2019 all units of the SI have been fixed in the second way.

The kilogram needs one more step. Its constant is the Planck constant $h$, which says how the energy of light depends on its frequency. Its value has a unit with a kilogram in it:
$$ h = 6.626\,070\,15\times10^{-34}\ \unit{kg.m^2/s}. $$
The metre and the second are already fixed. The number is fixed too, by agreement. Then only one thing in the line is still free, and you can solve for it:
$$ \qty{1}{kg} = \frac{h}{6.626\,070\,15\times10^{-34}}\ \unit{s/m^2}. $$ {#eq:usi-solve-for-kilogram}
You see here a sum with units as in @sec:a-factor-with-units, read backwards. There the units told you what a result is. Here a result tells you what a unit is. @fig:usi-kilogram-then-and-now has the two ways side by side.

::: figure fig:usi-kilogram-then-and-now {fig=f3-02-kilogram-then-and-now width=1}
What was fixed, and what had to be measured. (a) Until 2019 the metal was exact and the Planck constant had an uncertainty. (b) Now the Planck constant is exact and the metal has an uncertainty. The shape of the cylinder is a drawing.
:::

## Seven numbers {#sec:usi-seven-numbers}

::: law law:usi-si (The seven constants of the SI) {lean="none: an agreement of people on seven numbers, with nothing to prove"}
The SI is the system of units in which these seven constants have exactly these values [@sibrochure2019, Section 2.2]:

| Constant | Value | With it comes the |
| ---------------------------- | ------------------------------------------------ | ----------------- |
| Frequency of a caesium atom | 9,192,631,770 Hz | second |
| Speed of light in empty space | 299,792,458 m/s | metre |
| Planck constant | $6.626\,070\,15\times10^{-34}$ J s | kilogram |
| Elementary charge | $1.602\,176\,634\times10^{-19}$ C | ampere |
| Boltzmann constant | $1.380\,649\times10^{-23}$ J/K | kelvin |
| Avogadro constant | $6.022\,140\,76\times10^{23}$ mol⁻¹ | mole |
| Luminous efficacy of green light, $540\times10^{12}$ Hz | 683 lm/W | candela |
:::

The seven units in the last column are the **base units**. A base unit is one of the seven units from which all other units are built, by multiplying and dividing. A newton is a kg m/s², a joule is a newton times a metre, and a pascal is a newton on a square metre. The seven names are a custom and have not changed. What changed is what stands below them. @fig:usi-seven-constants has the order in which they stand on each other.

::: figure fig:usi-seven-constants {fig=f3-02-seven-constants width=1}
The seven base units, each with its own constant. An arrow leads from a unit to one that needs it. The mole and the second need no other.
:::

Follow the arrows in @fig:usi-seven-constants once. The metre needs the second, because a speed has a second in it. The kilogram needs both. The kelvin needs the joule, so it needs all three. But the mole stands by itself. It is a count, and to count things you need no ruler, no clock and no balance.

## The mole changed places {#sec:usi-mole}

This is the change that belongs to chemistry. Until 2019 a mole was defined by a mass: as many atoms as there are in 12 g of carbon-12. The 12 g were exact, and people had to find out how many atoms that is. In 2014 the best answer was $6.022\,140\,857(74)\times10^{23}$ [@codataolder2026]. Now the number is exact, and people have to find out what a mole of carbon-12 weighs, as @fig:usi-mole-before-and-after shows.

::: figure fig:usi-mole-before-and-after {fig=f3-02-mole-before-and-after width=1}
The two sides of one sentence about carbon-12. The lock shows which side is exact. The other side is measured, and it carries the uncertainty.
:::

You can turn the definition round and nothing falls down, because one sentence links the two: 12 g of carbon-12 have $6.022\times10^{23}$ atoms. Of its two numbers you may fix one, and nature then decides the other. People have only changed which one they fix.

Does it still weigh 12 g? The best values of 2018 and 2022 are 11.999 999 995 8(36) g and 12.000 000 012 6(37) g [@codataolder2026; @codata2022]. The digits in brackets are the uncertainty of the last digits. @fig:usi-how-far-the-mole-moved draws the two on a scale where one step is a part in a billion.

::: figure fig:usi-how-far-the-mole-moved {fig=f3-02-how-far-the-mole-moved width=0.85}
The mass of a mole of carbon-12 as a distance from 12 g. Before 2019 it was zero by definition. Each bar goes one standard uncertainty to each side. Data: [@codataolder2026; @codata2022].
:::

::: example ex:usi-mole-2019 (Does your balance notice?)
One mole of water has a mass of about 18 g. The value of 2022 moves all molar masses up by 1.05 parts in a billion ($10^9$). For the water this is
$$ \qty{18}{g}\times 1.05\times10^{-9} = \qty{1.9e-8}{g}, $$
19 nanograms. A good laboratory balance shows steps of 0.1 mg, and that is 100,000 nanograms. It would need steps some 5000 times finer to see the change.
:::

So keep your table of molar masses. The 18.015 g/mol of water has not moved in any digit that you can use. In Chapter 12 you will see that the atoms themselves, by their mix of isotopes, move it much more.

Then what was it good for? The new numbers were chosen so that nobody notices. A unit that jumps would be useless to a shop and to a laboratory alike. When the kilogram changed over, the cylinder had one kilogram to within 1 part in 100 million [@sibrochure2019, Section 2.3.1], and that is less than the doubt about its own copies. What has been won is that no vault has to stay locked. A laboratory with the right instruments can make a kilogram from the three constants, in any country and in a hundred years, and does not have to ask whether somebody touched the metal.

One thing has *not* been won, and it is often said in the wrong way. "Since 2019 the kilogram is exact." The definition is exact. Your weights are not, and the scale in your kitchen is as good or as bad as on the day before. An exact definition says what we compare with. How well we compare is the work of the rest of this book.

::: check chk:what-holds-the-units-up
1. Before 1983 the speed of light had an uncertainty, and since then it has none. Did light change? What has the uncertainty now?
2. Which of these are exact today, and which are measured? The mass of the cylinder near Paris; the number of atoms in a mole; the mass of a mole of carbon-12; the number of centimetres in an inch.
3. A friend says: "If nobody uses the cylinder any more, they could melt it, and the kilogram would be lost." Answer in two sentences.
4. In @eq:usi-solve-for-kilogram the unit s/m² stands behind the fraction. Put in the unit of $h$ and show that a kilogram is left.
:::
