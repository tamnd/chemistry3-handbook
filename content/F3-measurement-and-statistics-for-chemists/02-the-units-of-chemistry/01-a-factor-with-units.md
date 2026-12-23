---
title: A factor with units
---

What is 1.77? The fuelling company gave this number to every crew that asked for the factor of the day. It is the mass of one litre of the fuel, in pounds [@lockwood1985, page 80]. All the other aircraft of the company counted their fuel in pounds, and for them it was the right number. The new Boeing was the first one that counted in kilograms. But the factor came as a bare number, and in Montreal everybody took the product for kilograms. Nobody asked: 1.77 of what?

Now write the first step again and leave nothing out. A quantity is a number times a unit, as @eq:val-number-times-unit says, so the units take part in the multiplication as if they were letters:
$$ \qty{7682}{L}\times\frac{\qty{1.77}{}\ \mathrm{lb}}{\qty{1}{L}} = \qty{13597}{}\ \mathrm{lb}. $$
One litre stands on top and one below, and they leave together. What stays is the pound, and you cannot overlook it. The next step takes this number away from 22,300 kg, and kilograms minus pounds is no sum at all. The units would have stopped the work right there. @fig:usi-pounds-and-kilograms shows why nobody felt the mistake.

::: figure fig:usi-pounds-and-kilograms {fig=f3-02-pounds-and-kilograms width=1}
The fuel that was in the tanks before Montreal, as one block with a scale on each side. The block has one mass. The two edges give it two numbers.
:::

The number 13,597 is right. It stands on the upper scale and was read as if it stood on the lower one.

## A fraction that is one {#sec:usi-fraction-that-is-one}

How do you get from the upper scale to the lower one? You may remember "times 0.45 or divided by 0.45", but which of the two? You need no rule for it, because the units decide.

::: derivation der:usi-factor-one (Why a conversion factor changes nothing) {lean="none: a proof would only divide a number by itself"}
A pound is defined by the kilogram, and the number is exact [@thompson2008, Appendix B.8]:
$$ 1\ \mathrm{lb} = \qty{0.45359237}{kg}. $$
Left and right is the same mass. Divide both sides by it, once written as 1 lb and once as 0.45359237 kg:
$$ \frac{\qty{0.45359237}{kg}}{1\ \mathrm{lb}} = 1 \qquad\text{and}\qquad \frac{1\ \mathrm{lb}}{\qty{0.45359237}{kg}} = 1. $$ {#eq:usi-factor-one}
Each fraction has the same thing on top and below (@fig:usi-factor-is-one), so each of them is the number one. A quantity times one stays what it was. Only its number and its unit change, and they do it together.
:::

::: figure fig:usi-factor-is-one {fig=f3-02-factor-is-one width=0.8}
A fraction with equal things on top and below. Its value is one, though 0.4536 is not 1.
:::

So you may multiply by either fraction of @eq:usi-factor-one at any time. Both are allowed, and only one is useful. Take the one that lets the old unit leave:
$$ \qty{13597}{}\ \mathrm{lb}\times\frac{\qty{0.4536}{kg}}{1\ \mathrm{lb}} = \qty{6168}{kg}. $$
What happens if you take the other one? You get almost 30,000, and the unit is a pound times a pound for each kilogram. This is not even false. It is a correct value of the same mass, written in a unit that no person uses. The strange unit tells you that the fraction stands on its head. Turn it over, and go on.

@fig:usi-units-cancel has the whole way as a row of tiles.

::: figure fig:usi-units-cancel {fig=f3-02-units-cancel width=1 interactive=units-cancel}
From litres to kilograms in one line. A unit that stands once on top and once below leaves the line. What is left at the end must be the unit that you were looking for.
:::

## The fuel once more {#sec:usi-fuel-once-more}

::: example ex:usi-glider (The sum with its units)
**The factor in kilograms.** One litre of the fuel has
$$ \frac{\qty{1.77}{}\ \mathrm{lb}}{\qty{1}{L}}\times\frac{\qty{0.45359}{kg}}{1\ \mathrm{lb}} = \qty{0.8029}{kg/L}. $$

**On board before Montreal.** $\qty{7682}{L}\times\qty{0.8029}{kg/L} = \qty{6168}{kg}$.

**Missing.** $\qty{22300}{kg}-\qty{6168}{kg} = \qty{16132}{kg}$. This time both are kilograms, so the subtraction means something.

**In litres,** because the hose counts litres. Now the kilogram has to leave, so the fraction is turned over:
$$ \qty{16132}{kg}\times\frac{\qty{1}{L}}{\qty{0.8029}{kg}} = \qty{20090}{L}. $$
The inquiry found 20,036 L, because it divided by 2.2 where 2.2046 is closer. The factor of the day has three digits, so the honest answer is "about 20,100 L".

**What was there.** With the 5000 L that they asked for, the tanks had 12,682 L. That is 10,180 kg, or 46 percent of the 22,300 kg. @fig:usi-flight-added-fuel has the two numbers of litres.
:::

::: figure fig:usi-flight-added-fuel {fig=f3-02-flight-added-fuel width=0.85}
Fuel that was asked for in Montreal, and fuel that was missing. One tile is 1000 L.
:::

Then the same thing happened again. On the stop in Ottawa the fuel was measured a second time, as a check. The tanks had 11,430 L, somebody gave the factor as 1.78, and the product of a little over 20,000 was what everybody expected [@lockwood1985, page 43]. A check that repeats the same step repeats the same mistake. An error that is the same each time does not show when you do the work again. Chapter 4 is about errors of this kind.

## Two sorts of factor {#sec:usi-two-sorts}

We have used two factors, and they are not of the same sort.

The first, 0.45359237 kg for each pound, is a sentence about words. People agreed on it, it holds for fuel and for butter, and it has no uncertainty. The two sides are the same thing, so the fraction is one.

The second, 1.77 lb for each litre, is a sentence about a liquid. A litre is not the same thing as 1.77 pounds, and the fraction is not one. It is the density of this fuel at the temperature of this day. Somebody measured it, and so it has an uncertainty. In Ottawa it was 1.78. For water it would be 2.20. When you multiply by it, you go from one quantity to another, here from a volume to a mass.

| | Between two units | Between two quantities |
| ---------------- | ------------------------------ | --------------------------------- |
| Example | 0.45359237 kg for 1 lb | 0.803 kg for 1 L of the fuel |
| Value | exactly one | the density, never "one" |
| Where from? | an agreement | a measurement |
| Holds for | everything | this substance, at this temperature |
| Uncertainty | none, if it is defined | that of the measurement |

The units cancel in the same way in both, and so both can stand in one line. But the second sort needs a name beside its unit. Not "0.803 kg/L", but "0.803 kg of fuel for each litre of fuel, today". In chemistry most of the factors that matter are of this second sort. The molar mass takes you from grams to moles, the density from millilitres to grams, and the numbers of an equation from moles of one substance to moles of another. In S15 you did this with three separate rules. It is one rule.

## A factor three times {#sec:usi-three-times}

One place is dangerous even for people who are careful. A litre is a cube with edges of 1 dm. How many cubic centimetres go into it? There are 10 cm in a decimetre, but the answer is not 10. The small ³ belongs to the unit, so the factor comes three times, once for each direction in @fig:usi-cube-of-factors:
$$ \qty{1}{dm^3} = 1\times\qty{1}{dm}\times\qty{1}{dm}\times\qty{1}{dm}\times\left(\frac{\qty{10}{cm}}{\qty{1}{dm}}\right)^{3} = \qty{1000}{cm^3}. $$

::: figure fig:usi-cube-of-factors {fig=f3-02-cube-of-factors width=0.8}
One litre as a cube. The edge has 10 cm, a face has 100 cm², and the whole cube has 1000 cm³.
:::

::: example ex:usi-density-cubed (The density of water in kg/m³)
A table has 998 kg/m³ for water at 20 °C, and your bottle says g/mL. A millilitre is a cubic centimetre. Two units have to leave, the kilogram once and the metre three times:
$$ \frac{\qty{998}{kg}}{\qty{1}{m^3}}\times\frac{\qty{1000}{g}}{\qty{1}{kg}}\times\left(\frac{\qty{1}{m}}{\qty{100}{cm}}\right)^{3} = \frac{998\times1000}{\qty{1000000}{}}\,\unit{g/cm^3} = \qty{0.998}{g/cm^3}. $$
**Test.** A cubic metre of water has about a tonne, and a millilitre has about a gram. The one mass is a million times the other, and so is the volume.
:::

Now go back to the three answers at the beginning. The factor was not wrong, because 1.77 lb for a litre is right for this fuel. The method was not wrong either, for a volume times a density is a mass. The third answer is the good one. The table was a list of numbers, and the thing that would have shown the mistake had been left out as if it did not matter. After the accident the company changed the name on its fuel slip from "specific gravity" to "fuel weight conversion factor" [@lockwood1985, page 128]. The new name says what the number is for. It still does not say pounds or kilograms, so we would add that.

::: check chk:a-factor-with-units
1. A recipe asks for 8 ounces of flour. An ounce is 28.35 g. Write the two fractions that are equal to one, and use the right one.
2. A student changes 250 mL into litres and gets 250,000 L. Which fraction did the student take, and how do the units show it?
3. Which of these factors are one? 60 s for 1 min; 18.0 g of water for 1 mol of water; 1000 mL for 1 L; 0.998 g of water for 1 mL of water at 20 °C.
4. How many cm² are in a square metre?
:::
