---
title: A thumb and a cup
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the numbers that we print here are simulated.

## The question

How good is a unit that you make yourself? Your thumb is about as good as any other thing for measuring a table, for it has a width and you always have it with you. But another person has another thumb. Can two people with two private units come to one length?

Write down your guess before you start: when both of us have changed our results into centimetres, they will differ by ______ percent, because ______.

::: lab lab:usi-own-units (A thumb and a cup) {kind=home kit=kitchen,measuring materials="water"}

Two people need about 40 minutes. Each of you works with your own thumb and your own cup.

::: safety

Read this first. The lab needs nothing but a table, tap water and a scale, but a few things still need care.

- **Wear:** nothing special. There is nothing here that can splash into an eye, so safety glasses can stay in the box. If you have long sleeves, turn them up.
- **The water:** only cold water from the tap. Wipe up drops on the floor at once, because a wet floor is slippery.
- **The pot:** it stands empty and cold in the sink or on a firm table before you begin, and never on the stove. Full of water it is heavy. So nobody carries it when it is full; scoop most of the water out with a cup, and then tip out the rest.
- **The cups:** take cups of plastic or of thick china. Do not use one with a crack.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** the water is clean tap water. Give it to a plant or pour it into the sink.
- **If something goes wrong:** when a child has swallowed a battery, call the emergency number of your country at once. Write it here before you start: ______

:::

**On the table.** Two different cups, a large pot, a kitchen scale with steps of 1 g, a ruler of 30 cm with millimetres, a long tape if you have one, a dry cloth. Paper and a pencil for each person.

**Part one, the table in thumbs.**

1. Put your thumb flat at the edge of the table, across the way that you measure. Put the other thumb close beside it, then the first one beside the second, and go on to the far end. Count aloud. Guess the last piece in tenths of a thumb.
2. Do this three times. The other person then does it three times. Each of you writes on your own paper, and nobody says a result.

**Part two, the thumb in millimetres.** Now fix your unit, in two ways (@fig:usi-lab-setup).

3. *One thumb.* Press one thumb beside the ruler, at the zero mark, and read its width to a millimetre.
4. *Ten thumbs.* Begin at the zero mark, walk ten thumb widths along the ruler, and read the end to a millimetre. Divide by ten.

**Part three, the pot in cups.**

5. Put the pot where it can stay. Fill it with water from your cup, always to the same line on the cup, until the water is two fingers below the rim. Count the cups, and guess the last one in tenths.
6. Weigh your cup, first empty and dry, and then filled to your line. Dry its outside each time. Fill and weigh it three times.
7. Empty the pot as the safety box says. The other person repeats steps 5 and 6 with their own cup, up to the same height in the pot.

:::

::: figure fig:usi-lab-setup {fig=f3-02-lab-setup width=1}
Two ways to fix a unit. (a) Ten thumb widths along a ruler. (b) A cup on the scale, empty and then full. The difference is the mass of the water. The numbers are those of person A in our simulated run.
:::

## What you see, what the particles do, what the symbols say

**You see:** two people measure one table, and one gets 59 and the other 67. Neither has counted wrong.

**The particles:** nobody has counted atoms, but you could. A thumb is about 70 million atoms wide. The table is a fixed number of atoms, and your count and mine cut the same row into larger or smaller pieces.

**The symbols:** the length is a number times a unit, $\ell = n_\mathrm{A} \times d_\mathrm{A} = n_\mathrm{B} \times d_\mathrm{B}$. The person with the smaller thumb $d$ needs the larger number $n$. The product stays.

## The analysis

1. **In thumbs.** Compute the mean of your three counts. By how many percent do you two differ?
2. **In centimetres, first way.** Multiply your mean by the width of your *one* thumb. How far apart are you now?
3. **In centimetres, second way.** Multiply the same mean by a tenth of the *ten* thumbs. Compare again. Which way brings you closer together? Then measure the table with the tape.
4. **The pot.** The mass of the water in your cup is full minus empty. To get millilitres, divide by the density, 0.998 g/mL at 20 °C. This is a factor of the second sort (@sec:usi-two-sorts). Multiply by the number of cups.

| | Simulated, A | Simulated, B | Yours, A | Yours, B |
| ----------------------------- | ------- | ------- | ----- | ----- |
| Table, three counts, thumbs | 59.0, 59.2, 58.8 | 67.1, 67.1, 66.6 | | |
| One thumb, mm | 20 | 16 | | |
| Ten thumbs, mm | 201 | 180 | | |
| Table by one thumb, cm | 118.0 | 107.1 | | |
| Table by ten thumbs, cm | 118.6 | 120.5 | | |
| Pot, cups | 11.8 | 8.7 | | |
| Water in one cup, g | 230 | 314 | | |
| Pot, mL | 2720 | 2740 | | |

@fig:usi-lab-two-people has the table of this run in three stages. In the program the table was 120.0 cm long, the thumbs had 20.4 and 17.9 mm, and a thumb came out wider or narrower by typically 0.7 mm each time. The pot took 2750 mL.

Now look at the counts of B in our run. The three of them agree to half a thumb, which is less than one percent. And yet the length by one thumb is wrong by 13 cm! The counting was good, and the *unit* was bad. B pressed the thumb once and read 16 mm. (Such an unlucky reading is rare. The program gives it to a person with this thumb about 2 times in 100.) That one slip then went into each of the 67 thumbs, always in the same direction.

@fig:usi-chain-of-steps shows the difference between the two sorts of error. When each step is a little too long or too short by chance, the errors partly cancel, and after $n$ steps the end is off by about $\sqrt{n}$ steps' worth. When the unit is wrong, nothing cancels, and the error is $n$ times as large. For 59 thumbs of A the first sort gives $\sqrt{59}\times0.7 = 5$ mm. The second sort gives 24 mm already when the unit is wrong by 0.4 mm.

::: figure fig:usi-chain-of-steps {fig=f3-02-chain-of-steps width=0.85}
How far the end of a chain of thumbs is off. Grey: twenty simulated chains with the right unit and a chance error of 0.7 mm in each step. Red-brown: a unit that is 0.4 mm too wide. Chance grows slowly, and a wrong unit grows with each step.
:::

::: figure fig:usi-lab-two-people {fig=f3-02-lab-two-people width=1}
The simulated table in three stages. (a) In thumbs the two people disagree. (b) In centimetres, with the unit from one thumb. (c) In centimetres, with the unit from ten thumbs. The dashed line is the length that the program used.
:::

So a private unit is as good as its link to a common one. That link deserves as much work as the measurement itself. The kilogram in its vault was in the same place for all the scales of the world, and so were the pounds in a litre for the aircraft.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **Your three counts differ by more than two thumbs.** The thumbs leave gaps, or they lie on each other. Mark the end of each tenth thumb with a pencil on a strip of paper.
- **After the second way you still differ by more than three percent.** One of you measured the table with the flat thumb and the ruler with the tip. The unit has to be used in the same way when you fix it and when you work with it.
- **The two volumes of the pot do not fit.** Did both of you stop at the same height? Put a strip of tape on the inside as a mark.
- **The scale goes back to zero by itself, or shows a minus sign.** Look if the pan is wet, wipe it, and begin with the empty cup again.

## Change one thing

- Fix the thumb with 5 or with 14 widths, as many as the ruler allows. From which number on is one more thumb no longer worth the trouble?
- Let person A measure the table in the thumb of *B*, by asking B to lay the thumbs. Does the count of B come out again?
- Measure the table in a unit that is long, a rolled newspaper for example. Is the result better or worse than with the thumb? What has become better, and what worse?
