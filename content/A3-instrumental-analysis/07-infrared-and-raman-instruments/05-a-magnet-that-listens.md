---
title: A Magnet That Listens
---

A third instrument stands in another room, often in the cellar. It has no light at all, no mirror and no lamp. It has a coil of wire and a strong magnet, and it hears hydrogen atoms. You know it from volume A2 (@sec:cnm-push). We come back to it for two reasons. It makes its spectrum with the same trick as the two mirrors. And it can weigh, if you let it take its time.

## Strike, and be quiet {#sec:ift-push}

How do you find out which notes a bell has in it? You could sing one note after the other to it and listen for an answer. Or you strike it once and listen.

The magnet instrument strikes. A short push of radio waves goes through the coil, with all the frequencies of the range in it. Then the coil is silent, and listens. The nuclei of the hydrogen atoms turn round the direction of the field, each kind at its own speed, and together they make a weak voltage that fades away.

::: figure fig:ift-push {fig=a3-07-push-and-listen width=1}
Left, the tube inside the coil, between the two poles of the magnet. The field goes across the tube, and the push of the coil goes along it. Right, what happens in the coil: a push, a silence, and an answer that fades. Not to scale.
:::

::: remark rem:ift-magnet (A field that nobody sees)
The magnet of such an instrument is on day and night, also when nobody measures. Nobody sees its field. It can disturb a pacemaker or another implant, and it pulls iron [@standrewsnmr2026; @udelnmr2026]. Whoever has an implant stays out of the room and speaks to the staff first. What the line on the floor means, you can read at @lab:cnm-magnet. The magnet is closed, and it is never opened.
:::

## You have seen this curve before {#sec:ift-sound}

Look at the answer of the coil in @fig:ift-sound. It swells and shrinks, and it is strongest at the beginning. Where have we seen that?

::: figure fig:ift-sound {fig=a3-07-sound-to-lines width=1}
Left, an answer with two frequencies in it, 20 and 28 swings in one second. The second one is half as strong. Right, the two lines that a computer makes of it.
:::

It is the curve of the two mirrors. There, two colours gave a swelling along the way of the mirror. Here, two kinds of hydrogen give a swelling along the clock. In both cases one single detector hears the sum of everything. In both cases the transform asks for one wave after the other: how much of you is in here?

So everything that you have learned about the way of the mirror you may now say about time:

| | two mirrors | a magnet |
| --- | --- | --- |
| the sum is read | at each place of the mirror | at each moment |
| all waves in step | at equal paths | right after the push |
| what a line counts | waves in one centimetre | swings in one second |
| finest detail | 1 / longest path | 1 / longest time |

The last row can be checked. In a paper of 2023 the coil listened for 3.5 seconds, and the authors give 0.286 swings per second as the finest step of their spectrum. In another run it listened for 8 seconds, and the step was 0.125 [@tynkkynen2023]. Divide: $1/3.5 = 0.286$ and $1/8 = 0.125$.

One difference remains. The mirror can go as far as the builder likes. The answer of the nuclei fades by itself. When it is gone, listening longer brings only noise.

## How long until the next push? {#sec:ift-wait}

One push gives a weak answer. So one pushes again and adds up, just as with the mirrors. How soon may the next push come?

Not at once. The push has tipped the small magnets out of their rest, and they have to find their way back. What is not back yet gives no answer to the next push. The way back follows a law that you know from many other places: in equal times, an equal *share* of what is still missing comes back. The time that belongs to it is called $T_1$. After one $T_1$ there are 63 % back [@wikipediarelaxation2026], and in general

$$\frac{S}{S_\mathrm{full}} = 1 - e^{-t/T_1}.$$ {#eq:ift-recovery}

::: example ex:ift-wait (Three times or five times?)
*The question.* How much of the answer is back after three times $T_1$, and how much after five times?

*Put it in.* $e^{-3} = 0.050$, so 95.0 % are back. $e^{-5} = 0.0067$, so 99.3 % are back.

*What it says.* If you want to know which lines there are, you need not wait so long. If you want the area good to one percent, five times $T_1$ is the rule. And it is the $T_1$ of the *slowest* kind that counts.
:::

What does it matter, if all kinds lose in the same way? It would not matter. But they do not. In the paper of 2023 the $T_1$ was measured for two substances in one tube: about 9 seconds for water and 11 for formic acid [@tynkkynen2023]. (Formic acid is a corrosive liquid of the laboratory. It causes severe burns of skin and eyes, it is harmful when swallowed and toxic when inhaled, and its liquid can burn [@pubchem2026]. Here it is only a line in a spectrum.)

::: figure fig:ift-wait {fig=a3-07-wait-long-enough width=1}
How much of the answer is back, computed with @eq:ift-recovery for 9 and for 11 seconds.
:::

Say that somebody is in a hurry and pushes every 10 seconds. Water is back to 67 %, formic acid to 60 %. The area of water now looks 12 percent too large beside the other one. The lines are sharp, the ground is flat, nothing warns you, and the number is wrong. After 55 seconds the error is half a percent. The authors waited 60.

That is what a careful measurement looks like, by the way: 13 minutes for one spectrum, and nearly all of them spent waiting.

## An area that weighs {#sec:ift-area}

Why do we take so much trouble with areas? Because of something that hardly any other instrument can do.

Think of infrared light. A strong band says that the bond takes up light well. It does not say that there is much of it. To get an amount you need the same substance once more, pure and weighed, for a calibration line (Chapter 5). With the magnet it is different. Each hydrogen nucleus gives the same answer, whatever molecule it sits in, if all of them had time to come back. So the areas count atoms.

::: figure fig:ift-area {fig=a3-07-area-against-a-standard width=1}
A sample and a standard in one tube. The width of a line does not matter, and its height does not matter. Only the area counts.
:::

And whoever can count atoms can weigh. Put into the same tube a weighed amount of a *standard*, any pure substance whose lines are out of the way. Then compare one line of the sample with one line of the standard:

$$\frac{m_\mathrm{x}}{m_\mathrm{s}} = \frac{A_\mathrm{x}}{A_\mathrm{s}} \cdot \frac{N_\mathrm{s}}{N_\mathrm{x}} \cdot \frac{M_\mathrm{x}}{M_\mathrm{s}}.$$ {#eq:ift-area}

Here $A$ is the area of the line, $N$ the number of hydrogen atoms in a molecule that make this line, and $M$ the molar mass.

::: example ex:ift-area-weighs (Weigh with two areas)
*The question.* In the tube are $\qty{10.0}{mg}$ of a standard with $M_\mathrm{s} = \qty{100}{g/mol}$. Its line comes from 2 hydrogen atoms and has the area 1.00. The line of the sample comes from 3 hydrogen atoms and has the area 1.20. Its molar mass is $\qty{180}{g/mol}$. How much of it is there?

*First the molecules.* For each molecule of the standard there are $1.20/1.00 \times 2/3 = 0.80$ molecules of the sample.

*Then the mass.* One of them weighs $180/100 = 1.8$ times as much. So $\qty{10.0}{mg} \times 0.80 \times 1.8 = \qty{14.4}{mg}$.

*Look back.* Nowhere did we need the sample in pure form. That is the point. The substance may be new, and nobody has a pure gram of it.
:::

Does it work? The team of 2023 used it to count water. Some crystals hold water in fixed numbers. In citric acid monohydrate there is one water for each molecule, and in sodium acetate trihydrate there are three. From the areas they found 1.02 to 1.04 and 3.01 to 3.05, with two different standards and several waiting times [@tynkkynen2023]. From nothing but areas, that is close.

And the place of a line, what does it say? Its *kind*. The lines are not sorted by a wavenumber but by the chemical shift (@def:cnm-chemical-shift). Which hydrogen stands where is a matter for volume A2.

::: figure fig:ift-check-hurried {fig=a3-07-check-too-hurried width=1}
Two kinds of hydrogen, P and Q, and a push every 10 seconds.
:::

::: check chk:ift-hurried
Look at @fig:ift-check-hurried.

1. Which of the two kinds comes back faster? About how large is its $T_1$?
2. In the molecule there is one P for each Q. Which ratio of the areas do you read?
3. A friend pushes a hundred times more often and adds everything up. "Then the noise is smaller and the ratio gets right." What is right in this, and what is wrong?
4. How long would you wait?
:::
