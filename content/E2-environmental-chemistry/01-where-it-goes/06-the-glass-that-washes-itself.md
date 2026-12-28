---
title: The Glass That Washes Itself
---

**Not yet tested by a person.** We planned this lab with the numbers of the chapter. No person has washed the glass yet. Each share that we print here is computed.

## The question

How fast does a box get clean when its source has stopped? A glass of coloured water is the box. The colour is the pollution. In each round you take a fifth of the water out and put clean water in.

Write three predictions before you start. After 5 rounds I have taken out five fifths, so the glass is (clean, half as strong, a third as strong). After 10 rounds I (can, cannot) still see the colour. The number of rounds until one half of the colour is gone is ______.

::: lab lab:wdg-wash-out (Ten rounds of clean water) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="red-cabbage 100 g, warm-water 250 mL, water, coffee-filter 1 piece, measuring-jug 1 piece, pocket-scale 1 piece, safety-glasses 2 pieces"}

This is a model with a kitchen colour. It says nothing about how to clean any real water. It takes about an hour, and half an hour before it for the juice.

::: safety {}

- **An adult** cuts the cabbage, and pours the warm water on it. The water is never hotter than 50 °C.
- **Wear:** safety glasses, everybody at the table, because coloured water can splash. Wear an old shirt, too. The juice stains cloth. Put a tray or an old towel under the glasses.
- **Only cabbage juice and tap water.** No other substance goes into a glass, and no cleaning product stands on the table.
- **Not for drinking.** Write NOT A DRINK on the jug, and nobody tastes the water. Wash the glasses and the jug with soap before they go back to the kitchen.
- **Small children and pets:** no child under six years and no pet is in the room while the lab runs. Older children work beside an adult.
- **A wet floor** is slippery. Wipe up each spill at once.
- **A broken glass:** an adult picks up the pieces, with shoes on and with a thick cloth. Clear plastic cups are the better choice, because wet hands drop things.
- **The scale:** a small scale often has a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. The lid of the battery stays closed. If you think that a child has swallowed one, call the poison centre or the emergency number at once, and do not wait for a sign. After the lab the scale goes where no small child can reach it.
- **In an eye:** rinse at once with much running water. Contact lenses come out if this is easy, and the water goes on. Somebody calls the poison centre or the emergency number while you rinse. Do not stop until they tell you to. If nobody can call, rinse for at least 15 to 20 minutes first [@poisoncontrol2026].
- **Throw away:** the coloured water goes into the sink. The cabbage goes to the food waste.
- **If something goes wrong, call the poison centre.** If somebody cannot breathe, has a seizure or cannot be awakened, call the emergency number at once. Write both numbers here before you start: ______ and ______

:::

**What you need.** Red cabbage, 100 g. A clear glass or cup that holds 300 mL, with straight sides. A measuring jug. A small cup on which you mark the heights of 20 mL and of 40 mL, with 20 g and 40 g of water on a pocket scale. Eight small clear cups of one kind, two litres of tap water, a spoon, a pen, white paper, and safety glasses for everybody. @fig:wdg-lab shows the table.

::: figure fig:wdg-lab {fig=e2-01-lab-wash-out width=1}
What stands on the table. Left: the glass, which is the box. In the middle the marked cup, which takes a fifth out and brings a fifth in. Right: the scale of six cups, and below it the sample of one round. The colours are our drawing and no photograph.
:::

**The juice.** The adult cuts 100 g of red cabbage into small pieces and pours 250 mL of warm water on it. Stir, wait for half an hour, and pour the juice through a coffee filter.

**The scale.** Make it first, so that your eye does not know the result.

1. Pour the juice into the jug, and fill up with tap water to 260 mL. Stir. This is the full colour.
2. Take 20 mL of it into a small cup, and write 100 on it.
3. Make five more cups with full colour and tap water: 16 and 4 mL, 10 and 10 mL, 6 and 14 mL, 4 and 16 mL, 2 and 18 mL. Write 80, 50, 30, 20 and 10 on them. This is your scale.

**The rounds.**

4. Pour 200 mL of the full colour into the glass. This is round 0, and it has the colour of the cup 100.
5. Take out 40 mL with the marked cup, and pour it into the sink. This is a fifth.
6. Put in 40 mL of tap water, and stir. That was one round.
7. Take 20 mL into a small cup, hold it beside the scale on white paper, and write down between which two cups it stands. Pour it back into the glass.
8. Do ten rounds.

| Round | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Computed share, percent | 100 | 80 | 64 | 51 | 41 | 33 | 26 | 21 | 17 | 13 | 11 |
| I see it between | | | | | | | | | | | |

:::

## What you see, what the particles do, what the symbols say

**You see:** the colour should fade in each round. The first rounds change it much, and the last ones hardly. After ten rounds you have poured away twice as much water as the glass holds, and by our sum a tenth of the colour is still there.

**The particles:** in each round a fifth of the water leaves, and a fifth of the colour molecules that are in it leave as well. At first a fifth of many, and at the end a fifth of few. No molecule of the colour is left behind on purpose. Some of them are in the glass from the first round to the last, by chance.

**The symbols:** after $n$ rounds the share is $0.8^{\,n}$. A round is a step of time. A fifth leaves in each, so $k = 0.2$ per round.

## The analysis

1. **Draw it.** Plot what you saw against the number of rounds, as dots. For "between 50 and 30" put a dot at 40, and draw a line up and down to 50 and to 30. This line is as much a part of your result as the dot.
2. **The half.** Read from your curve after how many rounds one half is left. Computed: a little more than three.
3. **The residence time.** From @eq:wdg-tau-k you expect $1/0.2 = 5$ rounds. But read from the curve after how many rounds 37 percent are left. Computed: 4.5. Why are the two not the same? In the glass a fifth leaves all at once, and in a tub it leaves bit by bit. While it leaves bit by bit, clean water is already mixed in. With small steps the two numbers come together (@der:wdg-approach).
4. **The clean glass.** After how many rounds is less than one percent left? Compute it: $0.8^{\,n} = 0.01$ gives $n = \log 0.01/\log 0.8 = 20.6$, so 21 rounds. You would need 840 mL of clean water for a glass of 200 mL.

**What your data rule out.** "Five times a fifth is all of it." If this were true, the glass would be clear after round 5. Is it?

**Errors that a repeat does not show.** Cabbage juice changes its colour with the pH, and tap water has its own pH. So the *kind* of colour can change while you wash, from purple towards blue. Then judge how strong it is, and not which colour it is. That is hard, and it is why we made the scale with tap water too. Another error hides in the marked cup. If you always take out 45 mL and put in 40, the glass gets emptier, and each round takes a larger share.

## It did not work?

These are the causes that we expect, because nobody has sent a result yet.

- **The colour is gone after four rounds.** The juice was too thin. Take 200 g of cabbage the next time, and cut it finer.
- **All cups look alike.** Look down into the cups from above and not from the side. The way through the water is longer, and you see more colour.
- **The colour jumps from purple to blue in the first round.** Your water is hard. Make the scale and the first glass with the same water, and let both stand for five minutes.

## Change one thing

- *A source that goes on.* Put a spoon of juice, 5 mL, into the glass in each round, and take 35 mL of tap water. Does the colour go to zero now? Where does it stop? Compute it first with $m_\infty = S\tau$. E1 has the same question with drops (@sec:pil-buckets).
- *Smaller bites.* Take out a tenth and do twenty rounds. You use the same amount of clean water. Is the glass cleaner at the end? Computed: 12 percent are left in place of 11.
- *One big bite.* Pour out the whole glass and fill it once. You used 200 mL and it is nearly clean. Why can nobody do this with the air?
