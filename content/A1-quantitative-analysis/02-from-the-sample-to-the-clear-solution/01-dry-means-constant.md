---
title: Dry Means Constant
---

Two laboratories get leaves from the same basket. One reports 3.0 mg of iron in 100 g. The other one reports 16.7 mg in 100 g. The farmer is angry and wants to know which of the two cannot count.

Both can. The first one weighed the leaves as they came. The second one dried them first.

## The same iron, two numbers {#sec:sep-basis}

A fresh leaf is mostly water, and water is not a fixed part of it. It leaves on a warm afternoon and comes back at night. The iron does not move. So each percentage and each "milligram per 100 grams" goes up and down with the weather, while nothing happens to the thing that you want to know (@fig:sep-two-units).

::: figure fig:sep-two-units {fig=a1-02-leaf-in-two-units width=1}
100 g of fresh leaf, and the same leaf after drying. The iron is the same 3.0 mg. Only the mass below it has changed.
:::

::: example ex:sep-dry-basis (From the fresh leaf to the dry one)
A leaf holds 82 percent of water and 3.0 mg of iron in 100 g. (The numbers are invented.) How much iron is in 100 g of the dry leaf?

Of 100 g of fresh leaf, 82 g are water and 18 g are dry matter. All of the iron is in these 18 g. So 100 g of dry matter hold
$$ \qty{3.0}{mg} \times \frac{\qty{100}{g}}{\qty{18}{g}} = \qty{16.7}{mg}. $$
:::

With letters: if $w$ is the content of the sample as it comes, and $x$ is its share of water, then the content of the dry matter is
$$ w_\text{dry} = \frac{w}{1 - x}. $$ {#eq:sep-dry-basis}

It is a small sum, and it can move a result by a factor of five. So a result without its basis is half a result. Is it *on the dry mass*, or *as received*, which means as the thing was sold or sent? A report has to say it.

Both have their use. If you want to know what a plate of salad gives you, you eat the water too, so take the fresh mass. If you want to compare a wet field with a dry one, take the dry mass. A good certificate gives both. The National Institute of Standards and Technology (NIST) once sent dry cat food to many laboratories, to see how well they find the iodine in it. The food held 3.38 mg/kg on the dry mass and 3.23 mg/kg as received, because it held 4.36 percent of water [@phillips2016, page 6]. You can check it: $3.38 \times (1 - 0.0436) = 3.23$. Even "dry" cat food is not dry.

## When is it dry? {#sec:sep-when-dry}

You cannot see it, but a balance can. In a laboratory a small portion stands in an oven for some hours, cools down, and is weighed. Then it goes back. When two weighings agree within a limit that was set before, the portion has reached constant mass, and nobody argues about the word "dry" any more (@fig:sep-drying-curve).

::: figure fig:sep-drying-curve {fig=a1-02-drying-curve width=1}
A portion of a leaf in the oven of a laboratory, with invented numbers. The last two weighings differ by less than the limit of 2 mg. The portion lost 82 percent of its mass.
:::

Now look at what the balance does *not* say. It shows that something has left. It cannot say what (@fig:sep-what-leaves).

::: figure fig:sep-what-leaves {fig=a1-02-what-leaves-first width=1}
What can leave a warm solid. (a) Water on the surface goes first. (b) Water in a crystal has its place, and needs more heat. (c) Something that is not water goes with it. The balance sees only a smaller mass.
:::

Peppermint makes the point. When a leaf of it dries in warm air, the room smells wonderful. That smell is menthol and its relatives on their way out of the leaf. Suppose that the menthol is your analyte. Then the oven has just done two things. It has made the sample dry, and it has thrown a part of the answer into the room.

So laboratories have a neat habit. They do not dry the portion that they analyse. They take two portions from the same mixed powder at the same time. One goes into the oven and tells how much water there is. The other one is analysed as it is, and @eq:sep-dry-basis puts the two together. The oven may then blow away what it likes.

There is a price. If something else leaves together with the water, the oven counts it as water. In mint this is a small error in $x$. It would be a large error in the menthol.

## The air wants it back {#sec:sep-air-back}

The powder is dry, and you put it on the pan of a good balance. The last digit goes up. You wait for it to settle, and it goes up again.

Nothing is wrong with the balance. You are watching water come back out of the air, to a powder with a very large surface (@fig:sep-air-back). The number is different after one minute and after ten, so the result depends on how fast you write.

::: figure fig:sep-air-back {fig=a1-02-air-takes-back width=1}
A gram of dry powder on an open pan, with invented numbers. After ten minutes it is 25 mg heavier, and no analyte has come in.
:::

The cure is a vessel with a lid. The powder dries in a small glass with a ground stopper, cools down in a jar over a drying agent (@sec:cry-four-ways-to-dry), and is weighed with the stopper on. What does the wrong mass do to the result? The portion looks 2.5 percent heavier than it is, so the content comes out 2.5 percent too low. That is a small error beside the factor of five from the fresh leaf. But a good analysis wants a few parts in a thousand, and it is gone while you look for a pencil.

::: check chk:sep-which-basis
1. @fig:sep-check-basis has three labels. For each one, say if the number is on the dry mass, on the mass as sold, or if you cannot know.
2. Dried apple rings hold 24 percent of water and 1.2 mg of iron in 100 g. (Invented numbers.) How much iron is in 100 g of the dry matter?
3. A powder is weighed in an open dish on a wet day, and its iron is found by a perfect method. Is the result too high or too low?
:::

::: figure fig:sep-check-basis {fig=a1-02-check-which-basis width=1}
For the check. Three labels, all invented.
:::
