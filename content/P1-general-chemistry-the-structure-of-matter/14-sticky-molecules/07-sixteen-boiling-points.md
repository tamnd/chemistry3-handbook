---
title: Sixteen boiling points
---

**A lab on paper.** You need the table below, a ruler and graph paper, or a spreadsheet. A program typed the numbers from pictures of two pages of tables, and typed each one twice. No person has compared them with the book yet, and no person has done the lab.

## The question

In @sec:the-hydrogen-bond a ruler said that water should boil at $-93$ °C. The true value lies 193 degrees higher, and we gave the whole gap to the hydrogen bond. Was that fair? A ruler is a guess, and a guess can miss without any hydrogen bond. So before you believe a gap, you have to know how large a miss is when there is *nothing* to find.

@fig:sti-read-a-gap shows how the ruler works. Three points make the line, the line makes the guess, and the gap is what is left over.

::: figure fig:sti-read-a-gap {fig=p1-14-how-to-read-a-gap width=1}
How to read a gap, for a group that does not exist. The three heavier molecules give the line. The gap goes from the guess to the true value, so here it has a plus sign.
:::

The test for a ruler is an old trick of the laboratory. You do the same work once more on a case where you know the answer. Such a case is called a control.

::: lab lab:sti-hydrides (Sixteen boiling points) {kind=data data=rossini-1952}

All the work here is with numbers. Several of these gases are strong poisons, so nobody makes them at home or at school.

**The table.** For each molecule it has the boiling point and the heat of boiling of one mole [@rossini1952]. The book gives the heat in kilocalories, and one of them is 4.184 kJ. It has no heat for $\ce{SbH3}$.

| Group | | Period 2 | Period 3 | Period 4 | Period 5 |
| --- | --- | --- | --- | --- | --- |
| 14 | formula | $\ce{CH4}$ | $\ce{SiH4}$ | $\ce{GeH4}$ | $\ce{SnH4}$ |
| | boils at, °C | −161.49 | −111.4 | −88.36 | −51.8 |
| | heat, kJ/mol | 8.18 | 12.1 | 14.06 | 18.4 |
| 15 | formula | $\ce{NH3}$ | $\ce{PH3}$ | $\ce{AsH3}$ | $\ce{SbH3}$ |
| | boils at, °C | −33.43 | −87.74 | −62.5 | −17 |
| | heat, kJ/mol | 23.35 | 14.60 | 17.5 | |
| 16 | formula | $\ce{H2O}$ | $\ce{H2S}$ | $\ce{H2Se}$ | $\ce{H2Te}$ |
| | boils at, °C | 100.00 | −60.34 | −41.3 | −2.3 |
| | heat, kJ/mol | 40.66 | 18.67 | 19.3 | 23.2 |
| 17 | formula | $\ce{HF}$ | $\ce{HCl}$ | $\ce{HBr}$ | $\ce{HI}$ |
| | boils at, °C | 19.9 | −85.05 | −66.73 | −35.36 |
| | heat, kJ/mol | 7.5 | 16.2 | 17.61 | 19.77 |

**A second control.** The noble gases have no hydrogen at all. Argon boils at $-185.87$ °C, krypton at $-153.23$ °C and xenon at $-108.1$ °C [@rossini1952]. Neon boils at 27.10 K, which is $-246.05$ °C [@webbook2026].

**Your work.**

1. **Four rulers.** Plot the boiling point against the number of the period. For each group, lay a straight line through the points of periods 3, 4 and 5 and read it at period 2. The gap is the true value minus this guess. In a spreadsheet the function FORECAST does it.
2. **The controls.** Methane has no hydrogen bonds. How large is its gap? Do the same with neon, from argon, krypton and xenon. Do the two controls miss on the same side?
3. **Another ruler.** Nobody told you to use the period. Plot against the number of electrons instead: 10, 18, 36 and 54. Find all five gaps again. By how much does this choice move the gap of water?
4. **The fair gap.** Take the gap of methane away from the gaps of $\ce{NH3}$, $\ce{H2O}$ and $\ce{HF}$, once for each ruler. What happens to the quarrel between the two rulers?
5. **The heat.** Now do task 1 with the heat of boiling. In group 15 you have only two points for the line. Which molecule has a gap with the wrong sign?
6. **The price of one.** In water there are at most two hydrogen bonds for each molecule. How much of its heat gap belongs to one of them? Compare it with the upper limit of 25.5 kJ/mol in @sec:the-hydrogen-bond.
7. **The detective.** Divide each heat by the boiling point in kelvin. By @law:sti-boiling-trend you expect about 85 J/(mol K). One molecule falls far out of the row. What must be true of its vapour?

:::

## Compare

Finish your own work first. A small program found the numbers below from the same table.

**The gaps.** Here are the guesses and the gaps for both rulers, in degrees.

| | Guess, period | Gap | Guess, electrons | Gap |
| --- | --- | --- | --- | --- |
| $\ce{CH4}$ | −143.5 | −18 | −126.9 | −35 |
| Ne | −226.9 | −19 | −205.2 | −41 |
| $\ce{NH3}$ | −126.5 | +93 | −106.8 | +73 |
| $\ce{H2O}$ | −92.7 | +193 | −76.6 | +177 |
| $\ce{HF}$ | −112.1 | +132 | −98.3 | +118 |

The two controls miss by nearly the same amount, and on the same side. So the miss is no accident. A straight ruler guesses too high at the light end, since the true curve bends down there. The choice of the axis moves the gap of water by 16 degrees. For such a choice there is no right answer, and it is honest to say what it costs.

**The fair gap.** Take the miss of methane away, and the quarrel ends. Water has $192.7 + 18.0 = 210.7$ degrees with one ruler and $176.6 + 34.6 = 211.2$ with the other. For $\ce{NH3}$ you get 111 and 108, and for $\ce{HF}$ 150 and 153. @fig:sti-lab-four-rulers shows this in its left part. We do not know that the curves of the four groups bend alike, so this is an argument and not a measurement. But two rulers that disagreed by 14 to 20 degrees now agree to 3.

::: figure fig:sti-lab-four-rulers {fig=p1-14-lab-four-rulers width=1}
(a) The gaps at period 2, with two rulers. The two controls have no hydrogen bonds, and they lie below zero. (b) The heat of boiling, with a dashed line through the heavier molecules of groups 14, 16 and 17. $\ce{HF}$ falls below its line. Data from [@rossini1952] and, for neon, [@webbook2026].
:::

**The heat.** The gaps are $-0.4$ kJ/mol for $\ce{CH4}$, $+11.6$ for $\ce{NH3}$, $+24.8$ for $\ce{H2O}$ and $-6.7$ for $\ce{HF}$. This time methane lies nearly on its line, so for the heat the ruler is a good one.

**The price of one.** For water it is $24.8/2 = \qty{12.4}{kJ/mol}$, half of the upper limit. Both numbers have their reason. The upper limit gave the *whole* pull in ice to the hydrogen bonds. The ruler takes away all that a molecule like water would have without them. And in the hot liquid some hydrogen bonds are broken before the boiling begins. So a hydrogen bond in water is worth something between 12 and 25 kJ/mol, and the number depends on what you call the rest.

**The detective.** The ratios lie between 73 and 109 J/(mol K), but $\ce{HF}$ has 26. Its hydrogen bonds are strong, and still its heat is the smallest in the table. If each molecule went off by itself, all its hydrogen bonds would have to break. So they do not all break: many molecules leave the liquid still joined, as you saw in @sec:between-and-not-inside. One mole of $\ce{HF}$ then makes much less than one mole of free particles, and the heat for the rest is not paid at the boiling point. The boiling point shows the hydrogen bond of $\ce{HF}$, and the heat hides it. With one of the two columns only, you would have missed the story.

**What the table cannot tell.** The book gives no error for its values, and it warns that many digits do not mean a good value. They were chosen in about 1950. For $\ce{SbH3}$ it prints whole degrees. An error of one degree there moves the guess for $\ce{NH3}$ by less than a degree, so your gaps are safe from it. The weak point is the ruler and not the thermometer.

## Change one thing

- Leave out period 5 and draw each line through two points only. Which gaps change most? Do the controls still agree with each other?
- Take the logarithm of the kelvin temperature and draw the four lines again. What do the two controls say about this ruler?
- Suppose that somebody finds a gap of 25 degrees for a new substance and says that it has hydrogen bonds. Which question do you ask first?
