---
title: The emptying bottle
---

**Not yet tested by a person.** We planned this lab with a formula and a small program. Nobody has filled this bottle yet, so each time that we print here is invented.

## The question

Which order has a bottle with a hole? The derivation in @sec:fad-bottle says one half. It speaks of an ideal bottle. Yours is a real one.

Write this down before you start: the water falls from 16 to 8 cm in the time $T_1$, and from 8 to 4 cm in the time $T_2$. My guess for $T_2/T_1$ is ______, because ______.

::: lab lab:fad-emptying-bottle (The emptying bottle) {kind=home kit=kitchen,measuring adult=true materials="water"}

Water runs out of a small hole in a plastic bottle, and a phone films the level as it passes thirteen marks. You do this two times, from two heights.

::: safety {ghs=none}

- **An adult makes the hole, before the lab, with a drawing pin.** The bottle is empty and dry, its cap is on, and it lies on a board. The pin goes toward the board. The other hand holds the bottle at its neck and is never behind the place or beside it.
- **Never a hot nail, a drill, a knife or scissors.** A bottle slips, and a hot nail burns the hand and makes smoke.
- The adult counts the pins before and after, and puts them back into their box at once. If somebody has swallowed a pin, call the emergency number at once.
- **Which bottle:** an empty bottle of a drink, made of thin clear plastic. Never glass, and never a bottle that held a cleaner. No bottle with a sports cap, because a small child can swallow its parts.
- **The cap is off while the water runs.** Nobody squeezes the bottle.
- **Water on the floor is slippery.** Work in the sink, or in a wide basin on the floor of a bathroom. Wipe up drops at once. No socket, no cable and no device that is plugged in is near. The phone runs on its battery and stands where no water reaches it.
- **Not for drinking.** Nobody drinks from this bottle, not now and not later.
- **Safety glasses:** the adult puts them on before the pin goes in. Water from the tap needs none.
- **Under 14 years:** an adult stays with you. No child under six years and no animal is in the room.
- **A small child can drown in a few centimetres of water.** Somebody stays with the basin as long as there is water in it, also while the phone films. After the last run pour the water away at once, down the sink or on the plants. The bottle goes to the recycling.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** You need an empty bottle of 1.5 litres with a smooth, straight side. You need sticky tape, a ruler, a pen that writes on tape and a phone, and a plastic jug with water that stood in the room for an hour. You also need a sink or a wide basin that holds two litres and is longer than 25 cm, because the jet flies up to 15 cm.

**Before the lab.** The adult makes one hole, about 3 cm above the foot, where the side is straight. Then the adult dries the place and puts a piece of tape over the hole. Put a long strip of tape on the side of the bottle, a quarter of the way round from the hole, from bottom to top. Mark the height of the hole with 0, and then every centimetre up to 16. If your bottle has no straight side up to 16 cm, take the height that you have, and use a start, its half and its quarter. @fig:fad-lab-bottle-setting shows the marks.

::: figure fig:fad-lab-bottle-setting {fig=p4-02-lab-bottle-setting width=0.9}
The bottle in the basin. The marks count from the hole and not from the foot. The camera is at the height of the marks in the middle. It is drawn at one end here, but in the lab it stands in front of the long side of the basin and looks at the marks.
:::

**The first run.**

1. The bottle stands in the basin, upright, and its hole looks along the long side. The tape covers the hole. The water goes in up to 1 cm above the mark 16. The cap is off.
2. The phone stands in front of the long side of the basin and films the marks, with a clock in the picture or with the time of the film.
3. Pull the tape off the hole. The water runs.
4. Second zero is the moment when the level passes the mark 16. Write down the time at each mark down to 4. Read the lower edge of the curved surface, always in the same way.
5. Do not touch the bottle until the level has passed the mark 4. With a hole of 1 to 1.5 mm this takes between 10 and 20 minutes.

**The second run.** Dry the place, cover the hole, and fill the bottle to 1 cm above the mark 8. Now second zero is the mark 8. Write down the times to 4. This run asks a question of its own: does the water at 8 cm *know* that it has come from 16?

**The table.** The middle rows are our invented runs, with a hole of 1.2 mm.

| Mark, cm | 16 | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First run, s | 0 | 50 | 106 | 162 | 216 | 276 | 337 | 403 | 474 | 551 | 645 | 736 | 849 |
| Second run, s | | | | | | | | | 0 | 75 | 158 | 253 | 365 |
| Yours, s | | | | | | | | | | | | | |

:::

## The analysis

1. **Two times.** Take $T_1$ from 16 to 8 cm and $T_2$ from 8 to 4 cm. Compute the order with @eq:fad-order-from-halves. How well can you read a time? Say what this does to the order.
2. **Three views.** Draw $h$, $\sqrt{h}$ and $\ln h$ against the time. Lay a ruler on each. Which one is the straightest?
3. **The memory.** Lay the second run on the first, so that both are at 8 cm at the same moment. Do they agree?
4. **The end.** Extend the line of $\sqrt{h}$ down to zero. This gives the time $T$ at which an ideal bottle would be empty. What was the height at $T/2$? Is it a quarter?
5. **The hole.** From the slope of $\sqrt{h}$ you get $k$, and @eq:fad-bottle gives $f\,a$. You need the area $A$ of the bottle: measure around it with a strip of paper. How wide is your hole?

::: figure fig:fad-lab-example-heights {fig=p4-02-lab-example-heights width=1}
The invented first run in the three views, with a straight line through each. Below each view is what the line leaves over. Only the root comes close to a line, and even there the rest has a pattern.
:::

**What the invented set gives.** $T_1 = 474$ s and $T_2 = 375$ s, so the ratio is 0.79 and the order is 0.66. A mark can be read to about half a millimetre, and near 4 cm the level needs 6 s for that. So $T_1$ is good to about 1 percent and $T_2$ to 2, and the order to 0.03. The line for $h$ misses points by up to 7 percent of the range, the line for $\ln h$ by 4, and the line for $\sqrt{h}$ by 2. The two runs from 8 to 4 cm took 375 and 365 s. They differ by 3 percent, and a mark that one person reads two times can do this.

So it is not zero and not one. But it is not one half either, by five times the error. What did our formula forget?

## The skin of the jet {#sec:fad-skin}

Look at the hole. The water that comes out has a surface, and a surface pulls itself together (@def:sti-surface-tension in P1). In a thin jet this skin presses on the water inside, with $\gamma/R$ for a jet of the radius $R$. The push of the water above must first win against it.

How much is this? A hole of 1.2 mm makes a jet with a radius of about 0.47 mm. With $\gamma$ = 0.072 N/m the skin presses with 150 Pa. That is the push of 1.6 cm of water. So the bottle does not work with $h$. It works with $h - 1.6$ cm, and it stops when 1.6 cm are left and the jet falls apart into drops.

Try it: draw $\sqrt{h - 1.6}$ against the time. The rest of the line falls from 2 percent of the range to half a percent. Our program had this skin in it, so this is no discovery. Your bottle does not know our program. If *your* line gets better in the same way, you have found something.

| Hole, mm | The skin counts as, cm of water | $T_2/T_1$ | Order from the two times |
| --- | --- | --- | --- |
| 1.0 | 1.9 | 0.79 | 0.67 |
| 1.2 | 1.6 | 0.77 | 0.63 |
| 2.0 | 0.9 | 0.74 | 0.57 |
| very wide | 0 | 0.71 | 0.50 |

**What your data rule out.** Order zero needs $T_2/T_1 = 0.5$, and order one needs 1.0. If your ratio lies between 0.70 and 0.85, both are out.

**What they cannot tell.** They do not tell you *why* the order is what it is. A power of 0.35 fits our record better than the root does, with a rest of 1 percent. Would you print a law with a power of 0.35? The number is a sum of falling water and a skin. A smooth curve is polite to every formula that has a free number in it.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The water does not run, or it only drips.** The hole is too small or has a rag of plastic in it. Pour the water out, dry the bottle, and the adult pushes the pin through the same hole once more, in the same way as the first time. The adult counts the pins again.
- **The jet stops and starts.** The cap is on, or air bubbles sit at the hole. Take the cap off.
- **The jet runs down the side of the bottle.** The skin holds it. The level still counts. If it bothers you, begin higher.
- **The curve has a kink.** The side of the bottle is not straight there. Only marks where the bottle has the same width count. Leave the others out, and say so.

## Change one thing

- Begin at 12 cm. Before you start, say when the level will pass 6 cm. You have all that you need.
- Let another person read the same film. How large is the difference between two readers, in seconds?
- Let the first run go on to the mark 2. Now you have a third time, from 4 to 2 cm. Take the order from the last two times. If the skin is the cause, which way should the order go?
