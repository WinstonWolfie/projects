> Suppose that you undergo a medical test for a relatively rare cancer. The cancer has an incidence of 1% among the general population. (That is the base rate.) Extensive trials have shown that the reliability of the test is 79%. More precisely, although the test does not fail to detect the cancer when it is present, it gives a positive result in 21% of the cases where no cancer is present — what is known as a "false positive." When you are tested, the test produces a positive diagnosis. The question is: What is the probability that you have the cancer?
>
> If you are like most people, you will assume that if the test has a reliability rate of nearly 80%, and you test positive, then the likelihood that you do indeed have the cancer is about 80% (i.e., the probability is approximately 0.8). Are you right?
>
> The answer is no. You have focused on the test and its reliability, and overlooked the base rate, Given the scenario just described, the likelihood that you have the cancer is a mere 4.6% (i.e., the probability is 0.046). That's right, there is a less than 5% chance that you have the cancer. Still a worrying possibility, of course. But hardly the scary 80% you thought at first.

That is, you need to add up all the possibilities that the test shows cancer first:

- you have cancer and the test is positive: 1% \* 79%
- you don't have cancer and the test is false positive: 99% \* 21%

which gives about 22%. Among those 22%, only 1% \* 79% of the possibility is that you actually have cancer--thus 4.6%. There goes your intuition; the base rate is low enough to lower the cancer's seemingly high reliability rate.

Source: https://www.edge.org/responses/what-scientific-concept-would-improve-everybodys-cognitive-toolkit under the Base rate section.
