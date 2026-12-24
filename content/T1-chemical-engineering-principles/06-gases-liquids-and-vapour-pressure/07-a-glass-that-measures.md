---
title: A glass that measures
---

**Not yet tested by a person.** We planned this lab on paper. No person has done it yet, and the numbers that we print in it are computed or invented.

## The question {#sec:vap-lab-glass}

How much water is in the air of your room? You find it with a cup, some ice and a thermometer. Write down your guess before you start: the first mist will come at ______ °C, and the humidity of my room is ______ percent.

::: lab lab:vap-cold-glass (The dew point of a room) {kind=home kit=kitchen,measuring materials="water 200 mL, ice 200 g, thermometer 1 piece, measuring-jug 1 piece"}

You cool a cup of water slowly and read the temperature at which its outside gets misty. It takes about 30 minutes for one room.

::: safety

Read this first. Nothing here is hotter than the room. But a glass can break, a piece of ice can choke a small child, and wet floors are slippery.

- **The cup:** take a smooth one of metal. Only when you have none, take a glass, and never one that is hot or has a crack. In the bathroom it is the metal cup only, because the floor is wet and feet are bare.
- **How much:** one cup with 200 mL of water, and at most 200 g of ice.
- **The ice:** a spoon moves it, because ice from a freezer can stick to wet fingers. No child under six years and no animal is in the room, because a piece of ice can block the throat of a small child. If somebody chokes, call the emergency number at once.
- **The thermometer:** one without mercury. It only measures. The spoon stirs, never the thermometer, because its glass can break.
- **The button battery:** a thermometer with a display can have one, and a small child who swallows it can be badly hurt within two hours [@poisoncontrolbattery2026]. So its lid stays closed, and after the lab the thermometer goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Eyes:** cold water needs no safety glasses, because nothing burns or flies when the spoon stirs gently.
- **The floor:** wipe up each drop at once.
- **Broken glass:** an adult picks it up, with gloves or with a brush and a pan, and not a child.
- **Throw away:** water and ice go into the sink.
- **If something goes wrong:** the emergency number of your country is ______, and the number of the poison centre is ______. Write both here before you start.

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Cup of metal | smooth and thin, dry outside, without a handle that hides the wall |
| Water | 200 mL, which has stood in the room for an hour |
| Ice | up to 200 g, in small pieces, in a bowl |
| Spoon | long enough to stir |
| Thermometer | from 0 to 50 °C, with a sign for each degree |
| Cloth | under the cup, and one to wipe it dry |
| Measuring jug, paper, pencil | a table with three columns: place, mist comes, mist goes |

::: figure fig:vap-lab-cold-glass {fig=t1-06-lab-cold-glass width=1}
The places. The cup stands on a cloth, the ice waits in a bowl with the spoon, and the thermometer lies ready. You look at the wall of the cup at the height of the water.
:::

**The first mist.**

1. Measure the temperature of the air in the room. Write it down.
2. Pour 200 mL of the water into the cup. Dry the outside of the cup with the cloth.
3. Put in one small piece of ice with the spoon. Stir gently until it has melted.
4. Draw a dry finger over the wall of the cup, below the line of the water. Do you see a line where the finger was? Then there is mist.
5. No line? Put in the next piece, and stir again. Go slowly: about one degree in each minute.
6. As soon as the first line shows, hold the thermometer in the water and read it. Write it down under "mist comes".

**The mist goes away.**

7. Take out the ice that is left with the spoon. Wait, and stir from time to time. The cup gets warmer by itself.
8. When the mist has gone, read the thermometer again. Write it down under "mist goes".

**Other air.**

9. Do it again in the bathroom after somebody has had a hot shower, with the metal cup.
10. Do it once more outside, in the shade.

:::

## What you see, what the particles do, what the symbols say

**You see:** a smooth wall that loses its shine. A finger leaves a dark line on it. A little later there are drops.

**The particles:** water molecules of the air hit the wall all the time, also when it is warm. On a warm wall as many leave again as arrive. At the dew point this just stops being true, and from there on more stay than leave.

**The symbols:** at the wall $p_\mathrm{w} = p^*(T_\mathrm{dew})$. In the room the same $p_\mathrm{w}$ stands under $p^*(T_\mathrm{room})$. So $\varphi = p^*(T_\mathrm{dew})/p^*(T_\mathrm{room})$.

## The analysis

1. Take the middle of "mist comes" and "mist goes". This is your dew point.
2. Read $p_\mathrm{w}$ at the dew point in the table. Read $p^*$ at the temperature of the room. Divide.

| °C | kPa | °C | kPa | °C | kPa |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.61 | 11 | 1.31 | 22 | 2.65 |
| 1 | 0.66 | 12 | 1.40 | 23 | 2.81 |
| 2 | 0.71 | 13 | 1.50 | 24 | 2.99 |
| 3 | 0.76 | 14 | 1.60 | 25 | 3.17 |
| 4 | 0.81 | 15 | 1.71 | 26 | 3.36 |
| 5 | 0.87 | 16 | 1.82 | 27 | 3.57 |
| 6 | 0.94 | 17 | 1.94 | 28 | 3.78 |
| 7 | 1.00 | 18 | 2.06 | 29 | 4.01 |
| 8 | 1.07 | 19 | 2.20 | 30 | 4.25 |
| 9 | 1.15 | 20 | 2.34 | 31 | 4.50 |
| 10 | 1.23 | 21 | 2.49 | 32 | 4.76 |

3. Compute the humidity ratio with @eq:vap-humidity-ratio.
4. How sure is it? Say that you know the dew point to one degree. Do the sum again with one degree more.

| | Invented room | Your room |
| --- | --- | --- |
| Air of the room, °C | 22 | |
| Mist comes, °C | 13.5 | |
| Mist goes, °C | 14.5 | |
| Dew point, °C | 14 | |
| $p_\mathrm{w}$, kPa | 1.60 | |
| $p^*$ of the room, kPa | 2.65 | |
| $\varphi$, percent | 60 | |
| $\omega$, g/kg | 10.0 | |
| $\varphi$ with a dew point that is 1 °C higher | 65 | |

One degree in the dew point is four or five percent in the humidity. A cheap instrument with a display is not much better than this.

## It did not work?

- *There is no mist, even with much ice.* The dew point is below what the ice can reach. That happens in heated rooms in winter. Write "below 2 °C": this is a result. Then the humidity of a room at 20 °C is below 30 percent.
- *The mist came while I was looking at the thermometer.* You were too fast. Take smaller pieces of ice.
- *Mist comes at 13 and goes at 17 °C.* The wall and the water did not have the same temperature. Stir more, and go slower.
- *There is mist only at the bottom.* The cold water has sunk. Stir.
- *My breath makes mist, too.* It does, because it is warm and full of water. Turn your head away.

## Change one thing

Open the window for ten minutes, close it, and measure again. What does the dew point do? And if you turn on the heating and nothing else, what should it do? Say it first, then look.
