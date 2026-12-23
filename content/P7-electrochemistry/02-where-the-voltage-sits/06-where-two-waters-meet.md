---
title: Where two waters meet
---

Here is a cell in which nothing should happen. Two silver wires, both with a coat of silver chloride. The left one stands in hydrochloric acid with 0.1 mol/L, the right one in potassium chloride with 0.1 mol/L. The wires are alike, the coats are alike, and both feel the same chloride. By @eq:sit-chloride both have the same potential. The two liquids touch at one place, and nobody stirs.

The meter says 26.8 mV. This was measured with care, and it is not a dirty wire [@mesmer1991]. Before you read on, use @eq:sit-with-junction. Where are these volts?

## The quick one runs ahead {#sec:sit-two-waters}

They are in the water, at the place where the two liquids touch.

At first there is a sharp border: acid at the left, salt at the right. Then ions wander across, as always. $\ce{H+}$ goes to the right and $\ce{K+}$ to the left. But $\ce{H+}$ is almost five times as fast. More plus charge arrives at the right than leaves it. After the first billionths of a second the right side is a little positive, and now this charge pulls back. It slows the quick ones and speeds up the slow ones, until as much charge goes one way as the other. A voltage is standing there, and it stays as long as the two waters are different.

::: figure fig:sit-two-waters-meet {fig=p7-02-two-waters-meet width=1}
Thick and thin hydrochloric acid touch. Left: at the first moment. Middle: $\ce{H+}$ runs ahead of $\ce{Cl-}$. Right: the charge that is apart holds $\ce{H+}$ back and pulls $\ce{Cl-}$ along, and both go on at one pace. Drawn with too few ions and with too much charge apart.
:::

This voltage is the **liquid junction potential**. For one salt at two concentrations you can compute it with what Chapter 1 gave you.

::: derivation der:sit-junction (One salt, two concentrations) {lean="none: two currents that add to zero, integrated once"}
*The question.* A salt of $\ce{C+}$ and $\ce{A-}$ has the concentration $c_1$ at the left and $c_2$ at the right. Between them is a layer in which $c$ changes. No current runs in the wires. How large is $\varphi_2 - \varphi_1$?

*Each ion has two reasons to move*, the slope of the concentration and the field $-\mathrm{d}\varphi/\mathrm{d}x$. The amounts that cross one square metre in each second are
$$ J_+ = -D_+\frac{\mathrm{d}c}{\mathrm{d}x} - u_+c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}, \qquad J_- = -D_-\frac{\mathrm{d}c}{\mathrm{d}x} + u_-c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}. $$
Both ions have the same $c$ at each place, because the charge that is apart is far too small to count.

*No current* means $J_+ = J_-$. Put $D = uRT/F$ from @der:mob-einstein into it and collect:
$$ -(u_+ - u_-)\frac{RT}{F}\frac{\mathrm{d}c}{\mathrm{d}x} = (u_+ + u_-)\,c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}. $$
Divide by $(u_+ + u_-)\,c$. The fractions $u_+/(u_+ + u_-)$ and $u_-/(u_+ + u_-)$ are the transport numbers of @def:mob-transport-number:
$$ \frac{\mathrm{d}\varphi}{\mathrm{d}x} = (t_- - t_+)\frac{RT}{F}\,\frac{1}{c}\frac{\mathrm{d}c}{\mathrm{d}x}. $$

*Add up the layer* from side 1 to side 2. If $t_+$ is the same at all concentrations, it comes out of the sum:
$$ \varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}. $$ {#eq:sit-junction}

*Test it.* With $t_+ = t_-$ it is zero: two equal runners make no voltage. With $c_1 = c_2$ it is zero, too.
:::

The thickness of the layer has dropped out. That is the surprise in this formula. The border gets wider all the time, and yet the voltage does not fall as long as the two ends keep their concentrations. A road that goes up by 40 m does so whether it is steep or long.

::: figure fig:sit-how-long-a-junction-lasts {fig=p7-02-how-long-a-junction-lasts width=1}
Above: the concentration of the acid around the border after one minute, one hour and one day, with nobody stirring. Below: the potential along the same way. The slope gets gentle, and the height stays. Computed with $D = \qty{3.3e-9}{m^2/s}$ for hydrochloric acid.
:::

::: example ex:sit-junctions (Four borders in millivolts)
Take 25 °C and the bricks of @sec:mob-bricks, so that $t_+$ is 0.823 for hydrochloric acid and 0.497 for potassium chloride. How large is the junction between 0.1 mol/L (side 1) and 0.01 mol/L (side 2)? What happens when acid meets salt?

*Hydrochloric acid.* $\varphi_2 - \varphi_1 = (0.177 - 0.823) \times 25.7 \times \ln 0.1 = \qty{+38}{mV}$. The thin side is positive, because $\ce{H+}$ has run there.

*Potassium chloride.* $(0.503 - 0.497) \times 25.7 \times \ln 0.1 = \qty{-0.4}{mV}$. The same border, with a hundredth of the voltage.

*Acid against salt, both 0.1 mol/L.* The formula does not fit, because there are two salts. The same balance of currents, for equal concentrations and a common ion, gives $\frac{RT}{F}\ln(\Lambda_1/\Lambda_2)$ (@exr:sit-common-ion does it). With the values for 0.1 mol/L this is $25.7 \times \ln(391/129) = \qty{28.5}{mV}$. The meter said 26.8.

*Acid of 0.1 mol/L against a full solution of potassium chloride.* A longer formula with the same reasoning, named after Henderson, gives 4.6 mV [@mesmer1991].

*Second way for the first one.* At rest no work is to be won by letting one mole of charge pass. $t_+$ mol of $\ce{H+}$ go right and $t_-$ mol of $\ce{Cl-}$ go left. Their chemical parts add to $(t_+ - t_-)RT\ln(c_2/c_1)$ and their charge parts to $F(\varphi_2 - \varphi_1)$. The sum is zero, and that is @eq:sit-junction again.
:::

::: figure fig:sit-junction-sizes {fig=p7-02-junction-sizes width=1}
Junctions between two solutions of 0.1 mol/L with chloride in both. Bars: measured with two silver chloride electrodes, by MacInnes and Yeh. Rings: what Henderson's formula gives. Numbers from the table in [@mesmer1991], a report of Oak Ridge National Laboratory.
:::

Look at the rings and bars in @fig:sit-junction-sizes. The theory is right in the order and off by one or two millivolts. This is about as good as it gets. A junction cannot be measured directly, because it is a step between two waters and a meter needs wires [@wikipedialiquidjunction2026]. "Measured" means here: we believe that both silver chloride wires feel their chloride equally, and we give all that is left to the junction.

## Why the bridge has potassium chloride {#sec:sit-bridge}

Volume P2 put a bridge between two cups and said that it lets ions through (@sec:ele-the-bridge). Now you can say *which* ions it should have.

Two reasons speak for potassium chloride. Its two ions are nearly equally fast. And it dissolves well, so you can make it strong. At a border with a strong and a weak solution most of the ions that cross come from the strong one. If those are equal runners, their crowd sets the pace, and the acid with its quick $\ce{H+}$ is only a voice in it.

::: figure fig:sit-bridge-of-equal-runners {fig=p7-02-bridge-of-equal-runners width=1}
Two bridges beside the same acid. Left: thin potassium chloride, and the $\ce{H+}$ of the acid decides. Right: the full solution. Most of what crosses is $\ce{K+}$ and $\ce{Cl-}$, side by side.
:::

::: figure fig:sit-stronger-bridge {fig=p7-02-stronger-bridge width=0.9}
The junction between acid of 0.1 mol/L and potassium chloride, against the strength of the chloride. Computed with Henderson's formula. The upper curve uses newer values for the ions, the lower one the bricks of 1920.
:::

@fig:sit-stronger-bridge has a lesson in its two curves. At the strong end they give 4.7 and 3.8 mV. The reason is the difference between $\ce{K+}$ and $\ce{Cl-}$: the bricks of 1920 have 74.5 and 75.5, and newer tables have 73.5 and 76.4 [@wikipediamolarconductivity2026]. Each brick changed by about one percent. Their small difference, on which the bridge depends, became almost three times as large. A number that is a difference of two nearly equal ones is a tender thing. At the thin end the curves give 26.8 mV, and the ring in @fig:sit-junction-sizes stands at 28.5. The curves take the bricks of an endlessly thin solution, and the ring takes conductivities at 0.1 mol/L.

So a bridge does not take the junction away. It makes it small, from tens of millivolts to a few, and it makes it nearly the same in similar samples. Then it drops out when you compare two of them. How bad is a rest of 3 mV? On a pH meter 59 mV are one unit, so 3 mV are 0.05 of a unit. For a battery nobody would notice.

Is there a cell without any junction? Yes: both electrodes in *one* liquid. Hydrogen and silver chloride in the same acid are such a pair. This is why the exact zero of silver chloride was measured with it [@bates1954]. When you see a potential with five digits, look for a cell without a bridge.

::: check chk:where-two-waters-meet
1. Table salt of 0.1 mol/L meets table salt of 0.01 mol/L. Which side becomes positive? Do it without a number.
2. You want to measure silver ions. Which of these bridges do you take, and what is wrong with each of the others: potassium chloride, potassium nitrate, nitric acid?
3. A colleague reads two pH values, 4.02 and 4.05, in two different juices, and says that the second is less sour. What do you answer?
4. The border between two strengths of one salt is a day old. Somebody lets fresh liquid run in from both sides, and the layer is thin again. What happens to the voltage?
:::

Volts can sit in three places: at borders of metals, of metal and liquid, and of two liquids. You have them all now. It is time to build a pile and count.
