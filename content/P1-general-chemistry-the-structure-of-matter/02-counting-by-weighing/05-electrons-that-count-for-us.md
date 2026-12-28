---
title: Electrons that count for us
---

In @sec:the-mole you took one number on trust: 1 u is $\const[4]{m_u}$. Every count of particles since then rests on it. Did your spoon of salt hold $5\times10^{22}$ pairs of ions? Only if that number is right.

You were promised that you can measure it. One atom on a balance will not work. But there is something that passes one by one and leaves a trace that a cheap meter can read. It is the electron.

Vote first. A 9 V battery sends 60 mA through a wire, a small current. How many electrons pass in one second: a few thousand, a few thousand million, or more than there are people on Earth?

## A meter and a clock

A current is charge that passes in each second. One ampere is one coulomb per second. So when a steady current $I$ runs for a time $t$, the charge is
$$ Q = I\,t. $$ {#eq:mol-charge}
A water meter works the same way: litres per minute, times the minutes.

And every electron carries the same charge, $e = \const[4]{e}$. Chapter 4 tells how it was found. So do with the charge what you did with the bag of coins: divide the whole by one. Take 60.0 mA for ten minutes. The charge is $\qty{0.0600}{A} \times \qty{600}{s} = \qty{36.0}{C}$, and the number of electrons is
$$ \frac{Q}{e} = \frac{\qty{36.0}{C}}{\const[4]{e}} = \qty{2.25e20}{}. $$
In one second $3.7\times10^{17}$ of them pass, 46 million for each person on Earth. The third answer was right.

In a real run the current does not stand still. A small battery gets tired. Then read the meter every 30 s, and treat each half minute as a short steady run. In @fig:mol-current-log you see twenty readings and twenty rectangles. The area of a rectangle is a charge, and all the areas together are the charge of the run.

::: figure fig:mol-current-log {fig=p1-02-current-log width=1}
Twenty readings of a current that falls slowly. Simulated, not measured. The dark strip has 1.81 C, and all twenty together have 36.0 C. The mean current times 600 s gives the same.
:::

## Two electrons, one molecule

Now the electrons must do something that we can count in moles. Let them make a gas.

Two pencils are sharpened at both ends. One point of each is in water with some washing soda, and the other point is joined to the battery. The negative pole pushes electrons into one of the pencils. They come down the graphite, and at the wet point they meet water. @fig:mol-electrons-to-hydrogen shows what they do there.

::: figure fig:mol-electrons-to-hydrogen {fig=p1-02-electrons-to-hydrogen width=1}
At the point of the negative pencil. Two electrons and two molecules of water make one molecule of hydrogen and two hydroxide ions. The ions stay in the water, and the hydrogen leaves as a gas.
:::

In symbols:
$$ \ce{2H2O + 2e- -> H2 + 2OH-}. $$ {#eq:mol-hydrogen}
Check it as a bookkeeper does. There are four hydrogen atoms and two oxygen atoms on both sides. There are two negative charges on both sides, too. So for *two* electrons we get *one* molecule of hydrogen. To split a substance with a current is called [electrolysis]{.idx}.

At the other pencil water gives electrons away, and oxygen forms. We do not need that gas, and we must keep it out of our tube. But we do need its electrons, as @fig:mol-battery-circuit shows. The battery, the meter, the two pencils and the water are one loop. What goes through the meter in a second goes into the negative pencil in the same second. That is why the meter can count far away from the bubbles. The battery does not make the electrons. It pushes them round.

::: figure fig:mol-battery-circuit {fig=p1-02-battery-circuit width=1}
One loop. The number of electrons that go in on the left, in any time, is the number that comes out on the right and passes the meter. In the water ions move, and they carry the same charge.
:::

@fig:mol-battery-setup has the whole thing on a table. There the meter does not stand in the loop itself. Five resistors stand there, side by side, with 20 ohm together, and the meter reads the voltage across them. Divide this voltage by 20 ohm, and you have the current. A tube stands over the negative pencil, with its open end under water. It is the barrel of a plastic syringe. The hydrogen rises in it and pushes the water down, and the scale shows the volume.

::: figure fig:mol-battery-setup {fig=p1-02-battery-setup width=1}
A battery, five resistors with a meter across them, a tube with a scale, and two pencils in water. Only the negative pencil is under the tube. The oxygen of the other one goes into the air.
:::

::: remark rem:mol-battery-not-yet (Please do not build it from this page)
Hydrogen burns, and with oxygen in the same tube it can explode. This section explains the idea. The instructions, with their limits and their safety rules, come on a page of their own at the end of the chapter.
:::

## The same gas, counted twice

After the run we know the hydrogen from two sides. The electrons give a count of molecules. The volume gives an amount in moles, because one mole of gas has 24.79 L at 25 °C and \qty{1}{bar}. Divide the first by the second, and you have the number in one mole.

One thing is in the way. The gas stood over water, so some of it *is* water, as vapour. At 25 °C the vapour has a pressure of 3.17 kPa [@nistwatervapour2026]. The air outside presses with \qty{1}{bar}, which is 100 kPa. Each molecule adds the same share to the pressure, as Chapter 13 shows. So 3.17 of 100 molecules in the tube are water, and 96.83 of 100 are hydrogen.

::: derivation der:mol-battery (The number in one mole, from a battery) {lean="none: a quotient of two counts, with measured numbers in it"}
Let the charge $Q$ go through the water. By @eq:mol-hydrogen it makes
$$ N = \frac{Q}{2e} $$
molecules of hydrogen. Let $V$ be the volume in the tube, $p$ the pressure of the air and $p_\mathrm{w}$ that of the water vapour. Without its water the gas would have the volume $V_\mathrm{dry} = V\,(p-p_\mathrm{w})/p$. This is the amount
$$ n = \frac{V_\mathrm{dry}}{V_\mathrm{m}}. $$
The number in one mole is the number divided by the amount:
$$ N_\mathrm{A} = \frac{N}{n} = \frac{Q/2e}{V_\mathrm{dry}/V_\mathrm{m}}. $$ {#eq:mol-battery}
:::

::: example ex:mol-battery (One run, from the readings to the number)
A tube at 25 °C and 100 kPa has 4.8 mL of gas after 600 s, and the mean current was 60.0 mA. These readings are simulated. The charge is \qty{36.0}{C}. The hydrogen in it, counted by its electrons, is
$$ N = \frac{\qty{36.0}{C}}{2 \times \const[4]{e}} = \qty{1.12e20}{}. $$
The hydrogen by its volume is $V_\mathrm{dry} = \qty{4.8}{mL} \times 0.9683 = \qty{4.65}{mL}$, and that is
$$ n = \frac{\qty{4.65e-3}{L}}{\qty{24.79}{L/mol}} = \qty{1.88e-4}{mol}. $$
Divide them, with all digits kept until the end:
$$ N_\mathrm{A} = \frac{\qty{1.123e20}{}}{\qty{1.875e-4}{mol}} = \qty{5.99e23}{}\ \unit{mol^{-1}}. $$
The value in the table is $\const[4]{N_A}$. With the water vapour forgotten the result is $5.80\times10^{23}$.
:::

Turn it over, and you have the mass of an atom. One gram divided by $5.99\times10^{23}$ is $1.67\times10^{-24}$ g. That is 1 u, the number that you took on trust. A battery, a clock and a tube have checked it.

::: remark rem:mol-what-is-tested (What do you measure when the answer is fixed?)
Since 2019 the number in a mole is exact, and so is the charge of the electron. Then what is there to measure?

You have counted the same gas in two ways. One way uses charge. The other uses the molar volume, and people found that by weighing gases. Nothing in the definition says that your two counts must agree. If they do, then electrons, molecules and scales tell one story. If they do not, one of your readings is wrong, or one of our ideas is. Perhaps some electrons did not make hydrogen: we have assumed that all of them do.
:::

## How sure is the number?

The result is 5.99 and the table has 6.02. Is that good, or is it luck? Ask each reading how wrong it can be.

Start with the volume. The barrel stands on its head, so its numbers grow downwards, as in @fig:mol-reading-the-scale. You read the lowest point of the curved surface, with your eye at the same height. We give it an error of 0.1 mL, half the step between two marks. In 4.8 mL this is 2.1 percent. The volume stands below the line in @eq:mol-battery, so 2.1 percent in $V$ moves the result by 2.1 percent.

::: figure fig:mol-reading-the-scale {fig=p1-02-reading-the-scale width=0.8}
The surface of the water in the barrel. Its lowest point is at 4.8 mL. The shaded band is 0.1 mL up and down.
:::

Do the same with the other readings. We let the meter be wrong by 2 percent, the clock by 2 s in 600 s, and the pressure by 1 kPa. A temperature that is wrong by 2 K does harm twice. It changes the volume of the gas by 0.7 percent. And you take off the wrong vapour pressure, which is another 0.4. The first five bars of @fig:mol-error-budget are the answers.

::: figure fig:mol-error-budget {fig=p1-02-error-budget width=1}
The error budget of the run. Each bar says how far the result moves when one reading is wrong by the amount beside it. The last bar has all of them together.
:::

What do they make together? The sum of the five is 6.5 percent. But this would need five bad readings that all push to the same side. Mostly one pushes up while another pushes down. For errors that do not know of each other there is a rule. Add their squares and take the root:
$$ \sqrt{\qty{2.1}{}^2 + \qty{2.0}{}^2 + \qty{1.1}{}^2 + \qty{1.0}{}^2 + \qty{0.3}{}^2} = \qty{3.3}{}\ \text{percent}. $$ {#eq:mol-budget}
It is the rule for a walk: 3 km to the east and 4 km to the north take you 5 km from home, not 7. In @fig:mol-walk-of-errors you can take the walk with our five errors. The first two steps take you most of the way. The last one, for the clock, hardly takes you farther from the start.

::: figure fig:mol-walk-of-errors {fig=p1-02-walk-of-errors width=0.8}
The five errors in percent, as steps of a walk. Above: all in one direction, 6.5 from the start. Below: each step at a right angle to the way so far, 3.3 from the start.
:::

So our result is $(5.99 \pm 0.20)\times10^{23}$, and the true value lies well inside. The budget also tells you where to work. A perfect clock would change nothing that you can see. A tube that you can read to 0.05 mL would bring 3.3 down to 2.7 percent.

## Ten thousand kitchens

You cannot do the run ten thousand times. A program can, and @fig:mol-ten-thousand-tables has its results.

::: simulation sim:mol-battery-mole (Ten thousand kitchens) {sim=battery-mole}
The program knows the true number. In each virtual kitchen it makes the gas of our run and gives every reading an error by chance, as large as in the budget. Then it computes the number in one mole, as you did. No person has done these runs.

The mean is $6.03\times10^{23}$ and the spread is 3.3 percent, as in @eq:mol-budget. About two thirds of the kitchens lie within one spread of the true value. In these careful kitchens no gas is lost.
:::

::: figure fig:mol-ten-thousand-tables {fig=p1-02-ten-thousand-tables width=1}
The results of 10,000 simulated kitchens. The filled bars belong to careful readers. The two lines are the same kitchens with one mistake each: the water vapour forgotten, or no wait before the run.
:::

Look at the two lines in the picture. These bells are about as narrow as the first one, but they stand in the wrong place. A reader who forgets the vapour comes out 3 percent too low, in every kitchen. More runs do not help against this. The mean of ten thousand wrong results is a wrong result.

The other mistake is harder to see. Water takes up a little hydrogen, at most \qty{0.00078}{mol} in a litre at \qty{1}{bar} [@nisthydrogenwater2026]. That sounds like nothing. Yet the 25 mL round the pencil could swallow half a millilitre of our 4.8. @fig:mol-volume-against-time shows the cure: let the current run for five minutes before you put the tube over the pencil. The water is then nearly full.

::: figure fig:mol-volume-against-time {fig=p1-02-volume-against-time width=1}
Hydrogen in the tube, simulated. The dashed line has all the gas that forms. How much water drinks from it, and how fast, is a guess of ours: 25 mL, and most of it in the first five minutes. Only a real run can say if the guess is good.
:::

With the wait the program still loses 3 percent, and with no wait 9 percent. Lost gas makes $V$ too small, so the number in one mole comes out too large. This is not in the budget of 3.3 percent. It is no chance: it always goes to the same side, so a careful run may well end near 6.2. If you ever find 7 instead of 6, look for bubbles before you doubt the atoms.

And if 3 percent is not good enough? A better tube would win you one digit. For eight digits people left the gas altogether and counted the atoms in a ball of silicon. That story is @sec:eight-atoms-in-a-cube.

::: check chk:electrons-that-count-for-us
1. A current of \qty{100}{mA} runs for one minute. How many electrons pass, and how many molecules of hydrogen can they make?
2. The wires are exchanged by mistake, and the tube collects oxygen. One molecule of $\ce{O2}$ needs four electrons. What volume do you expect after 60.0 mA for 600 s, about?
3. Somebody finds $6.7\times10^{23}$. Which fits better: the water vapour was forgotten, or bubbles went past the tube?
4. A friend buys a clock that is right to 0.01 s. What becomes of the 3.3 percent?
5. Why may the meter stand on the other side of the room?
:::
