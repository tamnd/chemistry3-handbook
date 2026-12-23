---
title: When two disagree
---

You ask one database and get a number. You ask a second one, to be safe, and get another number. Now you know less than before, or so it seems. In truth you know more. Two numbers that differ are a gift: they show you a place where a question was not asked.

## Five reasons {#sec:dbs-five-reasons}

Before you think of a mistake, go through four harmless reasons. @fig:dbs-five has them all, with one pair of numbers for each.

::: figure fig:dbs-five {fig=f5-12-five-reasons width=1}
Five reasons why two records of one substance can differ. In the first four, both numbers are right.
:::

- *The unit.* Water boils at 100 and at 373.15. The first is in degrees Celsius and the second in kelvin. The solubility of salt at 25 °C is 36.0 in one list and 26.5 in another [@pubchemsolubility2026]. The first list means grams for 100 g of *water*, the second grams in 100 g of *solution*. Test it: $36.0 / (100 + 36.0) = 0.265$.
- *The sign.* Ice that melts takes up 6.01 kJ/mol, and water that freezes gives off 6.01 kJ/mol. One list writes +6.01 and the other −6.01. They speak about two directions of the same step.
- *The temperature.* Water has the density 0.9999 g/cm³ at 1 °C and 0.9970 g/cm³ at 25 °C. Without the temperature the last two digits mean nothing.
- *The form.* Soda in the shop is $\ce{Na2CO3}$ with 105.99 g/mol, or it is $\ce{Na2CO3.10H2O}$ with 286.14 g/mol. The name on the bag is often the same. Diamond and graphite are both carbon, and their densities are 3.52 and 2.26 g/cm³.
- *A plain mistake.* The practice server gives 324.297 g/mol for sugar. The formula gives 342.297. Two digits changed places.

Only the last one is an error. If you throw one of the two numbers away too soon, you throw away the answer to a question that you did not see: at which temperature, in which form, for 100 g of what?

The order matters too. Ask for the unit first, because this is quick. Then the sign, the temperature and the form. If nothing explains the difference, look for a mistake. There are typical ones, and each leaves a mark. A swap of two neighbouring digits changes a number by a multiple of nine: $342 - 324 = 18$. A lost point gives a factor of ten. A wrong sign gives a difference of twice the value.

::: figure fig:dbs-check-disagree {fig=f5-12-check-disagree width=1}
For question 1 of the check below. Two records for one property of water. Do they disagree?
:::

## Two witnesses or one {#sec:dbs-witness}

Suppose that two databases agree to the last digit. Is the number now sure? It depends on where they got it. @fig:dbs-two-sources has two cases.

::: figure fig:dbs-two-sources {fig=f5-12-two-sources-one-paper width=1}
On the left, two databases copied one paper. That is one witness who speaks twice. On the right, two groups measured, each with its own sample. Those are two witnesses.
:::

If both took the number from the same paper, they must agree, also when the paper is wrong. The second one adds nothing. It only shows that the copying went well. For the cell of ice, this book has a table of its own, in Volume F1. It agrees with the database perfectly. You should not be impressed, because we took it from there.

Two groups who measured independently almost never agree to the last digit. The boiling point of a common liquid has been measured dozens of times, and the values spread over a few tenths of a degree. So here is a strange sentence that is true: a small difference between two sources is a better sign than none at all.

::: misconception mis:dbs-two-is-proof (Two databases agree, so the number is right)
*The idea:* two independent sources say the same thing, so it must be true.

*What is true:* they are independent only if they do not come from one paper. Go back along both ways until you stand before a measurement. Count the measurements and not the databases, as in @sec:dbs-witness.
:::

::: figure fig:dbs-error-two {fig=f5-12-error-two-is-proof width=1}
Three pages say 80 and one says 78. The three copied one another. So it is one against one, and not three against one. All numbers are invented.
:::

## The one that stands out {#sec:dbs-outlier}

Often there is no second source at all. But there may be neighbours. In @fig:dbs-outlier the boiling points of the straight alkanes stand in a row, from one carbon atom to twelve. Each carbon atom more raises the boiling point, and it raises it by a little less than the one before.

::: figure fig:dbs-outlier {fig=f5-12-outlier-in-a-list width=1}
The boiling points of twelve straight alkanes. Filled dots are means from the NIST Chemistry WebBook, in the data of Volume O1. The open ring is invented: for this figure we let two digits of one value change places.
:::

The value for nonane does not sit on the curve. It is easier to see in the steps than in the points. From octane to nonane the list goes up by 34.1 K, and from nonane to decane by only 14.4 K. All its neighbours go up by 20 to 30 K. The true value is 423.8 K, and our invented slip made 432.8 K out of it. The difference is 9, and this is the mark of a swap.

A point that stands out is a question and not a verdict. The row of the boiling points of $\ce{H2S}$, $\ce{H2Se}$ and $\ce{H2Te}$ leads down to about −90 °C for water. Water boils at 100 °C. If somebody had "mended" this outlier, we would have lost the hydrogen bond (@sec:ice-four-families). So look first, then ask for the source, and only then speak of a mistake. And whatever you do, write it down: the old value, the new one, and the reason.

## Two lists, one key {#sec:dbs-key}

Now to the most common work of all. You have two lists and want one. One list has the chloride in 50 water samples. The other has the temperature of 50 water samples. Which line belongs to which?

It is tempting to use the name of the place. "Bridge" is in both lists. But twelve samples were taken at the bridge, on different days. Every bridge fits every bridge.

::: figure fig:dbs-join {fig=f5-12-join-by-key width=1}
The same two short lists, joined by the name of the place and by the number of the sample. With the name, two and two lines become four pairs, and two of them never existed.
:::

For substances it is the same. "Soda" is $\ce{Na2CO3}$ in one house and $\ce{NaHCO3}$ in the next (@sec:nam-four). "Salt" may mean any of a thousand substances. A name is for people. For joining we need a *key*: something that belongs to one thing only and that both lists have. A CAS number will do. So will an InChIKey [@heller2015], or the number on the bottle of the sample.

::: algorithm alg:dbs-merge (Join two lists)
1. Choose a key that both lists have. Never take a name.
2. Look in each list for keys that stand there twice. If there are any, stop, and let a person decide.
3. For each key of the first list, look for the same key in the second. If it is there, write one line with both values.
4. Write down the keys that only the first list has, and those that only the second has.
5. Count. The pairs and the lonely keys together must give the lengths of both lists.
:::

```go file=examples/F5/ask/join.go region=join
// Join brings two lists together by their keys.
// It also gives the keys that only one list has.
func Join(a, b []Row) (pairs []Pair, onlyA, onlyB []string) {
    inB := map[string]string{}
    for _, row := range b {
        inB[row.Key] = row.Value
    }
    inA := map[string]bool{}
    for _, row := range a {
        inA[row.Key] = true
        value, found := inB[row.Key]
        if found {
            pairs = append(pairs, Pair{row.Key, row.Value, value})
        } else {
            onlyA = append(onlyA, row.Key)
        }
    }
    for _, row := range b {
        if !inA[row.Key] {
            onlyB = append(onlyB, row.Key)
        }
    }
    return pairs, onlyA, onlyB
}
```

The two maps are built first, so that a key is found at once and the program does not have to walk through the list each time. The first round fills a map with the values of `b`. In the second round each line of `a` looks for its partner. The third round goes through `b` once more, because the first list knows nothing about lines that only the second one has.

```text
rows: 50 and 50
keys that stand twice: [] []
pairs by the number of the sample: 47
only in the first list: ["W-07" "W-23" "W-41"]
only in the second list: ["W23" "W-7" "w-41"]
```

@fig:dbs-vanish shows what happened. Both lists have 50 lines, but only 47 found each other. Look at the lonely ones. One person wrote W-07 and the other W-7. For you it is the same bottle. For the program it is another text.

::: figure fig:dbs-vanish {fig=f5-12-rows-that-vanish width=1}
Fifty lines and fifty lines give 47 pairs. The three lines without a partner are the same three samples, typed in another way. All samples are invented.
:::

Many programs join two lists and say nothing about the lines that fell out. You get 47 lines, they look fine, and the mean is a little wrong. So step 4 is the most important one of the five. A list that lost something must say so. Then a person mends the three keys, in the list and with a note, and joins again.

And the name of the place? It gives 510 pairs from 50 samples. That mistake at least is loud.

## What you may take along {#sec:dbs-licence}

You found the number, checked it, and it stands in your table. May you print it? That depends on what you take, and @fig:dbs-licence has three cases.

::: figure fig:dbs-licence {fig=f5-12-licence-of-a-number width=1}
One number, one picture and a whole collection. The more work somebody put into the form, the more a licence has to say. The law is not the same in every country.
:::

A single measured value is a fact, and in most countries nobody owns a fact. A text or a picture about it belongs to the person who made it. A whole collection can be protected as well, in some countries by a law of its own. The *licence* of a record says what its owners allow. If there is no licence, you do not know, and then you ask. This page is no advice from a lawyer. But one thing is right everywhere: say where the number comes from. You owe it to the people who measured, and also to the reader who wants to check you.

::: check chk:when-two-disagree
1. Look at the two records in @fig:dbs-check-disagree. Do they disagree?
2. Two lists give the heat of a reaction as −110.5 and +110.5 kJ/mol. Name two possible reasons.
3. Three web pages give the same melting point. What must you find out before you say "three sources"?
4. A list has 80 lines and another 90. The join gives 75 pairs. How many keys are left over in each list? What do you do with them?
:::
