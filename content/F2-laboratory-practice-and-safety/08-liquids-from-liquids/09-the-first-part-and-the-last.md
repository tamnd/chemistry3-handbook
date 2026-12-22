---
title: The first part and the last
---

**For a school or university laboratory only.** Hot glass, steam and running water stand close to each other here. The still is set up by a trained person, who watches it from the first drop to the last. This page tells what the experiment shows and how to treat its numbers. The working instructions and the safety plan come from your laboratory. The temperatures below are simulated: the program in `data/F2/salt-water-still/` made them, and no such flask was boiled. No person has tested this page yet.

::: lab lab:dis-coloured-water (The first part and the last) {kind=supervised level=upper data=salt-water-still}

**What it shows.** Salt water with a blue food colour is distilled. Two thermometers are read, one in the liquid and one at the arm (@sec:dis-thermometer). Three receivers take the first part, the middle and the last part. Then the parts are checked, first with the eye and then with something that sees better than the eye.

**The idea.** Salt and dye do not boil, so one distillation is enough. If the distillate is not pure, something has *carried* the salt over, and that is no matter of boiling points. A drop of the solution of silver nitrate shows it. Silver ions and chloride ions form a white solid that hardly dissolves, so a trace of salt makes the drop cloudy.

::: safety {ghs=GHS03,GHS05,GHS09}

<!-- chb:allow W002, W006 the fixed wording of the law -->
- **Silver nitrate,** as the solid. Danger. May intensify fire; oxidiser (H272). Causes severe skin burns and eye damage (H314). "Very toxic to aquatic life with long lasting effects" (H410) [@pubchem2026]. The thin solution for the test has its own label, and that label counts. It leaves dark spots on skin and cloth. Only the trained person drips it, with gloves and safety glasses.
- **Heat:** the flask, the head and the bath burn the skin, also some time after the end. Steam burns worse than water of the same temperature, because it gives off its heat when it turns liquid on the skin.
- **Pressure:** the still has an open end the whole time (@sec:dis-never-closed).
- **Never dry:** the heat goes away while there is still liquid in the flask (@sec:dis-never-dry).
- **Wear:** safety glasses and a laboratory coat, for everybody who stands near.
- **In an eye or on the skin:** rinse at once with a lot of running water, call the emergency number or the poison centre while you rinse, and do not stop until they tell you to.
- **Throw away:** what has silver in it goes into the container for silver, never into the sink. The laboratory says where the rest goes. Nobody drinks the distillate, because the glass has held other things before.

:::

**The simulated numbers.** At the start there are 200.0 g in the flask, and 10.0 g of them are salt.

| In the receivers, g | In the liquid, °C | At the arm, °C |
| --- | --- | --- |
| first drop | 100.9 | 100.1 |
| 20 | 101.0 | 100.0 |
| 40 | 101.1 | 100.0 |
| 60 | 101.2 | 99.9 |
| 80 | 101.5 | 100.0 |
| 100 | 101.9 | 100.0 |
| 120 | 102.4 | 100.0 |
| 140 | 103.3 | 100.0 |

| Part | From, to | To the eye | With silver nitrate |
| --- | --- | --- | --- |
| A | 0 to 20 g | clear | cloudy |
| B | 20 to 80 g | clear | clear |
| C | 80 to 140 g | clear | clear |
| the flask, one drop, thinned | | pale blue | thick and white |

**Your work.**

1. Draw both temperatures against the grams collected. Which of the two tells you what comes over, and which tells you what stays?
2. How much salt is in 100 g of the liquid at the start, and how much after 140 g have come over?
3. 100 g of water at 100 °C can hold 39 g of salt [@seidell1919]. At how many grams in the receivers would the first grains fall out in the flask? Why does the trained person stop long before that?
4. All three parts are clear to the eye. What does the silver nitrate say, and where can it come from?
5. Suppose that one drop of 0.05 g jumped from the boiling flask into A. How much salt is that, and how many times is the blue thinner in A than in the flask?
6. How would you find out whether it was a jump or a receiver that was not clean?

:::

## Compare

Do your own work first.

- **Two thermometers.** @fig:dis-lab-coloured-water has the curves. The arm stays within 0.1 °C of 100.0 °C from the first drop to the last, because what turns liquid there is water. The flask climbs, and it climbs faster and faster, because the same salt sits in less and less water.
- **The brine.** At the start 10.0 g in 200 g, that is 5.0 g in 100 g. At the end there are 60 g left, with the same 10.0 g of salt: 16.7 g in 100 g.
- **The first grains.** 10.0 g of salt need $10.0/0.39 = 25.6$ g of water. At the start there are 190 g, so 164 g may come over. But a wet crust of salt on hot glass jumps and spits, and after it comes the dry flask. The stop at 140 g comes 24 g before the first grains, and 50 g of water are still in the flask.

::: figure fig:dis-lab-coloured-water {fig=f2-08-lab-coloured-water width=0.85}
The simulated distillation. The upper points are the liquid in the flask, and the lower ones are the vapour at the arm. The dashed line is where the first grains of salt would fall out.
:::

- **Part A.** It has chloride in it, and B and C have none that the test can see. So it did not come from the boiling, or all three would have it. Either the flask jumped once at the start, or receiver A had been rinsed with tap water, which has chloride in it too.
- **One drop.** 0.05 g of the liquid hold 2.5 mg of salt. In 20 g this is 0.13 g of salt in a kilogram, and the test sees it at once. The blue is thinner by a factor of 400. The eye sees no blue, and it is not to blame. It was the wrong instrument.
- **Jump or glass?** Ask with a blank. Somebody rinses the receiver in the same way as before, with nothing distilled, and gives the last rinse the same drop. If it turns cloudy, it was the glass. If it stays clear, it was the flask, and the next one is filled less and boils over chips of pottery or a stirrer.

**What can you conclude?** "Clear" is a word about an eye, and "pure" is a word about a substance. Between them lies a factor that you can compute, here some hundreds.

**Change one thing.** Somebody forgets to change receivers and collects A, B and C in one. How thin is the salt of the drop now, and would you still find out where it came from?
