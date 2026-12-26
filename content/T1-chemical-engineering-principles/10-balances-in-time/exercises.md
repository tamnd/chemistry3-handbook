---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with a line, and write *in* and *out* beside it. The numbers are our round numbers, if no source stands beside them. For water take $c_p = 4.19$ kJ/(kg K).

## First steps

::: exercise exr:tim-rain-barrel {level=1 kind=computation}
A rain barrel holds 200 L, and there are 50 L in it. In a shower the roof gives 2.5 L/min. The small tap at its foot is not fully closed, and 0.5 L/min runs out.

- *(a)* How fast does the content grow? When is the barrel full?
- *(b)* After half an hour somebody closes the tap. When is it full now?
- *(c)* The rain ends just when the barrel is full, and the small tap is open again as before. How long does the water last?
:::

::: exercise exr:tim-level-from-flows {level=1 kind=data views=true}
@fig:tim-problem-level-from-flows shows the two flows of a tank. At the start there are 100 L in it.

::: figure fig:tim-problem-level-from-flows {fig=t1-10-problem-level-from-flows width=1}
For @exr:tim-level-from-flows. The inflow stays the same, and the outflow grows evenly.
:::

- *(a)* Say in words what the content does in the first 20 minutes and in the next 20 minutes.
- *(b)* When is there the most water in it, and how much is it? Use the area.
- *(c)* How much is in it after 40 minutes?
- *(d)* The flows go on like this. Is the tank empty before minute 50?
:::

::: exercise exr:tim-salt-after-an-hour {level=1 kind=computation}
A stirred tank holds 300 L of water with 6.0 kg of salt. Clean water runs in with 10 L/min, and the same flow runs off.

- *(a)* How large is the mean time?
- *(b)* How much salt is left after an hour, and what is the concentration?
- *(c)* The tank may be used again below 0.20 g/L. How long does this take, and how much water does it need?
- *(d)* The flow is doubled. What changes in (c)?
:::

::: exercise exr:tim-lakes {level=1 kind=data}
Use the numbers of @sec:tim-lakes.

- *(a)* How much water leaves Lake Superior in one year, and how much leaves Lake Erie?
- *(b)* Lake Erie is far smaller. Why can more water leave it than leaves Lake Superior? Look at a map.
- *(c)* A substance stops flowing in. Which share of it is left in each lake after 10 years, in the model of a stirred tank?
- *(d)* A person holds 40 L of water, and a tenth of it is exchanged in a day. How many litres are this? Nobody drinks so much. Where can the rest come from?
:::

::: exercise exr:tim-lid-or-no-lid {level=1 kind=computation}
A pot with 2.0 kg of soup stands on a plate that gives it 500 W. The kitchen has 20 °C, and so has the soup at first. Without a lid the pot loses 8 W for each degree above the kitchen, with a lid 4 W. Take $c_p$ of water.

- *(a)* Where does the soup come to rest without a lid?
- *(b)* Where does the curve aim with the lid? Does the soup boil?
- *(c)* How large is the mean time with the lid? When does it boil?
- *(d)* Now it boils with the lid on. To how many watts can the plate be turned down so that the soup stays at 100 °C?
:::

## Two ideas at once

::: exercise exr:tim-water-tower {level=2 kind=data views=true}
A pump gives a water tower 50 m³ in each hour, day and night. @fig:tim-problem-water-tower shows what is in the tower.

::: figure fig:tim-problem-water-tower {fig=t1-10-problem-water-tower width=1}
For @exr:tim-water-tower. The content of the tower during one day.
:::

- *(a)* How much does the town take in each hour, in each of the five parts of the day?
- *(b)* Draw the flow to the town above the content. Mark the pump as a flat line. Where do the two cross?
- *(c)* How much does the town take in the whole day? Which check do you have?
- *(d)* How large must the tower be at least, so that it neither overflows nor runs empty on such a day?
:::

::: exercise exr:tim-silent-gauge {level=2 kind=computation}
A tank for vegetable oil holds 500 m³. At 6:00 there are 120 m³ in it. The meter at the way in shows 45 m³/h the whole day. The meter at the way out shows 30 m³/h until 10:00, and then the valve there is closed. The gauge for the level shows 36 percent at 10:00, and at 13:00 it still shows 36 percent.

- *(a)* How much is in the tank at 10:00? Does the gauge agree?
- *(b)* How much is in it at 13:00? What does this say about the gauge?
- *(c)* When does the tank overflow?
- *(d)* Both meters can be wrong by 2 percent. By how much can your sum for 13:00 be wrong? Does this save the gauge?
- *(e)* Which one line would you put on the screen of the control room?
:::

::: exercise exr:tim-two-doses {level=2 kind=computation}
In a basin with 2000 L a dye shows how the water moves. The water runs through with 100 L/min, and the basin is stirred. At time zero 10 g of the dye are put in, and 20 minutes later another 10 g.

::: figure fig:tim-problem-two-doses {fig=t1-10-problem-two-doses width=1}
For @exr:tim-two-doses. The first dose is drawn. The second one is for you.
:::

- *(a)* What is the concentration right after the first dose, and right before the second one?
- *(b)* And right after the second one? Draw the curve on into @fig:tim-problem-two-doses.
- *(c)* After how many minutes is it back at 5.0 mg/L?
- *(d)* Now a dose of 10 g comes every 20 minutes, for ever. Between which two values does the curve go up and down in the end?
:::

::: exercise exr:tim-bedroom {level=2 kind=data}
One person sleeps in a room of 25 m³ and breathes out 0.012 m³ of carbon dioxide in an hour. Outside there are 420 ppm. The table is made up with a model.

| Time after going to bed, h | 0 | 1 | 2 | 3 | 4 | 6 | 8 |
| -------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Carbon dioxide, ppm | 420 | 816 | 1081 | 1259 | 1378 | 1511 | 1571 |

::: figure fig:tim-problem-bedroom {fig=t1-10-problem-bedroom width=1}
For @exr:tim-bedroom. The points of the table. Draw the flat line to which they go.
:::

- *(a)* How steep is the curve at the beginning, by the account? Compare it with the first hour.
- *(b)* To which value does the curve go? Guess it from the figure.
- *(c)* How much fresh air comes in in an hour? Find it from the end.
- *(d)* Find it a second time, from the mean time.
- *(e)* How much fresh air would keep the room below 1000 ppm all night?
:::

::: exercise exr:tim-double-stream {level=2 kind=computation}
A tank with a hole near its foot gets 3.0 L/min and rests at 8 cm above the hole. The outflow follows the root law of @sec:tim-hole.

- *(a)* Where does it rest with 6.0 L/min, and where with 4.5 L/min?
- *(b)* The rim is 25 cm above the hole. Which inflow is the largest that the tank can bear?
- *(c)* A second hole is made beside the first one, just as large. Where does the level rest with 3.0 L/min?
- *(d)* A friend says: "Twice the holes, half the level." For which kind of outflow would this be right?
:::

::: exercise exr:tim-car-park {level=2 kind=context views=true}
@fig:tim-problem-car-park shows how many cars stand in a car park.

::: figure fig:tim-problem-car-park {fig=t1-10-problem-car-park width=1}
For @exr:tim-car-park. Nobody has counted at the gate. Only the content is known.
:::

- *(a)* How many more cars come than leave between 7 and 9 o'clock, in each hour?
- *(b)* Between 9 and 15 o'clock the curve is flat. A guard says: "Six hours, and not one car has moved." What do you answer?
- *(c)* A second guard has asked drivers. Between 9 and 15 o'clock a car stays 2 hours on average. How many cars come in each hour, then?
- *(d)* Can you say from the figure at what time the most cars drove *out*?
- *(e)* How many counters at the gate do you need so that you know everything? How many if the content is known, too?
:::

::: exercise exr:tim-air-the-class {level=2 kind=computation}
A classroom has 180 m³ and 2400 ppm of carbon dioxide after a lesson. Outside there are 420 ppm. An adult opens all the windows, and nobody leans out. Now 900 m³ of fresh air come in each hour.

- *(a)* The class goes out. When is the air at 1000 ppm?
- *(b)* The class stays in and breathes out 0.45 m³ in an hour. Where does the curve end now, and when is it at 1000 ppm?
- *(c)* There is a wind, and each hour 1800 m³ come in. How long does it take with the class inside?
- *(d)* Write one sentence for the door of the classroom. It needs no formula.
:::

::: exercise exr:tim-dry-summer {level=2 kind=computation}
A lake has an area of 2.0 km². A river brings 8.0 m³/s, and the lake runs over a flat sill. For each metre that the lake stands above the sill 4.0 m³/s run out. Nothing evaporates and nothing seeps away.

- *(a)* How high does the lake stand above the sill?
- *(b)* In a dry summer the river falls to a half. Where does the lake go?
- *(c)* Write the account for the level, and find the mean time. Mind the units.
- *(d)* How high is the lake a week after the river has fallen?
- *(e)* A village measures the river *below* the lake. What does it notice of a storm that doubles the upper river for three hours?
:::

## Three stars

::: exercise exr:tim-not-so-clean-water {level=3 kind=derivation}
In @thm:tim-washout the new water is clean. Now it brings the concentration $c_\mathrm{in}$ with it.

- *(a)* Write the account of the salt.
- *(b)* Where does the concentration come to rest?
- *(c)* Show that $c = c_\mathrm{in} + (c_0 - c_\mathrm{in})\,\mathrm{e}^{-t/\tau}$ obeys the account and starts at $c_0$.
- *(d)* Which old results are hidden in it? Put in $c_\mathrm{in} = 0$ and then $c_0 = 0$.
- *(e)* A fish tank has 50 mg/L of nitrate, and the tap water has 10 mg/L. The water is changed slowly by a thin stream. After how many mean times is it at 20 mg/L? And at 10 mg/L?
:::

::: exercise exr:tim-area-is-stored {level=3 kind=derivation}
In @sec:tim-two-flows the area between the flows was the water that is stored.

- *(a)* Show this for flows that stay the same for a while and then jump to another value.
- *(b)* Why is it right for flows that change smoothly, too?
- *(c)* Show that a content can have its largest value only where the flows cross, or at the beginning, or at the end.
- *(d)* In @fig:tim-flow-above-level-below the content is $V = 20 + 6t - 0.3t^2$, in litres and minutes. Check it at the start, and check its slope against the two flows.
- *(e)* After minute 20 the pump runs on. When is the tank empty? Your friend puts $V = 0$ into the formula of (d) and gets 22.9 min. What is wrong?
:::

::: exercise exr:tim-window-a-hand-open {level=3 kind=estimation}
A flat has 70 m² and no fan. It is winter, and one window stands open by the width of a hand. *How long does it take until the air of the flat has changed once?* Estimate it.

- *(a)* Estimate the volume of the flat, and the open area of the window.
- *(b)* Air has to go in *and* out through the same gap. How fast does it move there? Think of a curtain that moves a little.
- *(c)* What is the mean time?
- *(d)* Two people live there and breathe out 0.018 m³ of carbon dioxide each in an hour. Where does the air come to rest?
- *(e)* The window is opened wide instead. What is your new mean time?
- *(f)* Which of your guesses is the worst one, and by which factor can it be wrong?
:::

::: exercise exr:tim-half-in-an-hour {level=3 kind=context}
*Can it be true?* We wrote this advertisement for the book: "Our filter takes half of the dirt out of your pool in the first hour. So after two hours your pool is clean."

- *(a)* How much of the dirt is left after two hours, and how much after five?
- *(b)* Which mean time belongs to "half in the first hour"?
- *(c)* The pool has 30 m³. How much water does the filter take in an hour, if it catches all the dirt that comes to it?
- *(d)* When is 1 percent left?
- *(e)* How would the water have to move so that the advertisement is right?
- *(f)* Each hour 10 g of new dirt fall into the pool. How much dirt is in it in the end?
- *(g)* Which question do you send to the maker?
:::

::: exercise exr:tim-the-tank-that-grows {level=3 kind=derivation}
*Break it.* A friend hands you this page.

> A stirred tank has 100 L of water with 2.0 kg of salt. Clean water runs in with 6 L/min, and 4 L/min run out. The mean time is content over outflow, so it is $100/4 = 25$ min. After 50 minutes, that is two mean times, 13.5 percent of the salt is left, so 270 g. In 100 L this is 2.7 g/L.

- *(a)* The page has two mistakes. Find the first one with the account of the *water*.
- *(b)* Write the account of the salt. Which share of it leaves in one minute at the start, and which after 50 minutes?
- *(c)* Will more or less salt be left than the friend says? Answer without a sum.
- *(d)* Show that $m = m_0 \left(\dfrac{100}{100 + 2t}\right)^2$ obeys the account, with $t$ in minutes. How much salt is left after 50 minutes?
- *(e)* What is the concentration then? Which of the two numbers of the friend was further off?
- *(f)* The tank holds 300 L. Up to which time may you use the formula?
:::
