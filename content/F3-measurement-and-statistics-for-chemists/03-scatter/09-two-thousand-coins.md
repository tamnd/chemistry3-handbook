---
title: Two thousand coins in your spreadsheet
---

**A lab on paper.** You need a computer with a spreadsheet and a list of 2000 masses from the net. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In @sec:sca-eight-packages we told you that eight packages of coins do not agree. Do not take our word for it. Can you find it in the list, and can you find something that we have not told you? Here is one thing to look for: does the mass change slowly through the whole list, or does it jump from package to package?

::: lab lab:sca-euro (Two thousand coins) {kind=data data=euro-coins-2006}

**Get the list.** The authors put it on the net, free to download [@shkedy2006]. It has no licence that would let us print it, so you fetch it yourself:

- the description: <https://jse.amstat.org/v14n2/datasets.aerts.html>
- the list: <https://jse.amstat.org/datasets/euroweight.dat.txt>

Each line has three columns: the number of the coin, its mass in grams, and the number of its package. Copy everything into a spreadsheet. If your computer writes decimals with a comma, change the points into commas first.

Is the address dead on the day when you read this? Then take our table `data/F3/euro-coins-2006/extract/parts.csv`. It has the mean and $s$ of each 25 coins that follow each other in the list, and it is enough for steps 3, 4 and 5.

**Your work.**

1. **Is the list complete?** Count the lines, and count the coins in each package. Find the smallest and the largest mass.
2. **The crowd.** Compute the mean and $s$ of all 2000 coins. Draw a histogram with bins of 0.02 g. Which share of the coins lies within one $s$ of the mean, and which share within two? Compare with the bell.
3. **The packages.** Compute the mean of each package and the standard deviation of the eight means. What does $s/\sqrt{250}$ foretell?
4. **Neighbours.** Cut each package into ten parts of 25 coins, in the order of the list. In each package compute the standard deviation of its ten means. Average the eight squares and take the root. If only chance is at work inside the packages, what should come out?
5. **The halves.** Cut each package into its first and its last 125 coins, and compute the 16 means. Let $d$ be the difference between the two halves of one package. If there is nothing but chance inside the packages, then these two are near each other:
$$ \sqrt{\frac{\sum d^2}{16}} \approx \frac{s}{\sqrt{125}}. $$ {#eq:sca-halves}
Each $d$ has the scatter of two means in it, so its square counts double, and there are eight of them. This is where the 16 comes from. Write down first what you expect if a balance drifted slowly through the whole list, and what you expect if it is the packages that differ.
6. **Two strange coins.** Two masses lie more than six $s$ from the mean. Leave them out and repeat step 3. Do they explain the packages?
7. **Shuffle.** Fill a new column with random numbers and sort the whole list by it. Now cut it into eight groups of 250 again. How much do the eight means scatter? Do it five times.

@fig:sca-lab-four-cuts shows where the cuts of steps 3, 4, 5 and 7 go.

::: figure fig:sca-lab-four-cuts {fig=f3-03-lab-four-cuts width=1}
One list and four ways to cut it. Each shade is a package. The numbers on the left say how many pieces there are, and how many coins each has. The mixed order of step 7 is only an example.
:::

:::

## Compare

Do your own work first.

- **The crowd.** The mean is 7.5212 g and $s$ is 0.0344 g. The masses run from 7.201 to 7.752 g. Within one $s$ are 68.8 percent of the coins and within two $s$ 97.0 percent. The bell has 68.3 and 95.4. If you look at all coins at once, nothing seems wrong.
- **The packages.** The standard deviation of the eight means is 0.0076 g, and the law foretells 0.0022 g.

| Package | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mean, g | 7.5197 | 7.5232 | 7.5095 | 7.5311 | 7.5314 | 7.5152 | 7.5230 | 7.5167 |
| $s$, g | 0.0344 | 0.0355 | 0.0370 | 0.0294 | 0.0296 | 0.0334 | 0.0330 | 0.0364 |

- **Neighbours.** The means of 25 coins inside a package scatter by 0.0109 g, and $s/5$ is 0.0069 g. This surprised us (@fig:sca-lab-tens). In a thousand lists that we shuffled inside the packages, no value was as large. So neighbours share something, inside a package too. How much they share is less sure, because it hangs on the place of the cut. Begin the parts ten coins later, with nine parts in each package, and the scatter is only 0.0079 g. We tried 24 other cuts. The mean of their results is 0.0086 g, or 1.3 times the law, and our first cut gave more than any of them. In two thousand shuffled lists this mean was never above 0.0083 g.
- **The halves.** The left side of @eq:sca-halves gives 0.0030 g, and the right side 0.0031 g. The two halves of a package stand together, and the packages do not (@fig:sca-lab-halves). The halves of package 3 are farther apart than the others, by 0.011 g. This is 2.5 times the scatter of such a difference, and among eight packages chance does this about once in ten times.
- **The strange coins.** They are number 516 with 7.201 g, in package 3, and number 1775 with 7.752 g, in package 8. Without them $s$ falls to 0.0332 g, and the eight means still scatter by 0.0074 g. They explain nothing.
- **The shuffle.** We did it a thousand times. The eight means then scatter by 0.0021 g on the average, and the largest of the thousand values was 0.0042 g. The 0.0076 g of the real order never came.

::: figure fig:sca-lab-tens {fig=f3-03-lab-tens width=1}
The whole list from left to right. Each dot is the mean of 25 coins. The level lines are the means of the packages, and the bands reach $s/5$ to each side. About two thirds of the dots should lie in the bands, and only 38 of the 80 do. Data: our sums from the list of [@shkedy2006].
:::

::: figure fig:sca-lab-halves {fig=f3-03-lab-halves width=0.85}
Each package in two halves of 125 coins. A bar reaches $s/\sqrt{125}$ to each side. A slow drift of the balance would separate the halves of a package too. Data: our sums from the list of [@shkedy2006].
:::

**What can you conclude?** The assistants needed 7 hours and 22 minutes for the 2000 coins. That is 13 seconds for a coin, 6 minutes for 25 coins and nearly an hour for a package. So the list tells two stories. One push jumps where one package ends and the next begins, and it stays for the whole package. A slow drift through the day does not fit, because it would not know where a package ends.

The other story is that neighbours share something. If each 25 coins had a push of their own, then the halves would have to show it too, with $0.0109/\sqrt{5} = 0.0049$ g in place of 0.0030 g. They show less than that. We put the ten parts of each package into a random order twenty thousand times, and in 8 of 100 cases the halves were as quiet as here. So this can be chance, and the list does not say.

We do not know the cause of either. Coins that lie side by side in a package may have been pressed one after the other. The scale showed 0.000 g before each coin, so its zero was right, but its reading at 7.5 g can still move. Two sentences of the paper speak against the scale: it was calibrated at the start, and the temperature of the room was kept constant. The paper also says that each mass was typed into the list when it was read, and the whole test of neighbours rests on this. The cause is not in the paper, and the list cannot tell you. Whoever weighs the next 2000 coins should mix them first.

You have used a comparison that chemists make each week: the scatter inside the groups against the scatter between them. Chapter 11 makes a method of it.

## Change one thing

- Move the cut. Leave out the first 5, 10 or 20 coins of each package and cut the rest into nine parts of 25. How much of the 1.6 stays?
- Cut the packages into parts of 5, 10 and 50 coins. At which size is the scatter farthest above the law?
- Take one coin from each package, eight in all, and compute their mean. Do this for the first, the second and the third coin of each package, and so on. How do these 250 means scatter, and what does the law say?
- Weigh 20 coins of one kind from your own purse on a scale with a step of 0.01 g. Is their $s$ larger than 0.034 g? What has happened to your coins that had not happened to these? Coins never go into the mouth, and they stay away from small children, who can choke on them. Wash your hands afterwards.
