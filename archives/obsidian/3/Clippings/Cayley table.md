---
title: "Cayley table"
source: "https://planetmath.org/cayleytable"
author:
published:
created: 2026-09-10
description:
tags:
  - "clippings"
---

A *[Cayley table](http://planetmath.org/cayleytable)* for a group is essentially the “multiplication table” of the group.<sup>1</sup> The columns and rows of the table (or matrix) are labeled with the elements of the group, and the cells represent the result of applying the group operation to the row-th and column-th elements.

Formally, let G $G$ be our group, with operation ∘ $∘$ the group operation. Let C $C$ be the Cayley table for the group, with C(i,j) $C⁢(i,j)$ denoting the element at row i $i$ and column j $j$. Then

|  | C(i,j)=ei∘ej  $$ C \left(i , j\right) = e_{i} \circ e_{j} $$ |  |
| --- | --- | --- |

where ei $e_{i}$ is the i $i$ th element of the group, and ej $e_{j}$ is the j $j$ th element.

Note that for an Abelian group, we have ei∘ej=ej∘ei $e_{i} \circ e_{j} = e_{j} \circ e_{i}$, hence the Cayley table is a symmetric matrix.

All Cayley tables for isomorphic groups are isomorphic (that is, the same, [invariant](http://mathworld.wolfram.com/Invariant.html) of the [labeling](http://planetmath.org/labeledgraph) and [ordering](http://mathworld.wolfram.com/Ordering.html) of group elements).

## 0.1 Examples.

- The Cayley table for Z4 $\mathbb{Z}_{4}$, the group of [integers](http://mathworld.wolfram.com/Integer.html) modulo 4 (under [addition](http://planetmath.org/addition)), would be
	|  | ⎛⎜ ⎜ ⎜ ⎜⎝\[0\]\[1\]\[2\]\[3\]\[0\]\[0\]\[1\]\[2\]\[3\]\[1\]\[1\]\[2\]\[3\]\[0\]\[2\]\[2\]\[3\]\[0\]\[1\]\[3\]\[3\]\[0\]\[1\]\[2\]⎞⎟ ⎟ ⎟ ⎟⎠  $$ \begin{pmatrix} \circ & \left[0\right] & \left[1\right] & \left[2\right] & \left[3\right] \\ \left[0\right] & \left[0\right] & \left[1\right] & \left[2\right] & \left[3\right] \\ \left[1\right] & \left[1\right] & \left[2\right] & \left[3\right] & \left[0\right] \\ \left[2\right] & \left[2\right] & \left[3\right] & \left[0\right] & \left[1\right] \\ \left[3\right] & \left[3\right] & \left[0\right] & \left[1\right] & \left[2\right] \end{pmatrix} $$ |  |
	| --- | --- | --- |
- The Cayley table for S3 $S_{3}$, the permutation group of order 3, is
	|  | ⎛⎜ ⎜ ⎜ ⎜ ⎜ ⎜ ⎜⎝(1)(123)(132)(12)(13)(23)(1)(1)(123)(132)(12)(13)(23)(123)(123)(132)(1)(13)(23)(12)(132)(132)(1)(123)(23)(12)(13)(12)(12)(23)(13)(1)(132)(123)(13)(13)(12)(23)(123)(1)(132)(23)(23)(13)(12)(132)(123)(1)⎞⎟ ⎟ ⎟ ⎟ ⎟ ⎟ ⎟⎠  [[Cayley table of S3]] |  |
	| --- | --- | --- |

| Title | Cayley table |
| --- | --- |
| Canonical name | CayleyTable |
| Date of creation | 2013-03-22 13:06:44 |
| Last modified on | 2013-03-22 13:06:44 |
| Owner | akrowne (2) |
| Last modified by | akrowne (2) |
| Numerical id | 11 |
| Author | akrowne (2) |
| Entry type | Definition |
| [Classification](http://mathworld.wolfram.com/Classification.html) | msc 20A99 |
| Synonym | Cayley-table |
