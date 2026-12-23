---
title: Exercises
---

You can do all 15 problems with a pencil and a pocket calculator, and no problem needs a computer. The masses are in g/mol: H 1.008, C 12.011, N 14.007, O 15.999, Na 22.990, S 32.06, Cl 35.45, Ca 40.078, Cu 63.546. The programs, the tables and the friends are invented for these problems, unless we say something else.

## First steps

::: exercise exr:tst-celsius {level=1 kind=computation}
A function takes a temperature in °C and gives it in kelvin. The rule is $T = t + 273.15$.

(a) Write down three tests, each with an input and the wanted answer. Take inputs whose answer you know without a calculator.

(b) Somebody typed `273.15 - t`. Which of your three tests stays green?

(c) Somebody else typed 273 for 273.15. Which tolerance is narrow enough to see it at 25 °C? Give it as a share.

(d) What should the function say to −300 °C?
:::

::: exercise exr:tst-near-or-not {level=1 kind=computation}
The rule is "near, with a share of one ten-thousandth". Which of these answers are near?

| Case | Got | Want |
| -- | --: | --: |
| A | 74.09 | 74.092 |
| B | 18.016 | 18.015 |
| C | 249.65 | 249.677 |
| D | 0.0000179 | 0.0000180 |
| E | 0.0001 | 0 |

(a) Compute the difference and the share for each case.

(b) A friend uses another rule: "less than 0.01 apart is near". For which cases does his rule say something else? Who is right there?
:::

::: exercise exr:tst-read-test {level=1 kind=computation}
Read the program in @fig:tst-problem-read. It is a test for a parser.

(a) Say in one sentence what this test compares.

(b) A parser gives Na 2, Cl 3 for `NaCl`. Is the lamp red or green?

(c) The copy with mistake 1 of @sec:tst-table reads only the first letter of a symbol. What does it give for `NaCl`, and what does the lamp say?

(d) Write the line with `if` anew, so that the test sees both.
:::

::: figure fig:tst-problem-read {fig=f5-02-problem-read-test width=0.95}
For @exr:tst-read-test. The word `len` gives the number of elements in the list.
:::

::: exercise exr:tst-empty-input {level=1 kind=context}
A laboratory has a list with 200 samples. In line 87 somebody forgot the formula, and the field is empty. The program computes the mass for each line. Three programmers have three ideas what it should do there: print 0.000 g/mol, print a message and go on, or stop.

(a) What will happen to each of the three lists on its way through the laboratory?

(b) Which one do you choose? Write the message.

(c) Write the test for it in words: input, wanted answer.
:::

## One more idea

::: exercise exr:tst-two-orders {level=2 kind=derivation}
In @fig:tst-order the same sum came out differently in two orders. Here is a small machine in which you can see why. It keeps three digits and rounds after each addition.

(a) Add 100 + 0.4 + 0.4 + 0.4 on this machine, from the left to the right. Then add the same numbers from the right to the left. What is the true sum, and which order is better?

(b) Each addition changes the sum by at most a share $u$ of what the sum is then. All the numbers are positive. Show that after $n$ additions the sum $S$ is wrong by at most about $n \times u \times S$.

(c) For a `float64`, $u$ is $1.1 \times 10^{-16}$. What does (b) allow for the thousand tenths of @fig:tst-add-tenth, as a share? There the sum was 100 and the error $1.4 \times 10^{-12}$. Does it fit?

(d) A mass spectrum has a million small signals and one that is huge. In which order do you add them?
:::

::: exercise exr:tst-digits-lost {level=2 kind=estimation}
A small dish weighs 25.4302 g. With a dry residue in it the dish weighs 25.4317 g. The last digit of the balance is 0.0001 g.

(a) How many significant digits has each of the two masses, and how many has the mass of the residue?

(b) A program subtracts and prints 0.0015000000000000568. Which of these digits come from the balance, and where do the others come from?

(c) Your test wants 0.0015. Estimate from what the balance can do which share of the residue may be wrong. Compare it with the share that the machine adds. Which of the two decides about your result?

(d) A colleague says: "I shall compute with more digits, then the result gets better." What do you answer?
:::

::: exercise exr:tst-above-twenty {level=2 kind=data}
Each two atoms of a molecule have a distance. How many distances are there? A program computes the number of pairs as $n!/(2 \times (n-2)!)$. A second program computes $n(n-1)/2$. We ran both of them, and this is the output:

| Atoms $n$ | First program | Second program |
| --: | --: | --: |
| 3 | 3 | 3 |
| 5 | 10 | 10 |
| 9 | 36 | 36 |
| 14 | 91 | 91 |
| 20 | 190 | 190 |
| 21 | −17 | 210 |
| 22 | 0 | 231 |
| 26 | 0 | 325 |

(a) Show that the two formulas are the same.

(b) The author of the first program tested it with water, methane, ethanol and benzene: 3, 5, 9 and 12 atoms. All was green. Which rule of @alg:tst-choose did he forget?

(c) What happens at 21 atoms? Why is −17 the better one of the wrong answers?

(d) The second program can also turn over. Estimate at which number of atoms. Could you see a piece of carbon with so many atoms? One mole has $6.0 \times 10^{23}$ of them and weighs 12 g.
:::

::: exercise exr:tst-charge {level=2 kind=derivation views=true}
Permanganate takes electrons from iron. Somebody has typed the equation in @fig:tst-problem-balance, and a program has counted the atoms.

(a) Fill in the three empty boxes.

(b) How many electrons does one permanganate ion take, if the manganese ends as $\ce{Mn^2+}$? How many does one $\ce{Fe^2+}$ give? Mend the equation.

(c) Draw one $\ce{MnO4-}$ and the iron ions that it needs, with an arrow for each electron.

(d) A purple solution drips into a pale one that has iron. With the wrong equation you would think that one drop of permanganate can deal with how many times too little iron?

<!-- chb:allow Q003 the question shows an ion before and after, and the electron is left out on purpose -->
(e) Show that you may add $\ce{Fe^2+ -> Fe^3+}$ to any equation as often as you like, and the test for atoms stays green. So why must a program test the charge as well?
:::

::: figure fig:tst-problem-balance {fig=f5-02-problem-mass-balance width=0.95}
For @exr:tst-charge. All four elements agree. Is the equation right?
:::

::: exercise exr:tst-mean {level=2 kind=context}
You ask four friends for a function that gives the mean of a list of numbers. One of them is right. The second begins with the second number of the list, but divides by the full count. The third divides by one less than the count. The fourth adds the smallest and the largest number and divides by 2.

(a) You test with the list 4, 5, 6. Which of the four pass?

(b) Find one list with three numbers that turns the lamp red for all three wrong ones.

(c) What does each of the four give for the list with only the number 7?

(d) Name two things that must be true for every mean, whatever the numbers are. Which of the wrong functions can they catch?

(e) What should the function say to an empty list?
:::

::: exercise exr:tst-balance {level=2 kind=data}
A program plans portions, and a student weighs them. Then a second program compares the weighed mass with the planned one. Which tolerance should it have? To find out, the student puts the same piece of brass on the balance ten times. The readings in grams are:

5.00, 5.01, 4.99, 5.00, 5.02, 4.99, 5.00, 5.01, 4.98, 5.00

(a) How far are the readings from 5.00 at most? Which share is this?

(b) The program planned 4.99 g of blue vitriol. Somebody may read a 4 for the last 9 and weigh 4.94 g. Between which two shares must the tolerance lie, so that the scatter of the balance passes and 4.94 does not?

(c) Now the plan says 0.10 g, on the same balance. Which share is the scatter now? What do you tell the author of the program?
:::

## An evening's work

::: exercise exr:tst-smallest-set {level=3 kind=computation}
With the nine inputs of @fig:tst-against you need six tests. If you may choose your own inputs, you need fewer.

(a) Find one formula in which each of the mistakes 1 to 6 of @sec:tst-table does harm. It should be the formula of a real salt.

(b) Show that no good formula can ever find mistake 7 or mistake 8.

(c) Show that one bad text cannot find both of them. What is the smallest number of tests, then?

(d) On paper your friend has one of the eight mistakes in secret. How many questions do you need at most, if you begin with your formula?

(e) Why would you still keep the six small tests for your own program?
:::

::: exercise exr:tst-unseen {level=3 kind=derivation views=true}
A substance A turns slowly into B, and nothing else happens. A program computes both concentrations at each time. It has a test: the sum of the two must stay what it was at the beginning. The lamp is green. But the program has written the two columns under each other's name.

(a) Write the test as an equation. Show that it stays true when A and B change places.

(b) Let the test compute any number $f$ from the two concentrations $a$ and $b$. Say what $f$ must do, if it is to see that the names are swapped. Give one $f$ that sees it.

(c) Draw ten molecules at the start and ten at a later time, as they are in the flask. Draw what the wrong table says. What would you see in the flask, if A is yellow and B has no colour?

(d) Ethanol and dimethyl ether both have the formula $\ce{C2H6O}$. A program writes the one for the other in an equation. Which of the tests in @sec:tst-same see it? What could?
:::

::: exercise exr:tst-no-table {level=3 kind=context}
A friend writes a program that gives the pH of a mixture. You put in the amount of vinegar acid, the amount of sodium hydroxide and the volume, all as numbers on paper. There is no table with the answers. Use the four questions of @fig:tst-four, and find at least six tests for the program. For each of them write the input, what you compare, and one mistake that would turn it red.

Use $\mathrm{p}K_\mathrm{a} = 4.76$. @fig:tst-limit helps with some of them. For 0.100 mol of the acid in one litre and no base, compute the wanted pH.
:::

::: exercise exr:tst-two-witnesses {level=3 kind=context}
What was lost? Two students write a program each, on their own. Both take the file with the readings of a reaction, and both find a half-life of 8.0 h. The report says: "The result was confirmed by a second, independent program." A year later somebody repeats the experiment, and the half-life is 8.0 minutes.

(a) Where was the mistake? Which parts did the two programs share?

(b) Let each student make a slip in one of ten programs. Let each slip lead to one of 20 wrong numbers, all equally often. How often will two such programs agree on the same wrong number?

(c) Let the head of a table be wrong in one of 100 files. How many times more often is this the reason, when two programs agree on a wrong number?

(d) What should a second way have looked like here? Mend the sentence in the report.
:::

::: exercise exr:tst-six-characters {level=3 kind=estimation}
"Why choose at all?" says a friend. "The computer is fast. Let it test every text that has six characters."

(a) A text can have the 26 capitals, the 26 small letters, the ten digits, two brackets, the dot and the star. How many texts with six characters are there?

(b) Let a computer read a million texts in a second. How long does it take? And how long for eight and for ten characters?

(c) What would you compare with? Which mistakes of @sec:tst-table can be found in this way without an answer for each text, and which cannot?

(d) Blue vitriol has ten characters. What does this say about the plan of your friend?
:::
