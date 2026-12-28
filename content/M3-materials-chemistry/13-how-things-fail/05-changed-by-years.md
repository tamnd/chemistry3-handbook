---
title: Changed by the years
---

## Nobody touched it {#sec:tir-nobody-touched-it}

A garden chair of white plastic stands outside for ten summers. Nobody overloads it, nobody shakes it, and it was never hot. One day somebody sits down as always, and a leg snaps like a biscuit. The load was the old one. The *material* was a new one.

::: definition def:tir-ageing (Ageing) {lean="none: a word for a behaviour"}
**Ageing** of a material is a slow change of its atoms, molecules or grains during storage or use that changes its properties. No load is needed for it.
:::

Three visitors do most of this work: oxygen, light and water. In a metal they start at the surface and eat their way in. This is rust and its relatives; Chapter 12 of Volume P2 has the cells (@sec:cor-in-the-books). In a plastic they can do harm without taking anything away.

## A chain that gets cut {#sec:tir-chain}

A plastic is tough because its chains are long. They are wound into each other like cooked noodles, and one must pull each of them out over a long way. Cut each chain only two or three times, and almost nothing has changed for a scale or for an eye. But short chains slip out easily. The plastic becomes brittle.

Sunlight can break a bond at a weak place of the chain. What remains is a radical, and with oxygen from the air it starts a chain of reactions (Volume O1, @sec:rad-oxygen). In the end some of the long molecules are in two parts. Water does the same to plastics that have ester or amide groups, only very slowly in the cold [@wikipediapolymerdegradation2026].

::: figure fig:tir-chain-that-gets-cut {fig=m3-13-chain-that-gets-cut width=1}
The same eight chains before and after three cuts each. The mass is nearly the same. The hold is not. The number of cuts is invented.
:::

Rubber has its own enemy. Traces of ozone in the air cut its double bonds. Where the rubber is stretched, cracks open at right angles to the pull [@wikipediaozonecracking2026]. Look at an old bicycle tyre that stood for years: the fine cracks in the side wall are often this.

Makers mix in helpers. Some swallow the light and give it back as heat. Others catch the radicals before they reach the next chain [@wikipediapolymerdegradation2026]. The helpers are used up over the years. This is why a plastic can look new for a long time and then fail within one season.

## Ten years in an oven {#sec:tir-oven}

A pipe should last for decades. How do you test it by next spring? Put it into an oven. Ageing is chemistry, and chemistry is faster when it is warm. The factor between two temperatures is the one of @eq:fas-arrhenius-two-point:
$$ F = \frac{t_\text{use}}{t_\text{oven}} = \exp\Bigl[\frac{E_\mathrm{a}}{R}\Bigl(\frac{1}{T_\text{use}} - \frac{1}{T_\text{oven}}\Bigr)\Bigr] . $$ {#eq:tir-arrhenius}

::: example ex:tir-oven-test (What a day in the oven is worth)
*The question.* A plastic ages with $E_\mathrm{a} = \qty{80}{kJ/mol}$. How many days at 25 °C is one day at 55 °C worth?

*Put it in.* $E_\mathrm{a}/R = 80{,}000/8.314 = \qty{9622}{K}$. The bracket is $1/298.15 - 1/328.15 = \qty{3.066e-4}{K^{-1}}$. The product is 2.95, and $F = \mathrm{e}^{2.95} = 19$.

*Beside the rule of thumb.* Many people double the speed for each ten degrees [@hukins2008]. For 30 degrees that gives $2^3 = 8$.

*Look back.* 19 or 8? For a year on the shelf the one says 19 days in the oven, the other 46. The rule of thumb is a guess about $E_\mathrm{a}$. If you know the value, use the value.
:::

Here is a real test. Bars of polypropylene with talc lay in ovens until half of their strength was gone. At 155 °C it took 347 hours, at 145 °C 1165 hours, and at 135 °C 2336 hours [@oh2026]. From such numbers the authors computed the time at 100 °C: 48 times the time at 135 °C, or 12.7 years.

Would you sign that? The authors themselves warn. Near 125 °C a part of the crystals of this plastic melts, and the ovens were all above it. In other studies the hot region has an activation energy between about 107 and 156 kJ/mol, and the cooler region only 35 to 50 [@oh2026].

## The trap in the fast test {#sec:tir-trap}

Why does the smaller number matter so much? Because *two* reactions run side by side, and the oven shows only the faster one.

Take two reactions that we made up. Reaction A has 100 kJ/mol. At 80 °C it would ruin the plastic in 20 days. Reaction B has 40 kJ/mol. At 80 °C it would need 200 days, so nobody notices it. Now go to 25 °C. A becomes 535 times slower and needs 29 years. B becomes only 12 times slower and needs 6.8 years. So it is B that ends the life of the part. Both together do it in 5.5 years.

::: figure fig:tir-fast-test-and-its-trap {fig=m3-13-fast-test-and-its-trap width=1}
Two reactions that change places. In the oven A is the faster one, on the shelf it is B. The dashed line is the promise of a maker who tested only in the oven.
:::

The maker promised 29 years with a clean test and right arithmetic. So there are three questions for each fast test:

- Is it the *same* change at both temperatures? Look at the broken pieces, not only at the time.
- Were there *three* temperatures or more, and do they lie on one line?
- How far is the way from the last oven to the place of use? Ten degrees are a step, and sixty are a leap.

And one question more, for the oven is dark and dry: what about light, water and load? A part outside has all of them at once. They help each other. A crack lets oxygen in, and oxygen makes the end of the crack brittle.

::: figure fig:tir-check-oven-test {fig=m3-13-check-oven-test width=1}
For check question 1. How many days at 25 °C one day in the oven is worth, for two activation energies.
:::

::: check chk:tir-changed-by-years
1. A test ran for 30 days at 60 °C. Read from @fig:tir-check-oven-test what it says about 25 °C, once for 80 and once for 50 kJ/mol. Which of the two would you print on the pack?
2. A bucket stood in the sun for years. It weighs what it always weighed, but it cracks when you put it down. What has changed, and what has not?
3. A maker tests two pipes in a dark oven, one with a helper against light and one without. Both last equally long. What does this say about a pipe on a roof?
:::
