---
title: Twenty Pictures of a Grey Card
---

Does the root law hold in your kitchen? Your phone can tell you. A dull grey card does not change in ten minutes. If the pictures of it differ, then the difference is noise, or drift, or both.

**Write down a guess.** You take twenty pictures of the same card and read one small square in each. The readings scatter. Now you take the mean of the first four, of the next four, and so on. How much closer together do the five means lie: twice, four times, or less than twice?

:::: lab lab:noi-twenty-pictures (How much do the means of four pictures scatter?) {kind=home kit=kitchen adult=true materials="paper 2 pieces"}

::: safety {}

**Nobody has done this lab yet.** We planned it on paper and computed what should come out. If you do it, you are the first, and some step may not work as it is written.

- **Whom to call:** the emergency number and the poison centre of your country. Write both here before you start: ______ and ______. What to do is in @sec:a3-first-aid.
- **Two people, and one of them is an adult.** No child under six and no animal is in the room until all things are put away. A child cuts only beside an adult.
- **The sun:** choose a window with no direct sun on it and no sun in sight. The camera points into the room, away from the window. Nobody looks toward the sun, and the camera does not point at it (@sec:a3-light).
- **The window** stays shut. Nobody climbs on anything or leans on the glass. Card and phone stand on one table.
- **The phone** runs on its battery, without a cable. It stands on something firm that cannot tip.
- **Paper burns:** no candle, no heater and no hot lamp is near the card.
- **Safety glasses:** nobody needs them here, because nothing splashes and nothing flies.
- **Afterwards:** the scissors go back to their place first, then the books and the phone. The card and the scraps go into the waste bin or to the old paper. You keep the pictures or delete them. No step asks you to send them to anybody.

:::

**You need.** A phone with a camera that can wait before it takes a picture. A piece of dull grey cardboard, for example the back of a writing pad, about as large as a postcard. A strip of dull white paper. Scissors, a little sticky tape, some books. A clock. A window with daylight. A free program that shows the mean value of a square in a picture. Two such programs need no account: ImageJ, where the command is called Measure [@imagej2026], and GIMP, where the window with the histogram shows a mean. It takes about an hour.

::: figure fig:noi-lab-card {fig=a3-02-lab-grey-card width=1}
Left: the table from above. The light comes from the side, and the camera looks away from the window. Right: what the phone sees, with the three squares that you will read.
:::

1. **Set up the card.** Tape the white strip beside the grey card. Lean both upright on books, so that the light from the window falls on them from the side.
2. **Set up the phone.** It stands on more books, half a metre away, so that it sees both. No zoom, no flash, no filter, no night mode. Hold the focus and the brightness if your phone can do it (@sec:a3-phone).
3. **Take one picture and look at the values.** The white strip must stay under 250. If it is higher, make the picture darker and hold it there.
4. **Take twenty pictures,** one every half minute. Use the self timer, so that no finger pushes the phone. Touch nothing else. Both of you stay where you are, because a person in a bright shirt is a lamp too.
5. **Choose two squares on the card.** They have the same middle: a small one of about 10 by 10 points and a large one of about 300 by 300. The program tells you the size. Choose a third one on the white strip, also large.
6. **Read all three squares in each of the twenty pictures.** Take the same places each time. Write the values in the order of time.
7. **Draw lots.** Write the numbers 1 to 20 on scraps of paper, mix them and lay them out in five groups of four.

::::

## Work it out {#sec:noi-lab-work}

**The record first.** Draw the small square against the time in @fig:noi-lab-graph. Do you see fur, waves, or a walk? Then draw the large square into the same graph.

::: figure fig:noi-lab-graph {fig=a3-02-lab-twenty-means width=1}
Your record goes here. The faint points are one simulated afternoon with a small square, and their mean was set to zero.
:::

**Then the scatter.** Compute the standard deviation four times for the small square:

1. of the twenty single readings;
2. of the five means of four neighbours in time;
3. of the five means of the groups that the lots made;
4. of the twenty differences of the small square and the large one of the same picture.

Do the first three once more for the large square.

**Then the ratio.** Take each value through the curve of your phone from Chapter 1, or through the rule of that chapter. This gives shares of light. Divide the share of the card by the share of the white strip, and compute the scatter of the twenty ratios.

## Compare {#sec:noi-lab-compare}

Here is what should come out if the daylight fell by 8 percent in the ten minutes, the exposure of the phone jumped by 1.5 percent from picture to picture, and the small square trembled by 1.5 more. **These are computed numbers, the middle of 3,000 simulated afternoons. Nobody has measured them.**

| What | Card, small square | Card, large square |
| --- | ---: | ---: |
| Mean value | 121 | 121 |
| Scatter of single readings | 2.2 | 1.7 |
| Means of four in the order of time | 1.7 | 1.6 |
| Means of four by lot | 1.1 | 0.8 |
| Small square less large square | 1.5 | |

*By lot, the law holds.* The scatter falls from 2.2 to 1.1, by the factor $\sqrt{4} = 2$. The lots have broken up the order, and so the readings of one group do not know of each other.

*In the order of time, it does not.* Four neighbours share the light of their two minutes. If the light walks, they walk together, and their mean walks too. In the large square the fine trembling is gone, and nearly nothing but the walk is left. There the means are as bad as the single readings.

*Did you get another picture?* Then it is yours that counts. Perhaps the sky was even, and the means of neighbours were as good as those by lot. Perhaps your phone corrects the brightness by itself. Look at the record, and it tells you.

*The ratio is the best of all.* The light falls on the card and on the strip alike. In our simulation the ratio of the shares is 32.3 percent, and it scatters by 0.1. This is one part in 300, with a phone. The strip has taken out the clouds *and* the jumps of the exposure, because both squares have them. It is the second beam of @sec:noi-two-beams, for the price of a strip of paper.

*The difference of the two squares* keeps only the trembling of the small one. The light and the exposure are the same in both, and they fall out.

*How sure are your four numbers?* Not much. A standard deviation from five means is itself uncertain by about 35 percent (@eq:sca-s-of-s). So a 0.8 where the law says 1.1 is no contradiction. If you want to test the law and not only to see it, you need more groups.

*Is it shot noise?* Probably only a part of it. Before a phone stores a picture, a program has smoothed it and squeezed it. So the points of your small square know each other, and you cannot count photons with it. What the lab shows is what the *repeats* do.

## Change one thing {#sec:noi-lab-change}

- The size of the small square: 10, 20, 40 and 80 points wide. By how much should the scatter fall each time, if the points knew nothing of each other? Guess first. Then find the size after which a larger square brings nothing more.
- The hour: take ten pictures at noon and ten at dusk, and look at the small square. Which light is more grainy? The rule for the sun in the box holds at noon too. If the sun has reached the window, take another window.
- The strip: cover it with a second grey card, and compute the ratio of grey to grey. Is it steadier or not?

Write under your numbers: **these are for this phone, in this mode, on this day.**
