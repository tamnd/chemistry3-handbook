---
title: Ten glasses and a camera that helps
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has filled the glasses yet, and each reading that we print here is computed.

## A row that should be even {#sec:fil-lab}

You make a small series: ten glasses with water, and in them one drop of blue, two drops, three, up to ten. Then you photograph them, once all together and once one by one. *Do the ten single pictures tell the same story as the one picture with all?*

Write down your guess before you start: the same story, or ______.

This is a lab about a file and not about a colour. You will make a table of your own, with a head and a card, and a camera will play the part of the helpful program.

:::: lab lab:fil-ten-glasses (Ten glasses and a camera that helps) {kind=home kit=kitchen,pharmacy adult=true materials="water, food-colour 3 mL, safety-glasses 2 pieces, paper 2 pieces"}

You need about an hour, and it is for everybody from ten years on. @fig:fil-lab-ten-glasses shows what stands on the table.

::: safety

- **Small child:** no child under six years is in the room, except with an adult who watches only the child. The bottle of food colour and its cap go to a high place after the lab.
- **An adult** is there the whole time and builds the pile of books for the phone.
- **Clothes and eyes:** everybody at the table wears safety glasses and old clothes, until the last glass is empty. Food colour stains cloth and skin, and a drop can jump when it falls.
- **Allergy:** a person who does not tolerate food colours does not do this lab.
- **Not for food.** Write "not for drinking" on each glass. Nobody drinks from them or tastes the water. Do not leave the row standing when you go away.
- **Only water and food colour,** and not more than 55 drops in the whole lab, which is about 3 mL. No cleaning product comes near the glasses.
- **Glass breaks.** Clear plastic cups are better than glasses. Put them all on a tray, and not at the edge of the table. If a glass breaks, an adult picks up the pieces, with thick gloves or with a brush and a pan, and nobody walks there with bare feet until it is done.
- **Water and electricity:** no lamp with a cable, no computer and no charger on this table. The phone is not on its charger. Use the light of the day.
- **The floor:** wipe up each spill at once, because a wet floor is slippery.
- **Throw away:** the blue water goes into the sink straight after the pictures, with water after it. Wash the glasses and the spoon with soap twice before anybody uses them again. Plastic cups go to the waste.
- **In an eye:** if a drop gets into an eye, rinse at once with much running water. Contact lenses come out if this is easy, and the water goes on. Somebody calls the poison centre or the emergency number while you rinse. Do not stop until they tell you to. If nobody can call, rinse for at least 15 to 20 minutes first [@poisoncontrol2026].
- **A cut:** press a clean cloth on it. If it is large or does not stop bleeding, call the emergency number of your country.
- **Write both numbers here before you start.** Poison centre: ______ Emergency: ______

:::

**On the table.** Ten equal clear cups or glasses with straight walls, a tray, a jug, blue food colour in a bottle that drips, a spoon, two sheets of white paper, a phone, a few books and a pen. One pair of safety glasses for each person at the table.

**The row.**

1. Write 1 to 10 on the glasses, low at the side, and "not for drinking". Put them on the tray in one row.
2. Fill each with the same amount of water, about two thirds. Use a line that you have drawn at the same height.
3. Let one drop of blue fall into glass 1, two drops into glass 2, and so on up to ten. Count aloud. Stir each, and rinse the spoon between two glasses.

**The pictures.**

4. Stand the white paper upright behind the row. The light comes from a window, without direct sun. The adult puts the phone on the books, at the height of the water.
5. Take *one* picture of all ten glasses. The flash is off.
6. Go nearer. Now take a picture of each glass by itself, so that it fills three quarters of the picture. Leave the camera free to choose. Change nothing. If you want to do the last part of this section too, take its ten pictures now, while the row still stands.
7. Pour everything away as the box above says. The rest is work with files, and it can be done at another table.

**The numbers.**

8. Copy the eleven pictures into a folder `raw`, and mark it as read-only. You will not change them.
9. Open the picture with all ten in a drawing program that shows the red number of a point, from 0 to 255. In glass 1 choose five points, in a small square in the middle of the water. Write down their mean. Do the same in each glass, always at the same height, as in @fig:fil-lab-square.
10. Do the same in the ten single pictures.

| Glass | Drops | Red, all in one picture | Red, single pictures |
| ---: | ---: | ------------ | ------------ |
| 1 | 1 | | |
| 2 | 2 | | |
| 3 | 3 | | |
| 4 | 4 | | |
| 5 | 5 | | |
| 6 | 6 | | |
| 7 | 7 | | |
| 8 | 8 | | |
| 9 | 9 | | |
| 10 | 10 | | |

11. Type the table into a file `glasses.csv`, with a semicolon between the fields and names with units. Write the card for it, `glasses.txt`. What is a stranger going to ask?

::::

::: figure fig:fil-lab-ten-glasses {fig=f5-03-lab-ten-glasses width=1}
Ten glasses on a tray, a white paper behind them and the phone on a pile of books. Not to scale.
:::

::: figure fig:fil-lab-square {fig=f5-03-lab-square-of-pixels width=1}
The same small square in each picture. Its pixels differ a little, so you take a mean of several.
:::

**What you should find.** Both columns get smaller from glass 1 to glass 10, because blue water swallows red light. But they do not fall equally far.

| Glass | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ---------------- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Computed, one picture | 217 | 204 | 192 | 181 | 170 | 160 | 150 | 141 | 132 | 124 |
| Computed, single pictures | 217 | 214 | 209 | 205 | 200 | 195 | 190 | 184 | 178 | 172 |

In the one picture the number falls by 93, and in the single ones by 45, not even half. Why? A camera is built to make every picture look well lit. It measures how bright the picture is and chooses how long it lets the light in. A dark glass gets more time, so it comes out brighter than it is. In the one picture with all ten this cannot happen. The camera chooses once, and the choice is the same for all glasses. Your numbers will be others, since each camera has its own way to help. The single pictures should still fall less.

::: figure fig:fil-lab-camera {fig=f5-03-lab-camera-that-helps width=1 interactive=lab-camera-that-helps}
Computed values. On the site you choose how much the camera mends each picture, from not at all to completely.
:::

At "completely" in @fig:fil-lab-camera the camera holds the mean of each picture steady, and more than half of the fall is gone from the numbers. Still the file of the series looks fine. It has ten rows, no gap and no strange value. No strict reader would stop at it. Only the metadata can tell: in the head of each picture stands how long the camera let the light in. If these times differ, the ten pictures do not belong to one series.

**From the red number to light.** The number of a pixel is not the light (@pit:sol-pixel-is-not-light). With the rule given there the column "one picture" turns into the light 0.694, 0.604, 0.527 and so on down to 0.202. Take the absorbance against glass 1, $A = \log_{10}(0.694/\text{light})$. It is 0, 0.060, 0.119, 0.177, and 0.537 for glass 10. The steps are equal, 0.060 for each drop, as it must be when each drop brings the same amount of colour (@eq:sol-beer-lambert). The single pictures give 0.226 for glass 10. An honest calculation with a table that was "helped" gives a wrong result with three digits.

**Look at yourself, too.** Did you count a drop twice, or did two fall at once? Did you write it on the card, or did you think "nobody will see that"? One line, "glass 7: perhaps eight drops", can save a whole evening of somebody who works with your table.

**It did not work?** If both columns fall equally far, your phone may have kept the same setting from picture to picture. Some do, when little time passes between two pictures. Look into the head of the files. If the numbers jump up and down, look for a reflection of the window in the glass and choose another height. If the darkest glasses all have nearly the same number, there is too much colour for this camera, and the first six are enough.

**Change one thing.** Many phones have a setting that holds the exposure. Take ten more single pictures with it, right after step 6 and from the same row. Do they agree with the big one now? Write the setting on the card.
