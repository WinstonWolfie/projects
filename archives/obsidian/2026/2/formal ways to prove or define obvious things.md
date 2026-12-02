---
related: "[[Analysis I (Tao).pdf]]"
created: 2026-08-20
---
## 3 is a [[natural number]]

> [!PDF|] [[Analysis I (Tao).pdf#page=30&selection=167,0,190,64|Analysis I (Tao), p.14]]
> > Proposition 2.1.4 3 is a natural number.
> >
> > Proof By Axiom 2.1, 0 is a natural number. By Axiom 2.2, 0++ = 1 is a natural number. By Axiom 2.2 again, 1++ = 2 is a natural number. By Axiom 2.2 again, 2++ = 3 is a natural number. 
> >
> > It may seem that this is enough to describe the natural numbers.
>
>

## 4 is not equal to 0

> [!PDF|] [[Analysis I (Tao).pdf#page=31&selection=28,0,78,1|Analysis I (Tao), p.15]]
> > Proposition 2.1.6 4 is not equal to 0.
> >
> > Don’t laugh! Because of the way we have defined 4—it is the increment of the increment of the increment of the increment of 0—it is not necessarily true a priori that this number is not the same as zero, even if it is “obvious”. (“a priori” is Latin for “beforehand”—it refers to what one already knows or assumes to be true before one begins a proof or argument. The opposite is “a posteriori”—what one knows to be true after the proof or argument is concluded.) Note for instance that in Example 2.1.5, 4 was indeed equal to 0, and that in a standard two-byte computer representation of a natural number, for instance, 65,536 is equal to 0 (using our definition of 65,536 as equal to 0 incremented sixty-five thousand, five hundred and thirty-six times).
> >
> > Proof By definition, 4 = 3++. By Axioms 2.1 and 2.2, 3 is a natural number. Thus by Axiom 2.3, 3++ ≠ 0, i.e., 4 ≠ 0. 
>
>

> [!PDF|] [[Analysis I (Tao).pdf#page=31&selection=13,0,24,1|Analysis I (Tao), p.15]]
> > Axiom 2.3 0 is not the successor of any natural number; i.e., we have n++ ≠ 0 for every natural number n.
>
>

## 6 is not equal to 2

> [!PDF|] [[Analysis I (Tao).pdf#page=32&selection=7,0,44,1|Analysis I (Tao), p.16]]
> > Proposition 2.1.8 6 is not equal to 2.
> >
> > Proof Suppose for sake of contradiction that 6 = 2. Then 5++ = 1++, so by Axiom 2.4 we have 5 = 1, so that 4++ = 0++. By Axiom 2.4 again we then have 4 = 0, which contradicts our previous proposition. 
>
>

> [!PDF|] [[Analysis I (Tao).pdf#page=31&selection=133,0,176,1|Analysis I (Tao), p.15]]
> > Axiom 2.4 Different natural numbers must have different successors; i.e., if n, m are natural numbers and n ≠ m, then n++ ≠ m++. Equivalently,4 if n++ = m++ then we must have n = m.
>
>

> [!PDF|] [[Analysis I (Tao).pdf#page=31&selection=177,0,205,2|Analysis I (Tao), p.15]]
> > 4 This is an example of reformulating an implication using its contrapositive; see Sect. A.2 for more details. In the converse direction, if n = m, then n++ = m++; this is the axiom of substitution (see Sect. A.7) applied to the operation ++.
>
>

## Defining addition

> [!PDF|] [[Analysis I (Tao).pdf#page=36&selection=21,0,153,2|Analysis I (Tao), p.20]]
> > Definition 2.2.1 (Addition of natural numbers). Let m be a natural number. To add zero to m, we define 0 + m := m. Now suppose inductively that we have defined how to add n to m. Then we can add n++ to m by defining (n++) + m := (n + m)++.
> >
> > Thus 0 + m is m, 1 + m = (0++) + m is m++; 2 + m = (1++) + m = (m++) ++; and so forth; for instance we have 2 + 3 = (3++)++ = 4++ = 5.
>
>

## Addition is associative

> [!PDF|] [[Analysis I (Tao).pdf#page=37&selection=573,0,617,1|Analysis I (Tao), p.21]]
> > Proposition 2.2.5 (Addition is associative). For any natural numbers a, b, c, we have (a + b) + c = a + (b + c).
> >
> > Proof See [[Exercise 2.2.1]]. 
>
>

## Defining multiplication

> [!PDF|] [[Analysis I (Tao).pdf#page=40&selection=240,0,342,12|Analysis I (Tao), p.24]]
> > Definition 2.3.1 (Multiplication of natural numbers). Let m be a natural number. To multiply zero to m, we define 0 × m := 0. Now suppose inductively that we have defined how to multiply n to m. Then we can multiply n++ to m by defining (n++) × m := (n × m) + m.
> >
> > Thus for instance 0 × m = 0, 1 × m = 0 + m, 2 × m = 0 + m + m, etc. By induction one can easily verify that the product of two natural numbers is a natural number.
>
>
