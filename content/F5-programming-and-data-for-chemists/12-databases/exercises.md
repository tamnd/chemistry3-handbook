---
title: Exercises
---

All problems can be done with a pencil. The masses are in g/mol: H 1.008, C 12.011, O 15.999, Na 22.990, Si 28.085, Cl 35.45. The density needs $\rho = Z M / (0.602214\, V)$ with $V$ in Å³ and gives g/cm³ (@law:dbs-density). The substances are here as names in lists. No problem is a reason to buy or to mix one.

## First steps

::: exercise exr:dbs-twelve-numbers {level=1 kind=computation}
@fig:dbs-problem-twelve has twelve substances from the kitchen and the bathroom, with their CAS numbers. Two of the numbers were typed wrong.

(a) Test the first six on paper.

(b) Find both wrong numbers. For each, say which last digit is needed and which one stands there.

(c) In both cases two neighbours changed places. Which numbers were meant?

(d) A friend mends both numbers at once in the list. What should he do first?
:::

::: figure fig:dbs-problem-twelve {fig=f5-12-problem-list-of-twelve width=0.85}
For @exr:dbs-twelve-numbers. Twelve names and twelve numbers. Two numbers are wrong, and we made them wrong.
:::

::: exercise exr:dbs-read-status {level=1 kind=context views=true}
A program asks for five records of table salt and gets these three digits: 200, 301, 404, 429, 500.

(a) What does the program of @sec:dbs-status do after each of them?

(b) Draw the two computers with a line between them, as in @fig:dbs-question. Write under each case on which of the two computers something must be changed.

(c) Next to your drawing, draw the jar of salt and a few of its ions. What happens to the jar and to the ions when the program gets a 404?

(d) In which cases is it useful to ask again with the same address, and when?
:::

::: exercise exr:dbs-read-record {level=1 kind=context}
Here is a record in JSON. It is invented.

```text
{"number": "7647-14-5", "name": "salt",
 "property": "solubility in water", "value": 36.0,
 "unit": "g", "temperature": "25 °C",
 "source": "our old database", "licence": ""}
```

(a) Which of the seven things of @sec:dbs-fields are here, and which are missing or useless?

(b) The unit says only "g". Which two different meanings can it have?

(c) Does the last digit of the number agree? What does this tell you about the 36.0?

(d) Write two questions to the person who keeps this database.
:::

::: exercise exr:dbs-records-in-a-day {level=1 kind=computation}
A place asks programs for a pause of 2 s after each answer. An answer takes 0.5 s.

(a) How many records can one program get in a day?

(b) The Crystallography Open Database had 535,110 entries in December 2026. How many days would one program need for all of them?

(c) Many places offer a whole collection as one large file. Why is this better for both sides?
:::

## One more idea

::: exercise exr:dbs-always-found {level=2 kind=derivation}
In Volume F4 you saw that the sum finds nearly every swap of two *neighbours*. What about two digits that stand further apart?

(a) The digit $a$ stands on place $m$ and the digit $b$ on place $n$. Somebody exchanges them. Show that the sum changes by $(m - n)(b - a)$.

(b) When does nobody notice it?

(c) Find two digits in 7732-18-5 that can change places without an alarm. Neither of them is the last one. Test the new number.

(d) Which is the smallest distance at which such a swap can pass?
:::

::: exercise exr:dbs-salt-cell {level=2 kind=computation}
@fig:dbs-problem-density has a record of rock salt. We put one wrong number into it.

(a) Compute the density from the volume, $Z$ and the molar mass. Compare it with the density from the balance.

(b) The cell of rock salt is a cube. Compute its volume from the edge.

(c) Which number is wrong, and what probably happened?

(d) Suppose that the record had only the volume and not the edge. What could you still say, and what not?
:::

::: figure fig:dbs-problem-density {fig=f5-12-problem-density width=0.8}
For @exr:dbs-salt-cell. The edge is from Swanson and Fuyat [@swanson1953], and the density from the balance is from PubChem [@pubchemsalt2026]. One of the other numbers was changed by us.
:::

::: exercise exr:dbs-two-meanings {level=2 kind=context}
Two shops join their lists of goods. Both have a line "soda". Shop A writes "soda, 84.006 g/mol, 144-55-8". Shop B writes "soda, 105.988 g/mol, 497-19-8".

(a) Test both numbers. Compute the mass of $\ce{NaHCO3}$ and of $\ce{Na2CO3}$. Which soda is which?

(b) A program joins the lists by the name and keeps the first mass that it finds. What will a customer of shop B read on the label? Is this only a small mistake? Think of what the two are used for.

(c) A third shop sends a line with "soda" and no number. What do you do with it?
:::

::: exercise exr:dbs-million-records {level=2 kind=estimation}
You plan a store for a million records like the one of water in @sec:dbs-two-programs.

(a) Estimate the size of one record in bytes. How large is the store?

(b) On many computers each file takes at least 4096 bytes on the disk, however short it is. How large is the store now, if each record is a file?

(c) How long does it take to ask for them, with a pause of one second and 0.1 s for each answer?

(d) Which of the three numbers tells you that the plan is a bad one? What would you do instead?
:::

::: exercise exr:dbs-missing-row {level=2 kind=data}
A school has two lists of its cupboard. The first one counts the bottles, and the second one says where they stand. Both lists are invented.

| Number | Bottles | | Number | Shelf |
| ------------ | -- | -- | ------------ | -- |
| 7647-14-5 | 3 | | 57-50-1 | B |
| 144-55-8 | 2 | | 77-92-9 | B |
| 57-50-1 | 1 | | 471-34-1 | C |
| 77-92-9 | 1 | | 7647-14-5 | A |
| 56-81-5 | 1 | | 56-81-05 | D |
| 57-13-6 | 2 | | 144-55-8 | A |

(a) Join the two lists by the number, with @alg:dbs-merge. Which pairs come out, and which keys are left over on each side?

(b) Do the count of step 5.

(c) One pair of lonely keys belongs together. Which one, and how would you prove it?

(d) A program gives you only the pairs, without a word. The teacher adds up the bottles and gets 7. How many are there in truth?
:::

::: exercise exr:dbs-two-rules {level=2 kind=context}
A place has two pages that speak about programs. Its page of rules, `/robots.txt`, closes nothing. But its page "Terms of use" says: "Please do not collect our data with programs. Write to us if you need many records." The place is invented.

(a) What does @alg:dbs-ask find, if it reads only the first page?

(b) Which of the two pages do you follow, and why?

(c) You need 300 records for a school project. Write the letter, in at most five sentences. What do you tell them, and what do you leave out?
:::

## One step further

::: exercise exr:dbs-two-solubilities {level=3 kind=data}
Three lists give the solubility of sugar in water at 25 °C. List A has 2120, list B has 68.0, and list C has 2.12. None of them has a unit. The value of list A is a real one, from PubChem [@pubchemsolubility2026], and the other two are worked out from it.

(a) Find a unit for each list so that all three say the same.

(b) A fourth list has 67.1. Is it wrong? Name two harmless reasons before you say so.

(c) You may keep one line for your own table. Write it down completely, so that no reader has to guess.
:::

::: exercise exr:dbs-own-check-digit {level=3 kind=derivation views=true}
Now you build a better alarm. Your numbers have six digits and one sign at the end. Multiply each digit by its place, 1 to 6 from the right, and add. But divide by **11** and not by 10, and take what is left.

(a) What stands at the end of 773218? What is new when 10 is left over?

(b) Show that each single wrong digit is found.

(c) Show that each swap of two different digits is found, also of digits that are far apart.

(d) Draw both alarms as wheels, one with ten marks and one with eleven. On each wheel show the steps for a digit on place 5 that is wrong by 2, 4, 6 and 8. Why does one wheel come back to its start?

(e) What does your alarm cost? Why did people not use it for CAS numbers, do you think?
:::

::: exercise exr:dbs-alcohols {level=3 kind=data}
Here are the boiling points of the straight alcohols with one to ten carbon atoms, in kelvin. They are means from the NIST Chemistry WebBook. We changed one of them.

| Carbon atoms | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------ | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| $T$ in K | 337.8 | 351.5 | 370.3 | 390.6 | 411 | 403 | 448 | 468 | 485 | 505 |

(a) Write down the nine steps from each value to the next. Which value stands out?

(b) Estimate the true value from its two neighbours only.

(c) Which slip do you suspect? Does its mark fit?

(d) The first step is also smaller than the others. Is the value for one carbon atom, or the one for two, a mistake as well? How could you find out?

(e) Write the note that belongs into your table after the repair.
:::

::: exercise exr:dbs-many-programs {level=3 kind=estimation}
A service can answer 100 questions in a second. A thousand programs use it. Each sends a question every $p$ seconds and does not wait for its answer.

(a) At which $p$ does the service just keep up?

(b) With $p$ = 5 s, how long is the queue after a minute?

(c) All thousand obey and use $p$ = 20 s. Then one more program comes with a forgotten "stop", and it sends ten questions in a second. Which share of the work of the service does it take?

(d) The service breaks for ten minutes. All programs get no answer, and all wait for exactly 8 s and try again. What does the service see when it comes back? Think of a small change in each program that would help.
:::

::: exercise exr:dbs-sign {level=3 kind=derivation}
A table has the heats of three reactions at 25 °C, all in kJ/mol.

| Reaction | $\Delta H$ |
| ---------------------------- | ------ |
| $\ce{C(s) + O2(g) -> CO2(g)}$ | −393.5 |
| $\ce{CO(g) + 1/2 O2(g) -> CO2(g)}$ | −283.0 |
| $\ce{C(s) + 1/2 O2(g) -> CO(g)}$ | +110.5 |

(a) Two of the reactions, one after the other, do the same as the third. Which ones? What must hold for their heats?

(b) By how much does the table miss it?

(c) One sign is wrong. Show that a wrong sign in one of the two steps always gives a gap of twice its value. Which sign is it here?

(d) Somebody says: "I see at once that it is the third one, because burning always gives off heat." Is this a good reason? Is it a proof?
:::

::: exercise exr:dbs-letter {level=3 kind=context}
The practice server says that sugar has the molar mass 324.297 g/mol. Suppose that it were a real database with real people.

(a) Which three things do you check before you write to them?

(b) Write the letter. Say which record you mean, what stands there, what you expected, and how you know. Use at most six sentences, and give no more about yourself than you need for an answer.

(c) They answer: "You are right, thank you. We mended it today." What do you do with your store?
:::
