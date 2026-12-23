---
title: Exercises
---

You need a pencil and a calculator for these problems, and no computer. All names, files and numbers are invented if nothing else is said. The problems at the end use the whole volume.

## First steps

::: exercise exr:onc-drawer {level=1 kind=context views=true}
Lan has measured the colour of ten glasses with food colour, as in @lab:fil-ten-glasses. Her folder holds this:

`glasses.csv`, `glasses2.csv`, `photo ok.jpg`, `plot.svg`, `plot new.svg`, `line.go`, `line old.go`, `todo.txt`

(a) Draw the folder as a tree with three places and one page. Where does each file go?

(b) Which files can she drop as soon as she has a history?

(c) `glasses2.csv` is `glasses.csv` with one number changed. What would you ask her before you do anything?

(d) Take one line of `glasses.csv`. Say what stood on the table when it was written, what the molecules did with the light, and what the number is.
:::

::: exercise exr:onc-made-or-measured {level=1 kind=context}
Made or measured? Say for each one if it can be deleted.

(a) A photograph of a plate with coloured spots.

(b) A spectrum from which a program has taken the baseline off.

(c) A list of 50 molecules that somebody typed from a book, as lines of letters.

(d) A plot into which somebody drew an arrow with the mouse.

(e) The paths of a million random molecules, with a printed seed. The computer needed two days for them.
:::

::: exercise exr:onc-read-a-history {level=1 kind=data}
Read the history in @sec:onc-beads once more.

(a) After which steps can the table with the constants be another one than before?

(b) After which steps are only the plots others?

(c) Which sentence would you ask the writer about, and what would you ask?

(d) Somebody wants the folder as it was before the grey dots. Which step does he need?
:::

::: exercise exr:onc-equal-by-chance {level=1 kind=computation}
A checksum has 64 signs, and there are 16 different ones.

(a) Two files differ. In how many places will their checksums have the same sign, on average?

(b) A colleague reads the first four signs to you on the telephone, and they fit. How large is the chance that another file has the same four?

(c) How many signs would you ask for, if you want the chance to be smaller than one in a million?
:::

## One more idea

::: exercise exr:onc-thousand-steps {level=2 kind=derivation}
(a) You halve a history of $n$ steps. How many steps can still be in question after $k$ looks? Derive from this how many looks 1000 steps need.

(b) A history has 40 steps, and one look takes three minutes. Compare the halving with the way from the bottom, in the worst case.

(c) Your test says "good" for a bad step in one case out of ten, by chance. Where can the halving lead you then, and what would you do?
:::

::: exercise exr:onc-one-disk {level=2 kind=estimation}
Take 1.57 percent as the chance that a disk fails in a year, as in @sec:onc-homes.

(a) How large is the chance that a disk fails within five years?

(b) You have two disks and look at them once a week. When one is dead, you buy another one and copy. Estimate the chance per year that you lose everything.

(c) You have two disks and never look at them for five years. What now?

(d) Give two reasons why your own numbers are worse than these.
:::

::: exercise exr:onc-three-sentences {level=2 kind=context}
Here are three steps, each with the line before and the line after. Write a sentence for each of them.

(a) `kelvin := celsius + 273` became `kelvin := celsius + 273.15`.

(b) `XWords: "time"` became `XWords: "time in min"`.

(c) `floor := lowest(points)` became `floor := line(points[0], points[last])`. The program computes the area of a peak (@law:pks-floor-foot-to-foot).

(d) Which of the three steps changes numbers in a report? What must happen after such a step?
:::

::: exercise exr:onc-order-of-a-sum {level=2 kind=computation}
A small machine keeps three digits of each number and rounds after each addition. It adds 100, 0.4, 0.4 and 0.4.

(a) What does it get if it begins with the 100? And if it begins with the small ones?

(b) What is the true sum, and which order is better?

(c) Both results go into a table. How many digits would you print so that the table is the same in both cases?

(d) Where in this volume did a program add many small shares to a large number?
:::

::: exercise exr:onc-which-licence {level=2 kind=context}
You make a poster for the door of your school. You want to put on it:

(a) a photograph with "CC BY-SA 4.0" beside it,

(b) a table of measured values with "CC0",

(c) a drawing from a web page on which nothing is said,

(d) the plot of the 18 runs from this chapter, which you have drawn again with your own program from readings with the licence CC BY.

What may you do with each of them, and what do you write under it?
:::

::: exercise exr:onc-what-runs-again {level=2 kind=data}
Look at the six steps of @fig:onc-chain and the five files that the program makes. Which of the five files change

(a) if you take another seed,

(b) if you change the word at an axis of all plots,

(c) if you take 0.0159 for 0.015,

(d) if somebody mends the reading of run 403 at 57 seconds by 0.0010?

(e) The program makes all five again in each case. Why is this a good idea here, and when would it not be one?
:::

## One step further

::: exercise exr:onc-lost-paper {level=3 kind=data}
@fig:onc-lost-paper has four sentences of an invented paper. Each of them hides something that you need to make the number again.

(a) For each sentence say what is missing. The chapters of this volume help you: peaks, fits, chance, and a database.

(b) Say for each gap how much it can matter: does it move the number by a little, or can it make another number of it?

(c) Write a letter to the authors with four questions. It should have at most eight lines and be friendly.
:::

::: figure fig:onc-lost-paper {fig=f5-13-problem-lost-paper width=1}
Four sentences from the methods of a paper, and the number that each of them gives. The paper is invented.
:::

::: exercise exr:onc-one-acid {level=3 kind=computation}
A folder is about acetic acid in water, 0.020 mol/L. Five programs of this volume work in it. Do the work of each of them with a pencil.

(a) *Chapter 11.* The program reads the line `CC(=O)O`. Which formula does it print, and which molar mass comes out of the parser of Chapter 1? (C 12.011, H 1.008, O 15.999 g/mol)

(b) *Chapter 9.* The constant is $\mathrm{p}K_\mathrm{a} = 4.76$. Which pH does the program print, with two decimals?

(c) *Chapter 8.* In the same glass an ester makes more acid, in three hours. The protons go to and fro, and a small push on them dies out with a speed of $5 \times 10^{7}$ per second (a rounded, invented value). How long may a step of Euler be, and how many steps are three hours? What do you do in place of this?

(d) *Chapter 7.* An infrared record of the solution was read in steps of 4.0 µm of the path difference. A band of the acid is at 1700 per centimetre. Where does it stand in the spectrum?

(e) *Chapter 12.* In another table the constant is 4.757. Which of your four answers change if the program takes this one? What should the folder say about the constant?
:::

::: exercise exr:onc-your-last-result {level=3 kind=context views=true}
Take a result of your own: a number from a school lab, a plot, a table for a talk. If you have none, take the end absorbance of run 403 in this chapter.

(a) Write down its way, from the glass to the page.

(b) A stranger wants to make it again from what you kept. Where does he stop first?

(c) What would he see on the table, what happened to the molecules, and which formula stands between the two? Which of these three did you write down, and which one did you think everybody knows?
:::

::: exercise exr:onc-too-short {level=3 kind=derivation}
How many files does one need until two different ones have the same checksum by chance?

(a) Show that $n$ files make $n(n-1)/2$ pairs. How many pairs are there with 23 files?

(b) A checksum of $k$ signs can have $16^k$ values. About how many pairs with the same checksum do you expect among $n$ files? For which $n$ is it one?

(c) We computed the checksums of the texts "1", "2", "3" and so on, and kept only the first signs. Compare with your formula.

| signs kept | the first two that agree |
| --: | ----------------- |
| 2 | 1 and 12 |
| 4 | 157 and 251 |
| 6 | 4163 and 8864 |
| 8 | 69235 and 95303 |

(d) Now take all 64 signs. Suppose that the world makes $10^{15}$ files in a second. How many years does it take?

(e) This is about accidents. What changes if somebody *looks* for two files with the same checksum?
:::

::: exercise exr:onc-first-reading {level=3 kind=data}
We left out the first readings of all 18 runs, set the clock back, and fitted again. The enzyme is $6.0 \times 10^{-4}$ µmol/L.

| left out | $K_\mathrm{M}$ in µmol/L | $V$ in µmol/L per minute |
| --: | --: | --: |
| 0 | 30.22 | 33.03 |
| 1 | 29.83 | 32.80 |
| 2 | 29.64 | 32.69 |
| 3 | 29.53 | 32.61 |

(a) Compute the turnover per second for each row.

(b) The bags of whole runs give ± 39 for the turnover. Does the choice matter?

(c) The four numbers are not scattered. They go down step by step. What does this tell you, and what not? Name two reasons that it could have in the glass cell.

(d) Without the clock set back the row with one reading left out gives 29.25 and 30.16. Compute its turnover. Would a person who only looks at $K_\mathrm{M}$ find the mistake?

(e) How do you report your choice in one sentence?
:::

::: exercise exr:onc-page-for-the-cup {level=3 kind=context}
You did @lab:cur-cup-for-an-hour, and you want to give it to another class: your table, the program `05-cup`, and the plot.

(a) Write the first page, with the five answers of @sec:onc-first-page, in at most fifteen lines. Our numbers for a computed cup stand in Chapter 5, and you may use them.

(b) Which three things about the cup can no program ever make again? Put them on the page.

(c) The other class gets another constant. Is your folder wrong?
:::
