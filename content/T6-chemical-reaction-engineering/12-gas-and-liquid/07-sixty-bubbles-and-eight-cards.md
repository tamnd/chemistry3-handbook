---
title: Sixty bubbles and eight cards
---

**Not yet tested by a person.** Both labs were planned at a desk. The bubbles of the first one are drawn and not photographed, and the cards of the second are invented. If you do one of them, tell us what you found, also when it was something else.

## Which mean is the right one? {#sec:bub-lab-question}

@prop:bub-surface-and-size asks for *the* diameter of the bubbles. But no two bubbles are equal. So which number goes into the formula? In a real laboratory people take a close-up picture and measure a hundred bubbles on it [@uyar2024]. You do the same with sixty.

Guess first. On the picture most bubbles are small, and a few are large. Who has more of the air, the many or the few?

::: lab lab:bub-count-the-bubbles (Sixty bubbles) {kind=activity materials="paper 1 piece" kit=kitchen}

You need the picture, a pencil and a strip of paper. It takes half an hour. The bubbles are on paper, so nothing gets wet, and you do not make any.

::: figure fig:bub-lab-count-bubbles {fig=t6-12-lab-count-bubbles width=1}
Sixty invented bubbles, thirty in each half. The bar below shows how long 5 mm are in this picture.
:::

1. Lay the edge of the strip on the bar, and mark every millimetre on it, and also the halves. Now the strip is your ruler. It is right for your page or your screen, whatever its size.
2. Take the *left* half. Measure the diameter of each bubble to half a millimetre. Tick off each one, so that none counts twice.
3. Fill in the first two rows of the table.

| diameter $d$, mm | 1 | 1.5 | 2 | 2.5 | 3 | 4 | 5 | 6 | sum |
| :--- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| number $n$ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| $n\,d$ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| $n\,d^2$ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| $n\,d^3$ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |

4. Compute the other two rows and the sums.

**Compute.** The *plain mean* is the sum of $nd$ over the sum of $n$. The *mean for the surface* is the sum of $nd^3$ over the sum of $nd^2$. Which one is larger, and by how much?

:::

## What you should find {#sec:bub-lab-find}

Cover this part until you have two means.

The left half has 7, 7, 6, 4, 2, 2, 1 and 1 bubbles from 1 to 6 mm. If you have one or two more in a class and fewer in the next, that is the ruler, and it changes little.

- The plain mean is 2.15 mm.
- The mean for the surface is $664/183$ = 3.63 mm.

::: figure fig:bub-lab-size-histogram {fig=t6-12-lab-size-histogram width=1}
The left half, once counted by bubbles and once by air. The small ones win by number. The four largest hold most of the air.
:::

*Why the third power over the second?* All the air is the sum of $\pi d^3/6$, and all the skin is the sum of $\pi d^2$. So the skin for each volume of air is six times $\sum nd^2/\sum nd^3$. Compare this with $6/d$. The $d$ that makes the formula right for a mixture of sizes is $\sum nd^3/\sum nd^2$. It carries the name of Josef Sauter, who used it for drops of fuel in the 1920s [@wikipediasautermeandiameter2026].

In the left half the four largest of thirty bubbles hold 71 percent of the air (@fig:bub-lab-size-histogram). With the plain mean you would believe in a surface that is 1.7 times as large as the true one.

So the answer to the guess is: the few. *A handful of large bubbles spoils a cloud of small ones,* because most of the air sits in them and hardly touches the water.

## Change one thing {#sec:bub-lab-change}

*Cut the largest.* In the left half, cut the bubble of 6 mm into eight of 3 mm, on paper. How much does the whole surface grow?

*Measure the right half* and do not look here before. Its means should be 2.07 mm and 3.04 mm. For all sixty together they are 2.11 mm and 3.36 mm. When you cut the largest one, the sum of $nd^2$ goes from 183 to 219, and the surface grows by a fifth. One bubble of thirty did that.

## Eight cards {#sec:bub-lab-eight-cards}

For the second lab you need a pencil. Eight people write to you about their tanks. Each has a gas that must react in a liquid. All numbers are invented.

::: lab lab:bub-film-or-bulk (Film or bulk?) {kind=activity materials=none}

Give each card one of four names. *Full bulk*: the reaction is slow, and it takes place in a liquid full of gas. *Empty bulk*: it takes place in the liquid too, but the gas is the narrow gate. *Film*: it takes place in the film. *Partner*: it is in the film, but the partner runs out. Two people have not told you enough. Say what you would ask them.

1. $k$ = 0.0010 1/s, $k_\mathrm{m}$ = 1.0 × 10⁻⁴ m/s, $a$ = 200 m²/m³, $D$ = 2.0 × 10⁻⁹ m²/s.
2. "Ten times the catalyst in the liquid brought nothing. Twice the surface brought twice as much."
3. "Ha is 12, and there is plenty of the partner. The limit is 900."
4. "My probe in the liquid reads 97 percent of what the liquid can hold."
5. "I doubled $k_\mathrm{m}$ at the same surface, and nothing changed. Four times as much partner brought twice as much uptake."
6. "I stirred harder, and it went faster."
7. "Ha is 200, and the limit is 15."
8. "My probe in the liquid reads zero."

:::

## What the cards say {#sec:bub-lab-cards-find}

- **1 is full bulk.** Ha is 0.014, so the film does nothing. And $k_\mathrm{m}a$ is 0.020 1/s, twenty times $k$. The liquid is 95 percent full.
- **2 is empty bulk.** More catalyst helps in each of the other cases with enough partner. Here the gas has to come first.
- **3 is film.** Ha is far above 3 and far below the limit.
- **4 is full bulk.** This one number is enough. A probe in the liquid is worth more than a page of theory.
- **5 is film.** The film does not count, and the root of four is two (@eq:bub-fast).
- **6 is open.** A stirrer makes surface *and* thins the film. Only a full bulk is ruled out. Ask for a test in which only one of the two changes.
- **7 is partner.** The reaction could do 200, and the supply allows 15.
- **8 is open.** The bulk is empty, but this can be so for two reasons. Either the reaction in the bulk eats all that comes, or nothing comes that far. Ask for the Hatta number, or for more catalyst as a test.

::: note {for=teachers}
Cards 6 and 8 are the ones to talk about. Let each group write a ninth card that is open, and give it to the next group.
:::
