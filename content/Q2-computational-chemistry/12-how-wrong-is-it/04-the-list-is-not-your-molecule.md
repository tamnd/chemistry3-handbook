---
title: The list is not your molecule
---

A paper says that a method is good to 3 kJ/mol. It was good to 3 kJ/mol for the molecules of the paper. In this section you learn to ask whether yours is one of them.

## What is in the box {#sec:err-in-the-box}

A shoe shop tests its new sole on twenty people, and all of them are happy. The people were twenty young runners in summer. Would you buy the shoe for your grandfather, for the winter?

::: definition def:err-benchmark (Benchmark set) {lean="none: a definition, with nothing to prove"}
A **benchmark set** is a list of molecules or reactions with one trusted number for each, on which many methods are tested in the same way.
:::

Such sets have grown large. One collection has 1505 energies, and its authors ran 217 forms of functionals on it [@goerigk2017]. A newer one has 137 sets with 8377 entries [@liang2025]. The table of this chapter has 643 molecules. But size is not the point. What matters is what is in there, and what is not.

::: figure fig:err-in-a-list {fig=q2-12-what-is-in-a-list width=1}
Our 74 molecules, sorted by kind. The empty boxes are questions that the list has never been asked.
:::

Our list has six kinds with carbon, hydrogen and oxygen. It has no nitrogen, no acid, no ion, no molecule with two groups that could touch each other, and nothing longer than twelve carbon atoms. The whole table is wider, but it has no ion either: all its molecules are neutral [@mobley2014]. The list does not say that the program is bad for ions. It says nothing, and in a table of numbers nothing looks the same as "fine".

## A mean over kinds {#sec:err-lists-hide}

Go back to @fig:err-points-and-line. The MAE of 3.0 kJ/mol belongs to all 74 molecules together. Now split it.

| Kind | Molecules | ME | MAE | Worst |
| --- | ---: | ---: | ---: | ---: |
| alkanes | 10 | +1.5 | 1.5 | 2.6 |
| alkenes | 10 | +4.2 | 4.2 | 4.6 |
| benzene with a chain | 7 | +0.4 | 0.5 | 0.8 |
| alcohols | 15 | +6.0 | 6.0 | 6.7 |
| ketones | 11 | +0.6 | 0.9 | 1.5 |
| esters | 21 | −2.8 | 2.9 | 5.5 |

::: figure fig:err-lists-hide {fig=q2-12-mean-over-lists-hides width=1}
The errors of all 74 molecules, kind by kind. The dashed line is the mean absolute error of the whole list. It fits none of the kinds but one.
:::

The program is excellent for benzene and its chains and more than ten times worse than that for alcohols. The number 3.0 describes neither. It describes how many of each kind we happened to put into the list. With fewer esters and more alcohols the same program would have an MAE of 4.

So there is something to win. Nearly all of the error belongs to the *kind* and not to the molecule. For each molecule, take the mean error of the others of its kind and subtract it. The mean absolute error falls from 3.0 to 0.7 kJ/mol. Nobody has touched the program for that. We have only used what the list knows.

But stop here for a moment. Was that fair?

## Two lists, please {#sec:err-two-lists}

It was fair for one reason only: we took *the others*. If a molecule helps to make its own correction, it grades its own exam. With seven to twenty others this is a small thing, 0.66 instead of 0.71 kJ/mol. With a flexible model it is not small at all. A model with ten free numbers can hit ten molecules exactly and be useless for the eleventh, as you know from the fits of F5.

The same happens without any fit. Test fifty functionals on fifteen reactions and take the best one. Its MAE looks good, partly because it *is* good and partly because it was lucky on these fifteen. The luck stays behind when you leave the list.

::: law law:err-two-lists (One list to choose, one list to judge) {lean="none: a rule for work; the reason is that the best of many scattered numbers is lower than its own mean"}
Choose or adjust a method with one list, and state its error from another list that had no part in the choice.
:::

For a small list there is a cheap way to have two. Leave one molecule out, do the whole job with the others, and test it on the one that was left out. Then do the same with the next one. Our 0.7 kJ/mol was made like this, and @sec:err-next-one uses it again.

## Is my molecule in there? {#sec:err-is-mine-in}

No formula decides this. But a sheet of squared paper helps. Choose two numbers that should matter for the error, put each molecule of the list on it as a point, and then put your own.

::: figure fig:err-outside {fig=q2-12-your-molecule-outside width=1}
The 74 molecules by the number of their heavy atoms and of their O and N atoms. Many molecules share a point. Alanine lies outside the cloud, and in water it carries two charges, which no molecule of the list has.
:::

Alanine, the molecule of our study, has six heavy atoms, which is an ordinary size here. It has three atoms of O and N, and no molecule of the list has more than two. And it has an acid, an amine, and in water a pair of charges. If you took the 3.0 kJ/mol from this list for alanine in water, nobody could say that it is wrong. It has no meaning at all.

Then what do you do? Three things are possible.

- *Find a nearer list.* There may be a set with amino acids in it.
- *Make a small list of your own.* Compute five molecules like yours for which somebody has a measured value.
- *Climb.* Compute your own molecule once more with a better method and take the gap as a sign of the error. @sec:err-alanine-bar does this.

::: figure fig:err-speaks-check {fig=q2-12-check-does-it-speak width=1}
Four lists and four questions. For which pairs does the list speak about the question?
:::

::: check chk:err-list
1. Answer the question of @fig:err-speaks-check for the four pairs.
2. A method was fitted to 40 molecules and has an MAE of 1 kJ/mol on them. What do you ask the author?
3. Take the table of this section. What would the ME of a list with 30 alcohols and 10 esters be?
4. Why does leaving one out not help if all molecules of the list are alkanes and yours is an alcohol?
:::
