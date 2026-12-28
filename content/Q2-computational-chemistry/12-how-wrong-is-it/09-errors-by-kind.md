---
title: Errors by kind
---

**A lab with stored numbers.** You need squared paper and a calculator. It takes about an hour.

## The question

A program is wrong by about 3 kJ/mol in the mean. Can you make it better without touching it, and how do you find out honestly if you did?

::: lab lab:err-errors-by-kind (Mend a program with a pencil) {kind=data data=hydration-kinds}

Here are 24 molecules of the table, four of each kind. The numbers are Gibbs energies for the step from the gas into $\ce{H2O}$ in kJ/mol, measured and computed.

| Kind | Molecule | Measured | Computed |
| --- | --- | ---: | ---: |
| alkane | ethane | 7.7 | 10.3 |
| | butane | 8.8 | 10.8 |
| | hexane | 10.4 | 11.9 |
| | octane | 12.0 | 12.9 |
| alkene | propene | 5.5 | 9.7 |
| | but-1-ene | 5.8 | 9.9 |
| | hex-1-ene | 6.6 | 11.0 |
| | oct-1-ene | 8.0 | 12.1 |
| benzene with a chain | toluene | −3.8 | −3.3 |
| | ethylbenzene | −3.3 | −2.6 |
| | butylbenzene | −1.7 | −1.0 |
| | pentylbenzene | −1.0 | −0.4 |
| alcohol | ethanol | −20.9 | −14.2 |
| | propan-1-ol | −20.3 | −13.9 |
| | butan-1-ol | −19.7 | −13.5 |
| | hexan-1-ol | −18.4 | −12.6 |
| ketone | acetone | −15.9 | −14.7 |
| | pentan-2-one | −14.7 | −13.3 |
| | hexan-2-one | −13.7 | −12.6 |
| | heptan-2-one | −12.7 | −12.3 |
| ester | methyl formate | −11.6 | −16.9 |
| | methyl acetate | −13.1 | −16.0 |
| | ethyl acetate | −12.3 | −15.7 |
| | ethyl propanoate | −11.2 | −13.5 |

And here are twelve more, for the test. *Do not use them before rule 6.*

| Molecule | Measured | Computed | Molecule | Measured | Computed |
| --- | ---: | ---: | --- | ---: | ---: |
| methane | 8.4 | 10.3 | methanol | −21.3 | −14.6 |
| decane | 13.2 | 13.9 | octan-1-ol | −17.1 | −11.3 |
| pent-1-ene | 7.0 | 10.6 | octan-2-one | −12.0 | −11.5 |
| hept-1-ene | 6.9 | 11.5 | nonan-2-one | −10.4 | −10.7 |
| propylbenzene | −2.2 | −2.1 | propyl acetate | −11.7 | −14.6 |
| hexylbenzene | −0.2 | −0.4 | methyl hexanoate | −10.4 | −13.8 |

**Your work.**

1. **Guess.** Which kind does the program treat worst? Write it down.
2. *Compute* the 24 errors, computed minus measured.
3. *Draw* them as points, one column for each kind.
4. *Make* ME, MAE and the worst case for each kind and for all 24.
5. *Write a rule* that mends the program: "for an alcohol, take off ...". One number for each kind.
6. **Test.** Take the twelve other molecules. Make their errors, first as they are and then after your rule. Compute the MAE of both.
7. *Compare with a poorer rule.* Take off the ME of all 24 from each of the twelve. Does this help?
8. **Decide.** A friend has computed an amine, a molecule with an $\ce{NH2}$ group. Which of your six numbers do you give him?

:::

::: figure fig:err-lab-kinds {fig=q2-12-lab-errors-by-kind width=1}
The errors of all 74 molecules of the file by the number of their carbon atoms. In some kinds the error is a level line, and in others it moves with the length of the chain. Look at it after your own drawing.
:::

## Compare

Do your own work first. These are our numbers.

| Kind | ME of four | MAE | Worst | Constant wrong by a factor of |
| --- | ---: | ---: | ---: | ---: |
| alkane | +1.8 | 1.8 | 2.6 | 2.0 |
| alkene | +4.2 | 4.2 | 4.4 | 5.4 |
| benzene with a chain | +0.6 | 0.6 | 0.7 | 1.3 |
| alcohol | +6.3 | 6.3 | 6.7 | 13 |
| ketone | +1.0 | 1.0 | 1.4 | 1.5 |
| ester | −3.5 | 3.5 | 5.3 | 4.1 |
| all 24 | +1.7 | 2.9 | 6.7 | 2.0 |

*The test.* The twelve others have an MAE of 2.6 kJ/mol as they are. After the rule with six numbers it is 0.6. After the poorer rule with one number it is 2.6 again, so that rule was good for nothing.

*Is 0.6 a fair number?* Yes, because none of the twelve had a part in the rule. But all twelve are of the same six kinds. The test says nothing about any other kind.

*The amine.* None of the six. Your friend must hear, "I have no list for this." It is the hardest sentence of this lab.

*What the longer chains tell.* In @fig:err-lab-kinds the errors of the alkanes fall from about +2.6 for ethane to +0.7 for decane, and those of the alcohols fall as well. So one number for each kind is not the last word. You could take a straight line for each kind. Then you would have twelve numbers from 24 molecules, and you should look at @law:err-two-lists again before you do it.
