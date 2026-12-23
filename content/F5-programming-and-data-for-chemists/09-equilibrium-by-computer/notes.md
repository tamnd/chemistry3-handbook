---
title: Notes
---

## History

::: note {for=history}
How do you find what is in a mixture at rest, when there are many reactions? In 1958 William White, Selmer Johnson and George Dantzig looked at it as a search for the lowest value of one number, the free energy of the mixture [@white1958]. We read only the abstract of their paper. The table with stones and species came into use for natural waters later, with programs that anybody could take and change. PHREEQC of the Geological Survey of the United States is one of them, and its data files are plain text [@parkhurst2013]. Our constants come from there. You can open such a file and read behind many constants who measured them.
:::

## For teachers

::: note {for=teachers}
No computer is needed. Write the 15 names of @fig:eqc-table on cards, and give pairs five kinds of small bricks or paper letters. Let them build each card. The question how to build $\ce{OH-}$ comes by itself, and the answer "take one away" is best found by the class. Water must be allowed as something that is there and is not counted.

The main difficulty is the queue (@mis:eqc-one-after-another). It helps to ask what the second reaction does to the result of the first one, and to do it once with numbers. The second one is trust: many learners believe a page of numbers with three digits each. Take the pair $\ce{CaHPO4}$ out of the list, and let them look for the test that sees it. There is none. The three misconceptions of this chapter come from our own thinking about the matter. We found no study on them.

@sec:eqc-below-zero and @ex:eqc-one-acid can be done on the board in one lesson. For a class without programming take Sections 1, 2 and 4 and the lab, with the printed output. The lab is a lab with numbers only and needs no preparation. It has not yet been done with a class.
:::

## Where the numbers come from {#sec:eqc-numbers-from}

- *The constants of @fig:eqc-table.* From the file `wateq4f.dat` of PHREEQC [@usgswateq4f2026], at 25 °C. The one of $\ce{H3PO4}$ is from the file `phreeqc.dat` of the same program. The constant 6.27 in @sec:eqc-two-tables stands in `phreeqc.dat`. Both files were read in December 2026. Water has $-14.000$.
- *The history of two constants.* The report of Ball and Nordstrom from 1991 [@ball1991] gives $1.11 \pm 0.07$ for $\ce{CaHCO3+}$ and 12.5 for $\ce{HPO4^{2-}}$. Of Plummer and Busenberg [@plummer1982] we read only the abstract.
- *Acetic acid.* The constant 4.757 is from the table of Harvey [@harveyacpka2026].
- *The uncertainties of @fig:eqc-shake.* From the same report of 1991: 0.01 for the two constants of carbonic acid, 0.03 for $\ce{H2PO4-}$ and $\ce{HPO4^{2-}}$, 0.07 for $\ce{CaHCO3+}$ and 0.14 for $\ce{CaCO3}$. For the other four we took a guess: 0.01 for water, 0.05 for $\ce{NH4+}$ and $\ce{H3PO4}$, and 0.10 for $\ce{CaHPO4}$. A hundred draws from bell curves. For the scatter from single constants, in the same section, we took 1500 draws each, with a second program.
- *The buffers.* Measured by Bates and Acree [@bates1943], in our folder `data/P2/phosphate-buffers-nbs`. We took mol for each kilogram of water as mol/L.
- *Computed.* All other amounts of the well water, with the program of this chapter and Go 1.26.5 on Linux. A second program in another language gave the same numbers.
- *Invented.* The recipe of the well, the bottle in the check of Section 4, the label of the mineral water, the sulfate and the five typing mistakes.

## Where it goes

Chapter 8 lets the reactions take their time, and this chapter asks only where they end. Chapter 10 looks at so few molecules that an amount is no longer a smooth number. The same table with a solid, a gas or a metal in it is daily work in the study of lakes, of soils and of waste water.

## Talk about it

1. A town asks if its well water will leave limestone in the pipes. You have a program and an analysis from last year. What do you say, and what do you ask for first?
2. Two tables disagree, and you cannot read the measurement behind either of them. How do you decide? What do you write down?
3. A program is free, and thousands of people use it. Does that make its constants more trustworthy? Find a reason for it and one against it.
