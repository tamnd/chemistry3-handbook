---
title: Twenty-four students and one paper
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

You know B. G. and her four stacks. There were 23 others in her class. All of them measured the same book, and each took four stacks. So how thick is the paper now, after 96 results? And who disagrees with whom: do the results of one student differ as much as the results of two students?

Write down what you expect before you open the table: one student differs from another ______ than from herself, because ______.

::: lab lab:val-paper (Twenty-four students and one paper) {kind=data data=youden-sp672}

**Get the table.** It is `data/F3/youden-sp672/extract/paper.csv` in the files of this book, typed from [@youden1984, Table 2]. Each of its 24 lines has the letter of a student and her four results in millimetres.

**Part one, look.**

1. **Find the odd one.** One of the 96 numbers lies far from all others. Which one is it? Leave it out of all that follows, and write down that you did and why. You have 95 results now.
2. **Student by student.** Compute the mean of each student, and her range, which is the largest result minus the smallest.
3. **Sort.** Sort the students by their means and draw the picture: one column of dots for each student.
4. **Compare.** How large is a typical range within one student? How far apart are the lowest and the highest mean? Do not compute more yet. What do your eyes say?

**Part two, mix them.** The highest and the lowest of 24 means differ in any case, also when nobody has a habit. So we ask how far apart they would be then.

5. **Shuffle.** Put the 95 results into one column, and a column of random numbers beside it. Sort by the random numbers. Now cut the column into groups of four from the top. The last group has three (@fig:val-lab-cards). These are 24 "students" who never lived, and none of them has a habit.
6. **Again.** Compute the 24 means and the distance from the lowest to the highest. Sort anew, and do this ten times. Write the ten distances beside the real one.

::: figure fig:val-lab-cards {fig=f3-01-lab-cards width=1}
Step 5, with only a few of the 95 rows. On the left are the results as they stand in the table, each with its random number and the letter of the student. On the right the random numbers are in order, and the letters are mixed. The cuts come after every fourth row, so three are left for the last group. The random numbers are simulated. Data: [@youden1984, Table 2].
:::

**Part three, one result.**

7. **The mean.** Compute the mean of the 24 means.
8. **Its uncertainty.** Chapter 3 explains the recipe, and here you may borrow it: take the standard deviation of the 24 means with `STDEV.S` and divide it by $\sqrt{24}$.
9. **The other way.** Do the same with the 95 results and $\sqrt{95}$. You get a smaller number. Which of the two do you believe? Write down your reason before you read on.
10. **Write it.** Write the thickness of one sheet with its uncertainty and with the right number of digits.

:::

## Compare

Do your own work first.

**The odd one.** It is the last result of student U, 0.0466 mm. All the others lie between 0.0655 and 0.0864 mm.

**Within and between.** The range within one student goes from 0.0013 mm (U, without the odd one) to 0.0099 mm (J). The mean of the 24 ranges is 0.0047 mm. The means of the students go from 0.0700 mm (D) to 0.0817 mm (P), and that is 0.0117 mm. @fig:val-lab-rows has all of it.

::: figure fig:val-lab-rows {fig=f3-01-lab-rows width=1}
The class in the order of the means. Dots: single results. Short lines: the mean of each student. Data: [@youden1984, Table 2].
:::

**Mixed.** Our first ten shuffles gave 0.0056, 0.0073, 0.0086, 0.0117, 0.0074, 0.0049, 0.0070, 0.0068, 0.0083 and 0.0075 mm. Nine of them are much smaller than the 0.0117 mm of the class. The fourth one is as large. What do you do with such a list? We could have started the program with another number and shown you ten nicer ones, but then we would have picked the evidence. Ten shuffles are too few, that is all. So we let the program shuffle 400,000 times. The typical distance is 0.0075 mm, and it is 0.0117 mm or more about 3 times in 1000. Our fourth shuffle was rare luck. @fig:val-lab-shuffled-class has the class and the first three.

::: figure fig:val-lab-shuffled-class {fig=f3-01-lab-shuffled-class width=0.85}
The 24 means of the class (top), and 24 means of simulated students who are only a mixture of all 95 results. These are the first three shuffles of our program. Each stroke is one mean. Data: [@youden1984, Table 2].
:::

So chance is a poor explanation for the class. It looks as if students do differ from each other by more than their own four results tell them. D and P each had four numbers, and each could believe in them. Neither could see from her own numbers that she stands at the edge of the class.

**Why?** The table does not say. Perhaps some pressed harder than others. Perhaps some read the ruler from the side, or from its worn end. Most of the class did not read tenths of a millimetre but quarters, and two or three read whole ones [@youden1984, page 30]. This makes the steps larger, but it cannot be the main cause. A quarter of a millimetre leaves $0.25/\sqrt{12} = 0.07$ mm for the stack, and for one of 170 sheets that is 0.0004 mm.

**One result.** The mean of the 24 means is 0.0771 mm. They have a standard deviation of 0.0032 mm, and divided by $\sqrt{24}$ this gives 0.0006 mm. With the 95 results it would be $0.0038/\sqrt{95} = 0.0004$ mm. That is too hopeful. The recipe is made for results that know nothing of each other, and the four results of one student share her habits. There are 95 numbers, but only 24 people. So we write
$$ \qty{0.0771}{mm} \pm \qty{0.0006}{mm}. $$

Now look at what B. G. had by herself: $0.0770 \pm 0.0006$ mm. It is the same, with one twenty-fourth of the work. Was the class a waste of time, then? Student D followed the same recipe and got a mean of 0.0700 mm. From inside, she had no way to know that she was not B. G.

And what do the 24 not know? If all their rulers were a little too short, the class agreed and was wrong together. More students would not help. That is the subject of Chapter 4.

## Change one thing

- Take the *median* in place of the mean: sort all 96 results, with the odd one, and take the middle of the two in the middle. We get 0.07735 mm, and 0.0775 mm without the odd one. By how much does the odd one move the median, and by how much does it move the mean?
- Leave out student D and shuffle again. Is the class still wider than its mixtures? What do you learn about how much hangs on one person?
- Measure the paper of a book of your own as B. G. did, four stacks with four different numbers of sheets. Let a second person do the same. Is the distance between your two means larger than your own range?
