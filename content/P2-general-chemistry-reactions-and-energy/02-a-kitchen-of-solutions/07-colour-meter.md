---
title: A colour meter from a phone
---

**Not yet tested by a person.** We planned this lab with the numbers of the chapter and with a program. No person has made the glasses yet. Each reading that we print here is simulated.

## The question

How well can a phone measure a concentration? You make seven glasses that you know. A second person makes one that you do not know. Then you say what is in it, and how sure you are.

Write your guess before you start: my answer will be right within ______ percent of the true value, because ______.

::: lab lab:sol-colour-meter (The colour meter, and sixteen drops) {kind=home kit=kitchen,pharmacy,measuring materials="food-colour 1 mL, epsom-salt 2.5 g, washing-soda 2.5 g 5 %, baking-soda 2.5 g, citric-acid 2.5 g 5 %, water, syringe 4 pieces, gloves 4 pieces, safety-glasses 2 pieces, pocket-scale 1 piece"}

The lab has two parts. The colours take about an hour, and the drops take half an hour. @fig:sol-lab-setup shows what stands on the table.

::: figure fig:sol-lab-setup {fig=p2-02-lab-setup width=1}
Upper row: the food colour, the stock, and the tools. Middle row: the seven known glasses with their stock, and the unknown one. Lower row: the four powders, the pocket scale, three small syringes and the plate for the drops. Not to one scale.
:::

::: safety {ghs=GHS07}

The pictogram is the exclamation mark. It stands for washing soda and citric acid, which irritate the eyes.

- **Wear:** everybody at the table wears safety glasses while the powders and the drops are out, the second person too. Both of you wear gloves for the drops. The food colour stains cloth.
- **Work:** all cups stay open. Never pull two liquids into one syringe: washing soda and citric acid make gas, and a closed syringe can burst. No lamp with a plug stands near the water.
- **Never mix with a cleaning product.** You need the materials of the list and nothing else.
- **Not for food.** The cups, the plate and the syringes do not go back to the kitchen. Nobody drinks from them.
- **The pocket scale:** it can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **A spill:** wipe it with a wet cloth.
- **Throw away:** all of it goes down the sink with water.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Swallowed:** rinse the mouth, and call the poison centre [@pubchem2026].
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**Part one: the glasses.** You need eight equal clear glasses with straight walls, a jar for the stock, a kitchen scale, the 10 mL syringe, a sheet of white paper and a phone.

1. **The stock.** Put one drop of blue food colour into 200 mL of water and stir. It must look like the first glass of the row in @fig:sol-opening.
2. **The known glasses.** Put 2.0, 4.0, 6.0, 8.0, 10.0 and 12.0 mL of stock into six glasses. Set each glass on the scale and add water until the liquid has 100 g. A seventh glass gets 100 g of plain water.
3. **The unknown.** Leave the room. The second person puts between 3 and 11 mL of stock into the last glass, fills it to 100 g and writes the number on a hidden paper.
4. **The place.** Stand the white paper in front of a window with no direct sun, or build the box of @fig:sol-phone-colorimeter with a battery lamp. Fix the phone, for example between books. Switch off the flash. A filter must be off too.
5. **The pictures.** Put the plain glass on the left and another glass on the right. Take a picture. Change the right glass only, until all seven others have had their turn. Last, empty one of the blue glasses, rinse it and give it 100 g of plain water. Stand it next to the plain glass, for a picture that should show no difference.
6. **The numbers.** Open each picture in a program that shows the red number of a point. Read it at five points in the middle of each glass, and take the mean.

| Stock, mL | Simulated red, plain glass | Simulated red, blue glass | $A$ | Your red, plain | Your red, blue | Your $A$ |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 231 | 233 | -0.01 | | | |
| 2.0 | 231 | 209 | 0.10 | | | |
| 4.0 | 231 | 188 | 0.20 | | | |
| 6.0 | 231 | 172 | 0.29 | | | |
| 8.0 | 231 | 157 | 0.38 | | | |
| 10.0 | 231 | 140 | 0.48 | | | |
| 12.0 | 231 | 126 | 0.58 | | | |
| the unknown | 231 | 162 | 0.35 | | | |

**Part two: the drops.** Rinse the syringe. It serves for the Epsom salt now, and the three small ones for the other liquids. You also need the pocket scale of the Measuring kit, with steps of 0.01 g, because a kitchen scale is too coarse for 2.5 g.

1. On the pocket scale, weigh 2.5 g of each powder into its own cup with 50 mL of water. Stir until the water is clear. Write the name on the cup and on its syringe.
2. Put a sheet of dark paper under a plate of clear plastic, or take a dark plate. Mark four rows and four columns, and give them the four names in the same order.
3. In a notebook, draw the sixteen places. Write "white", "bubbles" or "nothing" in each one, from the rules of @mod:sol-solubility-rules. Do this before the first drop.
4. Put two drops of the liquid of its row in each place. Then add two drops of the liquid of its column. The drops fall from above, and the syringe never touches the liquid.
5. Look at once, and look again after a quarter of an hour.

:::

## What you see, what the particles do, what the symbols say

**You see:** a row of blues from pale to dark. On the plate one pair turns white and two pairs make bubbles, each of them twice.

**The particles:** more dye molecules stand in the way of the red light, and the camera gets less of it. On the plate magnesium ions meet carbonate ions and leave the water together. Citric acid gives hydrogen ions to carbonate and to hydrogen carbonate, and carbon dioxide goes off as gas.

**The symbols:** for the colours it is $A = \varepsilon c l$, @eq:sol-beer-lambert. For the plate it is $\ce{Mg^2+(aq) + CO3^2-(aq) -> MgCO3(s)}$, and $\ce{HCO3-(aq) + H+(aq) -> H2O(l) + CO2(g)}$ for the bubbles in the baking soda.

## The analysis

**From the red number to the light.** The red number $v$ is not the light, as @pit:sol-pixel-is-not-light says. @fig:sol-pixel-curve has the rule as a curve, with the two numbers of the pitfall.

::: figure fig:sol-pixel-curve {fig=p2-02-pixel-curve width=1}
The light that belongs to each number of the picture file. The curve hangs below the line, so dark glasses are darker than their numbers look.
:::

This table has the light for some numbers. Between them, draw a curve or use the formula.

| $v$ | 100 | 120 | 140 | 160 | 180 | 200 | 220 | 240 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Light | 0.127 | 0.188 | 0.262 | 0.352 | 0.456 | 0.578 | 0.716 | 0.871 |

1. **The absorbance.** Divide the light of the plain glass by the light of the blue one. The logarithm to base ten is $A$.
2. **The test of the meter.** Two plain glasses should give $A = 0$. If your last picture gives more than 0.02, one side gets more light. Turn the paper or move the glasses, and take all the pictures again.
3. **The line.** Plot $A$ against the share $x$ of the stock, which is the number of millilitres in 100 mL. Fit a line, with the slope $B$. A spreadsheet does it with LINEST, and this function gives the scatter $s$ of the points too.
4. **The bow.** Plot the distance of each point from the line. If the ends lie low and the middle high, there is stray light. Use only the glasses below the bend.
5. **The unknown.** Read its share from the line. Its uncertainty is
$$ u(x) = \frac{s}{B} \sqrt{1 + \frac{1}{N} + \frac{(x - \bar{x})^2}{\sum_i (x_i - \bar{x})^2}}. $$ {#eq:sol-read-back}
Here $N = 7$ is the number of known glasses. The 1 under the root is for the reading of the unknown glass, and the rest is for the line. The simulated set has $B = 0.0484$ and $s = 0.0067$ and gives $7.2 \pm 0.15$.
6. **The hidden paper.** Write your answer and its uncertainty down. Then look.

**Which error counts?** One step of the red number near 140 is 0.007 in $A$. No camera can be better than its own steps, but the mean of five points helps. The syringe has marks, and you read them to about 0.1 mL. For the first known glass that is 5 percent of its stock. We let a computer do the whole lab 2000 times with both errors (@fig:sol-lab-spread). The syringe is the smaller of the two, and @eq:sol-read-back does not see all of it.

::: figure fig:sol-lab-spread {fig=p2-02-lab-spread width=1}
The answers of 2000 simulated labs for an unknown with 7.0 percent. The line has an error of the camera only, 0.007 in $A$. The bars also have an error of 0.1 mL in each volume of stock.
:::

**What this lab does not find.** You know the share of the stock, and not the concentration in mol/L, because no one told you how much dye is in a drop. If the label names the dye as Brilliant Blue FCF, you can estimate it. Measure the width $l$ of the glass and use $\varepsilon = \qty{1.30e5}{L/(mol cm)}$. A phone takes in a broad band of red, so expect too small a number.

**And the plate?** Compare it with @fig:sol-mixing-grid. That drawing shows what the rules foretell and not what somebody saw. Look well at Epsom salt with baking soda. The rules have no line for hydrogen carbonate. Write what you find there after a quarter of an hour, and what you would need to know to explain it.

## It did not work?

These are the causes that we expect, because no reader has sent a result yet.

- **All the blues are too pale.** The glass with 12 mL has $A$ below 0.3. Add one more drop of food colour to the stock, and make the glasses again.
- **They are too dark, and the line bends.** Dilute the stock with an equal volume of water.
- **The points jump.** The phone changed the picture from one shot to the next. Fix the brightness by hand if the camera allows it. The plain glass must be in each picture.
- **No white drop on the plate.** Baking soda and washing soda were exchanged, or the washing soda is a product with other things in it. Read the packet.

## Change one thing

- Look through the glasses from above, with the white paper below them. The way through the water is longer. Does $A$ grow as @eq:sol-beer-lambert says?
- Read the blue number in place of the red one. What does the line look like?
- Make a glass with 40 mL of stock. Where does it lie, compared with your line? Then dilute it by a known factor and try again.
