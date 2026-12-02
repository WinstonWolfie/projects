---
title: "Power of two"
source: "https://en.wikipedia.org/wiki/Power_of_two"
author:
  - "[[Wikipedia]]"
published: 2003-11-24
created: 2026-10-02
description:
tags:
  - "clippings"
---

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/16/Powers_of_two_cuboids.svg/250px-Powers_of_two_cuboids.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

[[power of two]]

A **power of two** is a number of the form 2 <sup><i>n</i></sup> where n is an [integer](https://en.wikipedia.org/wiki/Integer "Integer"), that is, the result of [exponentiation](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation") with the number [two](https://en.wikipedia.org/wiki/2 "2") as the [base](https://en.wikipedia.org/wiki/Base_(exponentiation) "Base (exponentiation)") and integer n as the [exponent](https://en.wikipedia.org/wiki/Exponent "Exponent"). In the [fast-growing hierarchy](https://en.wikipedia.org/wiki/Fast-growing_hierarchy "Fast-growing hierarchy"), 2 <sup><i>n</i></sup> is exactly equal to ${\displaystyle f_{1}^{n}(1)}.$ In the [Hardy hierarchy](https://en.wikipedia.org/wiki/Hardy_hierarchy "Hardy hierarchy"), 2 <sup><i>n</i></sup> is exactly equal to ${\displaystyle H_{\omega {n}}(1)}.$

Powers of two with [non-negative](https://en.wikipedia.org/wiki/Sign_(mathematics)#Terminology_for_signs "Sign (mathematics)") exponents are integers: 2 <sup>0</sup> = 1, 2 <sup>1</sup> = 2, and 2 <sup><i>n</i></sup> is *n* 2s [multiplied](https://en.wikipedia.org/wiki/Multiplication "Multiplication") together.[^1] [^2] The first ten powers of 2 for non-negative values of n are:

[1](https://en.wikipedia.org/wiki/1 "1"), [2](https://en.wikipedia.org/wiki/2 "2"), [4](https://en.wikipedia.org/wiki/4 "4"), [8](https://en.wikipedia.org/wiki/8 "8"), [16](https://en.wikipedia.org/wiki/16_(number) "16 (number)"), [32](https://en.wikipedia.org/wiki/32_(number) "32 (number)"), [64](https://en.wikipedia.org/wiki/64_(number) "64 (number)"), [128](https://en.wikipedia.org/wiki/128_(number) "128 (number)"), [256](https://en.wikipedia.org/wiki/256_(number) "256 (number)"), [512](https://en.wikipedia.org/wiki/512_(number) "512 (number)"),... (sequence [A000079](https://oeis.org/A000079 "oeis:A000079") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

By comparison, powers of two with [negative exponents](https://en.wikipedia.org/wiki/Negative_exponents "Negative exponents") are [fractions](https://en.wikipedia.org/wiki/Fraction "Fraction"): for positive integer n, 2 <sup>− <i>n</i></sup> is [one half](https://en.wikipedia.org/wiki/One_half "One half") multiplied by itself *n* times. Thus the first few negative powers of 2 are ⁠12⁠, ⁠14⁠, ⁠18⁠, ⁠116⁠, etc. Sometimes these are called *inverse powers of two* because each is the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of a positive power of two.

## Computer science

Most [computers](https://en.wikipedia.org/wiki/Computer "Computer") use a [binary](https://en.wikipedia.org/wiki/Binary_number "Binary number") (base two) representation of numbers, a number system in which each place represents a power of 2, and the only possible binary digits (" [bits](https://en.wikipedia.org/wiki/Bit "Bit") ") are 0 and 1. Powers of two are thus ubiquitous in computing and [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"). Written in binary, a power of two always has the form 100...000 or 0.00...001, like a [power of 10](https://en.wikipedia.org/wiki/Power_of_10 "Power of 10") in the [decimal](https://en.wikipedia.org/wiki/Decimal "Decimal") (base ten) system. Just as a decimal number can be multiplied by a power of ten by adding zeros or moving the [decimal point](https://en.wikipedia.org/wiki/Decimal_point "Decimal point"), a binary number can be multiplied by a power of two using [bit shifting](https://en.wikipedia.org/wiki/Bit_shift "Bit shift") (moving all of the bits a certain number of places to the left or right), one of the fastest available arithmetical operations.

Two to the *n* th power is the number of values in which the bits in a [binary word](https://en.wikipedia.org/wiki/Word_(computer_architecture) "Word (computer architecture)") of length *n* can be set. A word, interpreted as representing an [integer](https://en.wikipedia.org/wiki/Integer_(computer_science) "Integer (computer science)") in a range starting at zero, referred to as an "unsigned integer", can represent values from 0 (000...000 <sub>2</sub>) to 2 <sup><i>n</i></sup> − 1 (111...111 <sub>2</sub>) inclusively. An alternative representation, referred to as a [signed](https://en.wikipedia.org/wiki/Signedness "Signedness") integer, allows values that can be positive, negative and zero; see *[Signed number representations](https://en.wikipedia.org/wiki/Signed_number_representations "Signed number representations")*.

One less than a power of two is often the upper bound of an integer in binary computers. As a consequence, numbers of this form show up frequently in computer software. As an example, a [video game](https://en.wikipedia.org/wiki/Video_game "Video game") running on an 8-bit system might limit the score or the number of items the player can hold to 255—the result of using a [byte](https://en.wikipedia.org/wiki/Byte "Byte"), which is [8 bits long](https://en.wikipedia.org/wiki/Octet_(computing) "Octet (computing)"), to store the number, allowing the representation of 256 distinct values from 0 to 2 <sup>8</sup> − 1 = 255. For example, in the original *[Legend of Zelda](https://en.wikipedia.org/wiki/The_Legend_of_Zelda_(video_game) "The Legend of Zelda (video game)")* the main character was limited to carrying 255 rupees (the currency of the game) at any given time, and the video game *[Pac-Man](https://en.wikipedia.org/wiki/Pac-Man "Pac-Man")* famously has a [kill screen](https://en.wikipedia.org/wiki/Glossary_of_video_game_terms#Kill_screen "Glossary of video game terms") at level 256.

Powers of two are often used to define units in which to quantify computer memory sizes. A "byte" now typically refers to eight bits (an [octet](https://en.wikipedia.org/wiki/Octet_(computing) "Octet (computing)")), resulting in the possibility of 256 values (2 <sup>8</sup>). (The term *byte* once meant (and in some cases, still means) a [collection of bits](https://en.wikipedia.org/wiki/Bit#Multiple_bits "Bit") that was defined by the hardware context, typically of 5 to 32 bits, rather than only an 8-bit unit.) The prefix *kilo*, in conjunction with *byte*, has been used by computer scientists to mean 1024 (2 <sup>10</sup>). However, in general, the term *kilo* has been used in the [International System of Units](https://en.wikipedia.org/wiki/International_System_of_Units "International System of Units") to mean 1000 (10 <sup>3</sup>). A series of [binary prefixes](https://en.wikipedia.org/wiki/Binary_prefixes "Binary prefixes") has been standardized, including *kibi* (Ki) meaning 1024. Nearly all [processor registers](https://en.wikipedia.org/wiki/Processor_register "Processor register") have sizes that are a power of two bits, 8, 16, 32 or 64 bits being very common, with the last two being most common except for very small processors.

Powers of two occur in a range of other places as well. For many [disk drives](https://en.wikipedia.org/wiki/Disk_drive "Disk drive"), at least one of the sector size, number of sectors per track, and number of tracks per surface is a power of two. The logical block size is almost always a power of two.

Numbers that are closely related to powers of two occur in a number of computer hardware designs, such as with the number of pixels in the width and height of video screens, where the number of pixels in each direction is often the product of a power of two and a small number. For example, 640 = 128 × 5, and 480 = 32 × 15.

## Mersenne and Fermat primes

A [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") that is one less than a power of two is called a [Mersenne prime](https://en.wikipedia.org/wiki/Mersenne_prime "Mersenne prime"). For example, the prime number [31](https://en.wikipedia.org/wiki/31_(number) "31 (number)") is a Mersenne prime because it is 1 less than 32 (2 <sup>5</sup>). Similarly, a prime number (like [257](https://en.wikipedia.org/wiki/257_(number) "257 (number)")) that is one more than a positive power of two is called a [Fermat prime](https://en.wikipedia.org/wiki/Fermat_prime "Fermat prime") —the exponent itself is a power of two. A [fraction](https://en.wikipedia.org/wiki/Fraction_(mathematics) "Fraction (mathematics)") that has a power of two as its [denominator](https://en.wikipedia.org/wiki/Denominator "Denominator") is called a [dyadic rational](https://en.wikipedia.org/wiki/Dyadic_rational "Dyadic rational"). The numbers that can be represented as sums of consecutive positive integers are called [polite numbers](https://en.wikipedia.org/wiki/Polite_number "Polite number"); they are exactly the numbers that are not powers of two.

## Euclid's Elements, Book IX

The [geometric progression](https://en.wikipedia.org/wiki/Geometric_progression "Geometric progression") 1, 2, 4, 8, 16, 32,... (or, in the [binary numeral system](https://en.wikipedia.org/wiki/Binary_numeral_system "Binary numeral system"), 1, 10, 100, 1000, 10000, 100000,... ) is important in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"). Book IX, Proposition 36 of [*Elements*](https://en.wikipedia.org/wiki/Euclid's_Elements "Euclid's Elements") proves that if the sum of the first *n* terms of this progression is a prime number (and thus is a Mersenne prime as mentioned above), then this sum times the *n* th term is a [perfect number](https://en.wikipedia.org/wiki/Perfect_number "Perfect number"). For example, the sum of the first 5 terms of the series 1 + 2 + 4 + 8 + 16 = 31, which is a prime number. The sum 31 multiplied by 16 (the 5th term in the series) equals 496, which is a perfect number.

Book IX, Proposition 35, proves that in a geometric series if the first term is subtracted from the second and last term in the sequence, then as the excess of the second is to the first—so is the excess of the last to all those before it. (This is a restatement of our formula for geometric series from above.) Applying this to the geometric progression 31, 62, 124, 248, 496 (which results from 1, 2, 4, 8, 16 by multiplying all terms by 31), we see that 62 minus 31 is to 31 as 496 minus 31 is to the sum of 31, 62, 124, 248. Therefore, the numbers 1, 2, 4, 8, 16, 31, 62, 124 and 248 add up to 496 and further these are all the numbers that [divide](https://en.wikipedia.org/wiki/Divisor "Divisor") 496. For suppose that p divides 496 and it is not amongst these numbers. Assume *pq* is equal to 16 × 31, or 31 is to q as p is to 16. Now *p* cannot divide 16 or it would be amongst the numbers 1, 2, 4, 8 or 16. Therefore, 31 cannot divide *q*. And since 31 does not divide *q* and *q* measures 496, the [fundamental theorem of arithmetic](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic") implies that *q* must divide 16 and be among the numbers 1, 2, 4, 8 or 16. Let *q* be 4, then *p* must be 124, which is impossible since by hypothesis *p* is not amongst the numbers 1, 2, 4, 8, 16, 31, 62, 124 or 248.

## First 64 powers of two

(sequence [A000079](https://oeis.org/A000079 "oeis:A000079") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

<table><tbody><tr><th>n</th><th>2 <sup><i>n</i></sup></th><td rowspan="17"></td><th>n</th><th>2 <sup><i>n</i></sup></th><td rowspan="17"></td><th>n</th><th>2 <sup><i>n</i></sup></th><td rowspan="17"></td><th>n</th><th>2 <sup><i>n</i></sup></th></tr><tr><td>0</td><td align="right"><a href="https://en.wikipedia.org/wiki/1_(number)">1</a></td><td>16</td><td align="right"><a href="https://en.wikipedia.org/wiki/65536_(number)">65536</a></td><td>32</td><td align="right">4294967296</td><td>48</td><td align="right">281474976710656</td></tr><tr><td>1</td><td align="right"><a href="https://en.wikipedia.org/wiki/2_(number)">2</a></td><td>17</td><td align="right">131072</td><td>33</td><td align="right">8589934592</td><td>49</td><td align="right">562949953421312</td></tr><tr><td>2</td><td align="right"><a href="https://en.wikipedia.org/wiki/4_(number)">4</a></td><td>18</td><td align="right">262144</td><td>34</td><td align="right">17179869184</td><td>50</td><td align="right">1125899906842624</td></tr><tr><td>3</td><td align="right"><a href="https://en.wikipedia.org/wiki/8_(number)">8</a></td><td>19</td><td align="right">524288</td><td>35</td><td align="right">34359738368</td><td>51</td><td align="right">2251799813685248</td></tr><tr><td>4</td><td align="right"><a href="https://en.wikipedia.org/wiki/16_(number)">16</a></td><td>20</td><td align="right">1048576</td><td>36</td><td align="right">68719476736</td><td>52</td><td align="right">4503599627370496</td></tr><tr><td>5</td><td align="right"><a href="https://en.wikipedia.org/wiki/32_(number)">32</a></td><td>21</td><td align="right">2097152</td><td>37</td><td align="right">137438953472</td><td>53</td><td align="right">9007199254740992</td></tr><tr><td>6</td><td align="right"><a href="https://en.wikipedia.org/wiki/64_(number)">64</a></td><td>22</td><td align="right">4194304</td><td>38</td><td align="right">274877906944</td><td>54</td><td align="right">18014398509481984</td></tr><tr><td>7</td><td align="right"><a href="https://en.wikipedia.org/wiki/128_(number)">128</a></td><td>23</td><td align="right">8388608</td><td>39</td><td align="right">549755813888</td><td>55</td><td align="right">36028797018963968</td></tr><tr><td>8</td><td align="right"><a href="https://en.wikipedia.org/wiki/256_(number)">256</a></td><td>24</td><td align="right">16777216</td><td>40</td><td align="right">1099511627776</td><td>56</td><td align="right">72057594037927936</td></tr><tr><td>9</td><td align="right"><a href="https://en.wikipedia.org/wiki/512_(number)">512</a></td><td>25</td><td align="right">33554432</td><td>41</td><td align="right">2199023255552</td><td>57</td><td align="right">144115188075855872</td></tr><tr><td>10</td><td align="right"><a href="https://en.wikipedia.org/wiki/1024_(number)">1024</a></td><td>26</td><td align="right">67108864</td><td>42</td><td align="right">4398046511104</td><td>58</td><td align="right">288230376151711744</td></tr><tr><td>11</td><td align="right"><a href="https://en.wikipedia.org/wiki/2048_(number)">2048</a></td><td>27</td><td align="right">134217728</td><td>43</td><td align="right">8796093022208</td><td>59</td><td align="right">576460752303423488</td></tr><tr><td>12</td><td align="right"><a href="https://en.wikipedia.org/wiki/4096_(number)">4096</a></td><td>28</td><td align="right">268435456</td><td>44</td><td align="right">17592186044416</td><td>60</td><td align="right">1152921504606846976</td></tr><tr><td>13</td><td align="right"><a href="https://en.wikipedia.org/wiki/8192_(number)">8192</a></td><td>29</td><td align="right">536870912</td><td>45</td><td align="right">35184372088832</td><td>61</td><td align="right">2305843009213693952</td></tr><tr><td>14</td><td align="right"><a href="https://en.wikipedia.org/wiki/16384_(number)">16384</a></td><td>30</td><td align="right">1073741824</td><td>46</td><td align="right">70368744177664</td><td>62</td><td align="right">4611686018427387904</td></tr><tr><td>15</td><td align="right"><a href="https://en.wikipedia.org/wiki/32768_(number)">32768</a></td><td>31</td><td align="right">2147483648</td><td>47</td><td align="right">140737488355328</td><td>63</td><td align="right">9223372036854775808</td></tr></tbody></table>

### Last digits

Starting with 2 the last digit is periodic with period 4, with the cycle 2–4–8–6–, and starting with 4 the last two digits are periodic with period 20. These patterns are generally true of any power, with respect to any [base](https://en.wikipedia.org/wiki/Radix "Radix"). The pattern continues where each pattern has starting point 2 <sup><i>k</i></sup>, and the period is the [multiplicative order](https://en.wikipedia.org/wiki/Multiplicative_order "Multiplicative order") of 2 modulo 5 <sup><i>k</i></sup>, which is *φ* (5 <sup><i>k</i></sup>) = 4 × 5 <sup><i>k</i> −1</sup> (see *[Multiplicative group of integers modulo n](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n")*).

## Powers of 1024

(sequence [A140300](https://oeis.org/A140300 "oeis:A140300") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

The first few powers of 2 <sup>10</sup> are slightly larger than those same powers of 1000 (10 <sup>3</sup>). The first 11 powers of 2 <sup>10</sup> values are listed below:

| 2 <sup>0</sup> | \= | 1 | \= 1000 <sup>0</sup> | (0% deviation) |
| --- | --- | --- | --- | --- |
| 2 <sup>10</sup> | \= | 1024 | ≈ 1000 <sup>1</sup> | (2.4% deviation) |
| 2 <sup>20</sup> | \= | 1048576 | ≈ 1000 <sup>2</sup> | (4.9% deviation) |
| 2 <sup>30</sup> | \= | 1073741824 | ≈ 1000 <sup>3</sup> | (7.4% deviation) |
| 2 <sup>40</sup> | \= | 1099511627776 | ≈ 1000 <sup>4</sup> | (10.0% deviation) |
| 2 <sup>50</sup> | \= | 1125899906842624 | ≈ 1000 <sup>5</sup> | (12.6% deviation) |
| 2 <sup>60</sup> | \= | 1152921504606846976 | ≈ 1000 <sup>6</sup> | (15.3% deviation) |
| 2 <sup>70</sup> | \= | 1180591620717411303424 | ≈ 1000 <sup>7</sup> | (18.1% deviation) |
| 2 <sup>80</sup> | \= | 1208925819614629174706176 | ≈ 1000 <sup>8</sup> | (20.9% deviation) |
| 2 <sup>90</sup> | \= | 1237940039285380274899124224 | ≈ 1000 <sup>9</sup> | (23.8% deviation) |
| 2 <sup>100</sup> | \= | 1267650600228229401496703205376 | ≈ 1000 <sup>10</sup> | (26.8% deviation) |

It takes approximately 17 powers of 1024 to reach 50% deviation and approximately 29 powers of 1024 to reach 100% deviation of the same powers of 1000.[^3] Also see *[Binary prefixes](https://en.wikipedia.org/wiki/Binary_prefixes "Binary prefixes")* and *[IEEE 1541-2002](https://en.wikipedia.org/wiki/IEEE_1541-2002 "IEEE 1541-2002")*.

## Powers of two whose exponents are powers of two

Because data (specifically integers) and the addresses of data are stored using the same hardware, and the data is stored in one or more octets (2 <sup>3</sup>), [double exponentials](https://en.wikipedia.org/wiki/Double_exponential_function "Double exponential function") of two are common in computing. The first 21 of them are:

| n   | 2 <sup><i>n</i></sup> | 2 <sup>2 <sup><i>n</i></sup></sup> (sequence [A001146](https://oeis.org/A001146 "oeis:A001146") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")) | digits |
| --- | --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 0   | 1                     | [2](https://en.wikipedia.org/wiki/2_(number) "2 (number)")                                                                                                                                                                          | 1      |
| 1   | 2                     | [4](https://en.wikipedia.org/wiki/4_(number) "4 (number)")                                                                                                                                                                          | 1      |
| 2   | 4                     | [16](https://en.wikipedia.org/wiki/16_(number) "16 (number)")                                                                                                                                                                       | 2      |
| 3   | 8                     | [256](https://en.wikipedia.org/wiki/256_(number) "256 (number)")                                                                                                                                                                    | 3      |
| 4   | 16                    | [65536](https://en.wikipedia.org/wiki/65536_(number) "65536 (number)")                                                                                                                                                              | 5      |
| 5   | 32                    | 4294967296                                                                                                                                                                                                                          | 10     |
| 6   | 64                    | 18446744073709551616                                                                                                                                                                                                                | 20     |
| 7   | 128                   | 340282366920938463463374607431768211456                                                                                                                                                                                             | 39     |
| 8   | 256                   | 115792089237316195423570...039457584007913129639936                                                                                                                                                                                 | 78     |
| 9   | 512                   | 134078079299425970995740...946569946433649006084096                                                                                                                                                                                 | 155    |
| 10  | 1024                  | 179769313486231590772930...304835356329624224137216                                                                                                                                                                                 | 309    |
| 11  | 2048                  | 323170060713110073007148...193555853611059596230656                                                                                                                                                                                 | 617    |
| 12  | 4096                  | 104438888141315250669175...243804708340403154190336                                                                                                                                                                                 | 1234   |
| 13  | 8192                  | 109074813561941592946298...997186505665475715792896                                                                                                                                                                                 | 2467   |
| 14  | 16384                 | 118973149535723176508575...460447027290669964066816                                                                                                                                                                                 | 4933   |
| 15  | 32768                 | 141546103104495478900155...541122668104633712377856                                                                                                                                                                                 | 9865   |
| 16  | 65536                 | 200352993040684646497907...339445587895905719156736                                                                                                                                                                                 | 19729  |
| 17  | 131072                | 401413218203606303916606...850665812318570934173696                                                                                                                                                                                 | 39457  |
| 18  | 262144                | 161132571748576047361957...753862605349934298300416                                                                                                                                                                                 | 78914  |
| 19  | 524288                | 259637056783100077612659...369814364528226185773056                                                                                                                                                                                 | 157827 |
| 20  | 1048576               | 674114012549907340226906...009289119068940335579136                                                                                                                                                                                 | 315653 |

Also see *[Fermat number](https://en.wikipedia.org/wiki/Fermat_number "Fermat number")*, *[Tetration](https://en.wikipedia.org/wiki/Tetration "Tetration")* and *[Hyperoperation § Lower hyperoperations](https://en.wikipedia.org/wiki/Hyperoperation#Lower_hyperoperations "Hyperoperation")*.

### Last digits for powers of two whose exponents are powers of two

All of these numbers over 4 end with the digit 6. Starting with 16 the last two digits are periodic with period 4, with the cycle 16–56–36–96–, and starting with 16 the last three digits are periodic with period 20. These patterns generally occur with any power, with respect to any [base](https://en.wikipedia.org/wiki/Radix "Radix"). The pattern continues where each pattern has starting point 2 <sup><i>k</i></sup>, and the period is the [multiplicative order](https://en.wikipedia.org/wiki/Multiplicative_order "Multiplicative order") of 2 modulo 5 <sup><i>k</i></sup>, which is *φ* (5 <sup><i>k</i></sup>) = 4 × 5 <sup><i>k</i> −1</sup> (see *[Multiplicative group of integers modulo n](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n")*).

### Facts about powers of two whose exponents are powers of two

In a connection with [nimbers](https://en.wikipedia.org/wiki/Nimber "Nimber"), these numbers are often called *[Fermat](https://en.wikipedia.org/wiki/Pierre_de_Fermat "Pierre de Fermat") 2-powers*.

The numbers ${\displaystyle 2^{2^{n}}}$ form an [irrationality sequence](https://en.wikipedia.org/wiki/Irrationality_sequence "Irrationality sequence"): for every sequence ${\displaystyle x_{i}}$ of [positive integers](https://en.wikipedia.org/wiki/Positive_integer "Positive integer"), the [series](https://en.wikipedia.org/wiki/Series_(mathematics) "Series (mathematics)")

${\displaystyle \sum _{i=0}^{\infty }{\frac {1}{2^{2^{i}}x_{i}}}={\frac {1}{2x_{0}}}+{\frac {1}{4x_{1}}}+{\frac {1}{16x_{2}}}+\cdots }$

converges to an [irrational number](https://en.wikipedia.org/wiki/Irrational_number "Irrational number"). Despite the rapid growth of this sequence, it is the slowest-growing irrationality sequence known.[^4]

### Powers of two whose exponents are powers of two in computer science

Since it is common for computer [data types](https://en.wikipedia.org/wiki/Data_type "Data type") to have a *size* which is a power of two, these numbers count the number of representable *values* of that type. For example, a 32-bit word consisting of 4 bytes can represent 2 <sup>32</sup> distinct values, which can either be regarded as mere bit-patterns, or are more commonly interpreted as the unsigned numbers from 0 to 2 <sup>32</sup> − 1, or as the range of signed numbers between −2 <sup>31</sup> and 2 <sup>31</sup> − 1. For more about representing signed numbers see *[Two's complement](https://en.wikipedia.org/wiki/Two's_complement "Two's complement")*.

## Selected powers of two

2 <sup>2</sup> = 4

The number that is the [square](https://en.wikipedia.org/wiki/Square_number "Square number") of two. Also the first power of two [tetration](https://en.wikipedia.org/wiki/Tetration "Tetration") of two.

2 <sup>8</sup> = 256

The number of values represented by the 8 [bits](https://en.wikipedia.org/wiki/Bit "Bit") in a [byte](https://en.wikipedia.org/wiki/Byte "Byte"), more specifically termed as an [octet](https://en.wikipedia.org/wiki/Octet_(computing) "Octet (computing)"). (The term [byte](https://en.wikipedia.org/wiki/Byte "Byte") is often defined as a [collection of bits](https://en.wikipedia.org/wiki/Bit#Multiple_bits "Bit") rather than the strict definition of an 8-bit quantity, as demonstrated by the term [kilobyte](https://en.wikipedia.org/wiki/Kilobyte "Kilobyte").)

2 <sup>10</sup> = 1024

The binary approximation of the [kilo-](https://en.wikipedia.org/wiki/Kilo- "Kilo-"), or 1000 multiplier, which causes a change of prefix. For example: 1024 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [kilobyte](https://en.wikipedia.org/wiki/Kilobyte#Binary_(1024_bytes) "Kilobyte") [^5] (or [kibibyte](https://en.wikipedia.org/wiki/Kibibyte "Kibibyte")).

2 <sup>12</sup> = 4096

The hardware [page](https://en.wikipedia.org/wiki/Page_(computing) "Page (computing)") size of an [Intel x86](https://en.wikipedia.org/wiki/Intel_x86 "Intel x86") -compatible processor.

2 <sup>15</sup> = 32768

The number of non-negative values for a *signed* 16-bit integer.

2 <sup>16</sup> = 65536

The number of distinct values representable in a single [word](https://en.wikipedia.org/wiki/Word_(data_type) "Word (data type)") on a [16-bit](https://en.wikipedia.org/wiki/16-bit_computing "16-bit computing") processor, such as the original [x86](https://en.wikipedia.org/wiki/X86 "X86") processors.[^6]

The maximum range of a [short integer](https://en.wikipedia.org/wiki/Short_integer "Short integer") variable in the [C#](https://en.wikipedia.org/wiki/C_Sharp_(programming_language) "C Sharp (programming language)"), [Java](https://en.wikipedia.org/wiki/Java_(programming_language) "Java (programming language)"), and [SQL](https://en.wikipedia.org/wiki/SQL "SQL") programming languages. The maximum range of a **Word** or **Smallint** variable in the [Pascal](https://en.wikipedia.org/wiki/Pascal_(programming_language) "Pascal (programming language)") programming language.

The number of [binary relations](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") on a 4-element set.

2 <sup>20</sup> = 1048576

The binary approximation of the [mega-](https://en.wikipedia.org/wiki/Mega- "Mega-"), or 1000000 multiplier, which causes a change of prefix. For example: 1048576 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [megabyte](https://en.wikipedia.org/wiki/Megabyte#Base_2 "Megabyte") [^5] (or [mebibyte](https://en.wikipedia.org/wiki/Mebibyte "Mebibyte")).

2 <sup>24</sup> = 16777216

The number of unique [colors](https://en.wikipedia.org/wiki/Color "Color") that can be displayed in [truecolor](https://en.wikipedia.org/wiki/24-bit_color "24-bit color"), which is used by common [computer monitors](https://en.wikipedia.org/wiki/Computer_monitor "Computer monitor").

This number is the result of using the three-channel [RGB](https://en.wikipedia.org/wiki/RGB "RGB") system, where colors are defined by three values (red, green and blue) independently ranging from 0 (`00`) to 255 (`FF`) inclusive. This gives 8 bits for each channel, or 24 bits in total; for example, pure black is `#000000`, pure white is `#FFFFFF`. The space of all possible colors, 16777216, can be determined by 16 <sup>6</sup> (6 digits with 16 possible values for each), 256 <sup>3</sup> (3 channels with 256 possible values for each), or 2 <sup>24</sup> (24 bits with 2 possible values for each).

The size of the largest unsigned integer or address in computers with [24-bit](https://en.wikipedia.org/wiki/24-bit_computing "24-bit computing") registers or data buses.

2 <sup>30</sup> = 1073741824

The binary approximation of the [giga-](https://en.wikipedia.org/wiki/Giga- "Giga-"), or 1000000000 multiplier, which causes a change of prefix. For example, 1073741824 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [gigabyte](https://en.wikipedia.org/wiki/Gigabyte#Base_2_(binary) "Gigabyte") [^5] (or [gibibyte](https://en.wikipedia.org/wiki/Gibibyte "Gibibyte")).

2 <sup>31</sup> = 2147483648

The number of non-negative values for a *signed* 32-bit integer. Since [Unix time](https://en.wikipedia.org/wiki/Unix_time "Unix time") is measured in seconds since January 1, 1970, it will run out at 2147483647 seconds or 03:14:07 UTC on Tuesday, 19 January 2038 on 32-bit computers running Unix, a problem known as the [year 2038 problem](https://en.wikipedia.org/wiki/Year_2038_problem "Year 2038 problem").

2 <sup>32</sup> = 4294967296

The number of distinct values representable in a single [word](https://en.wikipedia.org/wiki/Word_(data_type) "Word (data type)") on a [32-bit](https://en.wikipedia.org/wiki/32-bit_computing "32-bit computing") processor.[^7] Or, the number of values representable in a [doubleword](https://en.wikipedia.org/wiki/Word_(data_type)#Size_families "Word (data type)") on a [16-bit](https://en.wikipedia.org/wiki/16-bit_computing "16-bit computing") processor, such as the original [x86](https://en.wikipedia.org/wiki/X86 "X86") processors.[^6]

The range of an `int` variable in the [Java](https://en.wikipedia.org/wiki/Java_(programming_language) "Java (programming language)"), [C#](https://en.wikipedia.org/wiki/C_Sharp_(programming_language) "C Sharp (programming language)"), and [SQL](https://en.wikipedia.org/wiki/SQL "SQL") programming languages.

The range of a `Cardinal` or `Integer` variable in the [Pascal](https://en.wikipedia.org/wiki/Pascal_(programming_language) "Pascal (programming language)") programming language.

The minimum range of a [long integer](https://en.wikipedia.org/wiki/Long_integer "Long integer") variable in the [C](https://en.wikipedia.org/wiki/C_(programming_language) "C (programming language)") and [C++](https://en.wikipedia.org/wiki/C++ "C++") programming languages.

The total number of [IP addresses](https://en.wikipedia.org/wiki/IP_address "IP address") under [IPv4](https://en.wikipedia.org/wiki/IPv4 "IPv4"). Although this is a seemingly large number, the number of available 32-bit [IPv4 addresses has been exhausted](https://en.wikipedia.org/wiki/IPv4_address_exhaustion "IPv4 address exhaustion") (but not for [IPv6](https://en.wikipedia.org/wiki/IPv6 "IPv6") addresses).

The number of [binary operations](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") with domain equal to any 4-element set, such as [GF](https://en.wikipedia.org/wiki/Galois_field "Galois field") (4).

2 <sup>40</sup> = 1099511627776

The binary approximation of the [tera-](https://en.wikipedia.org/wiki/Tera- "Tera-"), or 1000000000000 multiplier, which causes a change of prefix. For example, 1099511627776 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [terabyte](https://en.wikipedia.org/wiki/Terabyte "Terabyte") [^5] or tebibyte.

2 <sup>50</sup> = 1125899906842624

The binary approximation of the [peta-](https://en.wikipedia.org/wiki/Peta- "Peta-"), or 1000000000000000 multiplier. 1125899906842624 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [petabyte](https://en.wikipedia.org/wiki/Petabyte "Petabyte") [^5] or pebibyte.

2 <sup>53</sup> = 9007199254740992

The number until which all integer values can exactly be represented in IEEE [double precision floating-point format](https://en.wikipedia.org/wiki/Double_precision_floating-point_format "Double precision floating-point format"). Also the first power of 2 to start with the digit 9 in decimal.

2 <sup>56</sup> = 72057594037927936

The number of different possible keys in the obsolete 56 bit [DES](https://en.wikipedia.org/wiki/Data_Encryption_Standard "Data Encryption Standard") symmetric cipher.

2 <sup>60</sup> = 1152921504606846976

The binary approximation of the [exa-](https://en.wikipedia.org/wiki/Exa- "Exa-"), or 1000000000000000000 multiplier. 1152921504606846976 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [exabyte](https://en.wikipedia.org/wiki/Exabyte "Exabyte") [^5] or exbibyte.

2 <sup>63</sup> = 9223372036854775808

The number of non-negative values for a signed 64-bit integer.

2 <sup>63</sup> − 1, a common maximum value (equivalently the number of positive values) for a signed 64-bit integer in programming languages.

2 <sup>64</sup> = 18446744073709551616

The number of distinct values representable in a single [word](https://en.wikipedia.org/wiki/Word_(data_type) "Word (data type)") on a [64-bit](https://en.wikipedia.org/wiki/64-bit_computing "64-bit computing") processor. Or, the number of values representable in a [doubleword](https://en.wikipedia.org/wiki/Word_(data_type)#Size_families "Word (data type)") on a [32-bit](https://en.wikipedia.org/wiki/32-bit_computing "32-bit computing") processor. Or, the number of values representable in a [quadword](https://en.wikipedia.org/wiki/Word_(data_type)#Size_families "Word (data type)") on a [16-bit](https://en.wikipedia.org/wiki/16-bit_computing "16-bit computing") processor, such as the original [x86](https://en.wikipedia.org/wiki/X86 "X86") processors.[^6]

The range of a [long](https://en.wikipedia.org/wiki/Long_integer "Long integer") variable in the [Java](https://en.wikipedia.org/wiki/Java_(programming_language) "Java (programming language)") and [C#](https://en.wikipedia.org/wiki/C_Sharp_(programming_language) "C Sharp (programming language)") programming languages.

The range of a **Int64** or **QWord** variable in the [Pascal](https://en.wikipedia.org/wiki/Pascal_(programming_language) "Pascal (programming language)") programming language.

The total number of [IPv6 addresses](https://en.wikipedia.org/wiki/IPv6_address "IPv6 address") generally given to a single LAN or subnet.

2 <sup>64</sup> − 1, the number of grains of rice on a chessboard, [according to the old story](https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem "Wheat and chessboard problem"), where the first square contains one grain of rice and each succeeding square twice as many as the previous square. For this reason the number is sometimes known as the "chess number".

2 <sup>64</sup> − 1 is also the number of moves required to complete the legendary 64-disk version of the [Tower of Hanoi](https://en.wikipedia.org/wiki/Tower_of_Hanoi#Origins "Tower of Hanoi").

2 <sup>68</sup> = 295147905179352825856

The first power of 2 to contain all decimal digits. (sequence [A137214](https://oeis.org/A137214 "oeis:A137214") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

2 <sup>70</sup> = 1180591620717411303424

The binary approximation of the [zetta-](https://en.wikipedia.org/wiki/Zetta- "Zetta-"), or 1000000000000000000000 multiplier. 1180591620717411303424 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [zettabyte](https://en.wikipedia.org/wiki/Zettabyte "Zettabyte") [^5] (or [zebibyte](https://en.wikipedia.org/wiki/Zebibyte "Zebibyte")).

2 <sup>80</sup> = 1208925819614629174706176

The binary approximation of the [yotta-](https://en.wikipedia.org/wiki/Yotta- "Yotta-"), or 1000000000000000000000000 multiplier. 1208925819614629174706176 [bytes](https://en.wikipedia.org/wiki/Byte "Byte") = 1 [yottabyte](https://en.wikipedia.org/wiki/Yottabyte "Yottabyte") [^5] (or [yobibyte](https://en.wikipedia.org/wiki/Yobibyte "Yobibyte")).

2 <sup>86</sup> = 77371252455336267181195264

2 <sup>86</sup> is [conjectured](https://en.wikipedia.org/wiki/Conjecture "Conjecture") to be the largest power of two not containing a zero in decimal.[^8]

2 <sup>96</sup> = 79228162514264337593543950336

The total number of [IPv6 addresses](https://en.wikipedia.org/wiki/IPv6_address "IPv6 address") generally given to a [local Internet registry](https://en.wikipedia.org/wiki/Local_Internet_registry "Local Internet registry"). In [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing "Classless Inter-Domain Routing") notation, ISPs are given a */32*, which means that 128 − 32 = 96 bits are available for addresses (as opposed to network designation). Thus, 2 <sup>96</sup> addresses.

2 <sup>108</sup> = 324518553658426726783156020576256

The largest known power of 2 not containing a 9 in decimal. (sequence [A035064](https://oeis.org/A035064 "oeis:A035064") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

2 <sup>126</sup> = 85070591730234615865843651857942052864

The largest known power of 2 not containing a pair of consecutive equal digits. (sequence [A050723](https://oeis.org/A050723 "oeis:A050723") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

2 <sup>128</sup> = 340282366920938463463374607431768211456

The total number of [IP addresses](https://en.wikipedia.org/wiki/IPv6_address "IPv6 address") available under [IPv6](https://en.wikipedia.org/wiki/IPv6 "IPv6"), the number of distinct [universally unique identifiers (UUIDs)](https://en.wikipedia.org/wiki/Universally_unique_identifier "Universally unique identifier"), one [unit in the last place](https://en.wikipedia.org/wiki/Unit_in_the_last_place "Unit in the last place") greater than the maximum number that can fit in a 32-bit IEEE [single-precision floating-point format](https://en.wikipedia.org/wiki/Single-precision_floating-point_format "Single-precision floating-point format"), and the total number of different possible keys in the [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard "Advanced Encryption Standard") 128-bit [key space](https://en.wikipedia.org/wiki/Key_space_(cryptography) "Key space (cryptography)") (symmetric cipher).

2 <sup>168</sup> = 374144419156711147060143317175368453031918731001856

The largest known power of 2 not containing all decimal digits (the digit 2 is missing in this case). (sequence [A137214](https://oeis.org/A137214 "oeis:A137214") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

2 <sup>192</sup> = 6277101735386680763835789423207666416102355444464034512896

The total number of different possible keys in the [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard "Advanced Encryption Standard") 192-bit [key space](https://en.wikipedia.org/wiki/Key_space_(cryptography) "Key space (cryptography)") (symmetric cipher).

2 <sup>229</sup> = 862718293348820473429344482784628181556388621521298319395315527974912

2 <sup>229</sup> is the largest known power of two containing the least number of zeros relative to its power. It is conjectured by Metin Sariyar that every digit 0 to 9 is inclined to appear an equal number of times in the decimal expansion of power of two as the power increases. (sequence [A330024](https://oeis.org/A330024 "oeis:A330024") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

2 <sup>256</sup> = 115792089237316195423570985008687907853269984665640564039457584007913129639936

The total number of different possible keys in the [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard "Advanced Encryption Standard") 256-bit [key space](https://en.wikipedia.org/wiki/Key_space_(cryptography) "Key space (cryptography)") (symmetric cipher).

2 <sup>1024</sup> = 179769313486231590772930...304835356329624224137216 (309 digits)

One unit in the last place greater than the maximum number that can fit in a 64-bit IEEE [double-precision floating-point format](https://en.wikipedia.org/wiki/Double-precision_floating-point_format "Double-precision floating-point format") (hence one unit in the last place greater than the maximum number that can be represented by many programs, for example [Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel "Microsoft Excel")).

2 <sup>16384</sup> = 118973149535723176508575...460447027290669964066816 (4933 digits)

One unit in the last place greater than the maximum number that can fit in a 128-bit IEEE [quadruple-precision floating-point format](https://en.wikipedia.org/wiki/Quadruple-precision_floating-point_format "Quadruple-precision floating-point format") or the 80-bit x86 [extended precision](https://en.wikipedia.org/wiki/Extended_precision "Extended precision") floating-point format

2 <sup>65536</sup> = 200352993040684646497907...339445587895905719156736 (19729 digits)

The fifth iterate of 2 under [tetration](https://en.wikipedia.org/wiki/Tetration "Tetration").

2 <sup>262144</sup> = 161132571748576047361957...753862605349934298300416 (78914 digits)

One unit in the last place greater than the maximum number that can fit in a 256-bit IEEE [octuple-precision floating-point format](https://en.wikipedia.org/wiki/Octuple-precision_floating-point_format "Octuple-precision floating-point format")

2 <sup>136279841</sup> = 881694327503833265553939...665555076706219486871552 (41024320 digits)

One more than the [largest known prime number](https://en.wikipedia.org/wiki/Largest_known_prime_number "Largest known prime number") as of October 2024.[^9]

2 <sup>8589934592</sup> = 963035013392041301421370...499373822575361336016896 (2585827973 digits)

One less than the smallest [Fermat number](https://en.wikipedia.org/wiki/Fermat_number "Fermat number") whose primality is unknown as of 2026.[^10]

2 <sup>713739807325663489766475852620783120641</sup> = 414533118748612868176806...555801394430921043607552 (214857091104455254035802532723729912718 digits)

Smallest number of digits for which the *O* (*n* log *n*) [multiplication algorithm](https://en.wikipedia.org/wiki/Multiplication_algorithm "Multiplication algorithm") of Harvey and van der Hoeven (2019) [^11] is faster than the [Schönhage–Strassen algorithm](https://en.wikipedia.org/wiki/Sch%C3%B6nhage%E2%80%93Strassen_algorithm "Schönhage–Strassen algorithm").

2 <sup>2 <sup>65536</sup></sup> =...833548068862693010305614986891826277507437428736 (≈ 6.031226063×10 <sup>19727</sup> digits)

The sixth iterate of 2 under tetration.

2 <sup>2 <sup>18233954</sup></sup> =...575880368045713680680151005454394104213003042816 (≈ 3.733937161×10 <sup>5488966</sup> digits)

One less than the smallest [Fermat number](https://en.wikipedia.org/wiki/Fermat_number "Fermat number") known to be composite as of 2026.[^10]

Mega

Equal to 2 in a pentagon in [Steinhaus–Moser notation](https://en.wikipedia.org/wiki/Steinhaus%E2%80%93Moser_notation "Steinhaus–Moser notation"); it is between ${\displaystyle 10\uparrow \uparrow 257}$ and ${\displaystyle 10\uparrow \uparrow 258}$ in [Knuth's up-arrow notation](https://en.wikipedia.org/wiki/Knuth's_up-arrow_notation "Knuth's up-arrow notation").[^12]

Moser's number

Equal to 2 in a mega-gon in Steinhaus–Moser notation, where mega is as defined above.

## Powers of two in music theory

In [musical notation](https://en.wikipedia.org/wiki/Musical_notation "Musical notation"), all unmodified [note values](https://en.wikipedia.org/wiki/Note_value "Note value") have a duration equal to a [whole note](https://en.wikipedia.org/wiki/Whole_note "Whole note") divided by a power of two; for example a [half note](https://en.wikipedia.org/wiki/Half_note "Half note") (1/2), a [quarter note](https://en.wikipedia.org/wiki/Quarter_note "Quarter note") (1/4), an [eighth note](https://en.wikipedia.org/wiki/Eighth_note "Eighth note") (1/8) and a [sixteenth note](https://en.wikipedia.org/wiki/Sixteenth_note "Sixteenth note") (1/16). [Dotted](https://en.wikipedia.org/wiki/Dotted_note "Dotted note") or otherwise modified notes have other durations. In [time signatures](https://en.wikipedia.org/wiki/Time_signature "Time signature") the lower numeral, the *beat unit*, which can be seen as the [denominator](https://en.wikipedia.org/wiki/Denominator "Denominator") of a fraction, is almost always a power of two.

If the ratio of [frequencies](https://en.wikipedia.org/wiki/Frequency "Frequency") of two pitches is a power of two, then the [interval](https://en.wikipedia.org/wiki/Interval_(music) "Interval (music)") between those pitches is full [octaves](https://en.wikipedia.org/wiki/Octave "Octave"). In this case, the corresponding notes have the same name.

[[power of two]][^13]

## Other properties

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/00/Binomial_expansion_visualisation.svg/330px-Binomial_expansion_visualisation.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

[[power of two]]

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/20/Sum_of_powers_of_two_including_fractions.svg/330px-Sum_of_powers_of_two_including_fractions.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

[[power of two]]

The sum of all n-choose [binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficient "Binomial coefficient") is equal to 2 <sup><i>n</i></sup>. Consider the set of all n-digit binary integers. Its [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") is 2 <sup><i>n</i></sup>. It is also the sums of the cardinalities of certain subsets: the subset of integers with no 1s (consisting of a single number, written as n 0s), the subset with a single 1, the subset with two 1s, and so on up to the subset with n 1s (consisting of the number written as n 1s). Each of these is in turn equal to the binomial coefficient indexed by n and the number of 1s being considered (for example, there are 10-choose-3 binary numbers with ten digits that include exactly three 1s).

[[power of two]]

The number of [vertices](https://en.wikipedia.org/wiki/Vertex_(geometry) "Vertex (geometry)") of an n-dimensional [hypercube](https://en.wikipedia.org/wiki/Hypercube "Hypercube") is 2 <sup><i>n</i></sup>. Similarly, the number of (*n* − 1)-faces of an n-dimensional [cross-polytope](https://en.wikipedia.org/wiki/Cross-polytope "Cross-polytope") is also 2 <sup><i>n</i></sup> and the formula for the number of x-faces an n-dimensional cross-polytope has is ${\displaystyle 2^{x}{\tbinom {n}{x}}.}$

[[power of two]]

The [sum of the reciprocals of the powers of two](https://en.wikipedia.org/wiki/1/2_+_1/4_+_1/8_+_1/16_+_%E2%8B%AF "1/2 + 1/4 + 1/8 + 1/16 + ⋯") is [1](https://en.wikipedia.org/wiki/1_(number) "1 (number)"). The [sum of the reciprocals of the squared powers of two](https://en.wikipedia.org/wiki/1/4_+_1/16_+_1/64_+_1/256_+_%E2%8B%AF "1/4 + 1/16 + 1/64 + 1/256 + ⋯") (powers of four) is 1/3.

The smallest natural power of two whose [decimal representation](https://en.wikipedia.org/wiki/Decimal "Decimal") begins with 7 is [^14]

${\displaystyle 2^{46}=70\ 368\ 744\ 177\ 664.}$

Every power of 2 (excluding 1) can be written as the [sum of four square numbers in 24 ways](https://en.wikipedia.org/wiki/Jacobi's_four-square_theorem "Jacobi's four-square theorem"). The powers of 2 are the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") greater than 1 that can be written as the sum of four square numbers in the fewest ways.

As a real [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial"), *a* <sup><i>n</i></sup> + *b* <sup><i>n</i></sup> is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial"), if and only if *n* is a power of two. (If *n* is odd, then *a* <sup><i>n</i></sup> + *b* <sup><i>n</i></sup> is divisible by *a* + *b*, and if *n* is even but not a power of 2, then *n* can be written as *n* = *mp*, where *m* is odd, and thus ${\displaystyle a^{n}+b^{n}=(a^{p})^{m}+(b^{p})^{m}},$ which is divisible by *a* <sup><i>p</i></sup> + *b* <sup><i>p</i></sup>.) But in the domain of [complex numbers](https://en.wikipedia.org/wiki/Complex_numbers "Complex numbers"), the polynomial ${\displaystyle a^{2n}+b^{2n}}$ (where *n* ≥ 1) can always be factorized as ${\displaystyle a^{2n}+b^{2n}=(a^{n}+b^{n}i)\cdot (a^{n}-b^{n}i)},$ even if *n* is a power of two.

The only known powers of 2 with all digits even are 2 <sup>1</sup> = 2, 2 <sup>2</sup> = 4, 2 <sup>3</sup> = 8, 2 <sup>6</sup> = 64 and 2 <sup>11</sup> = 2048.[^15] The first 3 powers of 2 with all but last digit odd is 2 <sup>4</sup> = 16, 2 <sup>5</sup> = 32 and 2 <sup>9</sup> = 512. The next such power of 2 of form 2 <sup><i>n</i></sup> should have *n* of at least 6 digits. The only powers of 2 with all digits distinct are 2 <sup>0</sup> = 1 to 2 <sup>15</sup> = 32768, 2 <sup>20</sup> = 1048576 and 2 <sup>29</sup> = 536870912.

## Negative powers of two

[Huffman codes](https://en.wikipedia.org/wiki/Huffman_code "Huffman code") deliver optimal [lossless data compression](https://en.wikipedia.org/wiki/Lossless_data_compression "Lossless data compression") when probabilities of the source symbols are all negative powers of two.[^16]

[^1]: Lipschutz, Seymour (1982). *Schaum's Outline of Theory and Problems of Essential Computer Mathematics*. New York: McGraw-Hill. p. 3. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-07-037990-4](https://en.wikipedia.org/wiki/Special:BookSources/0-07-037990-4 "Special:BookSources/0-07-037990-4").

[^2]: Sewell, Michael J. (1997). [*Mathematics Masterclasses*](https://archive.org/details/mathematicsmaste0000unse/page/78). Oxford: Oxford University Press. p. [78](https://archive.org/details/mathematicsmaste0000unse/page/78). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-19-851494-8](https://en.wikipedia.org/wiki/Special:BookSources/0-19-851494-8 "Special:BookSources/0-19-851494-8").

[^3]: ${\displaystyle \log _{1024/1000}1.5\approx 17.1,}$ ${\displaystyle \log _{1024/1000}2\approx 29.2.}$

[^4]: [Guy, Richard K.](https://en.wikipedia.org/wiki/Richard_K._Guy "Richard K. Guy") (2004), "E24 Irrationality sequences", [*Unsolved problems in number theory*](https://books.google.com/books?id=1AP2CEGxTkgC&pg=PA346) (3rd ed.), [Springer-Verlag](https://en.wikipedia.org/wiki/Springer-Verlag "Springer-Verlag"), p. 346, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-387-20860-7](https://en.wikipedia.org/wiki/Special:BookSources/0-387-20860-7 "Special:BookSources/0-387-20860-7"), [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1058.11001](https://zbmath.org/?format=complete&q=an:1058.11001), [archived](https://web.archive.org/web/20160428053544/https://books.google.com/books?id=1AP2CEGxTkgC&pg=PA346) from the original on 2016-04-28

[^5]: Fortner, Brand (1995). "Byte Numbers". *The Data Handbook* (2nd ed.). New York: Springer; TELOS. Ch. 2, § "Kilobytes and Megabytes", p. 25. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4612-2538-6\_3](https://doi.org/10.1007%2F978-1-4612-2538-6_3). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4612-7572-5](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4612-7572-5 "Special:BookSources/978-1-4612-7572-5"). Disk file sizes are often expressed in kilobytes and megabytes. A file may be listed as taking 32 kilobytes, or 32K bytes. This does not mean exactly 32,000 bytes. A kilobyte is defined as 2 <sup>10</sup>, or 1024, bytes. So 32K bytes is actually equal to 32 × 1024, or 32768, bytes. A megabyte is correspondingly defined as 2 <sup>20</sup>, or 1,048,576, bytes. Therefore, 32 megabytes (32M bytes) equals 33554432 bytes. Sammes, Tony; Jenkinson, Brian (2007). "Understanding Information". *Forensic Computing* (2nd ed.). London: Springer. pp. 7–48. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-84628-732-9\_2](https://doi.org/10.1007%2F978-1-84628-732-9_2). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-84628-397-0](https://en.wikipedia.org/wiki/Special:BookSources/978-1-84628-397-0 "Special:BookSources/978-1-84628-397-0"). Today the byte is used as the basic measure of memory size, \[...\]. As computer memory and disk sizes have become very much larger, so the byte has become a comparatively small unit, and various powers of two are now used to qualify it: a kilobyte is 2 <sup>10</sup> = 1024 bytes; a megabyte is 2 <sup>20</sup> = 1048576 bytes; a gigabyte is 2 <sup>30</sup> = 1073741824 bytes; a terabyte is 2 <sup>40</sup> = 1099511627776 bytes; and a petabyte is 2 <sup>50</sup> = 1125899906842624 bytes. This sequence of powers of 2 units continues further with exabyte, zettabyte and yottabyte. Traditionally, computing scientists have always based their memory units on powers of 2 rather than on powers of 10, though this is a matter of some contention within the standards community. \[Footnote: The issue is whether the prefixes kilo, mega, giga etc. should be raised to powers of two as traditionally implemented by the computing fraternity or to powers of ten as decreed by the General Conference of Weights and Measures for SI units. If they were to be changed to powers of ten, kilo would become 10 <sup>3</sup> = 1000 and mega would become 10 <sup>6</sup> = 1000000.\]

[^6]: Though they vary in word size, all x86 processors use the term "word" to mean 16 bits; thus, a 32-bit x86 processor refers to its native wordsize as a dword

[^7]: ["Powers of 2 Table – Vaughn's Summaries"](https://web.archive.org/web/20150812072147/http://www.vaughns-1-pagers.com/computer/powers-of-2.htm). *www.vaughns-1-pagers.com*. Archived from [the original](https://www.vaughns-1-pagers.com/computer/powers-of-2.htm) on August 12, 2015.

[^8]: Weisstein, Eric W. "Zero". From MathWorld. ["Zero"](http://mathworld.wolfram.com/Zero.html). [Archived](https://web.archive.org/web/20130601190920/http://mathworld.wolfram.com/Zero.html) from the original on 2013-06-01. Retrieved 2013-05-29.

[^9]: ["Mersenne Prime Discovery – 2 <sup>136279841</sup> −1 is Prime!"](https://www.mersenne.org/primes/?press=M136279841). *www.mersenne.org*.

[^10]: ["Fermat factoring status"](http://www.prothsearch.com/fermat.html). *www.prothsearch.com*. Retrieved 5 July 2026.

[^11]: Harvey, David; [van der Hoeven, Joris](https://en.wikipedia.org/wiki/Joris_van_der_Hoeven "Joris van der Hoeven") (2021). ["Integer multiplication in time ${\displaystyle O(n\log n)}$ "](https://hal.archives-ouvertes.fr/hal-02070778v2/file/nlogn.pdf) (PDF). *[Annals of Mathematics](https://en.wikipedia.org/wiki/Annals_of_Mathematics "Annals of Mathematics")*. Second Series. **193** (2): 563–617. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4007/annals.2021.193.2.4](https://doi.org/10.4007%2Fannals.2021.193.2.4). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [4224716](https://mathscinet.ams.org/mathscinet-getitem?mr=4224716). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [109934776](https://api.semanticscholar.org/CorpusID:109934776).

[^12]: Hugo Steinhaus, *Mathematical Snapshots*, Oxford University Press 1969 <sup>3</sup>, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0195032675](https://en.wikipedia.org/wiki/Special:BookSources/0195032675 "Special:BookSources/0195032675"), pp. 28-29

[^13]: Manfred Robert Schroeder (2008). [*Number theory in science and communication*](https://books.google.com/books?id=2KV2rfP0yWEC&q=coincidence+circle-of-fifths+1024+7-octaves+%22one+part+in+a+thousand%22&pg=PA27) (2nd ed.). Springer. pp. 26–28. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-540-85297-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-85297-1 "Special:BookSources/978-3-540-85297-1").

[^14]: Paweł Strzelecki (1994). ["O potęgach dwójki (About powers of two)"](http://www.deltami.edu.pl/temat/matematyka/teoria_liczb/2011/03/07/O_potegach_dwojki/) (in Polish). Delta. [Archived](https://web.archive.org/web/20160509191813/http://www.deltami.edu.pl/temat/matematyka/teoria_liczb/2011/03/07/O_potegach_dwojki/) from the original on 2016-05-09.

[^15]: [Sloane, N. J. A.](https://en.wikipedia.org/wiki/Neil_Sloane "Neil Sloane") (ed.). ["Sequence A068994 (Powers of 2 with all even digits)"](https://oeis.org/A068994). *The [On-Line Encyclopedia of Integer Sequences](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")*. OEIS Foundation.

[^16]: [Huffman coding](https://www.sciencedirect.com/topics/mathematics/huffman-code), from: *Fundamental Data Compression*, 2006
