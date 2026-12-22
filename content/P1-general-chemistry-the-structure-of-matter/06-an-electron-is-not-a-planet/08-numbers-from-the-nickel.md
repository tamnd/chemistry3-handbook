---
title: Numbers from the nickel
---

One hit can be luck. In @sec:orb-how-long one voltage and one angle agreed with the wave of de Broglie to one part in a hundred. Would you bet your savings on a law that has passed one test? The paper of Davisson and Germer has two tables with 37 readings, and you are going to put the law through all of them that have an angle. In the first table it will do well. The second will make trouble, and the trouble is the better half of the lab.

**A lab on paper.** You need the two tables, a calculator with sines and roots, squared paper and a ruler. A spreadsheet does the same work faster. The numbers were typed from pictures of the printed pages, and a small program computed our results. No person has done the lab yet.

## Do it yourself {#sec:orb-lab-do-it}

The electrons fall straight on the face of the crystal, and the box looks for them at an angle $\theta$ from the way back. On the face the atoms stand in rows, and the direction of the box decides which rows count (@fig:orb-lab-rows-on-a-face). For the directions 1 and 2 the rows are 215 pm apart. For direction 3 they are 124 pm apart [@davisson1927, pp. 723 to 724].

::: figure fig:orb-lab-rows-on-a-face {fig=p1-06-lab-rows-on-a-face width=1}
The same atoms on the face of the crystal, seen from above and taken in rows in two ways. The way of the box goes across the rows. In the first layer the directions 1 and 2 are alike. The layers below it, which are not drawn, make them different.
:::

Each reading gives a wavelength in two ways that know nothing of each other. The angle gives the wave that the crystal *sees*, by the rule of the grating, @eq:lin-grating. The voltage gives the wave that de Broglie *foretells*, by the short rule of @sec:orb-how-long:
$$ \lambda_\text{seen} = d\,\sin\theta, \qquad \lambda_\text{foretold} = \frac{1226}{\sqrt{V}}. $$
Here $d$ is the distance of the rows and $V$ the number of volts. Both waves come out in pm.

::: lab lab:orb-davisson-germer (Put de Broglie to the test) {kind=data data=davisson-germer-1927}

**Table A.** Beams that come from the first layer of atoms. The box stood at an angle, and the voltage was turned up until the current was largest [@davisson1927, Table II].

| Angle | Direction 1: volts | Direction 2: volts | Direction 3: volts |
| --- | --- | --- | --- |
| $85^\circ$ | 32.5 | 32.0 | 97.5 |
| $80^\circ$ | 34.0 | 33.0 | 100.0 |
| $75^\circ$ | 35.0 | 35.0 | 103.5 |
| $70^\circ$ | 36.5 | 36.0 | 108.0 |
| $65^\circ$ | 35.0 | 38.5 | 112.5 |
| $60^\circ$ | | 42.5 | |

**Table B.** Beams that need many layers of the crystal [@davisson1927, Table I]. Two more beams are left out, since the paper says only that their angle is below $20^\circ$.

| Direction 1: volts | Angle | Direction 2: volts | Angle | Direction 3: volts | Angle |
| --- | --- | --- | --- | --- | --- |
| 54 | $50^\circ$ | 65 | $44^\circ$ | 143 | $56^\circ$ |
| 106 | $28^\circ$ | 126 | $28^\circ$ | 170 | $46^\circ$ |
| 174 | $22^\circ$ | 160 | $60^\circ$ | 188 | $43^\circ$ |
| 181 | $55^\circ$ | 190 | $20^\circ$ | 248 | $34^\circ$ |
| 248 | $44^\circ$ | 230 | $46^\circ$ | | |
| 343 | $34^\circ$ | 310 | $70^\circ$ | | |
| 347 | $62^\circ$ | 312 | $37^\circ$ | | |
| | | 370 | $57^\circ$ | | |

**Your work.**

1. **Look before you compute.** Go down the three columns of Table A. One number is out of step with its neighbours. Which one?
2. **The test.** For each reading of Table A compute the wave that is seen, the wave that is foretold, and the first divided by the second. What is the mean of the 16 ratios?
3. **Two rivals.** A friend says: "More voltage makes the wave shorter, and that is all you have shown. Maybe it goes as one over the voltage, or as one over the fourth root." Let both rules start at 32.0 V with 214 pm. What do they foretell for 112.5 V, and what is seen there?
4. **The constant of Planck.** Multiply each wave that is seen by $\sqrt{V}$ and take the mean. By de Broglie this number is $h/\sqrt{2 m_\mathrm{e} e}$. Write the mean in $\text{m}\sqrt{\text{V}}$ and multiply it by $5.40\times10^{-25}$. Then you have $h$ in J s.
5. **More than one wave.** Compute the ratio of step 2 for the beams of Table B. Many of them are not near 1. What are they near?
6. **The side of the misses.** Divide each ratio of step 5 by its nearest whole number. How many of the 19 results are below 1? How many would you expect if only chance were at work?

:::

## Compare {#sec:orb-lab-compare}

Finish your own work first.

**Step 1.** Each column should climb, because a smaller angle needs a shorter wave. In direction 1 the last number falls back from 36.5 to 35.0. Keep your eye on it.

**Step 2.** The mean ratio is 0.990. Fifteen of the ratios lie between 0.97 and 1.01. The odd reading from step 1 has 0.94. It is the worst of all, and the paper does not say why. We leave it in the table and in the mean. Without it the mean is 0.993.

**Step 3.** At 112.5 V and $65^\circ$ the crystal sees $124 \times \sin 65^\circ = 112$ pm. One over the voltage foretells 61 pm, and one over the fourth root 156 pm. De Broglie has 116 pm. The readings near 35 V could not have told you this. There all three curves of @fig:orb-lab-three-rules run through the same small cloud of dots. Direction 3 decides it, since its rows are closer together and need three times the voltage. If you want to test a rule, go far away from the place where it was made to fit.

::: figure fig:orb-lab-three-rules {fig=p1-06-lab-three-rules width=0.8}
The 16 waves of Table A over the voltage. Nothing in the black curve was fitted to the dots. The two dashed curves were made to start at the first reading.
:::

**Step 4.** The mean is $1.213\times10^{-9}\,\text{m}\sqrt{\text{V}}$, and $h$ comes out as $6.55\times10^{-34}$ J s. The value of today is $\const[3]{h}$. You are 1 percent below it. In @sec:lin-one-straight-line the same constant came out of light that falls on a metal. Here no light was used at all, only a voltage, the rows of a crystal and an angle.

**Step 5.** They are near 1, 2 and 3. In ten beams the extra way from row to row is one wave, in six it is two and in three it is three. @sec:lin-a-row-of-slits had such weaker bands farther out, and left them aside. In @fig:orb-lab-one-two-three-waves the dots fall into three groups by themselves.

::: figure fig:orb-lab-one-two-three-waves {fig=p1-06-lab-one-two-three-waves width=1}
The 19 beams of Table B. The lines are for an extra way of one, two and three whole waves. No dot is halfway between two lines, but look on which side of its line each dot lies.
:::

**Step 6.** Eighteen of the 19 are below 1. The mean is 0.94, and the worst, with 190 V and $20^\circ$, has 0.83. Chance would put about half of them above. To throw 18 or more heads with 19 coins you would have to try about 26 thousand times. So Table B says two things at once. The waves are there, and something pulls nearly every angle to the small side, by up to $6^\circ$.

## When can you believe a number? {#sec:orb-lab-believe}

What do you do with a miss that always goes the same way? You can take the mean and hide it. Davisson and Germer put it into the paper. They wrote that the dots fall off the lines "systematically". At first they had blamed a tube that was not straight. With more data they were "less certain" of this. They said so, and a new tube was already being built [@davisson1927, p. 730].

You can get some way on your own. Is the distance of the rows wrong? No, because Table A uses the same distances and fits. Is the rule for the wave wrong? Table A covers 32 to 112 V, and Table B has a beam at 106 V that misses by 15 percent. So the fault is in something that the two tables do not share.

One such thing is the layers. In Table A the electrons come from the first layer, and there the rule of the rows is the whole story. In Table B many layers send waves, and our rule has no word for them. Another is the angle. An error of $1^\circ$ changes the sine by less than 0.2 percent at $85^\circ$, and by 5 percent at $20^\circ$. So a tube that is a little crooked would hardly show in Table A, and it would show in Table B. Your numbers cannot decide between the two.

An honest result often looks like this. The wave has passed, with the numbers 1, 2 and 3 and with a constant that was known from light. The angles are not fully explained. The second does not cancel the first, and it tells you where to look next.

## Change one thing {#sec:orb-lab-change}

- Direction 3 needs 97.5 V where direction 1 needs 32.5 V. This is three times as much. Why three? (Draw three atoms that touch, and measure both distances of rows. The one is $\sqrt{3}$ times the other.)
- Suppose somebody had told you that the rows are 200 pm apart and not 215. How would the ratios of the directions 1 and 2 change? How could you notice the mistake with direction 3?
- A neutron has 1839 times the mass of an electron. Which energy gives it the same wave of 167 pm? (We get 0.029 eV.) A particle that is knocked about in a warm room has about 0.04 eV on the average. Would you need a high voltage for a neutron?
