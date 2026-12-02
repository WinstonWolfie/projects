This is perhaps the simplest known proof of [[Fermat's little theorem]], requiring the least mathematical background. It is an attractive example of a [combinatorial proof](https://en.wikipedia.org/wiki/Combinatorial_proof "Combinatorial proof") (a proof that involves [counting a collection of objects in two different ways](https://en.wikipedia.org/wiki/Double_counting_(proof_technique) "Double counting (proof technique)")).

The proof given here is an adaptation of [Golomb](https://en.wikipedia.org/wiki/Solomon_W._Golomb "Solomon W. Golomb") 's proof.

To keep things simple, let us assume that *a* is a [[natural number|positive integer]]. Consider all the possible [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") of *p* symbols, using an [alphabet](https://en.wikipedia.org/wiki/Alphabet "Alphabet") with a different symbols. The total number of such strings is *a <sup>p</sup>* since there are a possibilities for each of p positions (see [rule of product](https://en.wikipedia.org/wiki/Rule_of_product "Rule of product")).

For example, if *p* = 5 and *a* = 2, then we can use an alphabet with two symbols (say A and B), and there are 2 <sup>5</sup> = 32 strings of length 5:

*AAAAA*, *AAAAB*, *AAABA*, *AAABB*, *AABAA*, *AABAB*, *AABBA*, *AABBB*,

*ABAAA*, *ABAAB*, *ABABA*, *ABABB*, *ABBAA*, *ABBAB*, *ABBBA*, *ABBBB*,

*BAAAA*, *BAAAB*, *BAABA*, *BAABB*, *BABAA*, *BABAB*, *BABBA*, *BABBB*,

*BBAAA*, *BBAAB*, *BBABA*, *BBABB*, *BBBAA*, *BBBAB*, *BBBBA*, *BBBBB*.

We will argue below that if we remove the strings consisting of a single symbol from the list (in our example, *AAAAA* and *BBBBB*), the remaining *a <sup>p</sup>* − *a* strings can be arranged into groups, each group containing exactly p strings. It follows that *a <sup>p</sup>* − *a* is divisible by p.

#### Necklaces

![](https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/Proofs-of-Fermats-Little-Theorem-bracelet1.svg/250px-Proofs-of-Fermats-Little-Theorem-bracelet1.svg.png)

Figure: Necklace representing seven different strings (ABCBAAC, BCBAACA, CBAACAB, BAACABC, AACABCB, ACABCBA, CABCBAA).

![](https://upload.wikimedia.org/wikipedia/commons/thumb/0/08/Proofs-of-Fermats-Little-Theorem-bracelet2.svg/250px-Proofs-of-Fermats-Little-Theorem-bracelet2.svg.png)

Figure: Necklace representing only one string (AAAAAAA).

Let us think of each such string as representing a [necklace](https://en.wikipedia.org/wiki/Necklace_(combinatorics) "Necklace (combinatorics)"). That is, we connect the two ends of the string together and regard two strings as the same necklace if we can [rotate](https://en.wikipedia.org/wiki/Circular_shift "Circular shift") one string to obtain the second string; in this case we will say that the two strings are *friends*. In our example, the following strings are all friends:

*AAAAB*, *AAABA*, *AABAA*, *ABAAA*, *BAAAA*.

In full, each line of the following list corresponds to a single necklace, and the entire list comprises all 32 strings.

*AAAAA*,

*AAAAB*, *AAABA*, *AABAA*, *ABAAA*, *BAAAA*,

*AAABB*, *AABBA*, *ABBAA*, *BBAAA*, *BAAAB*,

*AABAB*, *ABABA*, *BABAA*, *ABAAB*, *BAABA*,

*AABBB*, *ABBBA*, *BBBAA*, *BBAAB*, *BAABB*,

*ABABB*, *BABBA*, *ABBAB*, *BBABA*, *BABAB*,

*ABBBB*, *BBBBA*, *BBBAB*, *BBABB*, *BABBB*,

*BBBBB*.

Notice that in the above list, each necklace with more than one symbol is represented by 5 different strings, and the number of necklaces represented by just one string is 2, i.e. is the number of distinct symbols. Thus the list shows very clearly why 32 − 2 is divisible by 5.

One can use the following rule to work out how many friends a given string *S* has:

If *S* is built up of several copies of the string *T*, and *T* cannot itself be broken down further into repeating strings, then the number of friends of *S* (including *S* itself) is equal to the *length* of *T*.

For example, suppose we start with the string *S* = *ABBABBABBABB*, which is built up of several copies of the shorter string *T* = *ABB*. If we rotate it one symbol at a time, we obtain the following 3 strings:

*ABBABBABBABB*,

*BBABBABBABBA*,

*BABBABBABBAB*.

There aren't any others because ABB is exactly 3 symbols long and cannot be broken down into further repeating strings.

#### Completing the proof

Using the above rule, we can complete the proof of Fermat's little theorem quite easily, as follows. Our starting pool of *a <sup>p</sup>* strings may be split into two categories:

- Some strings contain p identical symbols. There are exactly a of these, one for each symbol in the alphabet. (In our running example, these are the strings AAAAA and BBBBB.)
- The rest of the strings use at least two distinct symbols from the alphabet. If we can break up a given string S into repeating copies of some string T, the length of T must divide the length of S. But since the length of S is the prime p, the only possible length for T is also p. Therefore, the above rule tells us that S has exactly p friends (including S itself).

The second category contains *a<sup>p</sup>* − *a* strings, and they may be arranged into groups of p strings, one group for each necklace. Therefore, *a<sup>p</sup>* − *a* must be divisible by p, as promised.
