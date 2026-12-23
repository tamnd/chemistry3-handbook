---
title: Two Colours in a Bag
---

**Not yet tested by a person.** We planned this lab on paper and played it on a computer. Nobody has done it with beans, and the last part may show nothing at all.

## The question {#sec:qst-lab-question}

You know the truth this time: in the bag are 80 small beans and 20 large ones, so the share is 20 in 100. How large must a sample be before it tells you so? And what happens to the scatter when a second error comes on top of the first? @fig:qst-lab-setup shows what you need for it.

Write your prediction down first. In ten samples of 5 beans, the number of large ones will go from ______ to ______ . In ten samples of 50 beans, it will go from ______ to ______ .

::: figure fig:qst-lab-setup {fig=a1-01-lab-two-colours-setup width=1}
The bag, the spoon and the row on the paper. The lower picture is the tray that stands on a book for the last part. A drawing.
:::

::: lab lab:qst-two-colours (Two colours in a bag) {kind=home kit=kitchen adult=true materials="dry-beans 15 g, paper-bag 1 piece, paper 3 pieces"}

You need 80 dry mung beans, 20 dry soybeans, a paper bag, a clean spoon, a flat tray with a rim, a thin book of about 2 cm, paper and a pencil. Take no kidney beans, because they are poisonous when they are raw. The lab takes about one hour. An adult is there the whole time.

::: safety

Read this first. The danger is small things in small hands.

- **Allergy:** a person with an allergy to soy or to other beans does not do this lab and does not touch the beans.
- **The beans:** a bean can stick in the throat of a small child. So do the lab where no child under six years is in the room. No bean goes into the mouth, the nose or the ear. Use 100 beans and not more, and count them before and after. If one is missing, look for it on the floor, because a small child finds it later.
- **The bag** is of paper. No plastic bag, because a child can pull it over the head.
- **The floor:** a bean on a hard floor rolls under a foot. Pick it up at once.
- **Hands and food:** nobody eats or drinks at this table during the lab. Keep the beans dry. Wash your hands and the spoon at the end. Safety glasses are not needed, because nothing is thrown or heated, and the beans run out low above the tray.
- **Throw away:** all beans go into the waste bin. Nobody cooks or eats them. The paper goes to the waste paper.
- **If something goes wrong:** when somebody cannot breathe or has a bean stuck in the throat, call the emergency number of your country at once. A bean in the nose or the ear is not pulled out at home. A doctor does it on the same day. Write the number here before you start: ______

:::

**Part one: the size of the sample.**

1. Count 80 mung beans and 20 soybeans into the bag. Close it with your hand and turn it over ten times.
2. Take beans out with the spoon, without a look into the bag. Lay them in a row on the paper, in the order in which they come. The first 5 of the row are your sample. Your fingers do not choose, because fingers like the large ones.
3. Count the soybeans among the 5 and write the number down. Put all beans back, and turn the bag over ten times.
4. Do this ten times with 5 beans, ten times with 20, and ten times with 50. For 50 you need several spoons.

| Beans | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | mean | $s$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | | | | | | | | | | | | |
| 20 | | | | | | | | | | | | |
| 50 | | | | | | | | | | | | |

**Part two: a bad instrument.** Now suppose that an instrument counts your beans, and that it makes errors. Here are its ten errors, in order: +2, −1, −3, 0, +2, +3, −2, 0, +1, −2.

5. Add them to your ten counts for 20 beans, one to each, in this order. A sum below zero is allowed. Compute the standard deviation of the ten new numbers.

**Part three: a wrong place.**

6. Put the book under one side of the tray. Lay the paper bag at the high edge and let the 100 beans run out slowly, from low above the tray.
7. Take the 20 beans that lie nearest to the low edge, and count the soybeans among them. Do it three times.
8. Count all beans. Are there 80 and 20?

:::

## Compare {#sec:qst-lab-compare}

**Part one.** The bag has only 100 beans, and you do not put a bean back before the next one is drawn. So the scatter is a little smaller than in @eq:qst-relative. In a sample of 50 you already hold half of the truth. For $N$ out of 100 the root gets the factor $\sqrt{(100-N)/99}$.

| Sample | Expected soybeans | $R$ of @eq:qst-relative | Factor | Expected scatter | In beans |
| --- | --- | --- | --- | --- | --- |
| 5 beans | 1 | 89 % | 0.980 | 88 % | 0.9 |
| 20 beans | 4 | 45 % | 0.899 | 40 % | 1.6 |
| 50 beans | 10 | 28 % | 0.711 | 20 % | 2.0 |

@fig:qst-lab-data has these numbers as bars, with room for your own points. Do not expect a perfect match. A standard deviation from ten samples is a rough thing itself. We let a computer play the lab 20,000 times, and in two thirds of the games the scatter for 20 beans came out between 1.2 and 1.9.

::: figure fig:qst-lab-data {fig=a1-01-lab-two-colours-data width=1}
What ten samples should do. The bars reach one standard deviation to each side of the expected number. Computed, not measured. The free column beside each bar is for your ten points.
:::

**Part two.** The ten errors have a mean of 0 and a standard deviation of exactly 2.0. If your own counts scatter by 1.6, what do the sums do? Somebody who adds the scatters says 3.6. The law of @sec:qst-square says $\sqrt{1.6^2 + 2.0^2} = 2.6$. Put your own numbers in both rules and see which one is nearer. In our games on the computer the root was nearer in 91 of 100. So one time in eleven your ten beans will vote for the wrong rule! Ten more samples settle it.

**Part three.** If the large beans ran farther than the small ones, you found more than 4 in all three trials. This is a shift, and it does not go away with more trials. If you found about 4, the two kinds ran alike on your tray, and that is a result as well. Write down which.

And look at your means in part one. If they lie above 20 percent for all three sizes, your spoon takes the large beans more easily.

## Change one thing {#sec:qst-lab-change}

Take 10 of the 20 soybeans out of the bag and lay them on a plate that stands out of reach. In the bag are now 80 mung beans and 10 soybeans. How many soybeans do you expect among 20 beans, and by how many percent should this number scatter? Compute it with @eq:qst-relative. The bag has only 90 beans now, so the factor is $\sqrt{(90-N)/89}$.

Then do ten samples of 20 beans with the same rules of the safety box, and compare. Count the 10 beans on the plate at the end as well, so that you have all 100. For control: you should expect 2.2 soybeans, with a scatter of 56 percent.
