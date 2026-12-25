---
title: Two Saucers and a Dial
---

The first lab needs a shelf, a week and a little patience. The second one needs a pencil and the readings of two men who sat in a dark room in Washington in the 1930s. **Not yet tested by a person.** No reader has done them for the book, and we would like to hear how it went.

::: lab lab:sug-two-saucers (Two saucers) {kind=home kit=kitchen,pharmacy adult=true materials="honey 5 g, sugar 5 g, warm-water 5 mL, water 1 L, hand-lens 1 piece, paper 2 pieces, safety-glasses 1 piece"}

You need five minutes on the first day and two minutes on each of the next seven.

**The question.** Which finds its place in a crystal sooner: one sugar by itself, or a mixture of sugars?

::: safety

- **No food:** write "LAB, do not eat" on a slip of paper and lay it beside the saucers. Nobody tastes anything of this lab, on any day.
- **Babies:** honey is not for a child under one year, also not a taste of it, because it can carry germs that make a poison in the bowel of a baby.
- **Small children, ants and pets:** the saucers stand on a high shelf that none of them can reach.
- **Allergy:** a person with an allergy to honey or to pollen does not do this lab.
- **Hand lens:** it can start a fire and burn an eye. Nobody looks at the Sun or at a lamp through it. Use it away from the window, and an adult puts it into a drawer after each look.
- **Eyes:** wear safety glasses while you stir the syrup and while you wash the saucers. Syrup in an eye stings. If some gets in, hold the eye under running water from the tap.
- **Heat:** warm water from the tap is enough. Sugar does not go onto a stove or into a microwave oven, because hot syrup sticks to the skin and burns deep.
- **Throw away:** at the end both saucers go under the tap, into the sink, with much water. Wipe the shelf with a wet cloth.
- **If something goes wrong:** if a child under one year has eaten honey, or perhaps has, ask a doctor on the same day, also when the child looks well. If a person has trouble with breathing, or a face that swells, call the emergency number of your country at once. Before you start, write two numbers here, the emergency number and the number of the poison centre: ______

:::

**What to do.**

1. Look into your honey first. Is it clear, or has it grains already? Write it down. If it is hard, skip step 3 for the honey, look at its grains with the lens and draw them.
2. Stir one teaspoon of sugar with one teaspoon of warm water from the tap until the liquid is clear.
3. Spread the syrup on one saucer in a thin layer, and a teaspoon of clear honey on the other.
4. Lay a sheet of paper over each saucer, so that dust stays out and water can leave.
5. Look at both once a day for a week, with the hand lens. Draw what you see: large crystals, fine grains, a skin, or nothing.

::: figure fig:sug-two-saucers {fig=o2-13-lab-two-saucers width=1}
The plan of the lab. Two thin layers under paper, a label, and a line for each day. The squares are empty, because nobody has done it for the book.
:::

**What you should see.** The syrup of table sugar loses water and grows crystals, first at the rim. A thin layer can also dry to a clear, sticky skin. The honey most likely looks the same after a week.

**What it says.** Keep three cases apart. *Table sugar by itself* is one substance, and it crystallises soon when its water goes. *Honey* is a mixture, and its glucose needs months. *A syrup of cut sugar* is a mixture with less glucose for its water, and it stays clear. You have seen the first two. The third one is in the shop, and you do not make it at home.

**What it does not say.** The two saucers differ in more than one thing. Honey is thicker, and it does not dry as sugar water does. So this is a hint and not a proof. The proof is in the table of the 490 honeys (@sec:sug-honey).

**Change one thing.** Take a grain from a honey that is hard already and put it into the thin layer of clear honey. What do you expect, and what does it tell you about the months of waiting?
:::

::: lab lab:sug-running-dial (The running dial) {kind=data data=O2/glucose-dial materials=none}

**The question.** What do readings against time tell about the two forms of glucose, and do the two starts agree?

**The data.** H. S. Isbell and W. W. Pigman worked at the National Bureau of Standards in Washington. They dissolved 3.9 g of glucose in 100 mL and read the light in a tube of 40 cm, at 20 °C [@isbell1937]. The readings are in degrees of a sugar scale, °S, and not in degrees of an angle. To get the specific rotation, multiply by about 2.20 (2.201 for the run of α and 2.193 for the run of β, both in the file `lines.csv`). The folder has all 63 readings, also those at 0.2 °C. A program typed them two times, and from the typed readings it worked out the 55 rates that the authors print beside them. All fit. No person has compared the numbers with the page yet.

| Minutes | α put in, °S | Minutes | β put in, °S |
| ------ | ------ | ------ | ------ |
| 1.59 | 50.33 | 1.48 | 8.86 |
| 9.93 | 47.29 | 9.91 | 10.57 |
| 20.63 | 43.92 | 19.96 | 12.39 |
| 39.94 | 39.07 | 45.32 | 15.95 |
| 59.95 | 35.27 | 60.04 | 17.53 |
| 89.84 | 31.28 | 90.07 | 19.81 |
| 120.94 | 28.62 | 120.20 | 21.30 |
| 169.19 | 26.31 | 183.95 | 22.93 |
| at the end | 23.94 | at the end | 23.98 |

::: figure fig:sug-lab-angles {fig=o2-13-lab-angles-of-a-day width=1}
The readings of the table. The two dotted lines show the half of the way for each run. Read the time on the axis below.
:::

**What to do.**

1. Draw both runs on one sheet, time to the right and °S upward.
2. What is the reading at the end, from each side? How far are the two apart?
3. For each reading of the α run, subtract the end, 23.94. How long does it take until half of the first difference is left? And from there, until a quarter is left?
4. Go on with the β run in the same way. Is the half-life the same?
5. Draw the logarithm of the difference against time. Is it a straight line? Lengthen it back to the time zero, and read the start.
6. Change start and end into specific rotations, and work out the share of α with @eq:sug-share.

**What you should find.** The ends are 0.04 apart. The half-life is 48 minutes in both runs, and the next half takes the same time again. The line leads back to about 50.95 for α and 8.53 for β. That makes about 112.2 and 18.7, and with 52.7 at the end the share of α is 0.36.

**What it says.** Each half takes the same time. That is the mark of a first-order change (P2). And the two runs have *one* half-life, although one goes down and the other up, for the constant of the dial is the sum of both directions. A single run could be told as "something decays". Two runs from two sides cannot.

**Change one thing.** The folder has the same two runs at 0.2 °C. Find the half-life there. By which factor is the change slower, and what does it do to the share at the end?
:::
