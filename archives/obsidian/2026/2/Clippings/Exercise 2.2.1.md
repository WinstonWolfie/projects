---
title: "Exercise 2.2.1"
source: "https://taoanalysis.wordpress.com/2020/03/16/exercise-2-2-1/"
author:
  - "[[Issa Rice]]"
published: 2020-03-16
created: 2026-08-23
description: "Exercise statement Prove Proposition 2.2.5. Proposition 2.2.5 (Addition is associative). For any natural numbers $latex a,b,c,$ we have $latex (a+b)+c = a + (b+c).$ Hints Fix two of the variables and induct on the third. How to think about the exercise This is a simple induction exercise; it just tests your ability to write an…"
tags:
  - "clippings"
---
{% raw %}
## Exercise statement

Prove Proposition 2.2.5.

**Proposition 2.2.5** (Addition is associative)**.** For any natural numbers $a,b,c,$ we have $(a+b)+c = a + (b+c).$

## Hints

1. Fix two of the variables and induct on the third.

## How to think about the exercise

This is a simple induction exercise; it just tests your ability to write an induction proof and make use of the definition of addition. This sort of exercise requires no thinking (once you get the hang of things): at each step, you just do the next obvious thing.

## Model solution

We shall fix $b,c$ and induct on $a.$ For the base case, we want to show $(0+b)+c = 0 + (b+c).$ By definition of addition, $0+b = b,$ so $(0+b)+c = b+c.$ Again by definition of addition, $0 + (b+c) = b+c.$ Thus, $(0+b)+c = 0 + (b+c)$ as required.

Now suppose inductively that $(a+b)+c = a + (b+c).$ We wish to show that $((a{{+}\!{+}})+b)+c = (a{{+}\!{+}}) + (b+c).$ By definition of addition, $((a{{+}\!{+}}) + b) + c = ((a + b){{+}\!{+}}) + c = ((a+b) + c){{+}\!{+}}.$ Similarly, $(a{{+}\!{+}}) + (b+c) = (a + (b+c)){{+}\!{+}};$ by the inductive hypothesis, this is $((a+b)+c){{+}\!{+}}.$ In other words, both $((a{{+}\!{+}}) + b)+c$ and $(a{{+}\!{+}}) + (b+c)$ are equal to $((a+b)+c){{+}\!{+}}.$ This closes the induction.
{% endraw %}
