---
title: Solutions
---

## Check yourself

::: answer chk:eight-green-lamps
1. Test D. The copy adds the digits, so 10 becomes 1 and 22 becomes 4. It gets C 1, H 4 for `C10H22`. The other three have no number with two digits.
2. `NaCl` shows only mistake 1, with N 1 and C 1. `C6H12O6` shows only mistake 2, with H 2 for H 12.
3. He could multiply by the molar mass where he should divide, or have a wrong molar mass. In both cases 0 g gives 0 mol.
4. The friend is wrong. There are three groups with four O each, and this is 12. He got 7 as $4 + 3$: he added where he should have multiplied.
:::

::: answer chk:nearly-the-same
1. Compute the difference and divide it by the wanted number. For A it is $0.005/18.015 = 2.8 \times 10^{-4}$, and for C $15/96\,500 = 1.6 \times 10^{-4}$. Both are near. B is off by a fifth. D is not near by this rule, since a share of 0 is 0. Whether $10^{-9}$ is small enough must be said with a unit.
2. A half and a quarter are pieces of the machine, and three quarters are both together. So nothing is rounded. A tenth is no sum of such pieces that comes to an end.
3. One hydrogen atom is $1.008/14\,000$, a share of $7 \times 10^{-5}$. The wanted number is known within 0.05, and this is $4 \times 10^{-6}$. The tolerance must lie between the two, for example at $2 \times 10^{-5}$.
4. The largest `int` is about $9.2 \times 10^{18}$, and $1.7 \times 10^{21}$ is nearly 200 times larger. The number turns over, and you may get anything, with or without a minus sign. A `float64` can hold it, with 16 digits.
:::

::: answer chk:when-nobody-knows-the-answer
1. The amount of the dissolved substance, C. It is $0.010\ \mathrm{L} \times 0.50\ \mathrm{mol/L} = 0.0050$ mol, and in 50 mL this makes 0.10 mol/L.
2. A wrong sign of the difference pH − $\mathrm{p}K_\mathrm{a}$. In the middle the difference is 0, and a sign does not matter there.
3. The mass of a salt with `·2H2O` minus the mass of the same salt with `·H2O` must be 18.015 g/mol. Or: the text in brackets with a 2 behind it must have twice the mass.
4. They share something: the same table, the same formula from the same book, or a piece of the same program. A test sees only what the two do differently.
:::

::: answer chk:break-it-on-purpose
1. Test B, the only one with a star. The program says: position 6: found "*", which is no element.
2. A formula with two digits in one number, such as sugar. In a number with one digit the 9 is multiplied by 0.
3. B. It sees more, and it runs faster. Then look at the five mistakes that B did not catch, one after the other, and add a test for each.
4. Take the last planted mistake out again, and run the tests once more. They must be green.
:::

::: answer chk:stories-of-wrong-numbers
1. `run-1`, `run-10`, `run-11`, `run-12`, `run-2`, and so on to `run-9`. With names of the same length, `run-01` to `run-12`, both orders are the same.
2. A sum does not ask who belongs to whom, and the shares are the same in both cases. A test that compares the two names of each pair sees it.
3. If the substance should lose mass, it seems to gain some, and a chemist will ask why. If nearly nothing changes, or if nobody knows which way it should go, nobody will ask.
4. For example: "The program that I gave you on Monday has a wrong sign in the step from A to B. All results since then have the wrong hand. Here is the mended one, with a test that shows it." Say what is wrong, what it touches, and what to do.
:::

## First steps

::: answer exr:tst-celsius
(a) For example 0 → 273.15, 25 → 298.15, −273.15 → 0. (b) Only 0 °C. (c) Narrower than $5.0 \times 10^{-4}$. (d) An error.
:::

::: solution exr:tst-celsius
(a) The freezing point of water, a warm room, and the lowest temperature there is. The last one is an edge.

(b) At 0 it makes no difference if you add or subtract. For 25 the wrong function gives 248.15, and for −273.15 it gives 546.30. So a test with 0 is the weakest of the three, although it comes to mind first.

(c) It gives 298 for 298.15. The difference is 0.15, and $0.15/298.15 = 5.0 \times 10^{-4}$. A tolerance of $10^{-6}$ sees it, and one of $10^{-3}$ does not.

(d) There is no temperature below −273.15 °C. The function should give an error that names the input. This is the bad input of rule 3 in @alg:tst-choose.
:::

::: answer exr:tst-near-or-not
Near: A and B. Not near: C, D, E. The friend's rule differs for D and E.
:::

::: solution exr:tst-near-or-not
(a) The shares:

| Case | Difference | Share | Near? |
| -- | --: | --: | -- |
| A | 0.002 | $2.7 \times 10^{-5}$ | yes |
| B | 0.001 | $5.6 \times 10^{-5}$ | yes |
| C | 0.027 | $1.1 \times 10^{-4}$ | no |
| D | $1.0 \times 10^{-7}$ | $5.6 \times 10^{-3}$ | no |
| E | 0.0001 | none | no |

In case E the share of 0 is 0, and only an exact 0 would be near.

(b) For D and E he says "near". In case D the numbers differ in the third digit, and his rule cannot see it, because both are much smaller than 0.01. Here the share is right. In case E neither rule helps by itself. You must know the unit and how large a zero may be: 0.0001 mol of charge is far too much, and 0.0001 g on a kitchen balance is nothing.
:::

::: answer exr:tst-read-test
(a) It asks whether there was no error and whether the list has two elements. (b) Green. (c) It gives N 1 and C 1, and the lamp is green. (d) Compare each count.
:::

::: solution exr:tst-read-test
(a) The names of the elements and their numbers are printed in the red line, but nobody compares them.

(b) The list has two elements, sodium and chlorine. So the lamp is green, and the mass would be 2.6 times too large.

(c) Nitrogen and carbon are two elements as well. The formula that should show mistake 1 does not show it, because the test asks the wrong thing.

(d) `if err != nil || atoms["Na"] != 1 || atoms["Cl"] != 1 {`. A parser that finds a third element would still pass. You see that too if you add `|| len(atoms) != 2`.
:::

::: answer exr:tst-empty-input
There is no single right answer. A message that names line 87, with all other lines done, serves the laboratory best.
:::

::: solution exr:tst-empty-input
(a) The 0.000 looks like a result. Somebody computes a mean over the column, and it is too small. With the message the list is complete except for one line, and somebody can ask what sample 87 was. The program that stops is honest too, but 113 good lines wait for one bad line.

(b) "line 87: the formula is empty; the line was left out". It says where, what was found, and what the program did.

(c) Input: a list of three lines, of which the second is empty. Wanted: two masses, and one message that names line 2. A test with the empty text by itself is good as well: wanted is an error.
:::

## One more idea

::: answer exr:tst-two-orders
(a) 100 from the left, 101 from the right; the true sum is 101.2. (c) At most $1.1 \times 10^{-13}$; it was $1.4 \times 10^{-14}$. (d) The small ones first.
:::

::: solution exr:tst-two-orders
(a) From the left: $100 + 0.4 = 100.4$, rounded to 100. The same happens twice more, and the end is 100. From the right: $0.4 + 0.4 = 0.8$, then 1.2, then 101.2, rounded to 101. The small numbers may first grow together, and only then do they meet the large one.

(b) All the numbers are positive, so the sum grows from step to step, and no sum on the way is larger than $S$. Each rounding is wrong by at most $u$ times the sum on the way, and so by at most $uS$. There are $n$ roundings. If all of them go in the same direction, the error is $n \times u \times S$. We say "about", because each rounding works with a sum that is already a little wrong.

(c) $1000 \times 1.1 \times 10^{-16} = 1.1 \times 10^{-13}$. The error was $1.4 \times 10^{-12}/100 = 1.4 \times 10^{-14}$. It fits, and there is room to spare, since some of the roundings went the other way.

(d) First the small ones, and the huge one at the end. If you begin with the huge one, each small signal loses its last digits, a million times.
:::

::: answer exr:tst-digits-lost
(a) Six, six and two. (b) Only the 15. (c) About 13 percent from the balance and $4 \times 10^{-14}$ from the machine. (d) More digits in the machine do not bring back what the balance did not see.
:::

::: solution exr:tst-digits-lost
(a) 25.4302 and 25.4317 have six digits. The first four are the same and vanish in the subtraction. 0.0015 has two.

(b) The two digits of 15 come from the balance. The zeros and the 568 at the end are the rounding error of the machine. It keeps neither of the two masses exactly.

(c) Each mass may be wrong by about 0.0001 g. In the worst case the two add up to 0.0002 g, and $0.0002/0.0015 = 0.13$. The machine adds a share of $4 \times 10^{-14}$. So the balance decides, by a factor of more than a million million. A test of the *program* may use a tolerance of $10^{-9}$. What you write into your notebook is 0.0015 g.

(d) The digits were lost when the two masses were weighed. You could take more residue, a lighter dish or a better balance.
:::

::: answer exr:tst-above-twenty
(b) The largest input. (c) The product no longer fits into 64 bits. (d) At about $3 \times 10^9$ atoms.
:::

::: solution exr:tst-above-twenty
(a) $n! = n \times (n-1) \times (n-2)!$. The last factor cancels, and $n(n-1)/2$ is left. In words: each of the $n$ atoms has $n-1$ partners, and each pair was counted twice.

(b) Rule 2: one at each edge. His four molecules are all small. The question "and what is the largest molecule that somebody will type?" would have led him to 21.

(c) $21!$ is $5.1 \times 10^{19}$, and the largest whole number of 64 bits is $9.2 \times 10^{18}$. The product turns over and gets a minus sign. Fewer pairs than none: this makes everybody stop. The 0 at 22 is worse. In a sum over many molecules nobody would see it.

(d) The program computes $n(n-1)$ before it divides, and this must stay under $9.2 \times 10^{18}$. The root is $3.0 \times 10^9$. So many carbon atoms weigh $3.0 \times 10^9/(6.0 \times 10^{23}) \times 12\ \mathrm{g} = 6 \times 10^{-14}\ \mathrm{g}$. You could not see this piece. So the edge exists here as well. It only lies much further out.
:::

::: answer exr:tst-charge
(a) +9, +5, not equal. (b) Five and one: $\ce{MnO4- + 5 Fe^2+ + 8 H+ -> Mn^2+ + 5 Fe^3+ + 4 H2O}$. (d) Five times.
:::

::: solution exr:tst-charge
(a) Before: $-1 + 2 + 8 = +9$. After: $+2 + 3 = +5$.

(b) In $\ce{MnO4-}$ the manganese has the oxidation state +7, and it ends at +2. It takes five electrons. Each iron ion goes from +2 to +3 and gives one. So five iron ions are needed for one permanganate. The charge is then $-1 + 10 + 8 = +17$ before and $+2 + 15 = +17$ after.

(c) Draw one permanganate ion in the middle and five iron ions around it. From each iron goes one arrow to the manganese. If you draw only one iron ion, four arrows have no beginning.

(d) The wrong equation says one iron for one permanganate, and the right one says five. You would count five times too little iron.

(e) On both sides the iron grows by one, and nothing else changes in the count of atoms. So the test stays green for one, two or a hundred. The charge grows by 2 on the left and by 3 on the right, so the difference changes by 1 each time. Before we begin, without any iron, the left side has +7 and the right side +2. They meet after exactly five steps. The atoms leave a whole family of equations, and the charge picks one of them.
:::

::: answer exr:tst-mean
(a) The right one and the fourth. (b) For example 1, 2, 6. (c) 7; 0; no number; 7. (d) It lies between the smallest and the largest number, and it moves by 10 if all numbers move by 10. (e) An error.
:::

::: solution exr:tst-mean
(a) The right one gives 5. The second gives $11/3 = 3.7$, the third $15/2 = 7.5$, and the fourth $(4 + 6)/2 = 5$. So the fourth passes.

(b) The mean of 1, 2, 6 is 3. The second gives $8/3 = 2.7$, the third $9/2 = 4.5$, and the fourth 3.5. The list 4, 5, 6 was too tidy. When the numbers are spread evenly, the middle of the ends is the mean.

(c) The second starts behind the only number and gives 0. The third divides 7 by 0. For a `float64` Go gives the sign for infinity, `+Inf`, and no error. The other two give 7. A list with one number is an edge, and it finds both slips of one.

(d) 3.7 is smaller than each number in 4, 5, 6, and 7.5 is larger. So "between the smallest and the largest" catches the second and the third. Moving all numbers by 10 catches them too: the second moves by 6.7, and the third by 15. The fourth keeps both rules, and also the rule about the order. For it you need a list whose mean you know.

(e) There is no mean of nothing. The function gives an error, and not a 0.
:::

::: answer exr:tst-balance
(a) 0.02 g, a share of 0.4 percent. (b) Between 0.4 and 1.0 percent. (c) 20 percent; the program needs a size as well as a share.
:::

::: solution exr:tst-balance
(a) The readings 5.02 and 4.98 are 0.02 g away. $0.02/5.00 = 0.004$.

(b) $0.02/4.99 = 0.004$ must pass. $(4.99 - 4.94)/4.99 = 0.010$ must not. A tolerance of 0.7 percent lies between them. Ten readings are few, and the eleventh may be further away. If that happens often, the balance is too coarse to find this slip.

(c) $0.02/0.10 = 0.2$. The scatter of the balance does not shrink with the portion, so the share grows. A rule with 0.7 percent would allow 0.0007 g, which this balance cannot show at all. Every small portion would turn a lamp red. Tell the author to allow 0.02 g in any case, and a share only for the large portions.
:::

## An evening's work

::: hint exr:tst-smallest-set
Write down what each of the six rules needs: a symbol with two letters, a number with two digits, and so on. Then look for a salt with organic ions and with water. For (c), ask what the copy with mistake 7 says to a text that also has an open bracket.
:::

::: answer exr:tst-smallest-set
(a) For example `Ca(CH3COO)2·10H2O`. (c) Three. (d) Two.
:::

::: solution exr:tst-smallest-set
(a) The formula needs a symbol with two letters (1), a number with two digits (2), a bracket with a number and with more than one atom in it (3 and 4), an element that comes twice in one piece (5), and water with a number (6). `Ca(CH3COO)2·10H2O` has all of them. The right list is Ca 1, C 4, H 26, O 14. We made up the ten water molecules for this test. For a parser that does not matter.

(b) In a good formula there is nothing unknown to skip, and no bracket stays open. So these two lines of the program are never used, and what is never used cannot go wrong.

(c) Take a text with an unknown sign *and* an open bracket. The copy with mistake 7 skips the sign, comes to the end, finds the open bracket and gives an error. The copy with mistake 8 forgets the bracket, but it finds the unknown sign and gives an error, too. The test wanted an error, and both lamps are green. So each of the two needs a bad text of its own, and the mistakes 1 to 6 need at least one good formula. That makes three, and @fig:tst-answer has such a set. We ran it, and each of the eight copies turned red.

::: figure fig:tst-answer {fig=f5-02-answer-matrix width=1}
Three tests for eight mistakes. One long formula does the work of four short ones.
:::

(d) Two. Ask for the long formula first. The copies give these lists:

| Mistake | Ca | C | H | O |
| -- | --: | --: | --: | --: |
| 1 | 0 | 5 | 26 | 14 |
| 2 | 1 | 4 | 6 | 4 |
| 3 | 1 | 2 | 23 | 12 |
| 4 | 1 | 2 | 23 | 14 |
| 5 | 1 | 2 | 26 | 12 |
| 6 | 1 | 4 | 8 | 5 |
| 7 or 8 | 1 | 4 | 26 | 14 |

All six wrong lists are different, so one answer is enough for them. If the list is right, ask for `Water`. A copy that answers with a list has mistake 7, and a copy that says "error" has mistake 8.

The line for mistake 4 needs a word. In our copy the number behind the bracket multiplies the oxygen of the bracket as a whole, and there are two of them. If your friend doubles only the last O, the answer is O 13. It is still different from all others.

(e) A red lamp should point to the place. The long formula says "something is wrong", and you need the table to find out what. Among the six small ones the red one names the rule. Also, a program can have two mistakes at once, and then the lists of this table do not help.
:::

::: hint exr:tst-unseen
Write the sum twice, once with $a + b$ and once with the names swapped. What kind of expression changes when you swap two letters?
:::

::: answer exr:tst-unseen
(b) $f(a, b)$ must differ from $f(b, a)$, for example $f = a$ or $f = a - b$, with a known answer at the start. (d) None of them.
:::

::: solution exr:tst-unseen
(a) The test says $a + b = c_0$ at each time, and $c_0$ is the concentration at the beginning. With swapped names it says $b + a = c_0$. This is the same sentence.

(b) The test sees the swap only if $f(b, a)$ is another number than $f(a, b)$. The sum is the same for both, and so are the product and the larger one of the two. The difference $a - b$ changes its sign. The simplest choice is $a$ itself, at a time when you know it: at the start all of it is A, so $a = c_0$ and $b = 0$. This is question three of @fig:tst-four.

(c) In the flask: ten yellow dots at the start, and later for example seven yellow and three without colour. In the wrong table: ten without colour at the start, and later three yellow and seven without. In each picture there are ten molecules, and so the sum is content. But the flask on your table begins yellow and grows pale, and the table says the opposite. One look into the flask is a test that the sum cannot replace.

(d) Atoms, charge and mass are the same, so every test that counts them stays green. The two substances differ only in what is bound to what. A test can compare the *names* on both sides with a list. Or it compares the written structures, `CH3CH2OH` and `CH3OCH3`. The parser makes the same list from both, so the comparison must come before the parser.
:::

::: hint exr:tst-no-table
Begin with question three. What do you know if there is no base, if there is no acid, if there is neither, and if there is half as much base as acid?
:::

::: answer exr:tst-no-table
Without base the pH is 2.88. The solution has nine tests.
:::

::: solution exr:tst-no-table
For 0.100 mol of the acid in one litre, let $x$ be the concentration of the protons. Then $x^2/(0.100 - x) = 10^{-4.76}$. The root is $x = 1.31 \times 10^{-3}$ mol/L, and the pH is 2.88.

| Question | Input: acid, base (mol), litres | Compare | Red for |
| ------- | ---------------- | ---------------- | ---------------- |
| limit | 0.100, 0, 1 | pH 2.88 | a wrong root |
| limit | 0.100, 0.050, 1 | pH 4.76 | a swapped share |
| limit | 0, 0.010, 1 | pH 12.00 | a base that is forgotten |
| limit | 0, 0, 1 | pH 7.00 | a division by zero |
| stays | any | acid and its ion together are what was put in | a lost amount |
| stays | any | positive and negative charges are equal | a sodium ion that is forgotten |
| stays | 0.200, 0.100, 2 | the same pH as for 0.100, 0.050, 1 | amounts taken for concentrations |
| changes | 0.100, then 0.010, 0.020, 0.030 | the pH rises each time | a wrong sign |
| second way | any | put the pH back into the equation for $K_\mathrm{a}$ | a round that stops too early |

The value 4.76 in the second line is only nearly right, since a few of the acid molecules give away a proton by themselves. So this test needs a tolerance of about 0.01, and you can give the reason. You do not need all nine. The four limits and the charge would already find most slips that a person makes here.
:::

::: hint exr:tst-two-witnesses
Follow the number 8.0 back to the hand that wrote the first reading. Where do the two ways join?
:::

::: answer exr:tst-two-witnesses
(a) In the file; the unit of the time was wrong or missing. (b) One time in 2000. (c) 20 times.
:::

::: solution exr:tst-two-witnesses
(a) The number 8.0 is right, and the unit is wrong. The readings were taken every minute, and the head of the column said hours, or it said nothing. Both programs read the same column. They share the file, its head, and all that happened before. What was lost is the unit.

(b) The first makes a slip in 1 of 10 programs, and the second does so too. In 1 of 100 cases both do. That both land on the same one of 20 numbers has the chance 1/20. Together this is $0.1 \times 0.1/20 = 1/2000$.

(c) $0.01/(1/2000) = 20$. So when two programs agree and are wrong, look first at what they have in common. The agreement of the two says much about the two programs. It says nothing about the file.

(d) A second way must begin before the place where the ways join. Somebody could look into the notebook of the person who measured, or measure one point again. An honest sentence is: "Two programs, written by two people, give the same half-life from the same file. The unit of the time was not checked."
:::

::: hint exr:tst-six-characters
Count the choices for one place, and multiply six times. For (c), ask what you know about a text without counting its atoms.
:::

::: answer exr:tst-six-characters
(a) $8.3 \times 10^{10}$. (b) 23 hours, 11 years and 50 000 years. (c) Mistakes 7 and 8 surely; the others only with a second way.
:::

::: solution exr:tst-six-characters
(a) There are $26 + 26 + 10 + 2 + 2 = 66$ signs, and $66^6 = 8.3 \times 10^{10}$.

(b) $8.3 \times 10^{10}/10^6 = 8.3 \times 10^4$ seconds, which is 23 hours. Two more characters make it $66^2 = 4356$ times longer: 11 years for eight, and about 50 000 years for ten.

(c) Reading a text is fast. Knowing the right answer is slow. For $8 \times 10^{10}$ texts nobody counts atoms. What you know without counting is this: a text with a sign or a symbol that does not exist must be refused, and so must a text whose brackets do not close. This finds the mistakes 7 and 8. For the mistakes 1 to 6 you need a second program or a rule of the second kind, such as "`(OH)2` has twice the atoms of `(OH)`", which finds the mistakes 3 and 4.

(d) `CuSO4·5H2O` lies in the part that takes 50 000 years. Trying everything fails long before the formulas get interesting. The six chosen tests take less than a second. A choice with a reason is worth more than a fast machine.
:::
