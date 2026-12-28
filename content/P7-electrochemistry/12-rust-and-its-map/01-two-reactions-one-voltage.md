---
title: Two reactions, one voltage
---

A clip of steel lies in a glass of salt water. Nobody has joined a wire to it. Which voltage does it have?

The law of Nernst seems to answer this at once. Iron and its ions have a potential, and you can compute it. But oxygen is in the water, too, and oxygen and water have a potential of their own. The two values are more than a volt apart. One piece of metal can have only one potential. Which of the two does it take?

## One piece, two traffics {#sec:pou-two-traffics}

It takes neither. Think of the skin of the clip as a border with two kinds of traffic. Iron ions go out into the water and leave electrons behind. Oxygen comes to the metal and takes electrons away. The two have nothing to do with each other, except that they share the electrons of the metal.

Now suppose that the iron gives faster than the oxygen takes. Then electrons pile up, and the potential of the metal falls. You know from Chapter 7 what this does: a lower potential slows every giving and speeds up every taking. Suppose the opposite, and the metal runs out of electrons, its potential rises, and the giving gets faster. In both cases the potential walks to the point where the two traffics are equal. There it stays.

How long does this take? The skin of a metal holds some tens of microcoulombs on a square centimetre for each volt (Chapter 4). A current of some microamperes brings that in seconds. So a fresh clip finds its potential quickly, and after that it only creeps, while the water and the skin change.

::: definition def:pou-mixed-potential (Mixed potential) {lean="none: a definition"}
The **mixed potential** of a metal is the potential at which the currents of all reactions on its surface add up to zero, though no single one of them is at rest.
:::

::: figure fig:pou-three-views-nail {fig=p7-12-three-views-nail width=1}
A nail in salt water, in three views. What you see is brown water after a day. The particles do two things at once: iron ions leave, and oxygen takes the electrons that they left behind. The symbols are two currents of equal size and opposite sign. Drawn, not measured.
:::

Compare this with a silver wire in a solution of silver ions. There, too, two traffics are equal at rest. But they are the two directions of *one* reaction, and so nothing changes in the end. On the clip the two directions belong to two *different* reactions. The sum of the currents is zero, and still iron disappears hour after hour.

You have met this in Chapter 8. The wall of a cell lets sodium in and potassium out. The total current is zero, the voltage is steady, and yet each ion walks on, and a pump must bring it back. No pump brings the iron back.

::: figure fig:pou-like-the-nerve {fig=p7-12-like-the-nerve width=1}
Rest, a wall and a rusting nail. All three have a steady voltage and no total current. Only in the first is nothing used up.
:::

## Where the lines cross {#sec:pou-where-lines-cross}

To find the mixed potential we need the current of each traffic at each potential. Chapter 7 has the lines: far from rest the current of one electrode grows ten times for each 118 mV, if one electron crosses in the slow step and the hill is even. On paper with a logarithm for the current this is a straight line.

::: figure fig:pou-two-lines-cross {fig=p7-12-two-lines-cross width=1}
The size of two currents at one piece of iron. The solid line is iron that dissolves. The dashed line is oxygen that takes electrons, up to the ceiling that still water sets. Where they cross, giving and taking are equal. Both lines are invented, with slopes as in Chapter 7. Only the ceiling is computed, for 1 mm of still water.
:::

Read @fig:pou-two-lines-cross from the crossing. Go to the right, to a higher potential: iron gives more than oxygen takes, so electrons pile up and push you back. Go to the left: iron gives less, electrons are missing, and you climb. The crossing holds itself, like a ball in a bowl. Nobody chose it. It is not in any table of standard potentials, because it depends on the water, on the stirring and on the surface.

::: derivation der:pou-corrosion-current (The current of rust from two lines) {lean="none: two empirical lines are the premise, and what follows is their crossing"}
We let two reactions share one piece of metal. We look for the potential where they balance, and for the current of each.

*Step 1. Two lines.* Let $A_1$ be the potential at which the metal by itself would give the current density $j^\ast = 1$ µA/cm², and $b_1$ the volts for a factor of ten. For the taker we write $A_2$ and $b_2$, and its line falls when $E$ rises:
$$ E = A_1 + b_1 \lg\frac{j_1}{j^\ast}, \qquad E = A_2 - b_2 \lg\frac{j_2}{j^\ast}. $$

*Step 2. One metal.* A metal conducts well, so both reactions feel the same $E$. We assume the same area for both. No charge piles up, so $j_1 = j_2 = j_\mathrm{corr}$.

*Step 3. Set them equal.*
$$ \lg\frac{j_\mathrm{corr}}{j^\ast} = \frac{A_2 - A_1}{b_1 + b_2}. $$ {#eq:pou-crossing}

*Step 4. When the taker is at its ceiling.* If the water brings no more than $j_\mathrm{lim}$, the second line is level, and then
$$ j_\mathrm{corr} = j_\mathrm{lim}, \qquad E = A_1 + b_1 \lg\frac{j_\mathrm{lim}}{j^\ast}. $$ {#eq:pou-on-the-ceiling}
:::

This current density has the name [corrosion current]{.idx}, and that is what the index says.

::: example ex:pou-where-they-cross (A nail in still water)
The invented iron of @fig:pou-two-lines-cross gives 1 µA/cm² at −0.610 V, and ten times as much for each 0.118 V. How fast does it go under 1 mm of still water with air above it?

*The ceiling.* In Volume P2 we found that $\qty{5.6e-7}{mol/(m^2 s)}$ of oxygen comes through such a layer (@est:cor-how-fast). Each molecule takes four electrons:
$$ j_\mathrm{lim} = 4 \times \qty{96485}{} \times \qty{5.60}{}\times10^{-7} = \qty{0.216}{A/m^2}, \quad\text{or}\quad \qty{21.6}{}\ \text{µA/cm}^2. $$

*The potential.* $E = -0.610 + 0.118 \lg 21.6 = -0.610 + 0.157 = \qty{-0.453}{V}$.

*Is the oxygen there on its ceiling?* Its line would need less than 0.2 V to reach the ceiling, and we are 0.6 V below that. So yes.

*The loss.* This is the same current that made \qty{0.25}{mm} in a year in Volume P2. We come back to this step in @sec:pou-current-to-thickness.
:::

::: figure fig:pou-find-the-crossing {fig=p7-12-find-the-crossing width=1 interactive=find-the-crossing}
The crossing moves when you change the oxygen or the iron. On paper: half the oxygen, and iron that gives ten times as much at each potential. On the site you slide both. Watch which of the two changes the current, and which changes only the voltage. The lines are invented.
:::

Try both slides, or read the two examples on paper. More oxygen moves the crossing up *and* to the right, to a higher potential and more loss. A more eager iron moves it only to the left, to a lower potential. The current stays, because the water sets it. This is odd at first. A worse steel does not rust faster under still water. In @sec:pou-oxygen-sets-the-pace we look at how far this goes.

## A current that no meter sees {#sec:pou-no-meter}

On the nail each electron that iron leaves behind is taken by oxygen, perhaps a millimetre away. Where could you cut the metal and put a meter in?

::: figure fig:pou-no-wire-no-meter {fig=p7-12-no-wire-no-meter width=1}
Left, a cell with two metals and a wire: every electron passes the meter. Right, one nail: the electrons go from place to place inside the metal, and no wire carries the current of rust. A sketch.
:::

You cannot do it from inside. But you can push from outside and see how the nail resists. Join the nail to a source and to a third piece of metal, and draw a small current. If the nail has a large traffic of its own, a small push hardly moves its potential. If its own traffic is small, the same push moves it far. So the *stiffness* of the potential tells the hidden current.

For small pushes this has a simple form. When both lines have the slope of 118 mV, the two exponentials are those of @fig:pou-two-lines-cross, and close to the crossing the current from outside is
$$ j \approx j_\mathrm{corr}\,\frac{F}{RT}\,(E - E_\mathrm{corr}). $$ {#eq:pou-small-push}
This is the formula that Chapter 7 has for one couple at rest. The exchange current has given its place to the corrosion current. And when the taker sits on its ceiling, only the iron answers, and the factor is half as large.

The people at the Mississippi did it in another way. They pushed with larger and larger currents, first one way and then the other, and looked for the bends in the curve. A formula for the two bends gave them the hidden current [@schwerdtfeger1971]. We use their numbers in @lab:pou-pipe-in-the-soil. @fig:pou-opening-two-pipes shows how well it worked: not perfectly, and still well enough to tell a good soil from a bad one without a spade.

::: example ex:pou-ten-millivolts (Ten millivolts tell the rate)
You push a nail 10 mV away from its potential, and 0.80 µA flows for each square centimetre. Water brings the oxygen, so only the iron answers. How large is the hidden current?

*Half the factor.* $\frac{F}{2RT} = 38.92/2 = 19.5$ for each volt.
$$ j_\mathrm{corr} \approx \frac{\qty{0.80}{}}{\qty{19.5}{} \times \qty{0.010}{}} = \qty{4.1}{}\ \text{µA/cm}^2. $$

*If both lines answered,* it would be half of this, 2.1 µA/cm². So you must know who sets the pace before you trust the number, and a factor of two is a fair guess for the error of this method.
:::

::: figure fig:pou-check-which-crossing {fig=p7-12-check-which-crossing width=0.8}
For the first question below. The full point is the crossing in open water. The four rings are answers.
:::

::: check chk:two-reactions-one-voltage
1. The oxygen in the water falls to a half. To which ring of @fig:pou-check-which-crossing does the crossing go?
2. The potential of a clip has not moved for a day. A friend says that the clip is at rest and does not rust. What is wrong?
3. What happens to the mixed potential of iron, if you stir the water? And to the loss?
4. You take all oxygen out of neutral water. Who can take the electrons now? Look at the drop in Volume P2 again.
:::

So a rusting nail has one voltage and two currents, and the crossing gives both. But the lines of this section were invented. Where may iron give its electrons at all? For this we need no rate, only the law of Nernst, and one new axis: the pH.
