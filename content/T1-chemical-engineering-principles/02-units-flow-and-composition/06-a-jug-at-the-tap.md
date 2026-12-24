---
title: A jug at the tap
---

**Not yet tested by a person.** We planned this lab on paper. No person has held the jug yet, and the readings that we print here are invented by a computer.

## The question {#sec:ucf-jug-at-the-tap}

How well can you measure a flow with a jug and a clock? And if you hold the jug under the tap for twice the time, how much better does it get? Write down your guess: my ten flows will differ from their mean by about ______ percent.

::: lab lab:ucf-tap (How sure is the flow of a tap?) {kind=home kit=kitchen,measuring materials="water, measuring-jug 1 piece"}

You fill a jug twenty times at one setting of the cold tap, and you look at how much your results differ. It takes about 40 minutes.

::: safety

Read this first. The lab uses only cold water, but water on the floor, a bucket and a phone at a basin can each cause trouble.

- **The water:** cold water only.
- **The jug:** take one of plastic, because wet hands drop things and broken glass cuts.
- **Eyes:** cold water needs no safety glasses, because nothing burns, breaks or flies.
- **The phone:** it lies away from the basin and is not on a cable.
- **The basin:** its drain is open the whole time.
- **The floor:** spilled water on the floor is wiped up at once, because a wet floor is slippery.
- **The bucket:** it holds at most 5 L, never stands where a small child can reach it, and is emptied at once onto the plants or into the sink, because a small child can drown in a few centimetres of water.
- **Who is there:** no child under six years is in the room.
- **Throw away:** the water goes onto the plants or into the sink.
- **If something goes wrong:** call the emergency number of your country. Write it here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Measuring jug of plastic | 1 L, with a line for each 50 mL or finer |
| Phone with a stopwatch | on a dry place, an arm's length from the basin |
| Small bucket | it holds 5 L or less |
| Dry cloth | for the floor and for your hands |
| Paper and pencil | a table with three columns: time, volume, flow |

::: figure fig:ucf-lab-jug-at-the-tap {fig=t1-02-lab-jug-at-the-tap width=1}
The places. The jug is under the tap, the phone lies on a dry place, and the bucket stands beside you and not behind you.
:::

**Ten short runs.**

1. Open the cold tap until a jug of 1 L would fill in about 15 seconds. From now on nobody touches the tap.
2. Say "now", push the jug under the water and start the stopwatch at the same moment. A helper at the phone makes this easier.
3. After 5 seconds pull the jug away. Put it on the table and read it at the height of your eye.
4. Write down the volume. Empty the jug into the bucket.
5. Do this ten times. Then empty the bucket at once.

**Ten long runs.**

6. Do the same with 10 seconds. After five runs the bucket has about 3 L in it. Empty it, and do the other five.
7. Now close the tap.

**A drip.**

8. If you have a tap that drips, put the empty jug under it. Write down how long it takes until the water reaches the first line. You need not stand beside it, but the jug stays in the basin.

:::

## What you see, what the particles do, what the symbols say

**You see:** the water runs without a change, and still no two jugs are equal.

**The particles:** in each second about three moles of water leave the tap. They do not know that you are measuring. The differences come from your hand, your eye and the clock.

**The symbols:** you divide a volume by a time, $\dot V = V/t$. Your finger is late, and your eye misses the line a little. An error of 0.15 s in the time changes the volume by the water that runs in 0.15 s, for a short run and for a long run alike. In the long run it is the same error in a number that is twice as large.

## The analysis

1. Divide each volume by its time. Write all flows in L/min.
2. Take the mean of the ten short runs and the mean of the ten long runs.
3. Find the spread, the standard deviation $s$, for each ten. Volume F3 shows how, in its Chapter 3. If you do not know it, take the largest minus the smallest number and divide by three. That is close enough for ten readings.
4. Draw the flows as points over a ruler, as in @fig:ucf-lab-spread-of-flows.

::: figure fig:ucf-lab-spread-of-flows {fig=t1-02-lab-spread-of-flows width=1}
Invented readings, made by a computer with a fixed start of its random numbers. Each point is one jug. The triangles are the means. The long runs lie closer together.
:::

| | Invented | Yours |
| --- | --- | --- |
| Short runs, 5 s: mean, L/min | 3.60 | |
| Short runs: spread $s$, L/min | 0.16 | |
| Short runs: $s$ in percent of the mean | 4.4 | |
| Long runs, 10 s: mean, L/min | 3.59 | |
| Long runs: spread $s$, L/min | 0.07 | |
| Long runs: $s$ in percent of the mean | 2.0 | |

The two means agree, because the tap was the same. The spread is about half as large for twice the time. This is what the symbols said: the finger and the eye are as bad as before, but their error is shared by more water. With ten readings the spread itself is uncertain by about a quarter, so your ratio may well be 1.5 or 3.

**The drip.** Say the jug reached the line for 50 mL after 17 minutes. That is 2.9 mL in a minute. A year has 525,600 minutes, so
$$ \qty{2.9}{mL/min} \times \qty{525600}{min} = \qty{1.5e6}{mL} , $$
about 1500 L in a year, ten full bath tubs. Compute yours, and tell somebody who can repair it.

**What you cannot see.** A jug whose lines are wrong gives a wrong flow each time, and by the same share. Twenty runs do not show this, because they all agree with each other. How would you find out?

## It did not work?

- *The flow falls from run to run.* Somebody else in the house has opened a tap, or yours moved. Use the runs before that moment only.
- *The jug runs over.* Close the tap a little and begin again. All twenty runs need the same setting.
- *Water jumps out of the jug.* Hold it at an angle, so that the water meets the wall and not the bottom.
- *The long runs spread more than the short ones.* Look for a single jug that is far away from the others. Was it read in a hurry? Write down that you doubt it, and do not cross it out.

## Change one thing

- Let a helper say "now" and "stop" while you hold the jug. Does the spread change?
- Turn the task round: fill to the line for 500 mL and read the *clock*. Which way is better for you?
