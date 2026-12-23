---
title: A Number for Each Bone
---

The bones are drawn, and none of them has a number. Where do the numbers come from? You do not have to invent them, and mostly you do not have to measure them either. Many are printed somewhere. The work is to read them correctly, because the same sign ± can mean three things.

## Three ways to a number {#sec:ubg-three-ways}

@fig:ubg-three-ways has the three ways side by side.

::: figure fig:ubg-three-ways {fig=a1-13-three-ways-to-a-number width=1}
Three ways to a standard uncertainty. Left: you repeat and take the standard deviation. Middle: a certificate gives $U$ and $k$. Right: a maker gives a limit.
:::

**You repeat.** You do the step several times and compute the standard deviation $s$. If you use one reading, its standard uncertainty is $s$. If you use the mean of $n$ readings, it is $s/\sqrt{n}$ (@law:sca-mean-of-many).

**You read a certificate.** It gives an expanded uncertainty $U$ and a factor $k$. Divide: $u = U/k$. @fig:ubg-certificate does it for the salt that will carry our milestone, a potassium dichromate of NIST with 99.9954 ± 0.0044 percent and $k = 2.00$ [@srm136f]. So $u = 0.0022$ percent. (You meet this salt only as numbers. It is poisonous and can cause cancer [@pubchem2026], and its weighing and its titration belong in a supervised laboratory.)

::: figure fig:ubg-certificate {fig=a1-13-u-from-a-certificate width=1}
From the line of a certificate to a line of the budget. The numbers are those of SRM 136f [@srm136f].
:::

**You read a limit.** A maker writes "30 mL ± 0.03 mL" on a burette. This is a promise that the error is not larger. It does not say where inside the limits it lies. If you know no more, take every place as equally likely, and divide by $\sqrt{3}$ (@eq:bud-flat). Then $u = 0.03/\sqrt{3} = 0.017$ mL.

Why not use the 0.03 itself? Because it is the edge of a box and not a typical distance. @fig:ubg-box-and-bell shows a box, a triangle and a bell which all have the same standard uncertainty. Their edges lie at different places. When you add squares, only the standard uncertainty counts, and nobody asks for the shape.

::: figure fig:ubg-box-and-bell {fig=a1-13-flat-hill-and-bell width=1}
Three shapes with one standard uncertainty. The limits of the box lie at 1.73 $u$ and those of the triangle at 2.45 $u$. The bell has no edge.
:::

| What is printed | What it is | $u$ |
| --- | --- | --- |
| "$s = 0.9$ %, five tablets, mean" | a scatter | $0.9/\sqrt{5} = 0.40$ % |
| "99.9954 % ± 0.0044 %, $k = 2.00$" | an expanded uncertainty | $0.0044/2 = 0.0022$ % |
| "30 mL ± 0.03 mL" | a limit | $0.03/\sqrt{3} = 0.017$ mL |
| "± 0.5 mg" and nothing else | nobody knows | ask, and take 0.5 until you know |

The last row is the most frequent one. A ± without a word is not a number that you can use, and @sec:rep-back-to-u has more about it.

## The four bones get their numbers {#sec:ubg-four-numbers}

Now to the tablet. The laboratory has a burette of 30 mL, a flask of 250 mL and two pipettes. The way of the iodine will come step by step in @sec:ubg-one-tablet. Here you need only the size of each doubt. All readings are invented. The limits of the glass are those of a list of 1959 [@hughes1959], and the limit of the flask comes from a table of the University of Malta [@grima2003].

**The iodine.** Four small bones end on this one, and two of them have two causes each. The salt has its purity and its mass, and the glass of the comparison has the pipette and the last drop.

| Cause | What we know | Percent |
| --- | --- | --- |
| purity of the salt | certificate, $U/k$ | 0.002 |
| mass of the salt | 0.15 mg of 255 mg | 0.06 |
| scatter of three standardisations | 0.09 % divided by $\sqrt{3}$ | 0.05 |
| pipette of 50 mL | limit 0.05 mL | 0.06 |
| last drop, thiosulfate against iodine | 0.03 mL of 25 mL | 0.12 |
| age: iodine leaves the bottle | limit 0.45 % to either side, over a working day | 0.26 |
| **together** | | **0.30** |

Look at the last two lines. The certificate, the balance and the pipette are good to a few hundredths of a percent, and they do not matter. The iodine that leaves the bottle makes three quarters of the area. No digit of a balance can see it.

**The glass.** The burette has 0.077 percent at 22.6 mL, the pipette of 100 mL has 0.046, and the flask has 0.028. Together this is 0.09 percent. The laboratory writes 0.10, because the room was not always at 20 °C.

**The end point.** This one is hard. A tablet has starch and other white powders in it, and the liquid is cloudy. The first blue comes, fades and comes back. The person at the burette finds that the end can be called anywhere within a stretch of 0.47 mL, nine drops long. So the limit is 0.235 mL to either side. Divided by $\sqrt{3}$ this is 0.136 mL, and of 22.56 mL it is 0.60 percent.

Is that too much? There is a test for it. A known amount of pure vitamin C went through all the steps, and 99.3 percent of it came back (@sec:sep-recovery). A person who writes 0.60 percent for the end is not surprised by 0.7. A person who writes 0.1 percent has something to explain.

**The repeats.** Five tablets scatter with 0.90 percent. Their mean has $0.90/\sqrt{5} = 0.40$ percent.

You have your four numbers: 0.30, 0.60, 0.10 and 0.40. They are the bars of the opening.

## One cause, one bone {#sec:ubg-twice}

The repeats are a strange bone. All the others have one cause, and this one has many. When you do the whole analysis five times, everything that changes from one time to the next is in the scatter: the tablets, the last drop, the reading between two marks, the breath of air over the balance. So the repeats have already measured a part of the other bones.

If you now add "reading of the burette, 0.01 mL" as a line of its own, you count it twice (@fig:ubg-twice). In a budget with five lines this may be harmless. In one with thirty lines the total gets so wide that nobody believes it, and then somebody makes it smaller by hand. That is worse.

::: figure fig:ubg-twice {fig=a1-13-counted-twice width=1}
The same cause at two places. The reading between the marks changes from run to run, so it is in the scatter of the repeats. The wrong marks do not change, so no repeat sees them.
:::

The guide of the European laboratories puts all that changes from run to run on one common bone [@ellison2012]. So ask one question of each cause: *does it change from one repeat to the next?*

- **Yes:** it is in the scatter. Do not count it again.
- **No:** the repeats cannot see it, and it needs its own bone. Such causes are the marks of the burette, the salt, the age of the iodine if all runs are done with one bottle, and the eye of the person, who always stops at the same blue.
- **A part of it:** then split it. The end point has a part that jumps from run to run, and the repeats have it. It has another part that is the same each time, for example "this person stops too early". The 0.60 percent stands for that second part.

A recovery is no new bone either. It is a *test* of the drawing. It tells you if the numbers that you gave are of the right size.

## An hour is not a week {#sec:ubg-days}

There is a trap in the word "repeat". A laboratory mixes the powder of fifty tablets, so that all portions are equal. On Monday one person measures five portions in one hour, and later one portion on each of five days (@fig:ubg-days).

::: figure fig:ubg-days {fig=a1-13-within-and-between-days width=1}
Five results in one hour, and five on five days, of the same mixed powder. The thick bars are the standard deviations. All values are invented.
:::

The five of one hour have a standard deviation of 0.7 mg, or 0.15 percent. The five of the week have 2.8 mg, or 0.57 percent. Both were counted with care. In one hour the iodine is the same, the light is the same, and the person has the same blue in mind. In a week all this changes, and the changes show in the scatter.

Which one belongs in the budget? The one that fits your promise. If a customer sends a tablet today and another one next month, the result has to hold for both days. Then the scatter of one hour is too small by a factor of four, and its many digits make you feel safe. Or you take the scatter of the hour, and give the day its own bones, as we did with the age of the iodine. What you may not do is to take neither. Chapter 14 begins here, and it asks the same question for a whole year.

::: check chk:ubg-which-u
@fig:ubg-check-u has three printed lines.

1. Turn each of them into a standard uncertainty in percent.
2. Which of the three is the largest?
3. Somebody has also measured the scatter of ten pipette deliveries, each time with the same pipette. May the limit of the maker now leave the budget?
:::

::: figure fig:ubg-check-u {fig=a1-13-check-which-u width=1}
For the check. Three lines from three papers: the box of a pipette, a certificate, and a page of a notebook. The numbers are invented.
:::
