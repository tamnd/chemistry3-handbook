---
title: Twenty fills of a syringe
---

**Not yet tested by a person.** We planned this lab on paper. No person has done the twenty fills yet, and each mass that we print here is simulated.

## The question

A syringe has a mark at 10 mL. You fill it to the mark, empty it, and fill it again. How much water comes out each time? The mark does not move, so the differences are the work of your hand, your eye and the last drop.

Write down your guess before you start: my fills will lie typically ______ g from their mean, because ______.

::: lab lab:sca-twenty-fills (Twenty fills of a syringe) {kind=home kit=kitchen,pharmacy,measuring materials="water, syringe 1 piece, safety-glasses 2 pieces, measuring-jug 1 piece"}

You weigh 20 fills one by one. A second person then does ten fills with the same syringe. It takes less than an hour.

::: safety

Read this first. The lab uses only water, but water, a scale and a syringe can each cause trouble.

- **Wear:** safety glasses, both of you, because a syringe that is pushed hard squirts, and its tip points up in the first step.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children, because they can choke on it. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup with soap.
- **If something goes wrong:** when somebody chokes or has swallowed a part or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Syringe of 10 mL, without a needle | marks at each 0.2 or 0.5 mL |
| Scale | a step of 0.01 g or 0.1 g |
| Cup on the scale | light, and wide enough for the drops |
| Glass with water | it has stood in the room for an hour |
| Dry teaspoon, paper towel, pencil | the spoon tests the scale |

Your scale shows whole grams only? Then take a measuring jug in place of the syringe and fill it to its mark of 100 mL. The question stays the same, and only the numbers grow.

**The scale first.** Switch the scale on and wait five minutes. Put the dry teaspoon on it, read, and take it off. Do this ten times. The standard deviation $s_\mathrm{b}$ of the ten readings belongs to the scale and not to your hand.

@fig:sca-lab-syringe has the three steps of one fill.

::: figure fig:sca-lab-syringe {fig=f3-03-lab-syringe width=1}
One fill in three steps, on one scale. Left and middle: the tip points up, so that the air leaves first. Right: the tip points into the cup and does not touch the water.
:::

The three steps of one fill:

1. Draw water in past the mark. Turn the tip up, and tap the barrel until the air is at the tip.
2. Hold the syringe over the glass and push slowly until the seal stands at 10 mL. Hold your eye at the height of the mark, and read where @fig:sca-lab-mark tells you.
3. Set the scale with the cup to zero. Empty the syringe into the cup in one steady push. Read the display and write down all its digits.

Do this 20 times. Empty the cup when it is half full. Every fill counts, also one that you do not like. When a drop falls beside the cup, write that next to the number, and do not cross the number out. Do not compute anything before number 20, because a hand that knows the mean starts to aim at it.

**The second person** did not see your numbers. They read these three steps and do ten fills.

::: figure fig:sca-lab-mark {fig=f3-03-lab-mark width=0.8}
Where to read. The edge of the seal that touches the water counts, here at 10 mL. An eye that is too high looks at the scale along a slanted line and reads another number.
:::

:::

## What you see, what the particles do, what the symbols say

**You see:** the display ends in other digits each time, although you did the same thing.

**The particles:** 10 g of water are about $3.3\times10^{23}$ molecules. If your fills scatter by 0.1 g, the number changes by about $3\times10^{21}$ molecules from one fill to the next. A small drop at the tip has more than $10^{21}$. No hand counts molecules, and two fills never have the same number of them.

**The symbols:** you know them all by now. The scatter of the display has a part from the hand, $s_\mathrm{h}$, and a part from the scale. The two do not know of each other, so their squares add as in @eq:sca-squares-add:

$$ s^2 = s_\mathrm{h}^2 + s_\mathrm{b}^2. $$ {#eq:sca-hand-and-scale}

@fig:sca-lab-three-views has the three together.

::: figure fig:sca-lab-three-views {fig=f3-03-lab-three-views width=1}
Three views of the scatter of the fills. A drop of 0.05 g has about $1.7\times10^{21}$ molecules. With a hand that scatters by 0.10 g and a scale that scatters by 0.03 g, the display scatters by 0.104 g, so nearly all of it comes from the hand. The numbers are examples and not results.
:::

## The analysis

We foretell a mean near 10.0 g and an $s$ between 0.05 and 0.15 g. The second number is a guess from marks that are 0.2 mL apart. If you find 0.3 g, your number counts and our guess was wrong.

1. **The crowd.** Draw a histogram of the 20 masses with bins of 0.05 g, or of 0.1 g if this is the step of your scale. Is there one hill? Does one fill stand apart, and what did you write beside it?
2. **Mean and scatter.** Compute $\bar{x}$ and $s$. By @eq:sca-s-of-s an $s$ from 20 readings is uncertain by $1/\sqrt{38}$, or 16 percent. Do not give it more digits than that allows.
3. **The hand without the scale.** Take $s_\mathrm{b}$ out with @eq:sca-hand-and-scale. Often this changes little. A scale with steps of 0.1 g scatters by about 0.03 g from its steps, as you can show with @exr:sca-digits.
4. **The law of the mean.** Cut the 20 fills into five groups of four, in the order in which you did them. Compute the five means and their standard deviation. The law foretells $s/2$. Five means give a standard deviation that is uncertain by a third, so 0.06 in place of 0.05 is no contradiction.
5. **Two people.** How far apart are the two means? The difference scatters by
$$ u = \sqrt{\frac{s_1^2}{20} + \frac{s_2^2}{10}}, $$
with $s_1$ and $s_2$ for the two people. A difference of $1\,u$ is what chance gives. Do you find more than $3\,u$?

@fig:sca-lab-result shows how it can look. The program gave the first person a true mean of 9.98 g, the second 10.12 g, and both the same scatter of 0.10 g.

::: figure fig:sca-lab-result {fig=f3-03-lab-result width=0.85}
A simulated result, with a fixed start of the random numbers. Upper row: 20 fills of one person, rounded to 0.02 g for the drawing. Middle row: their means of four. Lower row: ten fills of a second person. Short red lines: the means of the rows.
:::

| | Simulated | Yours |
| --- | --- | --- |
| Mean of 20 fills, g | 9.98 | |
| $s$ of 20 fills, g | 0.097 | |
| Scatter of the five means, g | 0.063 | |
| $s/2$, g | 0.049 | |
| Mean of the second person, g | 10.15 | |
| $s$ of the second person, g | 0.069 | |
| Difference of the two means, g | 0.17 | |
| $u$ of the difference, g | 0.031 | |

In this simulation the difference is more than five times $u$. More fills would not have closed the gap. If you find such a gap, look at how each of you reads. One may take the upper edge of the seal and the other a line a little below, twenty times and ten times in the same way. Then you have made the shared push of @sec:sca-shared-push yourselves.

Which of the two is right? Twenty fills cannot say, and a third person cannot either. The marks of the syringe can be wrong too, and then both are. Keep the syringe and your numbers for Chapter 4.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **All 20 masses are the same.** The step of the scale is larger than your scatter. Take the jug of 100 mL.
- **The masses climb or fall from the first to the last.** Plot them against their number. The scale was still warming up, or your hand was learning. The law of the mean does not hold for such a list.
- **$s$ is above 0.3 g.** Air was left in the barrel, or the last drop sometimes fell and sometimes stayed. Look at the tip after each push.
- **The display runs while you read.** The scale stands in a draught, or the cup touches something.

## Change one thing

- Touch the inside of the cup with the tip after each push, so that the last drop always goes in. Which changes, the mean, the scatter or both?
- Fill to 2 mL and not to 10 mL. Does $s$ get five times smaller, or does it stay? What does this say about its cause?
- Make each 10 mL from two fills of 5 mL. Foretell the scatter first.
