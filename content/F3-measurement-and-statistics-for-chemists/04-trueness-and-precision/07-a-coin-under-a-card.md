---
title: A coin under a card
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the numbers that we print here are simulated.

## The question

Can you find the mass of a coin that you cannot see, on a scale whose zero is wrong, without any known mass? @eq:tru-hidden-offset says yes. And if the scale has a wrong factor on top of that, how would you notice?

Write down your guess before you start: the hidden mass that I compute will be within ______ g of the real one, because ______.

::: lab lab:tru-hidden-coin (A coin under a card) {kind=home kit=kitchen,pharmacy,measuring materials="coin 10 pieces, water, syringe 1 piece, safety-glasses 2 pieces"}

You need two people and about 40 minutes. One hides, and the other one computes.

::: safety

Read this first. Nothing here is poisonous, but small parts and water need care.

- **Wear:** safety glasses in part two, both of you, because a syringe that is pushed hard squirts, and its tip points up when you push the air out.
- **The coins:** a coin never goes into the mouth and stays away from small children, because they can choke on it. Count the coins before and after the lab. Wash your hands at the end, since coins have been in many hands.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children too. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup with soap. All coins go back into the purse.
- **If something goes wrong:** when somebody chokes or has swallowed a coin or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.** A kitchen scale with a step of 1 g or, better, 0.1 g. A sheet of stiff card, a little smaller than the pan. A coin, or three coins if your scale has a step of 1 g. For question 4 of the analysis you need ten coins of one kind. Two things of 50 to 300 g that stand well, for example a cup and a small box.

**Part one, the hidden coin.** @fig:tru-lab-pan shows the three weighings.

1. The first person lays the card on the pan, switches the scale on and waits until it shows zero. Now this person puts the coin under the card and covers the display with a hand. The second person looks away until the hand is there.
2. The second person puts the cup on the card. The hand goes away, and both write down the display $R_1$. The hand comes back before the cup is lifted, because the scale without the cup shows the secret.
3. Do the same with the box, $R_2$, and then with the cup and the box together, $R_{12}$.
4. The second person computes $R_1 + R_2 - R_{12}$ and says a number aloud. Only then does the coin come out.
5. Set the scale to zero, weigh the coin by itself, and write down the result.

::: figure fig:tru-lab-pan {fig=f3-04-lab-pan width=1}
The three weighings of part one. The coin lies under the card each time. The displays are simulated for a scale with a step of 0.1 g.
:::

If the scale switches itself off in the middle, begin again. When it comes back on, it takes the coin as a part of its new zero, and there is nothing left to find.

Do part one three times and take turns.

**Part two, the factor.** Take card and coin away. Put on the safety glasses, set an empty cup on the pan and press zero. Fill the syringe to 10 mL without air and empty it into the cup. Read the display after 10 mL, after 20 mL and after 50 mL.

:::

## What you see, what the crowd does, what the symbols say

**You see:** three displays that do not add up. The sum of the first two is larger than the third.

**The crowd:** think of all the readings that this scale could give for the cup. The coin has moved the whole crowd to the right and has not made it wider. So the readings of the cup look normal, and only the sum gives the coin away.

**The symbols:** with a wrong factor $c$ and a wrong zero $z$ the display is $R = c\,m + z$. In $R_1 + R_2 - R_{12}$ all that has a $c$ cancels, and $z$ stays. So part one is blind to $c$, and this is why part two is there.

## The analysis

We foretell how good part one can be. A display with a step of 0.1 g rounds each reading, and such a rounding has the standard deviation $0.1/\sqrt{12} = 0.03$ g. Three displays go into the hidden mass and one into the direct weighing. So the two results should differ typically by
$$ \sqrt{4} \times \qty{0.03}{g} = \qty{0.06}{g}, $$ {#eq:tru-lab-foretold}
and with a step of 1 g by 0.6 g. This is the best case, in which the scale does nothing worse than round.

1. **The coin.** Make a table with your three rounds: hidden mass, direct mass, difference. Are the differences as small as foretold? Do they have both signs?
2. **The zero.** Now compute $R_1 + R_2 - R_{12}$ for your scale *without* a coin. This is the test of an unknown scale, and you need no known mass for it.
3. **The factor.** In air, 10 mL of water at 20 °C give a display of 9.97 g on a good scale, as @eq:tru-air says. Draw your three displays against 9.97, 19.94 and 49.86 g. Is the deviation the same each time, or does it grow with the mass? Compare with @fig:tru-offset-or-factor and with our simulated run in @fig:tru-known-volume-check.
4. **Who is wrong?** If the deviation grows, it can be the scale, and it can also be the marks of the syringe. Which second test would tell them apart?

::: figure fig:tru-known-volume-check {fig=f3-04-known-volume-check width=0.8}
A simulated part two with 10, 20 and 50 mL, for a scale that shows 1.5 percent too much (dashed). The bars are what the hand with the syringe adds. At 10 mL the bias is hardly larger than its bar.
:::

| | Simulated | Yours |
| ----------------------- | ------- | ------- |
| $R_1$, cup, g | 212.6 | |
| $R_2$, box, g | 95.1 | |
| $R_{12}$, both, g | 300.3 | |
| Hidden mass, g | 7.4 | |
| Coin by itself, g | 7.5 | |
| Display after 10, 20 and 50 mL, g | 10.1, 20.3, 50.7 | |

For question 4 you can use the coins once more. In a country with the euro, ten coins of one euro have a mass of about 75.2 g (@sec:what-repeating-cannot-do). The scale meets the coins without the syringe. If it shows 1.5 percent too much there as well, it is the scale (@fig:tru-lab-two-suspects).

::: figure fig:tru-lab-two-suspects {fig=f3-04-lab-two-suspects width=1}
Two tests of one scale. The syringe and the scale both have a part in the first one, and only the scale has a part in the second. A fault that shows up in both belongs to the scale. The displays are simulated for a scale that shows 1.5 percent too much.
:::

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The hidden mass comes out as zero.** The coin was there when the scale made its zero.
- **It is off by several grams.** Something touched the card, or the box lay partly on the rim. Look if the card bends down and touches the scale beside the pan.
- **The display creeps.** The scale is warming up, or it follows its own zero. Leave it on for five minutes before you begin, and read soon after you put the thing down.
- **The three rounds do not agree.** Weigh the cup three times and look at the scatter first. A bias smaller than that cannot be seen in one round.

## Change one thing

- Do the three weighings in the order cup, both, box, cup. The last one is there for the drift. What do you do with the two values of the cup?
- Lay the coin into the dry, empty cup and not under the card. Foretell what $R_1 + R_2 - R_{12}$ gives now.
- Use three things in place of two: $R_1 + R_2 + R_3 - R_{123}$. How many coins does this contain?
