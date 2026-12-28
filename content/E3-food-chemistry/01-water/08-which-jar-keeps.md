---
title: Which Jar Keeps?
---

**Not yet tested by a person.** We planned this lab on paper. The numbers are typed from three published tables. No reader has worked through it yet.

## The question

Twelve foods stand on a shelf. Which of them hold off microbes by their water, and which of them need something else? You need a pencil and squared paper, and no food.

Write down before you start: how many of the twelve have so little water activity that no bacterium of the list can grow?

::: lab lab:jam-which-jar-keeps (Twelve foods and ten lines) {kind=data data=growth-limits}

**The foods.** Ten values are from a guide for food inspectors [@fdawater1984], and the two honeys are from a study at 20 °C [@polatidou2025]. Each is one value for one sample. The rows are in `data/E3/growth-limits`.

| Food | $a_\mathrm{w}$ | Food | $a_\mathrm{w}$ |
| --- | ---: | --- | ---: |
| liver sausage | 0.96 | salami | 0.82 |
| cheese spread | 0.95 | soy sauce | 0.80 |
| red bean paste | 0.93 | peanut butter | 0.70 |
| caviar | 0.92 | dry milk | 0.70 |
| fudge sauce | 0.83 | heather honey | 0.60 |
| soft food for pets | 0.83 | thyme honey | 0.53 |

**The lines.** The lowest activity at which growth was seen. The bacteria are from a table for food control [@fdapathogen2011]. The two moulds are from [@wikipediawateractivity2026; @hallsworth2019].

| Microbe | Lowest $a_\mathrm{w}$ | Microbe | Lowest $a_\mathrm{w}$ |
| --- | ---: | --- | ---: |
| *Campylobacter jejuni* | 0.987 | *Clostridium botulinum*, type A | 0.935 |
| *Clostridium botulinum*, type E | 0.97 | *Listeria monocytogenes* | 0.92 |
| *Shigella* | 0.96 | *Staphylococcus aureus* | 0.83 |
| *Escherichia coli* | 0.95 | most moulds | 0.80 |
| *Salmonella* | 0.94 | *Aspergillus penicillioides* | 0.585 |

**What to do.**

1. *Draw.* Make a line from 0.5 to 1, with 2 cm for each 0.1. Mark the foods above it and the microbes below it.
2. *Read.* For each food write down which microbes can grow in it, as far as the water decides. "Can" also holds when the two numbers are equal.
3. *Sort.* Make two heaps. Heap 1: no bacterium of the list can grow. Heap 2: at least one can.
4. *Ask.* For each food of heap 2, name something else that could hold the bacterium off. Think of cold, heat in a closed tin, acid, and salts of the chapter on preserving.
5. *The thirteenth jar.* A friend invents a nut cream with an activity of 0.90. She says: "Salmonella ends at 0.94, so it can stand on the shelf." We invented the cream and the number. Write her an answer in three sentences.
6. *Move a line.* Another source gives 0.86 for *Staphylococcus aureus* [@wikipediawateractivity2026]. Which foods change their heap?

:::

## What we found

*Reading.* In liver sausage with 0.96 everything of the list can grow except the first two. In cheese spread *Shigella* is out as well. Red bean paste leaves *Listeria* and *Staphylococcus*, and so does caviar, where *Listeria* stands exactly at its line. In the fudge sauce and in the pet food only *Staphylococcus* is left, exactly at its line, with the moulds. Salami and soy sauce leave no bacterium of the list, but moulds. In peanut butter and in dry milk only a few moulds that love dryness are left, and in heather honey as well, near their very end. Thyme honey is below them all.

*Sorting.* Six foods are in heap 1: salami, soy sauce, peanut butter, dry milk and the two honeys. Six are in heap 2.

*Asking.* Liver sausage, cheese spread and caviar stand in the refrigerator, or they were heated in a closed tin. The bean paste is heated in a tin, too. So the water of these foods is no protection, and something else must do the whole work. When that something ends, for example when the tin is open and stands in the warm, there is nothing behind it. This is why the packet tells you what to do after opening.

*The thirteenth jar.* A good answer has three parts. *Salmonella* does not *grow* at 0.90, but what came in with the nuts can stay alive. *Staphylococcus aureus* grows down to 0.83, so the water does not hold it off. And you do not know if the cream is the same everywhere, how warm it stands and for how long. So the number does not answer the question. The rules of the food office do.

*Moving a line.* With 0.86 the fudge sauce and the pet food go to heap 1. The food did not change. Two of the twelve hang on the third digit of one table. In the United States the line of 0.85 decides which rules a food falls under [@fdawater1984], and it lies between the two values.

**What your result rules out.** "The more water, the sooner it spoils." Soy sauce has 71 g of water in 100 g and is in heap 1.

**What it does not say.** Heap 1 does not mean safe. The list has no viruses, no poisons that were there before, and no cells that only wait. And nobody asked how the food was made.

Keep your drawing. It is the first part of the milestone of this volume, and in Chapter 11 you add the lines for warmth and for acid.

## Three wrong ideas

Many people have these three ideas, as far as we can tell from what is said in kitchens. We looked for studies with learners about them and found none.

::: misconception mis:jam-dry-is-empty (A dry food has no water)
"Rice is dry" means that no water runs out of it. In 100 g of raw rice there are 12 g of water, as many in dry beans, and 16 g in raisins [@usdafdc2025]. The hand feels whether water *leaves*, and it cannot feel whether water is there. @fig:jam-error-dry shows it.

*A better sentence:* in a dry food the water does not leave easily (@def:jam-water-activity).
:::

::: figure fig:jam-error-dry {fig=e3-01-error-dry width=1}
Water in 100 g of four foods that everybody calls dry. Each small square is 1 g. Data: [@usdafdc2025].
:::

::: misconception mis:jam-freezing-kills (Freezing kills the bacteria)
What comes out of the freezer looks clean and stiff, and so it seems that nothing in it can live. Ice takes the water, and a part of the cells is damaged. The others wait. When the food is thawed and warm, they go on where they stopped. Chapter 11 has the numbers.

*A better sentence:* the cold stops the clock and does not empty the room (@sec:jam-crystals).
:::

::: misconception mis:jam-salt-kills (Salt and sugar kill the microbes)
Nothing grows in the salt or in the honey, and so one thinks that they kill. They make the water hard to get. A cell that cannot grow can still wait, and some spores wait for years. This is why honey is not for a child under one year, although nothing grows in it.

*A better sentence:* salt and sugar close a gate, and those behind it are still there (@sec:jam-gate).
:::
