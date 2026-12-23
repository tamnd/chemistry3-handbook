---
title: Three cups without a cap
---

**Not yet tested by a person.** We planned this lab with Henry's constants and with a small program. Nobody has put these cups on a scale yet, so each reading that we print here is simulated.

## The question

You open a bottle and pour two cups. One cup stays cold and the other one gets warm. Which of them loses more gas in half an hour, and how much more? A scale that shows 0.01 g can tell you.

Write down your guess before you start: the ______ cup loses more, by about ______ g, because ______.

::: lab lab:mix-fizzy (Three cups without a cap) {kind=home kit=kitchen,pharmacy,measuring,models adult=true materials="sparkling-water 200 mL, water, warm-water 500 mL, ice 200 g, toothpicks 1 piece, safety-glasses 2 pieces, pocket-scale 1 piece, thermometer 1 piece"}

Cup C has cold sparkling water and stays cold. Cup W has the same sparkling water and gets warm. Cup S has still water and gets warm beside W. It tells you how much water goes into the air.

::: safety {ghs=none}

- **Open cups only.** Sparkling water makes gas for a long time. Never put it into a jar with a lid, a closed syringe or a bag, and never shake or warm the closed bottle. A closed vessel can burst.
- **The bottle:** it stays in the fridge and does not come near the warm bath. Open it slowly, with the cap away from every face.
- **Wear:** safety glasses, one pair for each person at the table, the adult too, from the opening of the bottle on. The list counts two persons.
- **Warm water:** the bath has 40 °C at most. An adult fills it, because water from the tap can be much hotter and burns the skin.
- **Plastic cups, no glass.** A cold glass can crack in a warm bath.
- **Not for food.** Nobody drinks from the three cups. The cups and the spoons do not go back to the kitchen.
- **The thermometer:** take no old one with mercury in it, because the vapour is poisonous when the glass breaks. If one of glass with a coloured liquid breaks, only the adult picks up the pieces, with thick paper and with shoes on.
- **The toothpick:** you need it only for the last part. It has a sharp point, so keep it away from the eyes.
- **Wet floor:** wipe up spilled water at once, because you can slip on it.
- **The scale** runs on its battery and never on a cable, because water is near. Some pocket scales have a button battery in them, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. A thermometer with a display can have one too. So the lid of the battery stays closed, and after the lab both things go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Throw away:** pour everything down the sink.
- **Under 14 years:** an adult stays at the table.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:mix-lab-bubbles has the things. You need three plastic cups of about 250 mL, all alike, with a mark C, W or S. Each has its own plastic spoon, which stays in the cup the whole time, also on the scale. The scale is a pocket scale that shows 0.01 g and carries 150 g. Take a bottle of sparkling water with nothing else in it, and put it into the fridge for a night, together with a plastic cup of still water.

::: figure fig:mix-lab-bubbles {fig=p3-10-lab-bubbles width=1}
Two baths, three open cups and one scale. The bottle is back in the fridge.
:::

**Do it.**

1. The adult makes the warm bath: a bowl with 500 mL of water of 40 °C at most. You make the cold bath: a bowl with ice and cold water. The water in each bowl is not higher than the water in the cups will be, so that no cup swims.
2. Pour 100 mL of still water into S. Open the bottle and pour 100 mL into C and 100 mL into W, slowly along the wall. Close it and put it back into the fridge. Dry each cup outside and weigh it with its spoon. This is time zero.
3. Put C into the cold bath, and W and S into the warm one.
4. Every 5 minutes stir each cup ten times, always in the same way. Take it out, dry it outside, weigh it and put it back. Dry C with care, because dew sits on a cold cup and weighs something.
5. Read the temperature in S and in the ice water each time. Do not put the thermometer into a cup with gas, because drops stick to it.
6. Stop after 30 minutes.

| Time, min | C has lost, g | W has lost, g | S has lost, g | W less S, g |
| --- | --- | --- | --- | --- |
| 5 | 0.06 | 0.21 | 0.03 | 0.18 |
| 10 | 0.09 | 0.35 | 0.10 | 0.25 |
| 15 | 0.12 | 0.45 | 0.17 | 0.28 |
| 20 | 0.13 | 0.53 | 0.25 | 0.28 |
| 25 | 0.13 | 0.59 | 0.33 | 0.26 |
| 30 | 0.14 | 0.67 | 0.40 | 0.27 |

All numbers are simulated, for a cold cup at 5 °C and a warm cup that comes to about 28 °C. The two cold cups cool the bath, so no cup reaches 40 °C. The end values for the gas come from Henry's law. The *speeds* and the loss of water are guesses, and your cups will have others.

:::

## What you see, what the particles do, what the symbols say

**You see:** strings of bubbles in W, more than in C, and after some minutes fewer of them. The number of W falls all the time, and the number of S falls too, without one bubble.

**The particles:** in W the molecules of water hold the carbon dioxide less well, because heat shakes it loose. So more of it is ready to go into a bubble. In both warm cups molecules of water go into the air as well.

**The symbols:** a bubble in an open cup has a pressure of about 1 bar, and it grows as long as the water holds more gas than belongs to 1 bar. So bubbles stop near $b = k \times \qty{1}{bar}$. In 100 g of water this is 0.27 g of carbon dioxide at 5 °C and 0.14 g at 28 °C, from the constants of @sec:mix-gas-in-water.

## The analysis

1. **Take the water away.** Compute W less S for each time. This is the gas that W has lost.
2. **The promise.** Both cups started with the same water. When the bubbles have stopped, W must have lost more than C, by $0.27 - 0.14 = 0.13$ g. Compute (W less S) less C for the last three rows and take the mean. The simulated set gives 0.14 g. It is near the promise, because we put the promise into it. What do yours give?
3. **Your own temperatures.** Compute the promise again with what your thermometer showed. In mol/(kg bar), $k$ is 0.0686 at 2 °C, 0.062 at 5 °C, 0.0341 at 26 °C, 0.0323 at 28 °C and 0.0306 at 30 °C. A cup that stands long in ice and water can go down to 2 °C, and then it can hold 0.30 g.

**What your data can rule out.** If warm water held *more* gas than cold water, (W less S) less C would be negative. A scale with 0.01 g sees this at once.

**What they cannot show.** You do not know how much gas went away while you poured. So you can test the difference between the cups and not the amount in one cup. After the bubbles have stopped, gas still leaves through the surface, slowly and without a sign, until the water is in balance with the room. So both losses go on growing, and the difference shrinks in the end.

**The largest error is the water in the air.** In our set S loses more than all the gas together. If W is a little warmer than S, or stands nearer to the window, the correction is wrong. Swap their places at each weighing. As a test, do the whole lab once with still water in both cups, in a fresh bath that again has 40 °C at most. W less S must then be zero, and what you find is your error.

## Change one thing

- Do the lab again on another day, with one clean wooden toothpick in W. Put it in before the first weighing and leave it there. Bubbles grow on the rough wood, so they should come faster. Does the end value change? It should not. The wood changes the speed, and $\mu$ sets the end.
- Take C out of the ice after half an hour and put it into the warm bath. How much more does it lose?
