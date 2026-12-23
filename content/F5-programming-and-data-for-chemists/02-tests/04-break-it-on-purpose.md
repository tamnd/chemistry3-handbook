---
title: Break it on purpose
---

A smoke alarm hangs on the ceiling, and it has been silent for three years. Is this because there was no smoke, or because the battery is dead? You cannot hear the difference. So the alarm has a button, and once a month somebody presses it.

A set of tests that is always green has the same problem. Are there no mistakes, or do the tests not see them? Tests need a button, too.

## Plant a mistake {#sec:tst-plant}

The button is a mistake that you put in yourself. You take a program that you trust, change one sign, and run the tests. If a lamp goes red, the tests can see this mistake. If all stay green, you have learned something about your tests. Then you put the sign back.

::: figure fig:tst-plant {fig=f5-02-plant-a-bug width=1 interactive=plant-a-bug}
Four steps around, and you are back at a good program. On the site you choose one of the mistakes and see which tests notice it.
:::

Let us do one round. In the function that reads numbers stands `n = 10*n + digit`. Suppose that a finger slipped and there is a 9 where the 10 was. What will happen to `CH3COOH`? Nothing, since each number in it has one digit, and 9 times 0 is 0 as well. In sugar the 12 becomes $9 \times 1 + 2 = 11$. The 22 becomes 20, and the 11 becomes 10. So the lamp of sugar must go red, and the others must not. We ran it:

```text
--- FAIL: TestAtoms
    parser_test.go:35: C12H22O11: got map[C:11 H:20 O:10] and <nil>, want map[C:12 H:22 O:11]
```

You said beforehand which lamp it would be, and it was this one. That is much more than "all green". Now you know that the lamp of sugar is connected to something.

## The mistake that survives {#sec:tst-survivor}

Not every mistake is caught. A digit is a character between `'0'` and `'9'`, and the program asks `r <= '9'`. Take the equals sign away, and it says `r < '9'`. Then 9 is no digit any more. It is the slip of one from @sec:hlo-slip, in a new dress.

All six of our chosen tests stay green. Look at them once more: `C12H22O11`, `Ca(OH)2`, `CH3COOH`, `CuSO4·5H2O`, `Water`, `Ca(OH2`. There is no 9 in any of them.

::: figure fig:tst-survives {fig=f5-02-bug-that-survives width=1}
A changed sign that nobody notices, and the test that was missing. The formula is that of paracetamol, and any other with a 9 would do.
:::

A planted mistake that no lamp shows is a gift. It tells you exactly which test you forgot. Here it is a formula with a 9 (@fig:tst-survives). Rule 2 of @alg:tst-choose had asked for the edges, and the digits have two: 0 and 9. We had read over it.

## What is a set of tests worth? {#sec:tst-worth}

Now do this with many mistakes, one after the other, and count. We went through the short parser of about a hundred lines and made 24 small changes: a sign turned, a 1 more or less, a number left out. After each change the program ran four sets of tests and wrote down whether a lamp was red:

```text
$ go run ./F5/cmd/02-plant
```

The four last lines of the output are these:

```text
water only          1 tests,  6 of 24 changes caught
ten of a kind      10 tests,  6 of 24 changes caught
six chosen          6 tests, 16 of 24 changes caught
six and six edges  11 tests, 23 of 24 changes caught
```

The second set has ten formulas, and they are all like water: `CO2`, `NH3`, `CH4`, `N2`, `O2`, `SO2`, `SO3`, `N2O`, `H2O2` and `H2O` itself. Ten tests catch what one test catches. The nine others did not see a single mistake more.

::: figure fig:tst-worth {fig=f5-02-worth-of-a-test-set width=1}
The same 24 planted mistakes against four sets of tests. The last set has five more tests at the edges, and it looks at one message.
:::

For the last set we went from survivor to survivor and asked each time which input was missing. `NaCl` has a symbol with two letters at the end of the text. `C8H9NO2` has the 9. `Na2SO4*10H2O` has a star for the dot and a 0 in a number. Two bad inputs came in: a bracket that closes and was never opened, and an empty text. And the test for `Water` now looks at the whole message, with the place in it.

One change got through everything. It says `r < 'z'` where `r <= 'z'` was. To see it you need a symbol whose second letter is a z, and no element has one. The rule was broken, and no formula in the world can show it. Such changes exist, and you must look at them one by one. So do not expect 24 of 24.

Do not carry the number 16 of 24 away with you, either. We chose the 24 changes. With others the count would be different. What stays is the order of the four bars, and the way to a better set: plant, look, add a test.

::: misconception mis:tst-all-passed (All tests passed, so there is no mistake)
*The idea:* the program has a hundred tests, and all are green. So it is free of mistakes. And two hundred tests would be twice as good.

*What is true:* tests show the mistakes that they can see (@law:tst-green-is-weak). A hundred tests of one kind are one test, asked a hundred times (@fig:tst-more). In @sec:tst-worth ten such tests caught no more than one test did. Ask which mistakes your tests have caught, planted or not. If the answer is "none so far", press the button.

We looked for a study that counts how many people hold this idea, and we found none.
:::

::: figure fig:tst-more {fig=f5-02-error-more-tests width=1}
More tests, or better chosen ones? Each ring is a planted mistake. A full ring was caught. At an empty one all lamps stayed green.
:::

Some teams go further and write the test first. They write it, run it, and see it red, because the program does not exist yet. Then they write the program until the lamp is green. So each test has been red once. You need not work like this every day. But for every test, see it red once.

::: figure fig:tst-check-survivor {fig=f5-02-check-survivor width=1}
For the check: the star in place of the dot is no longer known, and all lamps are still green.
:::

::: check chk:break-it-on-purpose
1. Which of the four new tests in @fig:tst-check-survivor shows the planted mistake? What will the program say to it?
2. Somebody plants `9*n` for `10*n`, and your tests stay green. Which kind of formula is missing?
3. Two sets of tests: A has 40 tests and catches 7 of 24 mistakes, B has 8 tests and catches 19. Which one do you take, and what do you do next?
4. After an evening of planting you go to bed. What must you do before that?
:::
