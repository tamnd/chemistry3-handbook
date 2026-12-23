---
title: Two stories of wrong numbers
---

Both stories are true, and both were told by people who found the fault and wrote it down for all to read. In neither of them did a computer break. Each program did, letter for letter, what stood in it. As you read, look for the place where a test would have stood.

## The same files, another computer {#sec:tst-files}

An organic molecule can bend into many shapes. If you want to compute its NMR spectrum, you compute the signals for each shape. Then you take a mean, in which the common shapes count more than the rare ones. For each shape there are two files: one says how much the shape counts, and the other has its signals. A small program puts the two lists together. Such programs were published with a guide in 2014, and many groups used them.

Then a group used them for a natural substance from a cyanobacterium. Members of the group wanted to get the same numbers once more. The same files went through the same programs on different computers, and the results were not the same. For one carbon atom the answer was 172.4 on a computer with Linux and 173.2 on one with Windows. For another one it was 36.0 on the first and 39.3 on a new Mac. The group looked for the reason, found it, and told it in their paper of 2019 [@bhandari2019].

The program asked the computer for the names of all files in a folder and took them in the order in which they came. It did this twice, once for each kind of file. Then it paired the first with the first and the second with the second. But no rule says in which order a computer hands out the names. One system sorts them. Another gives them as they lie on the disk.

Sorting is also less simple than it sounds. Is `shape-2` before `shape-10`? For you it is. Ask Go, which compares two texts character by character from the left:

```go file=examples/F5/cmd/02-files/main.go region=order
fmt.Println("shape-2" < "shape-10")
```

It prints `false`. At the seventh place stand a `2` and a `1`, and `1` comes first. So a computer that sorts puts `shape-10` in front of `shape-2`.

::: figure fig:tst-files {fig=f5-02-order-of-files width=1}
An invented case with six shapes. The two lists have different orders, and a program that pairs them by their places gives each share a strange partner.
:::

Do @fig:tst-files with a pencil. By name, the mean is $0.40 \times 171 + 0.25 \times 176 + 0.15 \times 173 + 0.10 \times 169 + 0.06 \times 178 + 0.04 \times 174 = 172.89$. By place, the shares meet other shifts, and you get 172.23. Both numbers look like a signal of a carbon atom. The shares add up to 1.00 in both cases. Nothing is printed in red.

What would have helped? The authors give the answer themselves. One new line sorts the files, and a new check asks if the two files belong together. The guide of 2014 had been cited more than 130 times by then, and nobody could tell from outside how many of those results were touched. In their own case the conclusion about the substance stayed the same on every computer. The people who had written the programs thanked them and agreed with the repair. This is how it should go.

## The sign that turned {#sec:tst-sign}

The second story is about the shape of a protein. When X-rays go through a crystal, they come out as thousands of spots. The spots come in pairs that are nearly equally strong. For some crystals the small difference inside the pairs says something that nothing else in the picture says: whether the structure is the one that we see or its mirror image (@def:mir-chirality). Call the two measured numbers $I^+$ and $I^-$, and the two that are computed from them $F^+$ and $F^-$.

A laboratory had a little program of its own for this step. In the list that it wrote, the two columns had changed places. So every difference had the wrong sign. The computation went on with it, and out came a protein whose spirals turned the wrong way.

::: figure fig:tst-sign {fig=f5-02-sign-that-turned width=1}
Two columns, straight and crossed. All the numbers are good numbers in both cases, and only their names are wrong.
:::

The structure was published in 2004. Three years later the authors withdrew the paper themselves, and their notice is one paragraph long. A program made in their own laboratory, it says, had brought in a change of sign. This program was no part of the usual package. So the structure had been reported in the wrong hand. They also say that they are sorry for the work that others may have done in vain because of it [@machang2007].

Look at what did *not* help. The program ran. The numbers had the right size. For three years the paper stood there like any other. And a test with a sum that must stay the same would have been green: if two columns change places, the sum of both is still the same.

What would have helped is question three from @fig:tst-four: where do I know the answer? Take a protein whose hand is known since long ago, send its data through the little program, and look which way the spiral turns. That takes hours, and the wrong structure stood for three years.

::: figure fig:tst-where {fig=f5-02-where-a-test-would-stand width=1}
Both stories as a chain, with the place where a test would have stood: directly after the step that somebody wrote at home.
:::

## What the two have in common {#sec:tst-common}

In both stories the fault sat in a small program between two large ones. The large ones had been tested by thousands of users. The small one had been written to change one list into another, and who tests that? It is the kind of program that you will write most often.

::: algorithm alg:tst-five (Before you trust a number)
1. Which small input would come out wrong, if a rule were broken?
2. How near is near enough, and why?
3. What must stay the same?
4. Has a planted mistake turned a lamp red?
5. Do the names of the data agree, or only their places?
:::

And in both stories somebody had looked at the numbers. Looking is good, and it is not enough. What do you see when you look at 172.23?

::: misconception mis:tst-i-looked (I looked at it, and it is right)
*The idea:* my spreadsheet is right, because I made it with care and looked through it at the end. It is only a small table, and it needs no test.

*What is true:* people make mistakes in a few of every hundred cells, also people who are careful. Raymond Panko collected the experiments. In 14 of them, with 967 people, 3.9 percent of the cells were wrong. Of 85 spreadsheets that were in use somewhere and were gone through, 94 percent had a mistake. A person who searched a sheet for mistakes found 63 percent of them, and a team of three 83 percent [@panko2016]. And those who made the sheets were too sure of them.

A spreadsheet is a program. Give it an input whose answer you know, as in @sec:tst-limit. (You have met the brother of this idea, "it runs, so it is right", as @mis:hlo-it-runs.)
:::

::: figure fig:tst-it-runs {fig=f5-02-error-it-runs width=1}
Two sentences that sound alike. Nothing on the left tells you that the number on the right exists.
:::

If you find a fault in your own work one day, you will be in good company. Tell the people who used it, say what was wrong, and mend it. Both groups in this section did so, and because of them you can learn from it.

::: check chk:stories-of-wrong-numbers
1. Files are called `run-1`, `run-2` and so on up to `run-12`. In which order does a computer list them, if it sorts by characters? How could you name them so that this order is also yours?
2. Why does the sum of the shares not show the mistake in @fig:tst-files? Which test does?
3. Two columns with the masses "before" and "after" change places in a table. Which result will look strange to a chemist, and which will not?
4. You find that a program which you gave to three friends has a wrong sign. Write the message to them in three sentences.
:::
