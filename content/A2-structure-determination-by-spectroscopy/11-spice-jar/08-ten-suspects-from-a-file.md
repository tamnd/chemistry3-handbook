---
title: Ten Suspects, One File
---

## The question {#sec:noe-file-question}

You have seen the case solved with two spots. But a verdict should not hang on two spots, if the file has more. *Can you give, for each of the nine wrong suspects, a clue that excludes it, and can you find a second one for thymol?*

You need paper and a pencil. No substance is used, and nobody needs one: the spectra are data.

::: lab lab:noe-two-phenols (Ten suspects, one file) {kind=data data=bmrb-carvacrol}

*The protons:* a 7.03 (d, 7.7 Hz, 1H), b 6.72 (d, 7.7 Hz, 1H), c 6.65 (s, 1H), d 4.76 (s, OH), e 2.82 (sept, 6.9 Hz, 1H), f 2.21 (s, 3H), g 1.22 (d, 6.9 Hz, 6H) [@bmrb2026].

*One bond (HSQC), from the list of the record:*

| Proton | a | b | c | e | f | g |
| --- | --- | --- | --- | --- | --- | --- |
| Carbon atom | C 130.8 | E 118.8 | F 113.0 | G 33.7 | I 15.3 | H 24.0 |

A 153.6, B 148.4 and D 120.8 have no hydrogen atom.

*Two or three bonds (HMBC).* The heights are in units of the noise. We read them from the raw file, because the record has no list. A dash says that nothing stands well above the noise, or that the spot has less than a twentieth of the tallest one in its column.

| Proton | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a | 1246 | 1294 | - | - | - | - | - | - | 843 |
| b | - | - | - | 985 | - | 981 | 423 | - | - |
| c | 446 | - | - | 764 | 1074 | - | 616 | - | - |
| d, OH | 1059 | - | - | 1344 | - | 1222 | - | - | - |
| e | - | 668 | - | - | 507 | 524 | - | 896 | - |
| f | 7339 | 498 | 8120 | 8130 | - | - | - | - | - |
| g | - | 10146 | - | - | - | - | 9664 | 10348 | - |

1. Copy the ten rings of @fig:noe-ten-ways and write the numbers beside them.
2. Use the combs first. Which suspects go, and by which line?
3. For each suspect that is left, write what f must see over two and three bonds, and what e must see. Strike out where the file does not agree.
4. Now find a *second* clue against thymol which does not use f at all.
5. Look at the rows a, b and c, and only at the columns G and I. Who of the three sits beside the $\ce{CH3}$ group? Who sits beside the propan-2-yl group?
6. Put the letters A to F round the ring. Start at A and use the row of d. Is there only one way?
7. In the row of f the spot at B is small. What would you conclude if you took it for one over three bonds? How do you notice the mistake?

:::

::: figure fig:noe-summary {fig=a2-11-summary-place-on-a-ring width=1}
From the combs to one spot, in the order of the case. Copy it, and write the letters of your own case into it.
:::

*And the file of thymol?* We would like to put it beside this one. We looked for a measured list of thymol that we may show here, and did not find one that we could open. There is a record in the database nmrshiftdb2, with the number [10.18716/nmrshiftdb2/10008971](https://doi.org/10.18716/nmrshiftdb2/10008971). We could not read it, so we do not quote a value from it. If you can open it, you have a second case: do step 2 to 6 with it, and see whether carvacrol falls.

## Compare {#sec:noe-file-compare}

*Combs.* 1, 2 and 3 need a third signal with a large step, and c has none. 4 has no pair next door, and a and b have a step of 7.7 Hz.

*What f says.* In 5, 7, 9 and 10 the $\ce{CH3}$ group is not beside the OH, so f should have no tall spot at A. It has 7339. That excludes all four. In 8 the $\ce{CH3}$ group sits beside the OH, but the CH on its other side is the lonely one, c, with the carbon atom F. f has its tall spot at C, and at F only 344.

*Against thymol, without f.* There are several. In thymol the OH sits beside the carbon atom with the propan-2-yl group. So d should see B, and it should not see D, the carbon atom with the $\ce{CH3}$ group. It is the other way round: D has 1344, and B has nothing. Or take c. In thymol the lonely hydrogen atom sits between the OH and the $\ce{CH3}$ group, and its way to the CH of the propan-2-yl group has four bonds. Yet c has a spot at G, 616. Or a: over three bonds it sees A, so a is *meta* to the OH, and it sees I, so it sits beside the $\ce{CH3}$ group. In thymol the hydrogen atom that is meta to the OH sits beside the propan-2-yl group.

*Columns G and I.* a sees the $\ce{CH3}$ group. b and c see the CH of the propan-2-yl group, so this group sits between them.

*Round the ring.* A has the OH. Its neighbours are D, with the $\ce{CH3}$ group, and F, with c. C, with a, comes after D. E, with b, comes after C. B, with the propan-2-yl group, sits between E and F. The ring is A, D, C, E, B, F, and it closes. No other order agrees with all rows.

*The small spot.* As one over three bonds, f and B would put the $\ce{CH3}$ group beside the propan-2-yl group. You notice the mistake in two ways: 498 is 16 times lower than the 8130 in the same row, and b, which sits between the two, would have no place.

## Change one thing {#sec:noe-file-change}

Take one row away, for instance the one of f, as if somebody had cut the map. Can you still exclude all nine? Try it before you read on.

You can. The combs leave 5 to 10. The row of d says that the OH has on one side a carbon atom without a hydrogen, D, and that B is not a neighbour. The row of a says that the hydrogen atom beside the $\ce{CH3}$ group is a doublet, and that it sees A. Only 6 fits. Now cut the row of a as well, and see how long the verdict lives. In this way you find out how strong it is.
