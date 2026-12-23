---
title: A hundred falls of sand
---

**Not yet tested by a person.** We planned this lab with the text and with a small program. Nobody has done it for the book yet, so each reading that we print here is simulated.

## The question

Does sand get warmer when it falls? @ex:acc-falling-sand says 0.66 °C for one hundred falls of half a metre, if nothing is lost. A thermometer with steps of 0.1 °C should see this. And how much is lost?

Write it down before you start: after 100 turns the sand will be warmer by ______ °C, and after 200 turns by ______ °C, because ______.

::: lab lab:acc-falling-sand (A hundred falls of sand) {kind=home kit=kitchen,measuring,pharmacy adult=true materials="sand 50 g, paper 6 pieces, cloth 2 pieces, pocket-scale 1 piece, thermometer 1 piece, safety-glasses 3 pieces"}

You close 50 g of dry sand into a tube of cardboard, read its temperature, turn the tube 100 times and read again. Then you do it once more. Two people take turns, and an adult is there.

::: safety {}

An adult stays in the room the whole time and makes the hole in the tube.

- **Wear:** safety glasses, one pair for each person in the room, from the filling until the sand is in the bin. A grain of sand can scratch an eye. No child under six is in the room.
- **In an eye:** do not rub. Rinse at once with running water for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre or a doctor [@poisoncontrol2026; @nhseye2026].
- **The sand:** washed sand with grains that one can see, from a shop for toys or for aquariums. Never a fine powder of quartz, because its dust harms the lungs. It is poured slowly, near the bowl, and nobody blows at it.
- **Closing the tube:** each end gets a disc of card and two layers of tape. Hold the tube over a tray and tip it once to each side before you begin. If grains come out, close it again.
- **Turning:** two hands hold the tube, and it is turned slowly and not thrown or swung. Nobody stands within its reach. Rest when the wrists are tired. The number of turns counts, and not the time.
- **Sand on the floor is slippery.** Sweep it up with a damp cloth at once, and shake the cloth out into the bin, never into the sink.
- **The scale and the thermometer:** one with a display can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, the scale runs on its battery and never on a cable, and after the lab both go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **No thermometer of glass.** Its tip can break in the sand.
- **Throw away:** open the tube slowly over a bowl. The sand goes into the waste bin and never into the sink, because it blocks the pipe. Wash your hands. The bowl, the spoon and the probe of the thermometer are washed before they go back to the kitchen.
- **If something goes wrong, call the emergency number of your country.** Write the number here before you start: ______

:::

**The tube.** It is 50 cm long and about 4 cm wide, as for posters. Two short tubes that are joined with tape do as well. The adult makes a small hole with a pencil in its side, 1.5 cm from one end, exactly wide enough for the thermometer, and closes it with a piece of tape. The tube lies flat on the table for this, and no hand is behind the point of the pencil. @fig:acc-lab-tube shows it.

::: figure fig:acc-lab-tube {fig=p3-02-lab-sand-tube width=1}
The tube during the turning and while you read. The hands hold it 10 cm from the ends, on folded cloth, so that they do not warm the sand.
:::

**The work.**

1. The evening before, put the sand in an open bowl beside the tube and the thermometer. All three get the temperature of the room.
2. Close the lower end of the tube. Weigh 50 g of sand and pour it in slowly with a spoon. Close the upper end. Test the tube over the tray.
3. Read the first temperature. Let the sand run to the end with the hole. Hold the tube at a slant, with the hole on its upper side, and take off the tape. Push the probe about 3 cm into the sand. Wait until the number has stayed the same for 20 seconds. Then take the probe out and close the hole.
4. **Rest trial.** Hold the tube level for five minutes, with the cloth and the hands in the same places. Read again. This shows what your hands and the room do without any falling. Joule did the same with his wheel at rest.
5. Turn the tube upside down, wait until all the sand has fallen, and turn it again. Count aloud. Each time the sand falls counts as one. After 100 turns read the temperature at once.
6. Do another 100 turns and read again.

| Reading | Simulated, °C | Yours, °C |
| --- | --- | --- |
| sand at the start | 20.0 | |
| after five minutes at rest | 20.0 | |
| after 100 turns | 20.5 | |
| after 200 turns | 20.8 | |

In our program one turn takes 3 seconds, and the discs of card take a part of the heat. These losses are guesses. When we changed them, the sand was warmer by 0.35 to 0.55 °C after 100 turns and by 0.6 to 1.0 °C after 200. The hands are not in the program. So your numbers will be different.

:::

## What you see, what the particles do, what the symbols say

**You see:** sand that falls, crashes and lies still, one hundred times. The number on the thermometer goes up by a few tenths.

**The particles:** a falling grain has all its atoms moving down together. In the crash this common motion breaks up. The atoms of the grain now shake a little more, each in its own direction. The order is lost, and the energy is not.

**The symbols:** the sand has the mass $m$ and the heat capacity $c$ for one gram. It falls $N$ times over the height $h$, and no heat passes. Then $mc\,\Delta T = Nmgh$, and
$$ \Delta T = \frac{Ngh}{c}. $$ {#eq:acc-sand}

## The analysis

**The height.** The sand itself fills about 2.5 cm of the tube. So its fall is 47.5 cm and not 50. Measure this in your tube, and calculate with @eq:acc-sand what 100 turns can give at most. For our tube it is 0.63 °C.

**The share.** Subtract the change of the rest trial from both results. Divide by the largest possible value. In the simulation 0.5 of 0.63 is 79 percent for the first 100 turns, and 0.8 of 1.26 is 63 percent for 200. Draw your points into a graph like @fig:acc-sand-graph.

::: figure fig:acc-sand-graph {fig=p3-02-sand-after-turns width=0.97}
The rise of the sand after 100 and 200 turns, simulated and not measured. The line has no losses. The grey bars show how far the result moves when we change the losses in our program.
:::

**The uncertainty.** The thermometer shows steps of 0.1 °C, so each reading can be wrong by 0.05 °C from the steps of the display. The difference of two readings then has an uncertainty of about 0.04 °C, if you count each step as equally likely all over ($0.1/\sqrt{12}$ for one reading, times $\sqrt 2$). That is one twelfth of 0.5 °C. The place of the probe in the sand gives a larger error. Read three times, at three places, to see how large it is.

**What your data rule out.**

- "Only heat makes things warm." In the rest trial the hands and the room are the same as before, and the sand does not get warmer. The falls are the only difference.
- "The rubbing on the wall does it, and the height does not count." Then a tube of half the length would give the same after the same number of turns. Try it, under "Change one thing".

## Compare

Do your own work first. The range that we expect is 0.35 to 0.55 °C after 100 turns. The second 100 turns should give less than the first. The sand is then warmer than the tube and the room, and it loses heat all the time.

Now go back to "Predict". Twice as much sand needs twice the work and twice the heat, so @eq:acc-sand has no mass in it. In the real tube 100 g would even be a bit warmer than 50 g, because the card takes a smaller part. (For the lab stay with 50 g.)

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The sand got warmer in the rest trial too.** Your hands were too near to the ends, or the sand came from a colder room.
- **Nothing changed.** The thermometer reads only the air in the tube. Push the probe into the sand, and wait until the number stands.
- **The number goes up and down.** The sand is not everywhere equally warm. Turn the tube twice to mix it, and read again.

## Change one thing

For each new trial the whole safety box holds again.

- **Half the length.** Close the tube in the middle with a third disc, or take a short tube. What must happen to the rise after 100 turns?
- **Twice as slow.** Take six seconds for each turn. The work is the same. What changes, and in which direction?
- **On paper only: water.** How many turns would water need for 0.5 °C? (More than 400. Keep water out of cardboard.)
