---
title: Does a hurried drop weigh less?
---

**Not yet tested by a person.** We planned this lab on paper. No person has counted the drops yet, and each mass that we print here is simulated.

## The question

Let water drip slowly from the tip of a syringe, one drop in three seconds. Then let it drip fast, two drops in a second. Do the drops have the same mass?

You could argue for each answer. A slow drop has time to grow until it falls by its own weight. A fast one is pushed, so it may fall early, or more water may run into it while it falls. We do not tell you what we expect. The question is open for you until you have done it.

The gap will be small beside a drop, and many other things change during an hour: the light, your hand, the wetness of the tip. So you work in pairs, as in @sec:pairs. Write down your guess before you start: twenty slow drops weigh ______ g more or less than twenty fast ones, because ______.

::: lab lab:two-drops (Does a hurried drop weigh less?) {kind=home kit=kitchen,pharmacy,measuring materials="water, syringe 1 piece, coin 1 piece, safety-glasses 2 pieces"}

You weigh ten pairs. Each pair has twenty slow drops and twenty fast drops. Two people take about an hour: one pushes, and the other counts and watches the clock.

::: safety

Read this first. The lab uses only water, but water, a scale and a syringe can each cause trouble.

- **Wear:** safety glasses, you and everyone at the table, whenever the syringe is in use. A syringe that is pushed hard squirts.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep the small cap and the coin away from small children, because they can choke on them. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup with soap.
- **If something goes wrong:** when somebody chokes or has swallowed a part or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Syringe of 10 mL, without a needle | the seal moves evenly when you push it slowly |
| Scale | a step of 0.01 g; one with 0.1 g is too coarse here |
| Cup on the scale | light, and high enough that no drop jumps out |
| Glass with water | it has stood in the room for an hour |
| Clock that shows seconds, a coin | the coin decides the order in each pair |
| Paper, pencil | a table with ten rows: order, slow, fast, remarks |

Switch the scale on and wait five minutes. Practise both speeds over the glass until you can keep them. The tip stays at one height, a little below the rim of the cup, and it points straight down. It must not touch the cup.

**One half of a pair.** @fig:two-lab-drops has the picture.

1. Let one drop fall into the glass, so that the tip is wet and full. Set the scale with the cup to zero.
2. Start the clock and drip twenty drops into the cup. For a slow half, one drop falls each three seconds. For a fast half, two drops fall each second, and then you wait.
3. When the clock shows 60 seconds, read the scale and write all its digits down.

A slow half and a fast half both last a minute. So the same time is there for water to dry up from the cup, and this error drops out of the pair.

::: figure fig:two-lab-drops {fig=f3-08-lab-drops width=1}
The lab. Left: the syringe over the cup. Right: the two halves of a pair in time. Each short line is a drop, and the scale is read after 60 seconds both times.
:::

**Ten pairs.** Throw the coin before each pair: heads, the slow half comes first. Do the second half right after the first. Fill the syringe between two pairs and never inside one.

**The rule for a bad half.** When the water runs as a thread, or the count is lost, write that into the row and do the whole pair again. Decide this at once, before you read the scale. A half with a strange mass and no such event stays in the table.

Do not compute anything before pair 10. Then stop, whatever the numbers say (@sec:two-until-it-works).

:::

## What you see, what the particles do, what the symbols say

**You see:** twenty drops weigh about a gram, and the last digit jumps from pair to pair.

**The particles:** in our simulation a drop has 0.055 g, and that is $1.8\times10^{21}$ molecules. Water molecules pull at each other. At the surface of the drop this makes a skin that carries the water below the tip. The drop grows until its weight is more than the skin can hold. Then a neck forms and breaks, and a part of the water stays at the tip. How much stays can depend on how fast water flows in while the neck breaks. This is what you test.

**The symbols:** let $d_i$ be the slow half minus the fast half in pair $i$. A habit that both halves share, such as a tip that is a little tilted, drops out of $d_i$ (@eq:two-pairs). What you want is the mean of the ten $d_i$ and its uncertainty
$$ u = \frac{s_\mathrm{diff}}{\sqrt{10}}. $$ {#eq:two-drops-uncertainty}

## The analysis

1. **The pairs.** Draw each pair as two dots with a line between them, as on the left of @fig:two-lab-drops-result. Do most of the lines go the same way?
2. **The differences.** Compute the ten $d_i$, always slow minus fast, with their signs. Find their mean, $s_\mathrm{diff}$ and $u$.
3. **The range.** For nine degrees of freedom $t_{95} = 2.26$. Write down the mean $\pm\ 2.26\,u$, and divide by 20 to have it for one drop.
4. **The chance.** Compute $t$ and look for it in the row for 9 of the table in @sec:two-t-to-chance.
5. **What could you have seen?** With this scatter, ten pairs find a gap of about $2.8\,u$ in 80 of 100 cases (@sec:two-three-numbers). If you found nothing, write this number next to the "nothing".

::: figure fig:two-lab-drops-result {fig=f3-08-lab-drops-result width=1}
A simulated result. Left: ten pairs, each a slow half and a fast half. Right: the ten differences, with their mean and its range for 95 percent.
:::

In our game the computer gave the slow drops a true lead of 0.020 g for twenty. We chose this number, so it says nothing about water. The ten pairs of @fig:two-lab-drops-result are, in grams:

| Pair | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Slow | 1.06 | 1.15 | 1.07 | 1.08 | 1.09 | 1.13 | 1.17 | 1.11 | 1.08 | 1.07 |
| Fast | 1.06 | 1.13 | 1.10 | 1.03 | 1.04 | 1.11 | 1.16 | 1.08 | 1.02 | 1.06 |

| | Simulated | Yours |
| --- | --- | --- |
| Mean difference, g | 0.022 | |
| $s_\mathrm{diff}$, g | 0.027 | |
| $u$, g | 0.0085 | |
| $t$ | 2.6 | |
| $P$ | between 0.05 and 0.02 | |
| Range for 95 percent, g | 0.003 to 0.041 | |
| Gap found in 80 of 100 cases, g | 0.024 | |

The pairs find the gap, and the range holds the true 0.020 g. If you forget the pairs and test two groups of ten, $t$ is only 1.2. We played the same game 2000 times. In about three of four games the pairs found the gap, and in the others they missed it. So one hour of drops can fail, even when the gap is there.

And a warning about words. If you find a gap, you know that slow and fast drops of *your* tip differ at *your* two speeds. It could be the speed, and it could be that you hold the syringe in another way when you push fast.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **One difference is about 0.05 g off.** This is the mass of a whole drop, so somebody may have counted 19 or 21. You cannot repair it afterwards. Next time make a dot on paper for each drop.
- **Every slow half is much too light.** Some scales take a slow change near zero for a drift and pull it back to zero. To test this, put a coin into the cup, do not set the scale to zero, and take the reading after the drops minus the one before them.
- **All differences are 0.0 or 0.1 g.** The step of the scale is too coarse. Take 100 drops for a half, and give each half five minutes.
- **The scale switches itself off.** Many do this after some minutes without a touch. Read quickly after the 60 seconds, and look into its manual for a way to keep it on.

## Change one thing

The safety box holds for these too.

- Plan before you repeat: how many pairs would you need with your $s_\mathrm{diff}$ to see half of your gap? Use @eq:two-plan-pairs.
- Let the second person push. Is the gap the same? Now you compare two gaps, and each has its own $u$.
- Do ten pairs in which both halves are slow. What should the mean difference be? This tells you if your way of working makes gaps by itself, as in the ten empty gaps of @xp:two-empty-gaps.
