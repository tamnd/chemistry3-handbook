---
title: Quiet years on a list
---

**Not yet tested by a person.** The numbers below were counted by a program. Nobody has done this lab with a pencil and a clock.

The Predict question asked if ten quiet years mean anything. The answer was a formula (@sec:rtk-ten-quiet). Here you look at a real list, count, and see if the formula has anything to do with it.

::: lab lab:rtk-quiet-years (Quiet years on a list) {kind=data data=T4/accidents-by-year materials=none}

The list has 23 accidents with ammonium nitrate, a fertilizer, from 1916 to 2020 [@wikipediaammoniumnitratelist2026]. People died in each of them. Attacks, and fires that somebody set, are left out. In one case, West in 2013, the cause is disputed. Another rule would give another count. The table holds only the years.

| Years | Accidents in |
| :--- | :--- |
| 1916 to 1920 | 1916, 1916, 1916 |
| 1921 to 1970 | 1921, 1921, 1924, 1942, 1947, 1947, 1959, 1963 |
| 1971 to 2020 | 1972, 1994, 1994, 1998, 2001, 2004, 2004, 2004, 2007, 2013, 2015, 2020 |

1. *Guess first.* Cut the hundred years from 1921 to 2020 into ten decades. How many of the ten have no accident at all? I expect ______
2. Count the accidents in each decade: 1921 to 1930, 1931 to 1940, and so on. Draw the ten bars.
3. Compute the mean for a decade.
4. Now count the decades. How many have 0 accidents, how many have 1, 2, 3, 4 and 5?
5. Compute what chance would give. The first bar is $10\,\mathrm{e}^{-2} = 1.35$ decades with none. Each next bar is the one before times $2/k$. Go on to $k = 5$.
6. Draw both rows beside each other: your count and the rule.
7. The first fifty years have 8 accidents, and the last fifty have 12. Has the danger grown? Use the root of a count (@eq:cha-root) before you answer.
8. Write one sentence about the years from 1973 to 1993. It must not hold the word "safe".
:::

## What you should find {#sec:rtk-quiet-found}

Cover this part until you have drawn your bars.

::: figure fig:rtk-lab-count-by-decade {fig=t4-14-lab-count-by-decade width=1}
Left, the accidents in each decade. Right, how many decades have 0, 1, 2, 3, 4 or 5 of them, with the rule for rare events as circles.
:::

*The decades.* They have 3, 0, 3, 1, 1, 1, 0, 3, 5 and 3 accidents, 20 all in all (@fig:rtk-lab-count-by-decade). So the mean is 2.

*The count and the rule.* Two decades have none.

| Accidents in a decade | 0 | 1 | 2 | 3 | 4 | 5 |
| :------------------ | --: | --: | --: | --: | --: | --: |
| counted | 2 | 3 | 0 | 4 | 0 | 1 |
| the rule | 1.4 | 2.7 | 2.7 | 1.8 | 0.9 | 0.4 |

The two rows do not agree well. No decade has two accidents, though the rule expects most of them there. But ten decades are few. A count of 0 where 2.7 is expected happens by luck about four times in a hundred. The rule gets the *kind* of the picture right: some empty decades, many with a few, now and then a full one.

*The two halves.* The difference is 4. The first count strays by about 3, and the second one by about 3.5. A difference of two counts strays more than each of them, here by $\sqrt{8+12} = 4.5$. So a 4 is no sign of a change. The study with the longer list came to the same answer [@sin2026].

*The quiet years.* A sentence could be: "From 1973 to 1993 there were no such accidents on this list, and with a mean of 2 in a decade this happens by luck about once or twice in a hundred tries." This is rare. But we *picked* the longest gap of a century, after we had seen it. In a hundred years there are many places where such a gap could begin. It is the painted target again (@sec:rtk-hundred-towns).

## It did not work? {#sec:rtk-quiet-not}

*Your decades have other numbers.* Look at the borders. The year 1970 belongs to 1961 to 1970, and 2020 to the last one. The three accidents of 1916 lie before the first decade, so they do not count here.

*Your sum is not 20.* Two accidents in one year are two. The year 2004 has three.

*Your bars of the rule add up to less than 10.* They should. A few hundredths of the decades belong to six accidents and more.

## Change one thing {#sec:rtk-quiet-change}

Start in 1916 and not in 1921: 1916 to 1925, 1926 to 1935, up to 2006 to 2015. The decades then have 6, 0, 1, 2, 2, 1, 0, 2, 5 and 3 accidents. The empty ones are still two, but the "worst decade of the century" is now the first one. Nothing has happened but a new border. Be careful with each sentence that begins with "the worst decade".

*What the list leaves out.* It has only accidents that somebody wrote about, and in this list only those with deaths. An old accident in a place without a newspaper is easily missing. So "more since 1990" can also mean "more was written down". And the list does not say how many tonnes were made and moved in each year, which went up over the century. A rate for each million tonnes would be a better question. We found no open table for it.
