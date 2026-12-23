---
title: Three spoons and two cubes of ice
---

**Not yet tested by a person.** We planned this lab with the text of this chapter and with a small program. Nobody has done it for the book yet, so each reading that we print here is simulated.

## The question

A steel spoon, a wooden spoon and a plastic spoon have lain on one table for a night. Your hand says that they are not equally cold. Is it right? You ask two other witnesses: a thermometer and a cube of ice.

Write it down before you start: the cube on the steel pot will melt ______ (faster / slower / just as fast) than the cube on the wooden board, because ______.

::: lab lab:zer-three-spoons (Three spoons and two cubes of ice) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="ice 100 g, water 100 g, paper 3 pieces, cloth 1 piece, pocket-scale 1 piece, thermometer 1 piece, safety-glasses 3 pieces"}

You rank three spoons by hand and by thermometer. Then you let two equal cubes of ice melt, one on steel and one on wood, and weigh what is left after 15 and after 30 minutes. One person handles the ice and one writes.

::: safety {}

An adult stays at the table the whole time.

- **Wear:** safety glasses, one pair for each person at the table. A cube that slips off the pot can break into sharp pieces.
- **Ice from the freezer can stick to dry skin and hurt it.** So nobody takes it with bare fingers. Tip the cubes onto a plate, and wait about five minutes until they are wet all over. Then move them with the plastic spoon.
- **Nothing is heated.** The stove stays off, and the pot is empty and has the temperature of the room.
- **A wet floor is slippery.** Pot and board stand on a tray that catches the water. Keep a cloth beside it, and wipe up each spill at once.
- **No thermometer with mercury in it.** When the glass breaks, the vapour is poisonous.
- **The scale and the thermometer:** one with a display can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, the scale runs on its battery and never on a cable, and after the lab both go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Ice is not a sweet.** A small child can choke on a cube, so no cube stays where a small child can reach it. A child who has a cube in the throat and cannot breathe or speak needs help at once, and somebody calls the emergency number. The ice of this lab does not go into a drink.
- **Throw away:** the ice and the water go into the sink. Wash the spoons, the pot and the board, and they go back to the kitchen.
- **If something goes wrong, call the emergency number of your country.** Write the number here before you start: ______

:::

**The evening before.** Put on one table, away from the sun and from any heater: three spoons of steel, wood and plastic, a steel pot upside down on a tray, a wooden board, and a dry folded paper. All of it is dry. Leave it there for the night.

**The three spoons.**

1. The other person closes the eyes. Lay the back of one of their fingers on each spoon for two seconds. Which is the coldest? Do it three times, each time in another order.
2. Lay the tip of the thermometer on the first spoon, with the folded paper over it so that the air of the room does not disturb it. Wait until the number has stayed the same for one minute. Write it down.
3. Do the same with the other two spoons, with the pot and with the board.

**The two cubes.** @fig:zer-lab-ice has the places of all things.

::: figure fig:zer-lab-ice {fig=p3-01-lab-ice-on-two-things width=1}
Two cubes that weigh the same, on two things that have the same temperature. The tray below catches the water.
:::

1. Tip three or four cubes from the freezer onto a plate and wait until they are wet all over. Choose two that weigh nearly the same, about 20 g each. Write down both masses.
2. Start the clock. With the spoon, set one cube in the middle of the bottom of the pot, and the other in the middle of the board.
3. Look at both every five minutes. Do not touch them, and do not blow on them.
4. After 15 minutes lift the first cube with the plastic spoon, let it drip for two seconds, and weigh it in a small dry bowl whose mass you have set to zero. Put it back at once. Then do the same with the second cube.
5. Do it again after 30 minutes.
6. Lay one dry finger beside the place where the cube was, on the pot and on the board. Which one is colder now?

| Reading | Steel, simulated | Yours | Wood, simulated | Yours |
| --- | --- | --- | --- | --- |
| temperature before the ice, °C | 20.0 | | 20.0 | |
| cube at the start, g | 20.0 | | 20.0 | |
| cube after 15 min, g | 14.3 | | 17.1 | |
| cube after 30 min, g | 9.3 | | 14.6 | |
| cube gone after about, min | 62 | | 190 | |

The program has a room of 20 °C and a pot with a bottom of steel 0.8 mm thick. The heat that the air brings is our guess. When we changed the guess, the cube on steel needed 52 to 78 minutes and the cube on wood 146 to 255 minutes. So your times will be different from ours. The order should be the same.

:::

## What you see, what the particles do, what the symbols say

**You see:** two cubes in one room, on two things that show one number on the thermometer. One cube lies in a pool after a few minutes. The other hardly changes.

**The particles:** the ice has 0 °C, and its molecules shake less than the atoms below it. So energy goes from the steel into the ice. In steel the neighbours further out hand on energy quickly, and the whole bottom of the pot sends its energy to the cube. In wood this goes slowly. The wood below the cube soon has almost the temperature of the ice, and little comes after it.

**The symbols:** to melt a mole of ice takes 6.01 kJ [@feistel2006], and that is 334 J for each gram. If the mass $\Delta m$ melts in the time $\Delta t$, the heat that comes in each second is
$$ P = \frac{\Delta m \times \qty{334}{J/g}}{\Delta t}. $$ {#eq:zer-lab-power}

## The analysis

**The flow.** Calculate $P$ for both cubes, for the first and the second quarter of an hour. For the simulated steel this is $\qty{5.7}{g} \times \qty{334}{J/g} / \qty{900}{s} = \qty{2.1}{W}$.

| Heat into the cube, W | Steel, simulated | Yours | Wood, simulated | Yours |
| --- | --- | --- | --- | --- |
| 0 to 15 min | 2.1 | | 1.1 | |
| 15 to 30 min | 1.9 | | 0.9 | |

**What comes from below?** Warm air touches both cubes in the same way. So subtract: the difference of the two flows is what the steel gives more than the wood. In the simulation it is about 1 W, at both times.

**The uncertainty.** The scale shows 0.1 g, but this is not the largest error. A film of water on a cube can weigh some tenths of a gram. If you take 0.3 g for each weighing, a loss of 5.7 g has an uncertainty of $\sqrt{0.3^2 + 0.3^2} = \qty{0.4}{g}$, or 7 percent. Is your difference between steel and wood larger than this?

**What your data rule out.**

- "The steel spoon is colder than the wooden one." Then the cube on steel would get *less* heat from below and would last longer. And the thermometer would show two numbers.
- "Steel gives off cold." Something that gives off cold does not melt ice.

One fault would spoil the comparison: a cube that is flat and wide melts faster than one that is tall. Two cubes from one tray have nearly the same form. If you doubt it, do the lab again with the two places changed.

## Compare

Do your own work first. The order that we expect by hand is steel, and then plastic and wood close to each other. We have no measured touch factor for your plastic, so we cannot say which of the two wins. The thermometer should give one number for all five things, within a few tenths of a degree.

Now go back to the two questions under "Predict" at the start of the chapter. Many people write that the pot is colder *and* that its cube melts later. The two answers fit together, and both are wrong. If your ice was faster on the steel, it has decided the second question as well.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The thermometer shows different numbers for the spoons.** It was not yet at rest, or one spoon lay in the sun, near a heater or in a draught. Or one was still wet from washing.
- **Both cubes melt equally fast.** The pot has a layer of something else on its bottom, or the cube on the steel stands on its edge and touches with one line only.
- **The cube on the wood slides away.** The board is not level. Put a folded paper under one side of it.

## Change one thing

- **Lay a dry folded paper between the pot and a new cube.** Is it now more like steel or more like wood? Decide first.
- **Take a pot with a thick bottom.** Will the ice be faster or slower? Decide first. In our program a bottom of 3 mm instead of 0.8 mm melts the cube in 27 minutes instead of 62, because more steel brings the heat from the side.
- **Think of a sauna.** In a room of 80 °C, which spoon would feel hotter? Use @eq:zer-touch with a skin of 32 °C, and leave the experiment on paper. It is in @exr:zer-sauna-and-pot.
