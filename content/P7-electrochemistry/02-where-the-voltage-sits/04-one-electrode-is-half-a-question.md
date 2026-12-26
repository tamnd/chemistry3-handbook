---
title: One electrode is half a question
---

"What is the voltage of this zinc strip?" sounds like "What is the weight of this zinc strip?" It is more like "How far is Hanoi?" Before you can answer, you must ask: from where?

## With one wire {#sec:sit-one-wire}

At the start of this chapter you put one wire on a zinc strip in salt water, and the other one hung in the air. Here is what happens. Inside the meter a large resistor, 10 megohm in most of them, joins its two sockets. No charge can come in through the hanging wire. So no current runs through the resistor, and both sockets have the same $\tilde\mu_\mathrm{e}$. The meter shows zero. In a sensitive range it may show a few millivolts that jump about, because the hanging wire works as an antenna. The answer is C.

::: figure fig:sit-lonely-electrode {fig=p7-02-lonely-electrode width=1}
Left: one wire in the air. The meter compares a wire with itself. Middle: the second wire touches the zinc, too, and the answer is zero again. Right: the second wire dips into the water. Now there is a number, but it belongs to a cell of zinc and copper.
:::

"Then I put the second wire into the water." Good, and look at what you did. The wire is copper. Where it enters the water there is a new border with a step of its own. You wanted the step at the zinc, and you have a cell of zinc and copper. Take a wire of gold, of carbon, of anything: each one brings its own step along. *A meter needs two wires, and the liquid can only be touched with something.*

So one electrode is half of a question. The other half has to be named.

## Everybody takes the same other half {#sec:sit-agreement}

::: definition def:sit-hydrogen-scale (The hydrogen scale) {lean="none: an agreement"}
The potential of an electrode is the voltage of a cell. The standard hydrogen electrode is at the left and this electrode at the right. The part from the meeting of the two liquids does not count. The potential of the standard hydrogen electrode itself is zero by agreement, at every temperature.
:::

You know this electrode from @sec:ele-zero: platinum, acid and hydrogen gas. What is new is how to read the definition. It does not say that hydrogen has no step. There is one at its platinum, as at any metal, and nobody knows its height. The agreement says that we do not mind. We put the same unknown thing at the left of every cell, and it drops out of each comparison.

"At every temperature" is a part of the agreement, too. A table says that the potential of silver chloride falls from 0.2366 V at 0 °C to 0.2223 V at 25 °C [@bates1954]. Which of the two electrodes changed? The question has no answer. The cell of the two changed, and we wrote it down under the name of one.

Is there a way to the true height, without a second electrode? People have estimated it: hydrogen lies about 4.44 V away from an electron at rest outside of everything [@wikipediastandardhydrogen2026]. This needs more than a voltmeter, and Chapter 14 looks at how much of it is measured. No cell in this book needs that number.

## Other rulers {#sec:sit-rulers}

A hydrogen electrode is a troublesome thing. It needs gas from a steel bottle, and hydrogen burns. In daily work people use an electrode that stands quietly in its glass tube, and they write its name beside the number. Then you have to change rulers. A height above the sea and a height above the lake differ by the height of the lake:
$$ E_\text{against hydrogen} = E_\text{against the reference} + E_\text{of the reference against hydrogen}. $$ {#eq:sit-ruler}

::: figure fig:sit-rulers-side-by-side {fig=p7-02-rulers-side-by-side width=1}
Three rulers beside the same couples. The marks are at the same places, and only the zero moves. The potentials are computed from [@wagman1968]. The two other zeros are 0.210 V for silver chloride with 3 mol/kg of potassium chloride and 0.244 V for calomel [@wikipediasilverchloride2026; @wikipediasaturatedcalomel2026].
:::

::: example ex:sit-other-ruler (A number from another ruler)
A paper gives 0.401 V "against Ag/AgCl" for a couple in water. The authors used an electrode with $E = \qty{0.222}{V}$ against hydrogen. What is the potential on the hydrogen scale, and what would a calomel electrode with 0.244 V show?

*Against hydrogen.* The reference is at 0.222 V, and the couple is 0.401 V above it: $0.401 + 0.222 = \qty{0.623}{V}$.

*Against calomel.* The couple is at 0.623 V and calomel at 0.244 V: $0.623 - 0.244 = \qty{0.379}{V}$.

*Second way.* Do not use hydrogen at all. Calomel lies $0.244 - 0.222 = \qty{0.022}{V}$ above the first reference, so the number gets smaller by 0.022: $0.401 - 0.022 = \qty{0.379}{V}$.
:::

The sign is where people slip. Do not learn "add" or "subtract". Draw a line, put the three marks on it, and read the distance.

::: figure fig:sit-shift-the-zero {fig=p7-02-shift-the-zero width=1}
The zero moves from hydrogen to silver chloride and then to copper. All three numbers beside the marks change. The distance between zinc and silver, 1.56 V, does not.
:::

In @fig:sit-shift-the-zero everything that a cell can do stays the same. Only differences drive anything. People on another planet, where hydrogen is rare, could take copper as their zero. Each of their batteries would work like ours.

Now the check that saves the most time in a library.

| The paper writes | Zero of its ruler, V | A couple at 0.500 V on this ruler, against hydrogen |
| ---------------------------------------- | ------------ | ---------------- |
| "vs SHE" | 0 | 0.500 |
| "vs SCE" (calomel, saturated) | 0.244 | 0.744 |
| "vs Ag/AgCl, saturated KCl" | 0.197 | 0.697 |
| "vs Ag/AgCl, 1 mol/kg KCl" | 0.235 | 0.735 |
| "vs Ag/AgCl" | ? | ? |

The zeros are from [@wikipediasilverchloride2026; @wikipediasaturatedcalomel2026]. The last row is the one that you find most often. Why can nobody fill it in?

::: check chk:one-electrode-is-half-a-question
1. In the last row you know only that the salt was between 1 mol/kg and full. How large is the doubt?
2. A couple has −0.10 V against saturated calomel. On which side of hydrogen does it stand?
3. A cell has 0.85 V. Both halves were measured against silver chloride, and you change both to the hydrogen scale. What happens to the 0.85 V?
4. A friend touches a battery with one wire of the meter, sees zero, and says that it is empty. What do you say?
:::
