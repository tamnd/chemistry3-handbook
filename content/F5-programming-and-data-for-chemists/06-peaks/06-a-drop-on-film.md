---
title: A drop on film
---

A drop of colour falls into still water. It gets wider and paler, until you cannot say where it ends. Anybody can film this with a phone. From the film you can take a bump, as from a column, and then you have the problem of this chapter on your own table: where is the floor?

## The dish {#sec:pks-dish}

**Not yet tested by a person.** The numbers further down are invented, and nobody has done this lab yet.

:::: lab lab:pks-drop-on-film (A drop on film) {kind=home kit=kitchen,pharmacy adult=true materials="water 500 mL, food-colour 1 mL, safety-glasses 3 pieces"}

This lab is for everybody from ten years on, best for two. You need a flat white dish, cold water from the tap, one drop of food colour, safety glasses for everyone at the table, a label, dish soap, a tray, two low piles of books, a stiff board, a phone with a camera, and later a program that shows the colour of a pixel. Most programs for drawing have this, under a sign like a small pipette.

::: safety

- **Water and electricity:** the phone is not on its charger. The computer and every lamp with a cable stand on another table.
- **Board and phone:** an adult builds it. The two piles are of wide books, equally high, not more than 20 cm, and do not move when you push them. The board lies flat across both. The phone lies on the board, and only the end with the camera is past its edge.
- **Dish:** it stands on the tray and not at the edge of the table. If it breaks, an adult picks up the pieces with thick gloves or with a brush and a pan. Nobody walks there with bare feet until it is done.
- **Wear:** you and everyone at the table wear safety glasses while the colour is dripped, because a drop can jump when the bottle is pressed. Wear old clothes, because it stains.
- **Allergy:** a person who does not tolerate food colours does not do this lab.
- **Label:** write "LAB, do not drink" on the dish, and also on the glass if you make a paler drop. Nobody drinks from them.
- **Wet floor:** wipe up spilled water at once, because the floor gets slippery.
- **Small child:** no child under six is in the room, except with an adult who watches only the child. The bottle of colour with its small cap is closed after the drop and stays out of reach of small children.
- **Throw away:** the water goes into the sink, with more water after it. Wash the dish and the glass with dish soap.
- **In an eye:** rinse at once with a lot of running water, call the emergency number or the poison centre while you rinse, and do not stop until they tell you to.
- **Call the poison centre or the emergency number of your country if something goes wrong.** Write the number down before you start: ______

:::

**Get ready.**

1. Put the tray with the dish between the two piles, with the middle of the dish a little before the edge of the board. Fill in water, about 2 cm high. The adult lays the phone on the board, so that the camera is over the middle of the dish.
2. Look at the picture on the phone. The whole dish must be in it, seen straight from above. Daylight from a window is good. Then wait ten minutes, until the water stands still.
3. If the camera has a lock for exposure and focus, use it.

**Film.**

4. Take one picture without colour. This is your blank.
5. Everyone at the table puts the safety glasses on. Start the film. Let *one* drop fall from just above the water into the middle.
6. Film for five minutes. Do not touch the table.

**Read.**

7. Stop the film at 10 s, at 1 min and at 5 min, and keep a picture of each.
8. In each picture think of a straight row through the middle of the drop, from white to white. Read the colour at 15 to 20 places at equal distances. Of the three numbers for red, green and blue take the one that changes most. For a blue drop this is red.
9. Your signal is 255 minus this number. Write the places and the signals into a table, also for the blank.

::::

::: figure fig:pks-lab-drop {fig=f5-06-lab-drop-from-above width=1}
The table of the lab, from the front and from above. The board lies on two piles of books, and the phone lies on the board.
:::

::: figure fig:pks-lab-row {fig=f5-06-lab-row-of-pixels width=1}
From the picture to the bump. A row of places through the drop gives a row of numbers, and 255 minus each number is the signal.
:::

## Two floors under one drop {#sec:pks-lab-floors}

Now the real experiment begins, and it needs no water. Each of you gets the same table of numbers for the picture at 1 min. Do not talk. Draw the bump on squared paper, draw the floor that you think is right, choose the limits, and add the strips. With a computer, type the table into the program `06-strips` in place of the seven readings, and put your floor in place of `Level(0)`.

Then compare. The numbers in the table were the same. If the two areas differ by a tenth, this tenth was made by you two and not by the drop.

After that take the blank. It has no colour in it, and still it is not flat: the window makes one side of the dish brighter. Draw it into the same picture. Which of your two floors was nearer?

## Does the area stay? {#sec:pks-lab-stays}

No colour gets lost in the dish. You would think that the area under the bump is the same at 10 s, at 1 min and at 5 min. We thought so too when we planned this lab, and it is wrong.

The row goes through the middle of the drop. But the drop spreads in *two* directions, along the row and away from it. What leaves the row to the side is missing in it. If the drop is three times as wide, the colour covers nine times the surface, so the middle is nine times paler. The bump in the row is three times wider and nine times lower, and its area is a third. In a column this does not happen, since the band can only spread along the tube.

What stays is the area of the row *times its width*. Here is a table with invented numbers:

| Time | width at half height | height | area of the row | area times width |
| ---- | ---- | ---- | ---- | ---- |
| 10 s | 2.4 cm | 120 | 307 | 736 |
| 1 min | 3.6 cm | 53.3 | 204 | 736 |
| 5 min | 7.2 cm | 13.3 | 102 | 736 |

::: figure fig:pks-lab-wider {fig=f5-06-lab-wider-and-lower width=1}
Three bumps at three times, invented. The bump gets wider and lower. The area of the row falls as one over the width, and the area times the width stays.
:::

**What we expect.** Your last column will not be the same three times. We name four reasons, and you can test each of them. The *floor*: at 5 min the bump is low, and a small slip of the floor takes much of it. The *camera*: some phones change the exposure when the picture gets darker, and you see it when the white rim of the dish changes its number. The *signal*: twice the colour does not make twice the signal, above all where the drop is dark. And the *water*: warm and cold parts move and carry the colour along, so the drop loses its round shape. For the last reason we do not compute from your film how fast colour spreads in still water. Volume P8 does this with better means.

**It did not work?** If the drop sinks as a ring or a string, it fell from too high up. If the picture is grey everywhere after a minute, the dish was shaken. If the bump is flat at the top, the signal is full there, and a paler drop helps: take one drop from a glass of water with one drop in it. The glass gets the label too. Everyone wears the safety glasses again while you drip.

**Change one thing.** Stand a sheet of white paper on the side of the dish opposite the window, so that both sides of the dish get the same light. Does the floor get flat? Do you two agree better now?
