---
title: Which one is the pass?
---

**A lab with stored numbers.** You need a pencil and a calculator. It takes about 40 minutes. No person has tried it for us yet.

## The question

Four calculations have ended, and each of them says "settled". Which of the four shapes is a pass, and of what? You get only what the program printed.

::: lab lab:sad-which-is-the-pass (Four printed sheets) {kind=data data=ammonia-turn}

Nothing in this lab is mixed or heated. The numbers are from our own runs, by B3LYP-D4 with def2-TZVP for the ammonia sheets and def2-SVP for the others. They stand in the folder `ammonia-turn` of Q2.

**Sheet 1.** $\ce{NH3}$. Largest slope left: {{SLOPE_1}} $E_\mathrm{h}$/bohr.

{{WAVES_1}}

**Sheet 2.** $\ce{NH3}$. Largest slope left: {{SLOPE_2}} $E_\mathrm{h}$/bohr.

{{WAVES_2}}

In the motion of the first wave each hydrogen atom goes down by 1.00, and the nitrogen atom goes up by 0.22.

**Sheet 3.** $\ce{C2H6}$. Largest slope left: {{SLOPE_3}} $E_\mathrm{h}$/bohr. The six lowest of 18 waves:

{{WAVES_3}}

In the motion of the first wave the three hydrogen atoms of one end go round the C-C line to the right, and the three of the other end go to the left. The carbon atoms stand still.

**Sheet 4.** $\ce{C3H8}$. Largest slope left: {{SLOPE_4}} $E_\mathrm{h}$/bohr. The six lowest of 27 waves:

{{WAVES_4}}

In the motion of the first wave {{MOTION_4A}} In the motion of the second wave {{MOTION_4B}}

**Your work.**

1. Guess first. All four have settled. How many of them, do you think, are shapes that you can find in a flask?
2. For each sheet count the waves with an i. Write "valley", "pass" or "neither".
3. Are the lists complete? Compute $3N - 6$ for each molecule and compare.
4. For each pass say what the atoms do. Which change is it the pass of?
5. In both motions of sheet 4 the two ends turn at the same time. How can you mix the two motions, so that only *one* end turns? Follow the mixture until this end is staggered. How many waves with an i do you expect there?
6. Which of the three proofs of @law:sad-three-proofs have you now for sheet 2? Which one is still missing, and how would you get it? For ammonia there is a shortcut. Find it.
7. A friend sends you sheet 4 and writes, "The transition state for the turn in propane. Barrier as computed." Write him two friendly sentences.

:::

## Compare

Do your own work first. These are our answers.

| Sheet | Shape | Waves with an i | What it is |
| --- | --- | ---: | --- |
| 1 | ammonia, bent | 0 | valley |
| 2 | ammonia, flat | 1 | pass of the umbrella turn |
| 3 | ethane, eclipsed | 1 | pass of the turn about C-C |
| 4 | propane, both ends eclipsed | 2 | neither |

*Only one of four is a molecule in a flask.* "Settled" means that the slopes are small. On sheets 2 and 3 they are as small as on sheet 1. On sheet 4 the slope is larger, and it is still 150 times below the mark of 0.00045 that you know from @sec:min-when-to-stop. The word says nothing about up and down.

*The lists.* Ammonia needs 6, ethane 18 and propane 27. For sheets 3 and 4 you see only the six lowest, and that is enough: they are sorted, so an i can only stand at the front.

*Going on from sheet 4.* Take both motions in equal parts. At one end the two turns go the same way and add up, and at the other end they go against each other and cancel. So one end turns and the other one stays. After 60° the first end is staggered, and the other one still stands eclipsed. That shape should have one wave with an i, and it is the pass that a propane molecule uses when it turns one end. The shape of sheet 4 is higher, because both ends stand badly at the same time. A molecule that turns one end after the other never has to go there. We have not computed the shape with one end turned, so this is a forecast. If you have a program, test it.

*The three proofs for sheet 2.* You have the list and the motion. The way down is missing. The shortcut is the mirror. The two sides of flat ammonia are mirror images, so the two ways down are mirror images too. If one of them ends in the usual bent shape, the other one ends in its mirror image. One walk gives you both proofs, and @fig:sad-flat-start shows such a walk.

*The letter to the friend.* For example: "Your list has two waves with an i, so this is a hilltop and not a pass. Turn one of the two ends by a little, start again, and you will find a lower place with a single one."

*What this lab cannot show.* You have judged four sheets, and somebody had chosen them for you. In a real search the hard part comes before: to get a sheet that is worth judging.
