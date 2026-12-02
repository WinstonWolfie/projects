![](https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/Permutations_with_repetition_cropped.svg/250px-Permutations_with_repetition_cropped.svg.png)

Figure: Permutations without repetition on the left, with repetition to their right.

If *M* is a finite [multiset](https://en.wikipedia.org/wiki/Multiset "Multiset"), then a **multiset permutation** is an ordered arrangement of elements of *M* in which each element appears a number of times equal exactly to its multiplicity in *M*. An [anagram](https://en.wikipedia.org/wiki/Anagram "Anagram") of a word having some repeated letters is an example of a multiset permutation.[^4] If the multiplicities of the elements of *M* (taken in some order) are ${\displaystyle m_{1}}$, ${\displaystyle m_{2}}$,..., ${\displaystyle m_{l}}$ and their sum (that is, the size of *M*) is *n*, then the number of multiset permutations of *M* is given by a [multinomial coefficient](https://en.wikipedia.org/wiki/Multinomial_coefficient "Multinomial coefficient"):[^43]

$$
{\displaystyle {n \choose m_{1},m_{2},\ldots ,m_{l}}={\frac {n!}{m_{1}!\,m_{2}!\,\cdots \,m_{l}!}}={\frac {\left(\sum _{i=1}^{l}{m_{i}}\right)!}{\prod _{i=1}^{l}{m_{i}!}}}.}
$$

 For example, the number of distinct anagrams of the word MISSISSIPPI is [^44]

$$
{\displaystyle {\frac {11!}{1!\,4!\,4!\,2!}}=34650.}
$$

A ***k* -permutation** of a multiset *M* is a sequence of *k* elements of *M* in which each element appears *a number of times less than or equal to* its multiplicity in *M* (an element's *repetition number*). In this case, the number of permutations can be determined with [generating functions](https://en.wikipedia.org/wiki/Generating_functions "Generating functions"): it is ${\displaystyle k!}$ times the coefficient of ${\displaystyle x^{k}}$ in the product

${\displaystyle \prod _{i=1}^{l}\sum _{j=0}^{m_{i}}{\frac {x^{j}}{j!}}}$.[^45]

Continuing the example from above, in the case of the multiset of letters in MISSISSIPPI, the resulting generating function is

$$
{\displaystyle {\begin{aligned}&(1+x)\cdot (1+x+x^{2}/2)\cdot (1+x+x^{2}/2+x^{3}/6+x^{4}/24)^{2}=\\&1+4x+{\frac {15}{2!}}x^{2}+{\frac {53}{3!}}x^{3}+{\frac {176}{4!}}x^{4}+{\frac {550}{5!}}x^{5}+{\frac {1610}{6!}}x^{6}+{\frac {4340}{7!}}x^{7}+{\frac {10430}{8!}}x^{8}+{\frac {21420}{9!}}x^{9}+{\frac {34650}{10!}}x^{10}+{\frac {34650}{11!}}x^{11}.\end{aligned}}}
$$

 Thus, the number of 11-permutations is 34650 (the same result as above), but we also have the number of *k* -permutations with *k* ranging from 0 to 11.
