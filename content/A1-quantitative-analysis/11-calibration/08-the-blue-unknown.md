---
title: The Blue Unknown
---

**Not yet tested by a person.** We planned this lab on paper. No person has filled the cups yet, and each reading that we print here is simulated.

## The question {#sec:cal-blue-question}

Somebody mixes a pale blue water for you and writes a number on a closed paper. You add a known amount of blue to it, four times, and take a picture. *Can you find out how much blue was in it at the beginning, with a ruler that the unknown makes itself?*

Write your guess down before you start. My answer will be within ______ percent of the number on the paper.

::: lab lab:cal-the-blue-unknown (The blue unknown) {kind=home kit=kitchen,pharmacy,measuring materials="food-colour 1 mL, water, syringe 1 piece, safety-glasses 2 pieces, paper 2 pieces"}

You need a second person and about an hour and a half. @fig:cal-lab-setup shows what stands on the table.

::: safety

- **Wear:** safety glasses, both of you, because a drop of food colour can jump when it falls. Wear old clothes too. The colour stains cloth and skin.
- **Allergy:** a person who does not tolerate food colours does not do this lab.
- **Not for food.** The unknown is water with colour, and it is not a drink. Nobody drinks from the cups or tastes the water. Cups, bowl, jug, spoon and syringe of this lab do not go back to the kitchen.
- **Only water and food colour,** and at most 5 mL of food colour in the whole lab. No cleaning product comes near the cups.
- **Cups:** take clear plastic and no glass, because wet hands drop things. The syringe has no needle.
- **The floor:** wipe up each spill at once with a wet cloth, because a wet floor is slippery.
- **The scale:** it can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. The lid of the battery stays closed, and after the lab the scale goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit. A scale with a plug does not stand near the water.
- **No child under six years is in the room,** because a small child can choke on the cap of the syringe. After the lab the syringe with its cap and the bottle of food colour go where no small child can reach them.
- **In an eye:** rinse at once with much running water. Contact lenses come out if this is easy, and the water goes on. Somebody calls the poison centre or the emergency number while you rinse. Do not stop until they tell you to. If nobody can call, rinse for at least 15 to 20 minutes first [@poisoncontrol2026].
- **Throw away:** all of the blue water goes into the sink straight after the pictures, with water after it.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

::: figure fig:cal-lab-setup {fig=a1-11-lab-additions-setup width=1}
What you build. The thin blue solution with its syringe, the five cups with the unknown, and the plain cup on the left. The phone stands on a stack of books at the height of the liquid. Not to one scale.
:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Ten clear plastic cups | equal, with straight walls; write 0, 1, 2, 3, 4 on five of them, and W0 to W4 on the others |
| Kitchen scale | steps of 1 g |
| Plastic jug and plastic bowl | the jug for 300 mL, marked "thin blue"; the bowl for 1 L, marked "unknown" |
| Syringe without a needle, 5 mL or 10 mL | with marks for 0.2 mL or finer |
| Blue food colour | in a bottle that drips |
| Two sheets of white paper | one behind the cups, one closed with the number in it |
| Phone, books, spoon, pen | the flash is off |

**The thin blue.** Put the jug on the scale and set it to zero. Let two drops of food colour fall into it, add water to 200 g and stir. One millilitre of this is our unit of blue.

**The unknown.** Now leave the room. The second person weighs 600 g of water into the bowl. With the syringe he or she adds between 10 and 20 mL of the thin blue, stirs, writes the volume $V$ on the paper and folds it. The syringe is rinsed with water.

**The cups.**

1. Put 100 g of the unknown into each of the cups 0 to 4.
2. Give them 0, 1, 2, 3 and 4 mL of the thin blue. Draw the order from a hat.
3. Rinse the syringe. Give the same cups 4, 3, 2, 1 and 0 mL of plain water. Now each cup has 104 mL. Stir, and rinse the spoon between two cups.
4. Do the same with 100 g of plain *water* in the cups W0 to W4. The cup W0 is plain water, and it is your blank.

**The pictures.**

5. Stand the white paper upright in front of a window without direct sun. Put W0 and the cups 0 to 4 in a row in front of it. Leave a finger of space between two cups.
6. Set the phone on the books, at the height of the liquid, as far away as the picture allows. Take one picture of the whole row.
7. Take away the cups 0 to 4 and put W1 to W4 in their place, beside W0. Take the second picture at once, before the light changes.

**The numbers.** Open the pictures in a program that shows the red number $v$ of a point. Read five points in the middle of each cup, and take the mean. The red number is not the light (P2, @pit:sol-pixel-is-not-light). This table turns it into light, and between two values you go along a line.

| $v$ | 100 | 120 | 140 | 160 | 180 | 200 | 220 | 240 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| light | 0.127 | 0.188 | 0.262 | 0.352 | 0.456 | 0.578 | 0.716 | 0.871 |

For each cup, $A = \log_{10}(\text{light of W0 in the same picture} / \text{light of the cup})$.

| Added, mL | 0 | 1 | 2 | 3 | 4 |
| --- | --: | --: | --: | --: | --: |
| Simulated $v$, unknown (W0 has 231) | 183 | 166 | 150 | 138 | 123 |
| Simulated $A$, unknown | 0.227 | 0.321 | 0.418 | 0.498 | 0.606 |
| Simulated $A$, water | 0 | 0.089 | 0.191 | 0.282 | 0.369 |
| Your $v$, unknown | | | | | |
| Your $A$, unknown | | | | | |
| Your $A$, water | | | | | |

**The answer.** Plot $A$ of the unknown against the added millilitres and draw the best line. Let it run back to the axis. The distance from zero to the crossing is the blue in your 100 g, in millilitres of the thin blue. Write it down with its bar, from @ex:cal-additions. *Then* open the paper.

:::

## Compare {#sec:cal-blue-compare}

On the paper stands $V$. The 600 g of water and the $V$ mL together make $600 + V$, and each cup got 100 g of them. So each cup had
$$ c_0 = \frac{100\,V}{600 + V} $$
millilitres of the thin blue in it. In the simulated lab $V$ was 15 mL, and this makes 2.44 mL.

The five points of the simulation give the slope 0.0935 for one millilitre and the height 0.227 (@fig:cal-lab-line). The crossing is at $-2.43$. The points scatter with 0.007, and the bar is
$$ u = \frac{\qty{0.007}{}}{\qty{0.0935}{}}\sqrt{\frac{1}{5} + \frac{(\qty{2.43}{} + 2)^2}{10}} = \qty{0.11}{}\ \mathrm{mL} . $$

::: figure fig:cal-lab-line {fig=a1-11-lab-additions-line width=1}
What you should get. The unknown with its additions (blue, full points) and the row in plain water (grey, open points). Simulated, with an error of 0.05 mL in each volume and of 0.7 in each red number.
:::

So plan for a bar of 4 or 5 percent. If the paper says a number that lies two bars away or nearer, the method has worked. Three bars away, something else was wrong.

**You see:** a row of blues, and each is a little darker than the one before. **The particles:** each millilitre brings the same number of dye molecules, and they join those that were there already. **The symbols:** $S = k\,(c_0 + x)$, and the line is zero at $x = -c_0$ (@law:cal-additions-meet-the-axis).

**Did the unknown change the slope?** Compare the slopes of the two rows. In the simulation they are 0.0935 and 0.0931. Your unknown has only water in it, so there is no reason for a tilt, and each slope is good to about 2 percent. If yours differ by more than 7 percent, look at the light first. The two pictures were taken one after the other, and a cloud is quick.

**It did not work?** We expect these causes. No reader has sent us a result yet.

| You see | It may be |
| --- | --- |
| the points bend down at the dark end | light goes around the cups; put black paper beside them, or leave out the cup with 4 mL |
| one point lies far off | the volume in this cup; make it again |
| the line is straight, and the result is too large | W0 stands in a darker place than the others; change its place and take the picture again |
| all is well, and the paper disagrees by a fifth | the drops: did the second person use the same thin blue as you? |

## Change one thing {#sec:cal-blue-change}

- Ask the second person for an unknown with more than 20 mL, and choose your additions anew. By @sec:cal-additions the last one should be twice as large as what is there. How do you know this before you know the result?
- Use the picture as an instrument with a limit. The scatter is 0.007, and one millilitre gives 0.093. By @eq:cal-limit, how little of the thin blue does the phone see in 100 g? Keep this number for the next lab. For control: about 0.2 mL.
- Leave out step 3, the plain water. What happens to the crossing? Compute it first (@exr:cal-volume-grows).
