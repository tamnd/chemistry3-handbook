---
title: Half and half again
---

Why does the pack say "every so many hours", and not only "take it"? Because the substance leaves. The liver changes it and the kidney washes it out, day and night, whether you still need it or not. This section is about how it leaves. It is the only part of the chapter with some arithmetic, and all of it is halving.

## A share, not an amount {#sec:pil-share}

::: remark rem:pil-from-zero-half (From zero: half-life)
The half-life is the time after which half is left. After one half-life there is a half, after two a quarter, after three an eighth. It does not matter how much there was at the start.
:::

Think of a room with dusty air and a machine that cleans it. Each hour half of the air goes through its filter. If there is much dust in the air, the machine catches much. If there is little dust, it catches little. The machine works the same all the time, and yet each hour it removes another amount: always the same *share* of what is still there.

The kidney is such a machine. In each minute it filters about the same volume of blood, and it can only catch what is in this volume. The liver works in this way too, as long as its enzymes are not all busy.

::: law law:pil-share-not-amount (A share, not an amount) {lean="none: an observation on many medicines, with exceptions"}
For most medicines the body takes away the same share of what is there in the same time. So each of them has a half-life (@fig:pil-half-of-what). For a few substances, such as alcohol, it takes away about the same amount in each hour, and those have no fixed half-life [@hallare2025].
:::

::: figure fig:pil-half-of-what {fig=e1-12-half-of-what-is-there width=1}
Sixteen portions, and each column is half of the one before. The first step takes eight away, and the fourth one takes one.
:::

Why is alcohol different? Its enzymes are all busy, even after a small amount. It is like a shop with one till. With five people in the line or with fifty, the same number of them gets out in an hour. In @fig:pil-share-or-amount both ways start at the same height. The straight line reaches the floor at a definite hour, and the curve only comes nearer and nearer.

::: figure fig:pil-share-or-amount {fig=e1-12-share-or-amount width=1}
Two ways to lose. Left: a share in each hour. Right: an amount in each hour. The numbers at the arrows are what is lost.
:::

## Up, over and down {#sec:pil-curve}

Now put the parts together. While the tablet falls apart and dissolves, the substance comes into the blood. At the same time the body takes it out. At first much comes in and little goes out, since only a little is there. Later the gut is empty, and the substance only leaves. In between there is a top. At the top as much leaves in a minute as comes in (@fig:pil-curve).

::: figure fig:pil-curve {fig=e1-12-curve-in-the-blood width=1 interactive=tablet-on-its-way}
The amount in the blood after one tablet. The curve is computed for a substance with no name and a half-life of four hours. Before the top, more comes in than goes out, and after it the other way round.
:::

You can read three things from such a curve: how high the top is, when it comes, and how fast the curve falls afterwards. For the last one, look at a point on the falling side, then at the place that is half as high. The time between the two is the half-life. In @fig:pil-curve it is about four hours. This works only when nothing more comes in. A tablet that lets go slowly still feeds the falling side, so its curve falls more slowly, and the half-life in the body is the same as before.

The substance does not switch off at an hour. It fades. After five half-lives about 3 percent is left, and after seven less than 1 percent.

## The same spoon every hour {#sec:pil-buckets}

Now for the bucket of the first page. Each hour half of the colour leaves, and each hour one spoon comes in.

::: example ex:pil-buckets (Does the bucket get darker for ever?)
Count the spoons in the bucket, right after each new one.

| Hour | Left from before | After the new spoon |
| --- | --- | --- |
| 0 | 0 | 1 |
| 1 | 0.5 | 1.5 |
| 2 | 0.75 | 1.75 |
| 3 | 0.875 | 1.875 |
| 4 | 0.9375 | 1.9375 |

**Look at the gap to 2.** It is 1, then 0.5, then 0.25, then 0.125. Each hour the gap is halved, and it is never gone. So after ten hours there are 1.999 spoons in the bucket, and after a year there are fewer than 2.

**Why 2?** At two spoons one spoon leaves in each hour, and one comes in. What goes out is equal to what comes in, and the level stays.
:::

If you guessed that it gets darker for ever, you are in good company. Most of us feel that what comes in must pile up. It would, if the body took away an *amount*. But the more there is, the more the same share takes away. That is a brake that pushes harder the faster you go.

What if the spoon comes at other times? @fig:pil-spoon has three rhythms. With a longer pause the level swings between nearly nothing and the top. With a shorter pause it climbs higher, and then it stays there too.

::: figure fig:pil-spoon {fig=e1-12-spoon-each-hour width=1 interactive=spoon-each-hour}
The same spoon in three rhythms, for a substance that halves in one hour: a spoon each two hours, each hour, and each half hour. The dashed line is the height that the tops come near to.
:::

Now you know what stands behind the line with the hours in a leaflet. The people who test a medicine look for a rhythm that keeps the level in a band: high enough to help, and low enough to do little harm [@adepu2021]. Some substances have a wide band, and for others it is narrow (@fig:pil-level). The band has no numbers here, on purpose. It is different for each substance, and it is found with patients and not with a pocket calculator.

::: figure fig:pil-level {fig=e1-12-level-that-stays width=1}
A level that swings inside a band. Below the band the substance does too little, and above it the harm grows. No numbers and no name, because this picture gives no advice.
:::

And what if a tablet is forgotten? In the bucket you can see what happens (@fig:pil-missed). One spoon is missing, and the level falls to half of its height. If the next spoon comes as usual, the level is nearly back after some hours. If two spoons come at once, it jumps over the line that it never crossed before. How bad is this, for a real medicine? The bucket does not know. For some it hardly matters, for others it matters much. Therefore many leaflets have a line on the forgotten tablet. That line counts, and this figure does not.

::: figure fig:pil-missed {fig=e1-12-missed-spoon width=1}
The bucket with one spoon missing in the sixth hour. Grey: the level with no mistake. Left: the next spoon comes as usual. Right: two spoons come at once. A model with colour, and no advice.
:::

## Twenty people, twenty curves {#sec:pil-people}

All this was a bucket, and a bucket has no parents, no kidneys and no breakfast. Give the same amount to twenty people and you get twenty curves (@fig:pil-people). One person has eaten and another has not. One is heavy, one is old, one was born with a slow enzyme, and one takes another medicine that keeps the same enzyme busy.

::: figure fig:pil-people {fig=e1-12-people-differ width=1}
One amount, twenty invented people. The thick curve is the middle one. The tops differ by more than a factor of two, and nobody did anything wrong.
:::

What helped your neighbour is therefore no proof of what helps you. It is also why a doctor or a pharmacist asks what else you take.

The largest difference is the one that you can see. A child has not only a smaller body. Its liver and its kidneys work in another way than those of an adult, and this changes with age [@beggs2005]. So half a tablet of an adult is no tablet for a child (@fig:pil-child). Aspirin is the best example: the health service of England says not to give it to children of 15 years or under, because in rare cases it can cause a serious illness [@nhsaspirin2026]. No small amount makes this right.

::: figure fig:pil-child {fig=e1-12-child-is-no-small-adult width=1}
A child has a product of its own and the measuring thing of the pack. The kitchen spoon stays in the drawer.
:::

Medicines for children are often liquids, and then somebody has to measure. In one study 287 parents poured out a medicine, and about four in ten were more than a fifth away from the amount that they meant. Among those who thought in spoons it was 42.5 percent, and among those who read millilitres 27.6 percent [@yin2014]. The authority of the United States asks for the measuring thing that comes with the product, and for no kitchen spoon [@fdaacetaminophen2025].

::: check chk:half-and-half-again
1. A substance has a half-life of six hours. How much is left after a day?
2. Both the straight line and the curve of @fig:pil-share-or-amount lose four portions in the first hour. What do they lose in the second hour?
3. In the bucket you pour in two spoons each hour in place of one. Which level does it come near to?
4. Where on the curve of @fig:pil-curve does as much leave as comes in?
5. A friend says: "I took the tablet ten hours ago, so it is gone." The half-life is four hours. What do you say?
:::
