---
title: Order from Pieces
---

**A lab on paper.** You need a pencil, a few strips of paper and scissors, and half an hour. The chain is a real one: the long chain of insulin from cattle, as it stands in a protein library [@uniprotinsulin2026]. The pieces were cut by a program that follows two simple rules. No person has done this lab yet.

## The question {#sec:ser-lab-order}

You have a chain, and you cannot read it. You can only cut it, spread out the pieces, and read each piece, because the pieces are short. When you cut, you lose the order. How can you get it back?

One knife is not enough. Two knives often are, if they cut at different places. Then a piece from the second cut lies over a gap of the first one, like a brick over the joint below it.

Each unit has a letter here, for short. The letters that you need for the knives are these.

| Knife | It cuts *behind* these units | Real enzyme |
| -------- | --------------------------------------- | ---------------- |
| 1 | K (lysine) and R (arginine) | trypsin |
| 2 | F (phenylalanine), Y (tyrosine) and W (tryptophan) | chymotrypsin |

Behind means: towards the C end. So each piece ends with one of the letters of its knife, apart from one piece. Which one? You will need this in step 2. (The real chymotrypsin also cuts behind leucine, but more slowly. Our program leaves this out, and so do you.)

::: lab lab:ser-order-from-pieces (Two knives and one chain) {kind=home materials=none}

You need paper, a pencil and scissors. A child does the cutting together with an adult.

::: safety {}

- **Hazards:** the scissors are sharp. Sit down to cut, keep the points away from you and from others, and lay the scissors down closed.
- **Eyes and hands:** safety glasses and gloves are not needed, because nothing can splash.
- **Throw away:** the strips go to the waste paper.
- **If somebody is cut all the same:** press a clean cloth on the cut and call an adult. If it does not stop, call the emergency number of your country. Write the number here before you start: ______

:::

*Table 1. A chain to warm up. It has nine units, and it was invented for this page.*

| Knife | The pieces, in the order of the alphabet |
| ------ | ------------------------------------------------ |
| 1 | AGFSK, VLYE |
| 2 | AGF, E, SKVLY |

*Table 2. The long chain of insulin. It has 30 units.*

| Knife | The pieces, in the order of the alphabet |
| ------ | ------------------------------------------------ |
| 1 | A, FVNQHLCGSHLVEALYLVCGER, GFFYTPK |
| 2 | F, F, LVCGERGF, TPKA, VNQHLCGSHLVEALY, Y |

1. **Count first.** Add up the letters of each row. Do both knives give nine units in Table 1, and 30 in Table 2?
2. **Find the last piece.** In each row one piece does not end with a letter of its knife. Why must it be the piece at the C end?
3. **Warm up.** Write the pieces of Table 1 on strips. Lay the strips of knife 1 in a row. Then find the strip of knife 2 that lies over the joint. Read the whole chain.
4. **How many orders?** Take only knife 1 in Table 2. In how many orders could its three pieces stand if you knew nothing? How many are left after step 2?
5. **Close the last gap.** One piece of knife 2 has an end of one piece and the beginning of another one of knife 1 in it. Find it, mark the joint in it, and write down the chain of 30.
6. **Test it.** Cut your chain with knife 2, on paper, from left to right. Do you get exactly the six pieces of the table, with both F?
7. **One knife only.** Somebody has lost the row of knife 1. In how many orders can the six pieces of knife 2 stand, if the last one is known and the two F look the same?
8. **A third witness.** Sanger could put a yellow mark on the unit at the N end. Which unit had it? Which of the orders in step 4 does this witness remove?

**What you should see.** Two rows of broken pieces give one chain, and there is only one that fits both.
:::

## If your chain does not fit

If you have 31 letters, one F is counted twice. The two F stand side by side in the chain, and knife 2 cuts between them. If your chain has GFFYTPK at the front, look at step 5 again: the piece LVCGERGF says that G comes behind R.

## The answers to the steps

Stop here if your own answers are not on paper yet.

*Step 1.* Yes. $5 + 4 = 9$ and $3 + 1 + 5 = 9$. In Table 2 it is $1 + 22 + 7 = 30$ and $1 + 1 + 8 + 4 + 15 + 1 = 30$.

*Step 2.* A piece ends where the knife has cut, so it ends with a letter of the knife. Only the last piece ends because the chain ends. It is VLYE and E in Table 1, and A and TPKA in Table 2.

*Step 3.* SKVLY lies over the joint. The chain is AGFSKVLYE.

*Step 4.* $3 \times 2 \times 1 = 6$. When A is the last one, 2 are left.

*Step 5.* It is LVCGERGF. LVCGER is the end of the long piece, and GF is the beginning of GFFYTPK. The chain is

FVNQHLCGSHLVEALYLVCGER GFFYTPK A.

*Step 6.* F, VNQHLCGSHLVEALY, LVCGERGF, F, Y, TPKA. Yes.

*Step 7.* TPKA is the last one. Five are left, and they have $5 \times 4 \times 3 \times 2 \times 1 = 120$ orders. The two F look the same, so each order is counted twice, and 60 different ones are left.

*Step 8.* F, phenylalanine. Only the long piece of knife 1 begins with F, so it is the first one. This one witness settles step 4, with A at the end. Two witnesses say the same, and that is worth more than one.

Your work was easier than Sanger's in one way: somebody had read the pieces for you. He had to find the order *inside* each piece as well, with weaker cuts and the yellow mark, and he had spots on paper and no letters. It took him and his coworkers years. The idea is the one that you have used.
