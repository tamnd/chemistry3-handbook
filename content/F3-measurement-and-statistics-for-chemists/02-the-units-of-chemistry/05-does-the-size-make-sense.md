---
title: Does the size make sense?
---

The paper in Montreal had no units on it. Could somebody still have seen the mistake? Take only two of its numbers: 7682 litres became 13,597 "kilograms". Then one litre of this fuel would have 1.77 kg. A litre of water has 1 kg, and fuel floats on water. So a litre of fuel must have *less* than 1 kg. The number was impossible, and one division shows it (@fig:usi-a-litre-of-fuel).

::: figure fig:usi-a-litre-of-fuel {fig=f3-02-a-litre-of-fuel width=0.8}
Three litres and what they weigh. Real fuel floats on water. The fuel of the sum in Montreal would sink like a stone.
:::

Units find a mistake in the way you compute. Size finds a mistake in what comes out. You need both, because each one sees what the other misses. In this section you learn to do the two tests fast, on formulas that you half remember and on results that you do not trust.

## Which of the two was it? {#sec:usi-which-formula}

You want the speed of the nitrogen molecules in the room. From P1 you remember a root, a three, $RT$ and the molar mass. But where did the $M$ stand? Was it
$$ v = \sqrt{\frac{3RT}{M}} \qquad\text{or}\qquad v = \frac{\sqrt{3RT}}{M}\ ? $$
You could go back and derive it. Or you ask the units, and they need one line. A joule is a newton times a metre, so it is $\unit{kg.m^2/s^2}$. The unit of $RT$ is J/mol. Divide it by the kg/mol of the molar mass:
$$ \frac{\unit{J/mol}}{\unit{kg/mol}} = \frac{\unit{kg.m^2/s^2}}{\unit{kg}} = \unit{m^2/s^2}. $$
The root of this is m/s, a speed. So the first formula can be right. In the second one $M$ is not under the root, the kilogram does not leave, and what comes out is no speed. It cannot be right for any gas at any temperature.

What did the test look at? It did not look at metres. With miles and hours it would give the same answer. It looked at the *sort* of quantity: a length divided by a time. This sort is called the [dimension]{.idx} of a quantity. All lengths have one dimension, whatever the unit, and all speeds have another.

::: model mod:usi-dimensions (What the units of a formula must do) {lean="none: a rule for the use of formulas, not a statement inside mathematics"}
1. The two sides of an equation have the same dimension.
2. Only quantities with the same dimension can be added, subtracted or compared. Before you do it with the numbers, the units must be the same too.
3. An exponent has no unit, and the thing of which you take a logarithm has none either.
:::

@fig:usi-adding-apples has three sums. The second one is the trap of this chapter, because the sort of quantity is right and the unit is not.

::: figure fig:usi-adding-apples {fig=f3-02-adding-apples width=1}
Three sums, two from the flight and one from P2. The first is ready. The second needs one factor before it. The third has no answer in any unit, because an enthalpy and an entropy are two sorts of quantity.
:::

The third sum is what you get when you forget the $T$ in @eq:why-gibbs. An entropy change has a kelvin below the line, and only a temperature takes it away. So the units say "something is missing here", and they even say what.

Be fair to the test and do not ask too much of it. It has no eyes for a pure number. Write $\sqrt{2RT/M}$ and it is content, for the 2 and the 3 have no unit. It also lets a wrong sign pass. If the units are wrong, the formula is wrong. If the units are right, the formula is still a candidate, and no more.

## An exponent has no unit {#sec:usi-exponent}

Why is the third rule true? Look at $10^3$. It says: write the ten three times and multiply. Now think of "ten to the power of three metres". Three metres are also 300 centimetres. Is it a thousand, or a 1 with 300 zeros? One length cannot give both, so the expression means nothing.

The rule is useful, because it says what has to stand on top and what below. In P2 the share of the meetings with enough energy was near $e^{-E_\mathrm{a}/RT}$. Take an activation energy of 50 kJ/mol at 25 °C. A calculator with the numbers 50, 8.314 and 298.15 gives
$$ \frac{50}{\qty{8.314}{}\times\qty{298.15}{}} = \qty{0.0202}{} \qquad\text{and}\qquad e^{-\qty{0.0202}{}} = \qty{0.98}{}. $$
Nearly each meeting would lead to a reaction. Let the units look at it. On top stand kilojoules, and below stand joules. The mole leaves, the kelvin leaves, and kJ/J stays behind. That is not "no unit". It is a factor of 1000 that somebody has to write down, as in @fig:usi-exponent-has-no-unit:
$$ \frac{\qty{50000}{J/mol}}{\qty{8.314}{J/(mol K)}\times\qty{298.15}{K}} = \qty{20.2}{} \qquad\text{and}\qquad e^{-\qty{20.2}{}} = \qty{1.7e-9}{}. $$

::: figure fig:usi-exponent-has-no-unit {fig=f3-02-exponent-has-no-unit width=1}
The exponent of the rule of Arrhenius, with its units. Each colour leaves in a pair. Between kilojoule and joule stands the factor 1000, and without it the exponent is a thousand times too small.
:::

So it is not 98 in a hundred. It is about two in a billion. Outside an exponent a forgotten "kilo" makes the result wrong by a thousand. Inside an exponent the mistake has no such limit.

The size would have warned you here as well. If 98 of 100 meetings did the job, the reaction would be over before you could start a clock.

## A ruler in your head {#sec:usi-size-ruler}

To judge a size you must have something to compare with. A few points are enough. @fig:usi-size-ruler has some for the concentration of a thing in water.

::: figure fig:usi-size-ruler {fig=f3-02-size-ruler width=1}
How much of a thing is in a litre, on a ruler where a small mark is a factor of ten. At the right end stands water itself, and at the left end one single molecule in the litre. The chloride is that of the sea, the glucose that of the blood in @ex:usi-glucose, the nitrate that of the Mississippi, and the arsenic is the limit for drinking water in the United States. Data: [@ioc2010; @hem1985; @epadrinking2026].
:::

The ruler has two ends, and both are useful. A litre has room for 55 mol of water, and most other molecules need more room than those of water. So a solution "with 80 mol/L of sugar" is a slip. At the left end, a litre with less than one molecule holds nothing.

Between the two ends lies more room than most people expect. The limit for arsenic is a trace, and yet it stands only a third of the way down from water itself. Two thirds of the ruler are still below it.

::: example ex:usi-arsenic (How many atoms are a trace?)
The limit for arsenic in drinking water in the United States is 0.010 mg in a litre [@epadrinking2026], and arsenic has 74.92 g/mol. By @eq:usi-mass-to-amount this is
$$ \frac{\qty{0.010}{mg/L}}{\qty{74.92}{mg/mmol}} = \qty{1.33e-4}{mmol/L} = \qty{133}{nmol/L}. $$
Then a litre at the limit has
$$ \qty{1.33e-7}{mol}\times\qty{6.022e23}{mol^{-1}} = \qty{8.0e16}{}\ \text{atoms}. $$
**Does the size make sense?** Eighty million billion atoms sound like a slip in the powers of ten. Compare them with the water around them. The litre has $55.3\times6.022\times10^{23} = 3.3\times10^{25}$ water molecules. So there is one atom of arsenic for 400 million molecules of water. It is a trace, and it is a huge number. Both are true.
:::

Remember this when somebody says that a glass of water has "not a single molecule" of some poison in it. No instrument could show that. The honest sentence says what was looked for, and how small an amount the method can see. More about this is in @sec:close-to-nothing.

## Two lines {#sec:usi-two-lines}

After each result, write two lines below it. They take less than a minute.

1. **The unit.** What is left when all pairs have gone? Is it a unit of the thing that was asked for?
2. **The size.** Which value may the result not pass, or which one do you know that is close to it?

For the second line you do not need a memory full of numbers. Most limits follow from what a thing *is*:

| You computed | It must be |
| ------------------------------------------ | -------------------------------- |
| a mass fraction or a mole fraction | between 0 and 1 |
| the yield of a pure, dry product | not above 100 percent |
| the molar mass of a compound | above 1 g/mol, which is one hydrogen atom |
| the density of a liquid that floats on water | below 1 kg/L |
| the concentration of something in water | below 55 mol/L |
| the end temperature when hot and cold water are mixed | between the two at the start |

@fig:usi-allowed-zones has the same limits as a picture, with a slip beside each.

::: figure fig:usi-allowed-zones {fig=f3-02-allowed-zones width=1}
What is possible, and one slip for each line. A result at a cross needs no second look at the sum, because it cannot be right. Each line has its own scale. The slips are made up, except the 1.77 kg/L, which is the fuel of the sum in Montreal.
:::

Now use the two lines on the flight. The fuel to add was 4917 L. *The unit:* kilograms minus something that has no name. *The size:* the aircraft needs 22,300 kg, and a litre of fuel has less than 1 kg. So it needs *more* than 22,300 L in its tanks. It had 7682 L, and with 5000 L more it had 12,682 L. That is far too little, and you know it without the density, without the pound and without a calculator.

::: check chk:does-the-size-make-sense
1. The pressure under a liquid of density $\rho$ at the depth $h$ is one of these three: $\rho g h$, $\rho g/h$, $\rho h/g$. A pascal is $\unit{kg/(m.s^2)}$, and $g$ has the unit m/s². Which one can it be?
2. A friend has $\sqrt{3RT/M} = 16.3$ for nitrogen at 25 °C and calls it metres per second. Sound runs at 340 m/s in air, and the molecules carry it. What says the size? Then find the mistake with the units.
3. Which test finds each mistake, the unit or the size? (a) Somebody multiplied by the density where a division was needed. (b) Somebody wrote 80 °C for the end of a mixture of water at 20 and 60 °C. (c) Somebody forgot the 3 in $\sqrt{3RT/M}$.
4. Somebody writes "$\ln(\qty{5}{min})$". What has to be done before the logarithm can be taken?
:::
