---
title: The leaking bottle
---

Can a level stand still while the water runs? You have seen it in a drawing (@fig:tim-crossing-of-in-and-out). Now you see it in a bottle.

**Not yet tested by a person.** We planned this lab with a formula and a small program. Nobody has filled this bottle for us yet.

## The lab {#sec:tim-lab}

**The question.** A bottle with four small holes stands under a thin stream. Where does the level come to rest, and where does it rest when you double the stream? Write your guess here before you start: *twice the stream, ______ times the level.*

::: lab lab:tim-leaking-bottle (A level that stands still) {kind=home kit=kitchen,measuring adult=true materials="drink-bottle 1 piece, drawing-pin 1 piece, water, measuring-jug 1 piece"}

A bottle has a leak near its foot, and a thin stream from the cold tap runs in at the top. You measure four streams, and for each one you mark where the level rests. It takes about an hour.

::: safety {ghs=none}

Read this first, together with an adult. The adult stays from the first step to the last one.

- **Before you begin:** write here the emergency number and the number of the poison centre of your country: ______
- **An adult makes the holes, before the lab, with a drawing pin,** and wears safety glasses for this. The bottle is empty and dry, its cap is on, and it lies on a board. The pin goes toward the board. The other hand holds the bottle at its neck and is never behind the place or beside it.
- **Never a hot nail, a drill, a knife or scissors.** A bottle slips, and a hot nail burns the hand and makes smoke.
- **The adult counts the pins** before and after, and puts them back into their box at once. If somebody has swallowed a pin, call the emergency number at once.
- **Which bottle:** thin clear plastic, 1.5 L at most, and it held a drink and nothing else before. Never glass, never a bottle that held a cleaner. No sports cap, because a small child can swallow its parts.
- **The cap is off while the water runs.** Nobody squeezes the bottle.
- **Cold water only.** The bottle stands in the sink, or in a basin in the sink, and the drain is open.
- **Nobody leaves the running tap.** A blocked drain floods a kitchen. When you go, the tap is closed.
- **Water on the floor is slippery.** Wipe up drops at once. No socket, no cable and no device that is plugged in is near. A phone runs on its battery and stands where no water reaches it.
- **A small child can drown in a few centimetres of water.** No child under six years and no animal is in the room. The sink and the basin are emptied at once at the end.
- **Not for drinking.** Nobody drinks from this bottle, not now and not later. The water goes down the sink or on the plants, and the bottle goes to the recycling.

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Bottle | the side is straight and smooth for at least 20 cm |
| Measuring jug | it shows 100 mL, or finer |
| Clock with seconds | the one in the phone is good |
| Sticky tape, ruler, pen | the pen must write on wet tape |

**Before the lab.** The adult makes four holes in a row round the bottle, all at the same height, about 3 cm above the foot. Put a long strip of tape on the side, from the holes to the top. Mark the height of the holes with 0, and then each centimetre. @fig:tim-lab-leaking-bottle shows the bottle in its place.

::: figure fig:tim-lab-leaking-bottle {fig=t1-10-lab-leaking-bottle width=1}
The bottle in the sink. The stream is thin and runs in at the top. The marks count from the holes and not from the foot.
:::

**The first stream.**

1. Set the cold tap to a thin stream, thinner than a pencil. From now on nobody touches the tap until step 4.
2. Hold the jug into the stream for 30 seconds. Read the jug and divide by 30. This is the stream in mL/s, as in @lab:ucf-tap. A good first value is 2 to 2.5 mL/s, so 60 to 75 mL in the jug. If you have much more or less, set the tap again.
3. Now the bottle stands under the stream, with its cap off. Write down the level every minute. When it has not moved for three minutes, it is at rest. Mark it on the tape.
4. *Measure the stream once more* with the jug. If it differs by more than a tenth, take the mean, and say so.

**Three more streams.** Do steps 1 to 4 again with about 3, about 4 and about 4.5 mL/s. You do not have to begin with an empty bottle each time. It is quicker if you go on from the last level. Does it matter where you begin?

| Stream, mL/s | Our model, cm | Yours: stream, mL/s | Yours: level, cm |
| ---: | ---: | --- | --- |
| 2.2 | 4.8 | | |
| 3.0 | 7.5 | | |
| 3.8 | 11.1 | | |
| 4.4 | 14.3 | | |

The numbers of the model are *calculated*, for four holes of 1.2 mm. Nobody has measured them. Your pin makes other holes, so your levels will be others, too. If the bottle fills to the top, your stream is too strong for your holes.

:::

## What you see, what happens, what the symbols say

**You see:** the level climbs, slower and slower, and then it stands. The water runs on as before.

**What happens:** each centimetre more of water pushes harder on the holes. The jets fly further. At one level the four jets together carry away just what the tap brings.

**The symbols:** $\mathrm{d}V/\mathrm{d}t = \dot V_\mathrm{in} - \dot V_\mathrm{out}(h) = 0$, and this is one equation for one unknown, the level.

::: figure fig:tim-lab-levels {fig=t1-10-lab-levels width=1}
The levels of our model against the stream. These are calculated points and not measured ones. The empty circles are for your own four points.
:::

## The analysis

1. *Draw your four points* into @fig:tim-lab-levels, or on paper of your own. Do they lie on a straight line through zero?
2. *Twice the stream.* The first and the last stream differ by a factor of two. By which factor do the levels differ? In the model it is 3.0. A bare root law would give 4.
3. *Where is the difference?* A thin jet has a skin that holds the water back. In Volume P4 it counts as 1.6 cm of water for a hole of 1.2 mm (@sec:fad-skin). Subtract 1.6 cm from each level of the model and divide again. What do you get?
4. *Back to rest.* Move the bottle out of the stream for one minute, and then back into it. Where does the level go? This is the arrow in @fig:tim-crossing-of-in-and-out.

**What your data can say.** They can say that a level rests although water flows, that a stronger stream rests higher, and that the level grows faster than the stream. **What they cannot say.** With four points and streams that wobble by a tenth nobody can tell a root from a power of 0.6.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The level never stands still.** The stream is not steady. Somewhere in the house another tap is open, or the washing machine runs. Measure the stream before and after, and write both down.
- **The bottle runs over.** Take a thinner stream. If the holes let less than 3 mL/s through with a full bottle, the adult makes them a little wider with the same pin, with the bottle empty, dry and on the board. The glasses are on as before, and the pin is counted again.
- **One of the holes only drips.** There is a rag of plastic or an air bubble in it. Then it is a lab with three holes. This is no fault. You only have another $k$.

## Change one thing

- Close one hole with tape. Before you do it: where will the level go with the same stream?
- Let one person read the level only, and another one the stream only. Which of the two would say "nothing happens here"?
