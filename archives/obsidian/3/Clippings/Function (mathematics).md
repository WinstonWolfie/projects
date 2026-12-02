---
title: "Function (mathematics)"
source: "https://en.wikipedia.org/wiki/Function_(mathematics)"
author:
  - "[[Wikipedia]]"
published: 2003-02-20
created: 2026-08-10
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), a **function** from a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") X to a set Y assigns to each element of X exactly one element of Y.[^9] The set X is called the [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") of the function [^10] and the set Y is called the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") of the function.[^11]

Functions were originally the idealization of how a varying quantity depends on another quantity. For example, the position of a [planet](https://en.wikipedia.org/wiki/Planet "Planet") is a *function* of time. [Historically](https://en.wikipedia.org/wiki/History_of_the_function_concept "History of the function concept"), the concept was elaborated with the [infinitesimal calculus](https://en.wikipedia.org/wiki/Infinitesimal_calculus "Infinitesimal calculus") at the end of the 17th century, and, until the 19th century, the functions that were considered were [differentiable](https://en.wikipedia.org/wiki/Differentiable_function "Differentiable function") (that is, they had a high degree of regularity). The concept of a function was formalized at the end of the 19th century in terms of [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), and this greatly increased the possible applications of the concept.

A function is often denoted by a letter such as f, g or h. The value of a function f at an element x of its domain (that is, the element of the codomain that is associated with x) is denoted by *f* (*x*); for example, the value of f at *x* = 4 is denoted by *f* (4). Commonly, a specific function is defined by means of an [expression](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)") depending on x, such as ${\displaystyle f(x)=x^{2}+1;}$ in this case, some computation, called [function evaluation](https://en.wikipedia.org/wiki/Function_evaluation "Function evaluation"), may be needed for deducing the value of the function at a particular value; for example, if ${\displaystyle f(x)=x^{2}+1,}$ then ${\displaystyle f(4)=4^{2}+1=17.}$

Given its domain and its codomain, a function is uniquely represented by the set of all [pairs](https://en.wikipedia.org/wiki/Pair_(mathematics) "Pair (mathematics)") (*x*, *f*  (*x*)), called the *[graph of the function](https://en.wikipedia.org/wiki/Graph_of_a_function "Graph of a function")*, a popular means of illustrating the function.[^1] [^12] When the domain and the codomain are sets of real numbers, each such pair may be thought of as the [Cartesian coordinates](https://en.wikipedia.org/wiki/Cartesian_coordinates "Cartesian coordinates") of a point in the plane.

Functions are widely used in [science](https://en.wikipedia.org/wiki/Science "Science"), [engineering](https://en.wikipedia.org/wiki/Engineering "Engineering"), and in most fields of mathematics. It has been said that functions are "the central objects of investigation" in most fields of mathematics.[^13]

The concept of a function has evolved significantly over centuries, from its informal origins in ancient mathematics to its formalization in the 19th century. See [History of the function concept](https://en.wikipedia.org/wiki/History_of_the_function_concept "History of the function concept") for details.

## Definition

![](https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Function_machine2.svg/250px-Function_machine2.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Schematic depiction of a function described metaphorically as a "machine" or " black box " that for each input yields a corresponding output

![](https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/Example_Function.png/250px-Example_Function.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The red curve is the graph of a function, because any vertical line has exactly one crossing point with the curve.

A **function** f from a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") X to a set Y is an assignment of one element of Y to each element of X. The set X is called the [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") of the function and the set Y is called the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") of the function.

If the element y in Y is assigned to x in X by the function f, one says that f *maps* x to y, and this is commonly written ${\displaystyle y=f(x).}$ In this notation, x is the *[argument](https://en.wikipedia.org/wiki/Argument_of_a_function "Argument of a function")* or *[variable](https://en.wikipedia.org/wiki/Variable_(mathematics) "Variable (mathematics)")* of the function.

A specific element x of X is a *value of the variable*, and the corresponding element of Y is the *value of the function* at x, or the [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of x under the function. The *image of a function*, sometimes called its [range](https://en.wikipedia.org/wiki/Range_of_a_function "Range of a function"), is the set of the images of all elements in the domain.[^14] [^15] [^16] [^17]

A function f, its domain X, and its codomain Y are often specified by the notation ${\displaystyle f:X\to Y.}$ One may write ${\displaystyle x\mapsto y}$ instead of ${\displaystyle y=f(x)}$, where the symbol ${\displaystyle \mapsto }$ (read ' [maps to](https://en.wikipedia.org/wiki/Maps_to "Maps to") ') is used to specify where a particular element x in the domain is mapped to by f. This allows the definition of a function without naming. For example, the [square function](https://en.wikipedia.org/wiki/Square_function "Square function") is the function ${\displaystyle x\mapsto x^{2}.}$

The domain and codomain are not always explicitly given when a function is defined. In particular, it is common that one might only know, without some (possibly difficult) computation, that the domain of a specific function is contained in a larger set. For example, if ${\displaystyle f:\mathbb {R} \to \mathbb {R} }$ is a [real function](https://en.wikipedia.org/wiki/Real_function "Real function"), the determination of the domain of the function ${\displaystyle x\mapsto 1/f(x)}$ requires knowing the [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of f. This is one of the reasons for which, in [mathematical analysis](https://en.wikipedia.org/wiki/Mathematical_analysis "Mathematical analysis"), "a function from X to Y " may refer to a function having a proper subset of X as a domain.[^2] For example, a "function from the reals to the reals" may refer to a [real-valued](https://en.wikipedia.org/wiki/Real-valued_function "Real-valued function") function of a [real variable](https://en.wikipedia.org/wiki/Function_of_a_real_variable "Function of a real variable") whose domain is a proper subset of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"), typically a subset that contains a non-empty [open interval](https://en.wikipedia.org/wiki/Open_interval "Open interval"). Such a function is then called a [partial function](https://en.wikipedia.org/wiki/Partial_function "Partial function").

A function f on a set S means a function from the domain S, without specifying a codomain. However, some authors use it as shorthand for saying that the function is *f*: *S* → *S*.

### Formal definition

![](https://upload.wikimedia.org/wikipedia/commons/thumb/8/83/Injection_keine_Injektion_2a.svg/250px-Injection_keine_Injektion_2a.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Diagram of a function

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/bd/Injection_keine_Injektion_1.svg/250px-Injection_keine_Injektion_1.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Diagram of a relation that is not a function. One reason is that 2 is the first element in more than one ordered pair. Another reason is that neither 3 nor 4 are the first element (input) of any ordered pair.

The above definition of a function is essentially that of the founders of [calculus](https://en.wikipedia.org/wiki/Calculus "Calculus"), [Leibniz](https://en.wikipedia.org/wiki/Leibniz "Leibniz"), [Newton](https://en.wikipedia.org/wiki/Isaac_Newton "Isaac Newton") and [Euler](https://en.wikipedia.org/wiki/Euler "Euler"). However, it cannot be [formalized](https://en.wikipedia.org/wiki/Formal_proof "Formal proof"), since there is no mathematical definition of an "assignment". It is only at the end of the 19th century that the first formal definition of a function could be provided, in terms of [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"). This set-theoretic definition is based on the fact that a function establishes a *relation* between the elements of the domain and some (possibly all) elements of the codomain. Mathematically, a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") between two sets *X* and *Y* is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of the set of all [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair") ${\displaystyle (x,y)}$ such that ${\displaystyle x\in X}$ and ${\displaystyle y\in Y.}$ The set of all these pairs is called the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") of *X* and *Y* and denoted ${\displaystyle X\times Y.}$ Thus, the above definition may be formalized as follows.

A *function* with domain *X* and codomain *Y* is a binary relation R between *X* and *Y* that satisfies the two following conditions:[^18]

- For every ${\displaystyle x}$ in ${\displaystyle X}$ there exists ${\displaystyle y}$ in ${\displaystyle Y}$ such that ${\displaystyle (x,y)\in R.}$
- If ${\displaystyle (x,y)\in R}$ and ${\displaystyle (x,z)\in R,}$ then ${\displaystyle y=z.}$

This definition may be rewritten more formally, without referring explicitly to the concept of a relation, but using more notation (including [set-builder notation](https://en.wikipedia.org/wiki/Set-builder_notation "Set-builder notation")):

A function is formed by three sets (often as an ordered triple), the *domain* ${\displaystyle X,}$ the *codomain* ${\displaystyle Y,}$ and the *graph* ${\displaystyle R}$ that satisfy the three following conditions.

- ${\displaystyle R\subseteq \{(x,y)\mid x\in X,y\in Y\}}$
- ${\displaystyle \forall x\in X,\exists y\in Y,\left(x,y\right)\in R\qquad }$
- ${\displaystyle (x,y)\in R\land (x,z)\in R\implies y=z\qquad }$

A relation satisfying these conditions is called a [functional relation](https://en.wikipedia.org/wiki/Binary_relation#Types_of_binary_relations "Binary relation").

The more usual terminology and notation can be derived from this formal definition as follows. Let ⁠ ${\displaystyle f}$ ⁠ be a function defined by a functional relation ⁠ ${\displaystyle R}$ ⁠. For every ⁠ ${\displaystyle x}$ ⁠ in the domain of ⁠ ${\displaystyle f}$ ⁠, the unique element of the codomain that is related to ⁠ ${\displaystyle x}$ ⁠ is denoted ⁠ ${\displaystyle f(x)}$ ⁠. If ⁠ ${\displaystyle y}$ ⁠ is this element, one writes commonly ⁠ ${\displaystyle y=f(x)}$ ⁠ instead of ⁠ ${\displaystyle (x,y)\in R\,}$ ⁠ or ⁠ ${\displaystyle xRy}$ ⁠, and one says that "⁠ ${\displaystyle f}$ ⁠ maps ⁠ ${\displaystyle x}$ ⁠ to ⁠ ${\displaystyle y}$ ⁠", "⁠ ${\displaystyle y}$ ⁠ is the image by ⁠ ${\displaystyle f}$ ⁠ of ⁠ ${\displaystyle x}$ ⁠", or "the application of ⁠ ${\displaystyle f}$ ⁠ on ⁠ ${\displaystyle x}$ ⁠ gives ⁠ ${\displaystyle y}$ ⁠", etc.

### Partial functions

Partial functions are defined similarly to ordinary functions, with the "total" condition removed. That is, a *partial function* from X to Y is a binary relation R between X and Y such that, for every ${\displaystyle x\in X,}$ there is *at most one* y in Y such that ${\displaystyle (x,y)\in R.}$

Using functional notation, this means that, given ${\displaystyle x\in X,}$ either ${\displaystyle f(x)}$ is in Y, or it is undefined.

The set of the elements of X such that ${\displaystyle f(x)}$ is defined and belongs to Y is called the *domain of definition* of the function. A partial function from X to Y is thus an ordinary function that has as its domain a subset of X called the domain of definition of the function. If the domain of definition equals X, one often says that the partial function is a *total function*.

In several areas of mathematics, the term "function" refers to partial functions rather than to ordinary (total) functions. This is typically the case when functions may be specified in a way that makes difficult or even impossible to determine their domain.

In [calculus](https://en.wikipedia.org/wiki/Calculus "Calculus"), a *real-valued function of a real variable* or *[real function](https://en.wikipedia.org/wiki/Real_function "Real function")* is a partial function from the set ${\displaystyle \mathbb {R} }$ of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") to itself. Given a real function ${\displaystyle f:x\mapsto f(x)}$ its [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") ${\displaystyle x\mapsto 1/f(x)}$ is also a real function. The determination of the domain of definition of a multiplicative inverse of a (partial) function amounts to compute the [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of the function, the values where the function is defined but not its multiplicative inverse.

Similarly, a *[function of a complex variable](https://en.wikipedia.org/wiki/Function_of_a_complex_variable "Function of a complex variable")* is generally a partial function whose domain of definition is a subset of the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") ${\displaystyle \mathbb {C} }$. The difficulty of determining the domain of definition of a [complex function](https://en.wikipedia.org/wiki/Complex_function "Complex function") is illustrated by the multiplicative inverse of the [Riemann zeta function](https://en.wikipedia.org/wiki/Riemann_zeta_function "Riemann zeta function"): the determination of the domain of definition of the function ${\displaystyle z\mapsto 1/\zeta (z)}$ is more or less equivalent to the proof or disproof of one of the major open problems in mathematics, the [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis "Riemann hypothesis").

In [computability theory](https://en.wikipedia.org/wiki/Computability_theory "Computability theory"), a [general recursive function](https://en.wikipedia.org/wiki/General_recursive_function "General recursive function") is a partial function from the integers to the integers whose values can be computed by an [algorithm](https://en.wikipedia.org/wiki/Algorithm "Algorithm") (roughly speaking). The domain of definition of such a function is the set of inputs for which the algorithm does not run forever. A fundamental theorem of computability theory is that there cannot exist an algorithm that takes an arbitrary general recursive function as input and tests whether 0 belongs to its domain of definition (see [Halting problem](https://en.wikipedia.org/wiki/Halting_problem "Halting problem")).

### Multivariate functions

![](https://upload.wikimedia.org/wikipedia/commons/thumb/7/79/Binary_operations_as_black_box.svg/250px-Binary_operations_as_black_box.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

A binary operation is a typical example of a bivariate function which assigns to each pair {\\displaystyle (x,y)} the result {\\displaystyle x\\circ y}.

A **multivariate function**, **multivariable function**, or **function of several variables** is a function that depends on several arguments. Such functions are commonly encountered. For example, the position of a car on a road is a function of the time travelled and its average speed.

Formally, a function of n variables is a function whose domain is a set of n-tuples.[^3] For example, multiplication of [integers](https://en.wikipedia.org/wiki/Integer "Integer") is a function of two variables, or **bivariate function**, whose domain is the set of all [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pairs "Ordered pairs") (2-tuples) of integers, and whose codomain is the set of integers. The same is true for every [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation"). The graph of a bivariate surface over a two-dimensional real domain may be interpreted as defining a [parametric surface](https://en.wikipedia.org/wiki/Surface_(mathematics)#Graph_of_a_bivariate_function "Surface (mathematics)"), as used in, e.g., [bivariate interpolation](https://en.wikipedia.org/wiki/Bivariate_interpolation "Bivariate interpolation").

Commonly, an n-tuple is denoted enclosed between parentheses, such as in ${\displaystyle (1,2,\ldots ,n).}$ When using [functional notation](https://en.wikipedia.org/wiki/Functional_notation "Functional notation"), one usually omits the parentheses surrounding tuples, writing ${\displaystyle f(x_{1},\ldots ,x_{n})}$ instead of ${\displaystyle f((x_{1},\ldots ,x_{n})).}$

Given n sets ${\displaystyle X_{1},\ldots ,X_{n},}$ the set of all n-tuples ${\displaystyle (x_{1},\ldots ,x_{n})}$ such that ${\displaystyle x_{1}\in X_{1},\ldots ,x_{n}\in X_{n}}$ is called the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") of ${\displaystyle X_{1},\ldots ,X_{n},}$ and denoted ${\displaystyle X_{1}\times \cdots \times X_{n}.}$

Therefore, a multivariate function is a function that has a Cartesian product or a [proper subset](https://en.wikipedia.org/wiki/Proper_subset "Proper subset") of a Cartesian product as a domain.

$$
{\displaystyle f:U\to Y,}
$$

where the domain U has the form

$$
{\displaystyle U\subseteq X_{1}\times \cdots \times X_{n}.}
$$

If all the ${\displaystyle X_{i}}$ are equal to the set ${\displaystyle \mathbb {R} }$ of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") or to the set ${\displaystyle \mathbb {C} }$ of the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), one talks respectively of a [function of several real variables](https://en.wikipedia.org/wiki/Function_of_several_real_variables "Function of several real variables") or of a [function of several complex variables](https://en.wikipedia.org/wiki/Function_of_several_complex_variables "Function of several complex variables").

## Notation

There are various standard ways for denoting functions. The most commonly used notation is functional notation, which is the first notation described below.

### Functional notation

The functional notation requires that a name be given to the function, which, in the case of an unspecified function is often the letter f. Then, the application of the function to an argument is denoted by its name followed by its argument (or, in the case of a multivariate functions, its arguments) enclosed between parentheses, such as in

$$
{\displaystyle f(x),\quad \sin(3),\quad {\text{or}}\quad f(x^{2}+1).}
$$

The argument between the parentheses may be a [variable](https://en.wikipedia.org/wiki/Variable_(mathematics) "Variable (mathematics)"), often x, that represents an arbitrary element of the domain of the function, a specific element of the domain (3 in the above example), or an [expression](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)") that can be evaluated to an element of the domain (${\displaystyle x^{2}+1}$ in the above example). The use of an unspecified variable between parentheses is useful for defining a function explicitly such as in "let ${\displaystyle f(x)=\sin(x^{2}+1)}$ ".

When the symbol denoting the function consists of several characters and no ambiguity may arise, the parentheses of functional notation might be omitted. For example, it is common to write sin *x* instead of sin(*x*).

Functional notation was first used by [Leonhard Euler](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler") in 1734.[^19] Some widely used functions are represented by a symbol consisting of several letters (usually two or three, generally an abbreviation of their name). In this case, a [roman type](https://en.wikipedia.org/wiki/Roman_type "Roman type") is customarily used instead, such as "sin" for the [sine function](https://en.wikipedia.org/wiki/Sine_function "Sine function"), in contrast to italic font for single-letter symbols.

The functional notation is often used colloquially for referring to a function and simultaneously naming its argument, such as in "let ${\displaystyle f(x)}$ be a function". This is an [abuse of notation](https://en.wikipedia.org/wiki/Abuse_of_notation "Abuse of notation") that is useful for a simpler formulation.

### Arrow notation

Arrow notation defines the rule of a function inline, without requiring a name to be given to the function. It uses the ↦ arrow symbol, read as " [maps to](https://en.wikipedia.org/wiki/Maps_to "Maps to") ". For example, ${\displaystyle x\mapsto x+1}$ is the function which takes a real number as input and outputs that number plus 1. Again, a domain and codomain of ${\displaystyle \mathbb {R} }$ is implied.

The domain and codomain can also be explicitly stated, for example:

$$
{\displaystyle {\begin{aligned}\operatorname {sqr} \colon \mathbb {Z} &\to \mathbb {Z} \\x&\mapsto x^{2}.\end{aligned}}}
$$

This defines a function sqr from the integers to the integers that returns the square of its input.

As a common application of the arrow notation, suppose ${\displaystyle f:X\times X\to Y;\;(x,t)\mapsto f(x,t)}$ is a function in two variables, and we want to refer to a [partially applied function](https://en.wikipedia.org/wiki/Partial_application "Partial application") ${\displaystyle X\to Y}$ produced by fixing the second argument to the value *t* <sub>0</sub> without introducing a new function name. The map in question could be denoted ${\displaystyle x\mapsto f(x,t_{0})}$ using the arrow notation. The expression ${\displaystyle x\mapsto f(x,t_{0})}$ (read: "the map taking x to f of x comma t nought") represents this new function with just one argument, whereas the expression *f* (*x* <sub>0</sub>, *t* <sub>0</sub>) refers to the value of the function f at the point (*x* <sub>0</sub>, *t* <sub>0</sub>).

### Index notation

Index notation may be used instead of functional notation. That is, instead of writing *f*  (*x*), one writes ${\displaystyle f_{x}.}$

This is typically the case for functions whose domain is the set of the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number"). Such a function is called a [sequence](https://en.wikipedia.org/wiki/Sequence_(mathematics) "Sequence (mathematics)"), and, in this case the element ${\displaystyle f_{n}}$ is called the nth element of the sequence.

The index notation can also be used for distinguishing some variables called *[parameters](https://en.wikipedia.org/wiki/Parameter_(mathematics) "Parameter (mathematics)")* from the "true variables". In fact, parameters are specific variables that are considered as being fixed during the study of a problem. For example, the map ${\displaystyle x\mapsto f(x,t)}$ (see above) would be denoted ${\displaystyle f_{t}}$ using index notation, if we define the collection of maps ${\displaystyle f_{t}}$ by the formula ${\displaystyle f_{t}(x)=f(x,t)}$ for all ${\displaystyle x,t\in X}$.

### Placeholder notation

In the notation ${\displaystyle x\mapsto f(x),}$ the symbol x does not represent any value; it is simply a [placeholder](https://en.wikipedia.org/wiki/Placeholder_name "Placeholder name"), meaning that, if x is replaced by any value on the left of the arrow, it should be replaced by the same value on the right of the arrow. Therefore, in the expression to the right of the arrow, x may be replaced by a placeholder symbol, often an [interpunct](https://en.wikipedia.org/wiki/Interpunct "Interpunct") " ⋅ " or a dash "–", and this new expression containing the placeholder symbol may be used as a shorthand for the function itself. As in the case of the arrow notation, this is useful in cases where the function is not given an explicit name like *f* or sin, etc.

For example, ${\displaystyle a(\cdot )^{2}}$ or ${\displaystyle a(-)^{2}}$ may stand for the function ${\displaystyle x\mapsto ax^{2}}$, and ${\textstyle \int _{a}^{\,(\cdot )}f(u)\,du}$ or ${\textstyle \int _{a}^{\,(-)}f(u)\,du}$ may stand for a function defined by an [integral](https://en.wikipedia.org/wiki/Integral "Integral") with variable upper bound: ${\textstyle x\mapsto \int _{a}^{x}f(u)\,du}$.

### Specialized notations

There are other, specialized notations for functions in sub-disciplines of mathematics. For example, in [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") and [functional analysis](https://en.wikipedia.org/wiki/Functional_analysis "Functional analysis"), [linear forms](https://en.wikipedia.org/wiki/Linear_form "Linear form") and the [vectors](https://en.wikipedia.org/wiki/Vector_(mathematics_and_physics) "Vector (mathematics and physics)") they act upon are denoted using a [dual pair](https://en.wikipedia.org/wiki/Dual_pair "Dual pair") to show the underlying [duality](https://en.wikipedia.org/wiki/Duality_(mathematics) "Duality (mathematics)"). This is similar to the use of [bra–ket notation](https://en.wikipedia.org/wiki/Bra%E2%80%93ket_notation "Bra–ket notation") in quantum mechanics. In [logic](https://en.wikipedia.org/wiki/Mathematical_logic "Mathematical logic") and the [theory of computation](https://en.wikipedia.org/wiki/Theory_of_computation "Theory of computation"), the function notation of [lambda calculus](https://en.wikipedia.org/wiki/Lambda_calculus "Lambda calculus") is used to explicitly express the basic notions of function [abstraction](https://en.wikipedia.org/wiki/Abstraction_(computer_science) "Abstraction (computer science)") and [application](https://en.wikipedia.org/wiki/Function_application "Function application"). In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory") and [homological algebra](https://en.wikipedia.org/wiki/Homological_algebra "Homological algebra"), networks of functions are described in terms of how they and their compositions [commute](https://en.wikipedia.org/wiki/Commutative_property "Commutative property") with each other using [commutative diagrams](https://en.wikipedia.org/wiki/Commutative_diagram "Commutative diagram") that extend and generalize the arrow notation for functions described above.

### Functions of more than one variable

In some cases the argument of a function may be an ordered pair of elements taken from some set or sets. For example, a function f can be defined as mapping any pair of real numbers ${\displaystyle (x,y)}$ to the sum of their squares, ${\displaystyle x^{2}+y^{2}}$. Such a function is commonly written as ${\displaystyle f(x,y)=x^{2}+y^{2}}$ and referred to as "a function of two variables". Likewise one can have a function of three or more variables, with notations such as ${\displaystyle f(w,x,y)}$, ${\displaystyle f(w,x,y,z)}$.

## Other terms

[[map, homomorphism and morphism]]

A function may also be called a **map** or a **mapping**, but some authors make a distinction between the term "map" and "function". For example, the term "map" is often reserved for a "function" with some sort of special structure (e.g. [maps of manifolds](https://en.wikipedia.org/wiki/Maps_of_manifolds "Maps of manifolds")). In particular *map* may be used in place of *homomorphism* for the sake of succinctness (e.g., [linear map](https://en.wikipedia.org/wiki/Linear_map "Linear map") or *map from G to H* instead of *[group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") from G to H*). Some authors [^22] reserve the word *mapping* for the case where the structure of the codomain belongs explicitly to the definition of the function.

Some authors, such as [Serge Lang](https://en.wikipedia.org/wiki/Serge_Lang "Serge Lang"),[^21] use "function" only to refer to maps for which the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") is a subset of the [real](https://en.wikipedia.org/wiki/Real_number "Real number") or [complex](https://en.wikipedia.org/wiki/Complex_number "Complex number") numbers, and use the term *mapping* for more general functions.

In the theory of [dynamical systems](https://en.wikipedia.org/wiki/Dynamical_system "Dynamical system"), a map denotes an [evolution function](https://en.wikipedia.org/wiki/Discrete-time_dynamical_system "Discrete-time dynamical system") used to create [discrete dynamical systems](https://en.wikipedia.org/wiki/Dynamical_system#Maps "Dynamical system"). See also [Poincaré map](https://en.wikipedia.org/wiki/Poincar%C3%A9_map "Poincaré map").

Whichever definition of *map* is used, related terms like *[domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function")*, *[codomain](https://en.wikipedia.org/wiki/Codomain "Codomain")*, *[injective](https://en.wikipedia.org/wiki/Injective_function "Injective function")*, *[continuous](https://en.wikipedia.org/wiki/Continuous_function "Continuous function")* have the same meaning as for a function.

## Specifying a function

Given a function ${\displaystyle f}$, by definition, to each element ${\displaystyle x}$ of the domain of the function ${\displaystyle f}$, there is a unique element associated to it, the value ${\displaystyle f(x)}$ of ${\displaystyle f}$ at ${\displaystyle x}$. There are several ways to specify or describe how ${\displaystyle x}$ is related to ${\displaystyle f(x)}$, both explicitly and implicitly. Sometimes, a theorem or an [axiom](https://en.wikipedia.org/wiki/Axiom "Axiom") asserts the existence of a function having some properties, without describing it more precisely. Often, the specification or description is referred to as the definition of the function ${\displaystyle f}$.

### By listing function values

On a finite set a function may be defined by listing the elements of the codomain that are associated to the elements of the domain. For example, if ${\displaystyle A=\{1,2,3\}}$, then one can define a function ${\displaystyle f:A\to \mathbb {R} }$ by ${\displaystyle f(1)=2,f(2)=3,f(3)=4.}$

### By a formula

Functions are often defined by an [expression](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)") that describes a combination of [arithmetic operations](https://en.wikipedia.org/wiki/Arithmetic_operations "Arithmetic operations") and previously defined functions; such a formula allows computing the value of the function from the value of any element of the domain. For example, in the above example, ${\displaystyle f}$ can be defined by the formula ${\displaystyle f(n)=n+1}$, for ${\displaystyle n\in \{1,2,3\}}$.

When a function is defined this way, the determination of its domain is sometimes difficult. If the formula that defines the function contains divisions, the values of the variable for which a denominator is zero must be excluded from the domain; thus, for a complicated function, the determination of the domain passes through the computation of the [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of auxiliary functions. Similarly, if [square roots](https://en.wikipedia.org/wiki/Square_root "Square root") occur in the definition of a function from ${\displaystyle \mathbb {R} }$ to ${\displaystyle \mathbb {R} ,}$ the domain is included in the set of the values of the variable for which the arguments of the square roots are nonnegative.

For example, ${\displaystyle f(x)={\sqrt {1+x^{2}}}}$ defines a function ${\displaystyle f:\mathbb {R} \to \mathbb {R} }$ whose domain is ${\displaystyle \mathbb {R} ,}$ because ${\displaystyle 1+x^{2}}$ is always positive if x is a real number. On the other hand, ${\displaystyle f(x)={\sqrt {1-x^{2}}}}$ defines a function from the reals to the reals whose domain is reduced to the interval \[−1, 1\]. (In old texts, such a domain was called the *domain of definition* of the function.)

Functions can be classified by the nature of formulas that define them:

- A [quadratic function](https://en.wikipedia.org/wiki/Quadratic_function "Quadratic function") is a function that may be written ${\displaystyle f(x)=ax^{2}+bx+c,}$ where *a*, *b*, *c* are [constants](https://en.wikipedia.org/wiki/Constant_(mathematics) "Constant (mathematics)").
- More generally, a [polynomial function](https://en.wikipedia.org/wiki/Polynomial_function "Polynomial function") is a function that can be defined by a formula involving only additions, subtractions, multiplications, and [exponentiation](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation") to nonnegative integer powers. For example, ${\displaystyle f(x)=x^{3}-3x-1}$ and ${\displaystyle f(x)=(x-1)(x^{3}+1)+2x^{2}-1}$ are polynomial functions of ${\displaystyle x}$.
- A [rational function](https://en.wikipedia.org/wiki/Rational_function "Rational function") is the same, with divisions also allowed, such as ${\displaystyle f(x)={\frac {x-1}{x+1}},}$ and ${\displaystyle f(x)={\frac {1}{x+1}}+{\frac {3}{x}}-{\frac {2}{x-1}}.}$
- An [algebraic function](https://en.wikipedia.org/wiki/Algebraic_function "Algebraic function") is the same, with [nth roots](https://en.wikipedia.org/wiki/Nth_root "Nth root") and [roots of polynomials](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") also allowed.
- An [elementary function](https://en.wikipedia.org/wiki/Elementary_function "Elementary function") [^4] is the same, with [logarithms](https://en.wikipedia.org/wiki/Logarithm "Logarithm") and [exponential functions](https://en.wikipedia.org/wiki/Exponential_functions "Exponential functions") allowed.

### Inverse and implicit functions

A function ${\displaystyle f:X\to Y,}$ with domain X and codomain Y, is [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective"), if for every y in Y, there is one and only one element x in X such that *y* = *f* (*x*). In this case, the [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function") of f is the function ${\displaystyle f^{-1}:Y\to X}$ that maps ${\displaystyle y\in Y}$ to the element ${\displaystyle x\in X}$ such that *y* = *f* (*x*). For example, the [natural logarithm](https://en.wikipedia.org/wiki/Natural_logarithm "Natural logarithm") is a bijective function from the positive real numbers to the real numbers. It thus has an inverse, called the [exponential function](https://en.wikipedia.org/wiki/Exponential_function "Exponential function"), that maps the real numbers onto the positive numbers.

If a function ${\displaystyle f:X\to Y}$ is not bijective, it may occur that one can select subsets ${\displaystyle E\subseteq X}$ and ${\displaystyle F\subseteq Y}$ such that the [restriction](https://en.wikipedia.org/wiki/Restriction_of_a_function "Restriction of a function") of f to E is a bijection from E to F, and has thus an inverse. The [inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions "Inverse trigonometric functions") are defined this way. For example, the [cosine function](https://en.wikipedia.org/wiki/Cosine_function "Cosine function") induces, by restriction, a bijection from the [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") \[0, *π*\] onto the interval \[−1, 1\], and its inverse function, called [arccosine](https://en.wikipedia.org/wiki/Arccosine "Arccosine"), maps \[−1, 1\] onto \[0, *π*\]. The other inverse trigonometric functions are defined similarly.

More generally, given a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") R between two sets X and Y, let E be a subset of X such that, for every ${\displaystyle x\in E,}$ there is some ${\displaystyle y\in Y}$ such that *x R y*. If one has a criterion allowing selecting such a y for every ${\displaystyle x\in E,}$ this defines a function ${\displaystyle f:E\to Y,}$ called an [implicit function](https://en.wikipedia.org/wiki/Implicit_function "Implicit function"), because it is implicitly defined by the relation R.

For example, the equation of the [unit circle](https://en.wikipedia.org/wiki/Unit_circle "Unit circle") ${\displaystyle x^{2}+y^{2}=1}$ defines a relation on real numbers. If −1 < *x* < 1 there are two possible values of y, one positive and one negative. For *x* = ± 1, these two values become both equal to 0. Otherwise, there is no possible value of y. This means that the equation defines two implicit functions with domain \[−1, 1\] and respective codomains \[0, +∞) and (−∞, 0\].

In this example, the equation can be solved in y, giving ${\displaystyle y=\pm {\sqrt {1-x^{2}}},}$ but, in more complicated examples, this is impossible. For example, the relation ${\displaystyle y^{5}+y+x=0}$ defines y as an implicit function of x, called the [Bring radical](https://en.wikipedia.org/wiki/Bring_radical "Bring radical"), which has ${\displaystyle \mathbb {R} }$ as domain and range. The Bring radical cannot be expressed in terms of the four arithmetic operations and [nth roots](https://en.wikipedia.org/wiki/Nth_root "Nth root").

The [implicit function theorem](https://en.wikipedia.org/wiki/Implicit_function_theorem "Implicit function theorem") provides mild [differentiability](https://en.wikipedia.org/wiki/Differentiability "Differentiability") conditions for existence and uniqueness of an implicit function in the neighborhood of a point.

### Using differential calculus

Many functions can be defined as the [antiderivative](https://en.wikipedia.org/wiki/Antiderivative "Antiderivative") of another function. This is the case of the [natural logarithm](https://en.wikipedia.org/wiki/Natural_logarithm "Natural logarithm"), which is the antiderivative of 1/ *x* that is 0 for *x* = 1. Another common example is the [error function](https://en.wikipedia.org/wiki/Error_function "Error function").

More generally, many functions, including most [special functions](https://en.wikipedia.org/wiki/Special_function "Special function"), can be defined as solutions of [differential equations](https://en.wikipedia.org/wiki/Differential_equation "Differential equation"). The simplest example is probably the [exponential function](https://en.wikipedia.org/wiki/Exponential_function "Exponential function"), which can be defined as the unique function that is equal to its derivative and takes the value 1 for *x* = 0.

[Power series](https://en.wikipedia.org/wiki/Power_series "Power series") can be used to define functions on the domain in which they converge. For example, the [exponential function](https://en.wikipedia.org/wiki/Exponential_function "Exponential function") is given by ${\textstyle e^{x}=\sum _{n=0}^{\infty }{x^{n} \over n!}}$. However, as the coefficients of a series are quite arbitrary, a function that is the sum of a convergent series is generally defined otherwise, and the sequence of the coefficients is the result of some computation based on another definition. Then, the power series can be used to enlarge the domain of the function. Typically, if a function for a real variable is the sum of its [Taylor series](https://en.wikipedia.org/wiki/Taylor_series "Taylor series") in some interval, this power series allows immediately enlarging the domain to a subset of the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), the [disc of convergence](https://en.wikipedia.org/wiki/Disc_of_convergence "Disc of convergence") of the series. Then [analytic continuation](https://en.wikipedia.org/wiki/Analytic_continuation "Analytic continuation") allows enlarging further the domain for including almost the whole [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane"). This process is the method that is generally used for defining the [logarithm](https://en.wikipedia.org/wiki/Logarithm "Logarithm"), the [exponential](https://en.wikipedia.org/wiki/Exponential_function "Exponential function") and the [trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions "Trigonometric functions") of a complex number.

### By recurrence

Functions whose domain are the nonnegative integers, known as [sequences](https://en.wikipedia.org/wiki/Sequence "Sequence"), are sometimes defined by [recurrence relations](https://en.wikipedia.org/wiki/Recurrence_relation "Recurrence relation").

The [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") function on the nonnegative integers (${\displaystyle n\mapsto n!}$) is a basic example, as it can be defined by the recurrence relation

$$
{\displaystyle n!=n(n-1)!\quad {\text{for}}\quad n>0,}
$$

and the initial condition

$$
{\displaystyle 0!=1.}
$$

## Representing a function

A [graph](https://en.wikipedia.org/wiki/Graph_of_a_function "Graph of a function") is commonly used to give an intuitive picture of a function. As an example of how a graph helps to understand a function, it is easy to see from its graph whether a function is increasing or decreasing. Some functions may also be represented by [bar charts](https://en.wikipedia.org/wiki/Bar_chart "Bar chart").

### Graphs and plots

![](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d1/Motor_vehicle_deaths_in_the_US.svg/250px-Motor_vehicle_deaths_in_the_US.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The function mapping each year to its US motor vehicle death count, shown as a line chart

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/Motor_vehicle_deaths_in_the_US_histogram.svg/250px-Motor_vehicle_deaths_in_the_US_histogram.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The same function, shown as a bar chart

Given a function ${\displaystyle f:X\to Y,}$ its *graph* is, formally, the set

$$
{\displaystyle G=\{(x,f(x))\mid x\in X\}.}
$$

In the frequent case where X and Y are subsets of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") (or may be identified with such subsets, e.g. [intervals](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)")), an element ${\displaystyle (x,y)\in G}$ may be identified with a point having coordinates *x*, *y* in a 2-dimensional coordinate system, e.g. the [Cartesian plane](https://en.wikipedia.org/wiki/Cartesian_plane "Cartesian plane"). Parts of this may create a [plot](https://en.wikipedia.org/wiki/Plot_(graphics) "Plot (graphics)") that represents (parts of) the function. The use of plots is so ubiquitous that they too are called the *graph of the function*. Graphic representations of functions are also possible in other coordinate systems. For example, the graph of the [square function](https://en.wikipedia.org/wiki/Square_function "Square function")

$$
{\displaystyle x\mapsto x^{2},}
$$

consisting of all points with coordinates ${\displaystyle (x,x^{2})}$ for ${\displaystyle x\in \mathbb {R} ,}$ yields, when depicted in Cartesian coordinates, the well known [parabola](https://en.wikipedia.org/wiki/Parabola "Parabola"). If the same quadratic function ${\displaystyle x\mapsto x^{2},}$ with the same formal graph, consisting of pairs of numbers, is plotted instead in [polar coordinates](https://en.wikipedia.org/wiki/Polar_coordinates "Polar coordinates") ${\displaystyle (r,\theta )=(x,x^{2}),}$ the plot obtained is [Fermat's spiral](https://en.wikipedia.org/wiki/Fermat's_spiral "Fermat's spiral").

### Tables

A function can be represented as a table of values. If the domain of a function is finite, then the function can be completely specified in this way. For example, the multiplication function ${\displaystyle f:\{1,\ldots ,5\}^{2}\to \mathbb {R} }$ defined as ${\displaystyle f(x,y)=xy}$ can be represented by the familiar [multiplication table](https://en.wikipedia.org/wiki/Multiplication_table "Multiplication table")

| y  x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 3 | 4 | 5 |
| 2 | 2 | 4 | 6 | 8 | 10 |
| 3 | 3 | 6 | 9 | 12 | 15 |
| 4 | 4 | 8 | 12 | 16 | 20 |
| 5 | 5 | 10 | 15 | 20 | 25 |

On the other hand, if a function's domain is continuous, a table can give the values of the function at specific values of the domain. If an intermediate value is needed, [interpolation](https://en.wikipedia.org/wiki/Interpolation "Interpolation") can be used to estimate the value of the function.[^5] For example, a portion of a table for the sine function might be given as follows, with values rounded to 6 decimal places:

| x | sin *x* |
| --- | --- |
| 1.289 | 0.960557 |
| 1.290 | 0.960835 |
| 1.291 | 0.961112 |
| 1.292 | 0.961387 |
| 1.293 | 0.961662 |

Before the advent of handheld calculators and personal computers, such tables were often compiled and published for functions such as logarithms and trigonometric functions.[^6]

### Bar chart

A bar chart can represent a function whose domain is a finite set, the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number"), or the [integers](https://en.wikipedia.org/wiki/Integer "Integer"). In this case, an element x of the domain is represented by an [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") of the x-axis, and the corresponding value of the function, *f* (*x*), is represented by a [rectangle](https://en.wikipedia.org/wiki/Rectangle "Rectangle") whose base is the interval corresponding to x and whose height is *f* (*x*) (possibly negative, in which case the bar extends below the x-axis).

## General properties

This section describes general properties of functions, that are independent of specific properties of the domain and the codomain.

### Standard functions

There are a number of standard functions that occur frequently:

- For every set X, there is a unique function, called the **empty function**, or **empty map**, from the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") to X. The graph of an empty function is the empty set.[^7] The existence of empty functions is needed both for the coherency of the theory and for avoiding exceptions concerning the empty set in many statements. Under the usual set-theoretic definition of a function as an [ordered triplet](https://en.wikipedia.org/wiki/Tuple "Tuple") (or equivalent ones), there is exactly one empty function for each set, thus the empty function ${\displaystyle \varnothing \to X}$ is not equal to ${\displaystyle \varnothing \to Y}$ if and only if ${\displaystyle X\neq Y}$, although their graphs are both the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set").
- For every set X and every [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set") { *s* }, there is a unique function from X to { *s* }, which maps every element of X to s. This is a surjection (see below) unless X is the empty set.
- Given a function ${\displaystyle f:X\to Y,}$ the *canonical surjection* of f onto its image ${\displaystyle f(X)=\{f(x)\mid x\in X\}}$ is the function from X to *f* (*X*) that maps x to *f* (*x*).
- For every [subset](https://en.wikipedia.org/wiki/Subset "Subset") A of a set X, the [inclusion map](https://en.wikipedia.org/wiki/Inclusion_map "Inclusion map") of A into X is the injective (see below) function that maps every element of A to itself.
- The [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function") on a set X, often denoted by id <sub><i>X</i></sub>, is the inclusion of X into itself.

### Function composition

Given two functions ${\displaystyle f:X\to Y}$ and ${\displaystyle g:Y\to Z}$ such that the domain of g is the codomain of f, their *composition* is the function ${\displaystyle g\circ f:X\rightarrow Z}$ defined by

$$
{\displaystyle (g\circ f)(x)=g(f(x)).}
$$

That is, the value of ${\displaystyle g\circ f}$ is obtained by first applying *f* to *x* to obtain *y* = *f* (*x*) and then applying *g* to the result y to obtain *g* (*y*) = *g* (*f* (*x*)). In this notation, the function that is applied first is always written on the right.

The composition ${\displaystyle g\circ f}$ is an [operation](https://en.wikipedia.org/wiki/Operation_(mathematics) "Operation (mathematics)") on functions that is defined only if the codomain of the first function is the domain of the second one. Even when both ${\displaystyle g\circ f}$ and ${\displaystyle f\circ g}$ satisfy these conditions, the composition is not necessarily [commutative](https://en.wikipedia.org/wiki/Commutative_property "Commutative property"), that is, the functions ${\displaystyle g\circ f}$ and ${\displaystyle f\circ g}$ need not be equal, and may deliver different values for the same argument. For example, let *f* (*x*) = *x* <sup>2</sup> and *g* (*x*) = *x* + 1, then ${\displaystyle g(f(x))=x^{2}+1}$ and ${\displaystyle f(g(x))=(x+1)^{2}}$ agree just for ${\displaystyle x=0.}$

The function composition is [associative](https://en.wikipedia.org/wiki/Associative_property "Associative property") in the sense that, if one of ${\displaystyle (h\circ g)\circ f}$ and ${\displaystyle h\circ (g\circ f)}$ is defined, then the other is also defined, and they are equal, that is, ${\displaystyle (h\circ g)\circ f=h\circ (g\circ f).}$ Therefore, it is usual to just write ${\displaystyle h\circ g\circ f.}$

The [identity functions](https://en.wikipedia.org/wiki/Identity_function "Identity function") ${\displaystyle \operatorname {id} _{X}}$ and ${\displaystyle \operatorname {id} _{Y}}$ are respectively a [right identity](https://en.wikipedia.org/wiki/Right_identity "Right identity") and a [left identity](https://en.wikipedia.org/wiki/Left_identity "Left identity") for functions from X to Y. That is, if f is a function with domain X, and codomain Y, one has ${\displaystyle f\circ \operatorname {id} _{X}=\operatorname {id} _{Y}\circ f=f.}$

- ![A composite function g(f(x)) can be visualized as the combination of two "machines".](https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Function_machine5.svg/250px-Function_machine5.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	A composite function g(f(x)) can be visualized as the combination of two "machines".
	A composite function *g* (*f* (*x*)) can be visualized as the combination of two "machines".
- ![A simple example of a function composition](https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Example_for_a_composition_of_two_functions.svg/250px-Example_for_a_composition_of_two_functions.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	A simple example of a function composition
	A simple example of a function composition
- ![Another composition. In this example, (g ∘ f )(c) = #.](https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/Compfun.svg/250px-Compfun.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	Another composition. In this example, (g ∘ f )(c) = #.
	Another composition. In this example, (*g*  ∘  *f*  )(c) = #.

### Image and preimage

Let ${\displaystyle f:X\to Y.}$ The *image* under f of an element x of the domain X is *f* (*x*).[^14] If *A* is any subset of *X*, then the *image* of A under f, denoted *f* (*A*), is the subset of the codomain *Y* consisting of all images of elements of A,[^14] that is,

$$
{\displaystyle f(A)=\{f(x)\mid x\in A\}.}
$$

The *image* of *f* is the image of the whole domain, that is, *f* (*X*).[^25] It is also called the [range](https://en.wikipedia.org/wiki/Range_of_a_function "Range of a function") of f,[^14] [^15] [^16] [^17] although the term *range* may also refer to the codomain.[^17] [^25] [^26]

On the other hand, the *[inverse image](https://en.wikipedia.org/wiki/Inverse_image "Inverse image")* or *[preimage](https://en.wikipedia.org/wiki/Preimage "Preimage")* under f of an element y of the codomain Y is the set of all elements of the domain *X* whose images under f equal y.[^14] In symbols, the preimage of y is denoted by ${\displaystyle f^{-1}(y)}$ and is given by the equation

$$
{\displaystyle f^{-1}(y)=\{x\in X\mid f(x)=y\}.}
$$

Likewise, the preimage of a subset *B* of the codomain *Y* is the set of the preimages of the elements of *B*, that is, it is the subset of the domain *X* consisting of all elements of *X* whose images belong to *B*.[^14] It is denoted by ${\displaystyle f^{-1}(B)}$ and is given by the equation

$$
{\displaystyle f^{-1}(B)=\{x\in X\mid f(x)\in B\}.}
$$

For example, the preimage of ${\displaystyle \{4,9\}}$ under the [square function](https://en.wikipedia.org/wiki/Square_function "Square function") is the set ${\displaystyle \{-3,-2,2,3\}}$.

By definition of a function, the image of an element *x* of the domain is always a single element of the codomain. However, the preimage ${\displaystyle f^{-1}(y)}$ of an element y of the codomain may be [empty](https://en.wikipedia.org/wiki/Empty_set "Empty set") or contain any number of elements. For example, if f is the function from the integers to themselves that maps every integer to 0, then ${\displaystyle f^{-1}(0)=\mathbb {Z} }$.

If ${\displaystyle f:X\to Y}$ is a function, *A* and *B* are subsets of *X*, and *C* and *D* are subsets of *Y*, then one has the following properties:

- ${\displaystyle A\subseteq B\Longrightarrow f(A)\subseteq f(B)}$
- ${\displaystyle C\subseteq D\Longrightarrow f^{-1}(C)\subseteq f^{-1}(D)}$
- ${\displaystyle A\subseteq f^{-1}(f(A))}$
- ${\displaystyle C\supseteq f(f^{-1}(C))}$
- ${\displaystyle f(f^{-1}(f(A)))=f(A)}$
- ${\displaystyle f^{-1}(f(f^{-1}(C)))=f^{-1}(C)}$

The preimage by f of an element y of the codomain is sometimes called, in some contexts, the [fiber](https://en.wikipedia.org/wiki/Fiber_(mathematics) "Fiber (mathematics)") of *y* under *f*.

If a function f has an inverse (see below), this inverse is denoted ${\displaystyle f^{-1}.}$ In this case ${\displaystyle f^{-1}(C)}$ may denote either the image by ${\displaystyle f^{-1}}$ or the preimage by f of C. This is not a problem, as these sets are equal. The notation ${\displaystyle f(A)}$ and ${\displaystyle f^{-1}(C)}$ may be ambiguous in the case of sets that contain some subsets as elements, such as ${\displaystyle \{x,\{x\}\}.}$ In this case, some care may be needed, for example, by using square brackets ${\displaystyle f[A],f^{-1}[C]}$ for images and preimages of subsets and ordinary parentheses for images and preimages of elements.

### Injective, surjective and bijective functions

Let ${\displaystyle f:X\to Y}$ be a function.

The function f is *[injective](https://en.wikipedia.org/wiki/Injective_function "Injective function")* (or *one-to-one*, or is an *injection*) if *f* (*a*) ≠ *f* (*b*) for every two different elements *a* and *b* of X.[^25] [^27] Equivalently, f is injective if and only if, for every ${\displaystyle y\in Y,}$ the preimage ${\displaystyle f^{-1}(y)}$ contains at most one element. An empty function is always injective. If X is not the empty set, then f is injective if and only if there exists a function ${\displaystyle g:Y\to X}$ such that ${\displaystyle g\circ f=\operatorname {id} _{X},}$ that is, if f has a [left inverse](https://en.wikipedia.org/wiki/Left_inverse_function "Left inverse function").[^27] *Proof*: If f is injective, for defining g, one chooses an element ${\displaystyle x_{0}}$ in X (which exists as X is supposed to be nonempty),[^8] and one defines g by ${\displaystyle g(y)=x}$ if ${\displaystyle y=f(x)}$ and ${\displaystyle g(y)=x_{0}}$ if ${\displaystyle y\not \in f(X).}$ Conversely, if ${\displaystyle g\circ f=\operatorname {id} _{X},}$ and ${\displaystyle y=f(x),}$ then ${\displaystyle x=g(y),}$ and thus ${\displaystyle f^{-1}(y)=\{x\}.}$

The function f is *[surjective](https://en.wikipedia.org/wiki/Surjective "Surjective")* (or *onto*, or is a *surjection*) if its range ${\displaystyle f(X)}$ equals its codomain ${\displaystyle Y}$, that is, if, for each element ${\displaystyle y}$ of the codomain, there exists some element ${\displaystyle x}$ of the domain such that ${\displaystyle f(x)=y}$ (in other words, the preimage ${\displaystyle f^{-1}(y)}$ of every ${\displaystyle y\in Y}$ is nonempty).[^25] [^28] If, as usual in modern mathematics, the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice") is assumed, then f is surjective if and only if there exists a function ${\displaystyle g:Y\to X}$ such that ${\displaystyle f\circ g=\operatorname {id} _{Y},}$ that is, if f has a [right inverse](https://en.wikipedia.org/wiki/Right_inverse_function "Right inverse function").[^28] The axiom of choice is needed, because, if f is surjective, one defines g by ${\displaystyle g(y)=x,}$ where ${\displaystyle x}$ is an *arbitrarily chosen* element of ${\displaystyle f^{-1}(y).}$

The function f is *[bijective](https://en.wikipedia.org/wiki/Bijective "Bijective")* (or is a *bijection* or a *one-to-one correspondence*) if it is both injective and surjective.[^25] [^29] That is, f is bijective if, for every ${\displaystyle y\in Y,}$ the preimage ${\displaystyle f^{-1}(y)}$ contains exactly one element. The function f is bijective if and only if it admits an [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"), that is, a function ${\displaystyle g:Y\to X}$ such that ${\displaystyle g\circ f=\operatorname {id} _{X}}$ and ${\displaystyle f\circ g=\operatorname {id} _{Y}.}$ [^29] (Contrarily to the case of surjections, this does not require the axiom of choice; the proof is straightforward).

Every function ${\displaystyle f:X\to Y}$ may be [factorized](https://en.wikipedia.org/wiki/Factorization "Factorization") as the composition ${\displaystyle i\circ s}$ of a surjection followed by an injection, where s is the canonical surjection of X onto *f* (*X*) and i is the canonical injection of *f* (*X*) into Y. This is the *canonical factorization* of f.

"One-to-one" and "onto" are terms that were more common in the older English language literature; "injective", "surjective", and "bijective" were originally coined as French words in the second quarter of the 20th century by the [Bourbaki group](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki") and imported into English.[^30] As a word of caution, "a one-to-one function" is one that is injective, while a "one-to-one correspondence" refers to a bijective function. Also, the statement " *f* maps *X* *onto* *Y* " differs from " *f* maps *X* *into* *B* ", in that the former implies that *f* is surjective, while the latter makes no assertion about the nature of *f*. In a complicated reasoning, the one letter difference can easily be missed. Due to the confusing nature of this older terminology, these terms have declined in popularity relative to the Bourbakian terms, which have also the advantage of being more symmetrical.

### Restriction and extension

If ${\displaystyle f:X\to Y}$ is a function and *S* is a subset of *X*, then the *restriction* of ${\displaystyle f}$ to *S*, denoted ${\displaystyle f|_{S}}$, is the function from *S* to *Y* defined by

$$
{\displaystyle f|_{S}(x)=f(x)}
$$

for all *x* in *S*. Restrictions can be used to define partial [inverse functions](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"): if there is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") *S* of the domain of a function ${\displaystyle f}$ such that ${\displaystyle f|_{S}}$ is injective, then the canonical surjection of ${\displaystyle f|_{S}}$ onto its image ${\displaystyle f|_{S}(S)=f(S)}$ is a bijection, and thus has an inverse function from ${\displaystyle f(S)}$ to *S*. One application is the definition of [inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions "Inverse trigonometric functions"). For example, the [cosine](https://en.wikipedia.org/wiki/Cosine "Cosine") function is injective when restricted to the [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") \[0, *π*\]. The image of this restriction is the interval \[−1, 1\], and thus the restriction has an inverse function from \[−1, 1\] to \[0, *π*\], which is called [arccosine](https://en.wikipedia.org/wiki/Arccosine "Arccosine") and is denoted arccos.

Function restriction may also be used for "gluing" functions together. Let ${\textstyle X=\bigcup _{i\in I}U_{i}}$ be the decomposition of X as a [union](https://en.wikipedia.org/wiki/Set_union "Set union") of subsets, and suppose that a function ${\displaystyle f_{i}:U_{i}\to Y}$ is defined on each ${\displaystyle U_{i}}$ such that for each pair ${\displaystyle i,j}$ of indices, the restrictions of ${\displaystyle f_{i}}$ and ${\displaystyle f_{j}}$ to ${\displaystyle U_{i}\cap U_{j}}$ are equal. Then this defines a unique function ${\displaystyle f:X\to Y}$ such that ${\displaystyle f|_{U_{i}}=f_{i}}$ for all i. This is the way that functions on [manifolds](https://en.wikipedia.org/wiki/Manifold "Manifold") are defined.

An *extension* of a function f is a function g such that f is a restriction of g. A typical use of this concept is the process of [analytic continuation](https://en.wikipedia.org/wiki/Analytic_continuation "Analytic continuation"), that allows extending functions whose domain is a small part of the [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane") to functions whose domain is almost the whole complex plane.

Here is another classical example of a function extension that is encountered when studying [homographies](https://en.wikipedia.org/wiki/Homography "Homography") of the [real line](https://en.wikipedia.org/wiki/Real_line "Real line"). A *homography* is a function ${\displaystyle h(x)={\frac {ax+b}{cx+d}}}$ such that *ad* − *bc* ≠ 0. Its domain is the set of all [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") different from ${\displaystyle -d/c,}$ and its image is the set of all real numbers different from ${\displaystyle a/c.}$ If one extends the real line to the [projectively extended real line](https://en.wikipedia.org/wiki/Projectively_extended_real_line "Projectively extended real line") by including ∞, one may extend h to a bijection from the extended real line to itself by setting ${\displaystyle h(\infty )=a/c}$ and ${\displaystyle h(-d/c)=\infty }$.

## In calculus

The idea of function, starting in the 17th century, was fundamental to the new [infinitesimal calculus](https://en.wikipedia.org/wiki/Infinitesimal_calculus "Infinitesimal calculus"). At that time, only [real-valued](https://en.wikipedia.org/wiki/Real-valued_function "Real-valued function") functions of a [real variable](https://en.wikipedia.org/wiki/Function_of_a_real_variable "Function of a real variable") were considered, and all functions were assumed to be [smooth](https://en.wikipedia.org/wiki/Smooth_function "Smooth function"). But the definition was soon extended to [functions of several variables](#Multivariate_function) and to [functions of a complex variable](https://en.wikipedia.org/wiki/Functions_of_a_complex_variable "Functions of a complex variable"). In the second half of the 19th century, the mathematically rigorous definition of a function was introduced, and functions with arbitrary domains and codomains were defined.

Functions are now used throughout all areas of mathematics. In introductory [calculus](https://en.wikipedia.org/wiki/Calculus "Calculus"), when the word *function* is used without qualification, it means a real-valued function of a single real variable. The more general definition of a function is usually introduced to second or third year college students with [STEM](https://en.wikipedia.org/wiki/STEM "STEM") majors, and in their senior year they are introduced to calculus in a larger, more rigorous setting in courses such as [real analysis](https://en.wikipedia.org/wiki/Real_analysis "Real analysis") and [complex analysis](https://en.wikipedia.org/wiki/Complex_analysis "Complex analysis").

### Real function

![](https://upload.wikimedia.org/wikipedia/commons/thumb/7/76/Gerade.svg/250px-Gerade.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Graph of a linear function

![](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/Polynomialdeg2.svg/250px-Polynomialdeg2.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Graph of a polynomial function, here a quadratic function

![](https://upload.wikimedia.org/wikipedia/commons/thumb/7/71/Sine_cosine_one_period.svg/250px-Sine_cosine_one_period.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Graph of two trigonometric functions: sine and cosine.

A *real function* is a [real-valued](https://en.wikipedia.org/wiki/Real-valued_function "Real-valued function") [function of a real variable](https://en.wikipedia.org/wiki/Function_of_a_real_variable "Function of a real variable"), that is, a function whose codomain is the [field of real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") and whose domain is a set of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") that contains an [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)"). In this section, these functions are simply called *functions*.

The functions that are most commonly considered in mathematics and its applications have some regularity, that is they are [continuous](https://en.wikipedia.org/wiki/Continuous_function "Continuous function"), [differentiable](https://en.wikipedia.org/wiki/Differentiable_function "Differentiable function"), and even [analytic](https://en.wikipedia.org/wiki/Analytic_function "Analytic function"). This regularity insures that these functions can be visualized by their [graphs](#Graph_and_plots). In this section, all functions are differentiable in some interval.

Functions enjoy [pointwise operations](https://en.wikipedia.org/wiki/Pointwise_operation "Pointwise operation"), that is, if f and g are functions, their sum, difference and product are functions defined by

$$
{\displaystyle {\begin{aligned}(f+g)(x)&=f(x)+g(x)\\(f-g)(x)&=f(x)-g(x)\\(f\cdot g)(x)&=f(x)\cdot g(x)\\\end{aligned}}.}
$$

The domains of the resulting functions are the [intersection](https://en.wikipedia.org/wiki/Set_intersection "Set intersection") of the domains of f and g. The quotient of two functions is defined similarly by

$$
{\displaystyle {\frac {f}{g}}(x)={\frac {f(x)}{g(x)}},}
$$

but the domain of the resulting function is obtained by removing the [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of g from the intersection of the domains of f and g.

The [polynomial functions](https://en.wikipedia.org/wiki/Polynomial_function "Polynomial function") are defined by [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial"), and their domain is the whole set of real numbers. They include [constant functions](https://en.wikipedia.org/wiki/Constant_function "Constant function"), [linear functions](https://en.wikipedia.org/wiki/Linear_function "Linear function") and [quadratic functions](https://en.wikipedia.org/wiki/Quadratic_function "Quadratic function"). [Rational functions](https://en.wikipedia.org/wiki/Rational_function "Rational function") are quotients of two polynomial functions, and their domain is the real numbers with a finite number of them removed to avoid [division by zero](https://en.wikipedia.org/wiki/Division_by_zero "Division by zero"). The simplest rational function is the function ${\displaystyle x\mapsto {\frac {1}{x}},}$ whose graph is a [hyperbola](https://en.wikipedia.org/wiki/Hyperbola "Hyperbola"), and whose domain is the whole [real line](https://en.wikipedia.org/wiki/Real_line "Real line") except for 0.

The [derivative](https://en.wikipedia.org/wiki/Derivative "Derivative") of a real differentiable function is a real function. An [antiderivative](https://en.wikipedia.org/wiki/Antiderivative "Antiderivative") of a continuous real function is a real function that has the original function as a derivative. For example, the function ${\textstyle x\mapsto {\frac {1}{x}}}$ is continuous, and even differentiable, on the positive real numbers. Thus one antiderivative, which takes the value zero for *x* = 1, is a differentiable function called the [natural logarithm](https://en.wikipedia.org/wiki/Natural_logarithm "Natural logarithm").

A real function f is [monotonic](https://en.wikipedia.org/wiki/Monotonic_function "Monotonic function") in an interval if the sign of ${\displaystyle {\frac {f(x)-f(y)}{x-y}}}$ does not depend of the choice of x and y in the interval. If the function is differentiable in the interval, it is monotonic if the sign of the derivative is constant in the interval. If a real function f is monotonic in an interval I, it has an [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"), which is a real function with domain *f* (*I*) and image I. This is how [inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions "Inverse trigonometric functions") are defined in terms of [trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions "Trigonometric functions"), where the trigonometric functions are monotonic. Another example: the natural logarithm is monotonic on the positive real numbers, and its image is the whole real line; therefore it has an inverse function that is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between the real numbers and the positive real numbers. This inverse is the [exponential function](https://en.wikipedia.org/wiki/Exponential_function "Exponential function").

Many other real functions are defined either by the [implicit function theorem](https://en.wikipedia.org/wiki/Implicit_function_theorem "Implicit function theorem") (the inverse function is a particular instance) or as solutions of [differential equations](https://en.wikipedia.org/wiki/Differential_equation "Differential equation"). For example, the [sine](https://en.wikipedia.org/wiki/Sine "Sine") and the [cosine](https://en.wikipedia.org/wiki/Cosine "Cosine") functions are the solutions of the [linear differential equation](https://en.wikipedia.org/wiki/Linear_differential_equation "Linear differential equation")

$$
{\displaystyle y''+y=0}
$$

such that

$$
{\displaystyle \sin 0=0,\quad \cos 0=1,\quad {\frac {\partial \sin x}{\partial x}}(0)=1,\quad {\frac {\partial \cos x}{\partial x}}(0)=0.}
$$

### Vector-valued function

When the elements of the codomain of a function are [vectors](https://en.wikipedia.org/wiki/Vector_(mathematics_and_physics) "Vector (mathematics and physics)"), the function is said to be a vector-valued function. These functions are particularly useful in applications, for example modeling physical properties. For example, the function that associates to each point of a fluid its [velocity vector](https://en.wikipedia.org/wiki/Velocity_vector "Velocity vector") is a vector-valued function.

Some vector-valued functions are defined on a subset of ${\displaystyle \mathbb {R} ^{n}}$ or other spaces that share geometric or [topological](https://en.wikipedia.org/wiki/Topological "Topological") properties of ${\displaystyle \mathbb {R} ^{n}}$, such as [manifolds](https://en.wikipedia.org/wiki/Manifolds "Manifolds"). These vector-valued functions are given the name *vector fields*.

## Function space

In [mathematical analysis](https://en.wikipedia.org/wiki/Mathematical_analysis "Mathematical analysis"), and more specifically in [functional analysis](https://en.wikipedia.org/wiki/Functional_analysis "Functional analysis"), a **function space** is a set of [scalar-valued](https://en.wikipedia.org/wiki/Scalar-valued_function "Scalar-valued function") or [vector-valued functions](https://en.wikipedia.org/wiki/Vector-valued_function "Vector-valued function"), which share a specific property and form a [topological vector space](https://en.wikipedia.org/wiki/Topological_vector_space "Topological vector space"). For example, the real [smooth functions](https://en.wikipedia.org/wiki/Smooth_function "Smooth function") with a [compact support](https://en.wikipedia.org/wiki/Compact_support "Compact support") (that is, they are zero outside some [compact set](https://en.wikipedia.org/wiki/Compact_set "Compact set")) form a function space that is at the basis of the theory of [distributions](https://en.wikipedia.org/wiki/Distribution_(mathematics) "Distribution (mathematics)").

Function spaces play a fundamental role in advanced mathematical analysis, by allowing the use of their algebraic and [topological](https://en.wikipedia.org/wiki/Topology "Topology") properties for studying properties of functions. For example, all theorems of existence and uniqueness of solutions of [ordinary](https://en.wikipedia.org/wiki/Ordinary_differential_equation "Ordinary differential equation") or [partial differential equations](https://en.wikipedia.org/wiki/Partial_differential_equation "Partial differential equation") result of the study of function spaces.

## Multi-valued functions

![](https://upload.wikimedia.org/wikipedia/commons/thumb/f/fb/Function_with_two_values_1.svg/250px-Function_with_two_values_1.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Together, the two square roots of all nonnegative real numbers form a single smooth curve.

![](https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/Xto3minus3x.svg/250px-Xto3minus3x.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Several methods for specifying functions of real or complex variables start from a local definition of the function at a point or on a [neighbourhood](https://en.wikipedia.org/wiki/Neighbourhood_(mathematics) "Neighbourhood (mathematics)") of a point, and then extend by continuity the function to a much larger domain. Frequently, for a starting point ${\displaystyle x_{0},}$ there are several possible starting values for the function.

For example, in defining the [square root](https://en.wikipedia.org/wiki/Square_root "Square root") as the inverse function of the square function, for any positive real number ${\displaystyle x_{0},}$ there are two choices for the value of the square root, one of which is positive and denoted ${\displaystyle {\sqrt {x_{0}}},}$ and another which is negative and denoted ${\displaystyle -{\sqrt {x_{0}}}.}$ These choices define two continuous functions, both having the nonnegative real numbers as a domain, and having either the nonnegative or the nonpositive real numbers as images. When looking at the graphs of these functions, one can see that, together, they form a single [smooth curve](https://en.wikipedia.org/wiki/Smooth_curve "Smooth curve"). It is therefore often useful to consider these two square root functions as a single function that has two values for positive x, one value for 0 and no value for negative x.

In the preceding example, one choice, the positive square root, is more natural than the other. This is not the case in general. For example, let consider the [implicit function](https://en.wikipedia.org/wiki/Implicit_function "Implicit function") that maps y to a [root](https://en.wikipedia.org/wiki/Root_of_a_function "Root of a function") x of ${\displaystyle x^{3}-3x-y=0}$ (see the figure on the right). For *y* = 0 one may choose either ${\displaystyle 0,{\sqrt {3}},{\text{ or }}-{\sqrt {3}}}$ for x. By the [implicit function theorem](https://en.wikipedia.org/wiki/Implicit_function_theorem "Implicit function theorem"), each choice defines a function; for the first one, the (maximal) domain is the interval \[−2, 2\] and the image is \[−1, 1\]; for the second one, the domain is \[−2, ∞) and the image is \[1, ∞); for the last one, the domain is (−∞, 2\] and the image is (−∞, −1\]. As the three graphs together form a smooth curve, and there is no reason for preferring one choice, these three functions are often considered as a single *multi-valued function* of y that has three values for −2 < *y* < 2, and only one value for *y* ≤ −2 and *y* ≥ −2.

Usefulness of the concept of multi-valued functions is clearer when considering complex functions, typically [analytic functions](https://en.wikipedia.org/wiki/Analytic_function "Analytic function"). The domain to which a complex function may be extended by [analytic continuation](https://en.wikipedia.org/wiki/Analytic_continuation "Analytic continuation") generally consists of almost the whole [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane"). However, when extending the domain through two different paths, one often gets different values. For example, when extending the domain of the square root function, along a path of complex numbers with positive imaginary parts, one gets i for the square root of −1; while, when extending through complex numbers with negative imaginary parts, one gets − *i*. There are generally two ways of solving the problem. One may define a function that is not [continuous](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") along some curve, called a [branch cut](https://en.wikipedia.org/wiki/Branch_cut "Branch cut"). Such a function is called the [principal value](https://en.wikipedia.org/wiki/Principal_value "Principal value") of the function. The other way is to consider that one has a *multi-valued function*, which is analytic everywhere except for isolated singularities, but whose value may "jump" if one follows a closed loop around a singularity. This jump is called the [monodromy](https://en.wikipedia.org/wiki/Monodromy "Monodromy").

## In the foundations of mathematics

The definition of a function that is given in this article requires the concept of [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)"), since the domain and the codomain of a function must be a set. This is not a problem in usual mathematics, as it is generally not difficult to consider only functions whose domain and codomain are sets, which are well defined, even if the domain is not explicitly defined. However, it is sometimes useful to consider more general functions.

For example, the [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set") may be considered as a function ${\displaystyle x\mapsto \{x\}.}$ Its domain would include all sets, and therefore would not be a set. In usual mathematics, one avoids this kind of problem by specifying a domain, which means that one has many singleton functions. However, when establishing foundations of mathematics, one may have to use functions whose domain, codomain or both are not specified, and some authors, often logicians, give precise definitions for these weakly specified functions.[^31]

These generalized functions may be critical in the development of a formalization of the [foundations of mathematics](https://en.wikipedia.org/wiki/Foundations_of_mathematics "Foundations of mathematics"). For example, [Von Neumann–Bernays–Gödel set theory](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory "Von Neumann–Bernays–Gödel set theory"), is an extension of the set theory in which the collection of all sets is a [class](https://en.wikipedia.org/wiki/Class_(set_theory) "Class (set theory)"). This theory includes the [replacement axiom](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory#NBG's_axiom_of_replacement "Von Neumann–Bernays–Gödel set theory"), which may be stated as: If X is a set and F is a function, then *F* \[*X*\] is a set.

In alternative formulations of the foundations of mathematics using [type theory](https://en.wikipedia.org/wiki/Type_theory "Type theory") rather than set theory, functions are taken as [primitive notions](https://en.wikipedia.org/wiki/Primitive_notion "Primitive notion") rather than defined from other kinds of object. They are the inhabitants of [function types](https://en.wikipedia.org/wiki/Function_type "Function type"), and may be constructed using expressions in the [lambda calculus](https://en.wikipedia.org/wiki/Lambda_calculus "Lambda calculus").[^32]

## In computer science

In [computer programming](https://en.wikipedia.org/wiki/Computer_programming "Computer programming"), a [function](https://en.wikipedia.org/wiki/Function_(programming) "Function (programming)") is, in general, a [subroutine](https://en.wikipedia.org/wiki/Subroutine "Subroutine") which [implements](https://en.wikipedia.org/wiki/Implementation "Implementation") the abstract concept of function. That is, it is a program unit that produces an output for each input. [Functional programming](https://en.wikipedia.org/wiki/Functional_programming "Functional programming") is the [programming paradigm](https://en.wikipedia.org/wiki/Programming_paradigm "Programming paradigm") consisting of building programs by using only subroutines that behave like mathematical functions, meaning that they have no [side effects](https://en.wikipedia.org/wiki/Side_effect_(computer_science) "Side effect (computer science)") and depend only on their arguments: they are [referentially transparent](https://en.wikipedia.org/wiki/Referential_transparency "Referential transparency"). For example, `if_then_else` is a function that takes three ([nullary](https://en.wikipedia.org/wiki/Nullary "Nullary")) functions as arguments, and, depending on the value of the first argument (*true* or *false*), returns the value of either the second or the third argument. An important advantage of functional programming is that it makes easier [program proofs](https://en.wikipedia.org/wiki/Program_proof "Program proof"), as being based on a well founded theory, the [lambda calculus](https://en.wikipedia.org/wiki/Lambda_calculus "Lambda calculus") (see below). However, side effects are generally necessary for practical programs, ones that perform [input/output](https://en.wikipedia.org/wiki/Input/output "Input/output"). There is a class of *[purely functional](https://en.wikipedia.org/wiki/Purely_functional_programming "Purely functional programming")* languages, such as [Haskell](https://en.wikipedia.org/wiki/Haskell "Haskell"), which encapsulate the possibility of side effects in the type of a function. Others, such as the [ML](https://en.wikipedia.org/wiki/ML_(programming_language) "ML (programming language)") family, simply allow side effects.

In many [programming languages](https://en.wikipedia.org/wiki/Programming_language "Programming language"), every subroutine is called a function, even when there is no output but only side effects, and when the functionality consists simply of modifying some data in the [computer memory](https://en.wikipedia.org/wiki/Computer_memory "Computer memory").

Outside the context of programming languages, "function" has the usual mathematical meaning in [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"). In this area, a property of major interest is the [computability](https://en.wikipedia.org/wiki/Computable_function "Computable function") of a function. For giving a precise meaning to this concept, and to the related concept of [algorithm](https://en.wikipedia.org/wiki/Algorithm "Algorithm"), several [models of computation](https://en.wikipedia.org/wiki/Models_of_computation "Models of computation") have been introduced, the old ones being [general recursive functions](https://en.wikipedia.org/wiki/%CE%9C-recursive_function "Μ-recursive function"), [lambda calculus](https://en.wikipedia.org/wiki/Lambda_calculus "Lambda calculus"), and [Turing machine](https://en.wikipedia.org/wiki/Turing_machine "Turing machine"). The fundamental theorem of [computability theory](https://en.wikipedia.org/wiki/Computability_theory "Computability theory") is that these three models of computation define the same set of computable functions. The [Church–Turing thesis](https://en.wikipedia.org/wiki/Church%E2%80%93Turing_thesis "Church–Turing thesis") is the claim that every philosophically acceptable definition of a *computable function* defines also the same functions. All the other models of practicably computable functions that have ever been proposed define the same set of computable functions or a smaller one

General recursive functions are [partial functions](https://en.wikipedia.org/wiki/Partial_function "Partial function") from integers to integers that can be defined from

- [constant functions](https://en.wikipedia.org/wiki/Constant_function "Constant function"),
- [successor](https://en.wikipedia.org/wiki/Successor_function "Successor function"), and
- [projection](https://en.wikipedia.org/wiki/Projection_function "Projection function") functions

via the operators

- [composition](#Function_composition),
- [primitive recursion](https://en.wikipedia.org/wiki/Primitive_recursion "Primitive recursion"), and
- [minimization](https://en.wikipedia.org/wiki/%CE%9C_operator "Μ operator").

Although defined only for functions from integers to integers, they can model any computable function as a consequence of the following properties:

- a computation is the manipulation of finite sequences of symbols (digits of numbers, formulas, etc.),
- every sequence of symbols may be coded as a sequence of [bits](https://en.wikipedia.org/wiki/Bit "Bit"),
- a bit sequence can be interpreted as the [binary representation](https://en.wikipedia.org/wiki/Binary_representation "Binary representation") of an integer.

[Lambda calculus](https://en.wikipedia.org/wiki/Lambda_calculus "Lambda calculus") is a theory that defines computable functions without using [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), and is the theoretical background of functional programming. It consists of *terms* that are either variables, function definitions (*𝜆* -terms), or applications of functions to terms. Terms are manipulated by interpreting its [axioms](https://en.wikipedia.org/wiki/Axiom "Axiom") (the *α* -equivalence, the β-reduction, and the η-conversion) as [rewriting](https://en.wikipedia.org/wiki/Rewriting "Rewriting") rules, which can be used for computation.

In its original form, lambda calculus does not include the concepts of domain and codomain of a function. Roughly speaking, they have been introduced in the theory under the name of *type* in [typed lambda calculus](https://en.wikipedia.org/wiki/Typed_lambda_calculus "Typed lambda calculus"). Most kinds of typed lambda calculi can define fewer functions than untyped lambda calculus.

[^1]: This definition of "graph" refers to a *set* of pairs of objects. Graphs, in the sense of *diagrams*, are most applicable to functions from the real numbers to themselves. All functions can be described by sets of pairs but it may not be practical to construct a diagram for functions between other sets (such as sets of matrices).

[^2]: The true domain of such a function is often called the *domain of definition* of the function.

[^3]: n may also be 1, thus subsuming functions as defined above. For *n* = 0, each [constant](https://en.wikipedia.org/wiki/Constant_(mathematics) "Constant (mathematics)") is a special case of a multivariate function, too.

[^4]: Here "elementary" has not exactly its common sense: although most functions that are encountered in elementary courses of mathematics are elementary in this sense, some elementary functions are not elementary for the common sense, for example, those that involve roots of polynomials of high degree.

[^5]: provided the function is continuous, see [below](#Real_function)

[^6]: See e.g. [commons:Category:Logarithm tables](https://commons.wikimedia.org/wiki/Category:Logarithm%20tables "commons:Category:Logarithm tables") for a collection of historical tables.

[^7]: By definition, the graph of the empty function to X is a subset of the Cartesian product ∅ × *X*, and this product is empty.

[^8]: The [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice") is not needed here, as the choice is done in a single set.

[^9]: [Halmos 1970](#CITEREFHalmos1970), p. 30; the words *map*, *mapping*, *transformation*, *correspondence*, and *operator* are sometimes used synonymously.

[^10]: [Halmos 1970](#CITEREFHalmos1970)

[^12]: ["function | Definition, Types, Examples, & Facts"](https://www.britannica.com/science/function-mathematics). *Encyclopædia Britannica*. Retrieved 2020-08-17.

[^13]: [Spivak 2008](#CITEREFSpivak2008), p. 39.

[^14]:

[^15]: [Taalman, Laura](https://en.wikipedia.org/wiki/Laura_Taalman "Laura Taalman"); Kohn, Peter (2014). *Calculus*. New York City: W. H. Freeman and Company. p. 3. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4292-4186-1](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4292-4186-1 "Special:BookSources/978-1-4292-4186-1"). [LCCN](https://en.wikipedia.org/wiki/LCCN_(identifier) "LCCN (identifier)") [2012947365](https://lccn.loc.gov/2012947365). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [856545590](https://search.worldcat.org/oclc/856545590). [OL](https://en.wikipedia.org/wiki/OL_(identifier) "OL (identifier)") [27544563M](https://openlibrary.org/books/OL27544563M).

[^16]: Trench, William F. (2013) \[2003\]. [*Introduction to Real Analysis*](https://digitalcommons.trinity.edu/mono/7/) (2.04th ed.). [Pearson Education](https://en.wikipedia.org/wiki/Pearson_Education "Pearson Education") (originally; self-republished by the author). pp. 30–32. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-13-045786-8](https://en.wikipedia.org/wiki/Special:BookSources/0-13-045786-8 "Special:BookSources/0-13-045786-8"). [LCCN](https://en.wikipedia.org/wiki/LCCN_(identifier) "LCCN (identifier)") [2002032369](https://lccn.loc.gov/2002032369). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [953799815](https://search.worldcat.org/oclc/953799815). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1204.00023](https://zbmath.org/?format=complete&q=an:1204.00023).

[^17]: Thomson, Brian S.; Bruckner, Judith B.; [Bruckner, Andrew M.](https://en.wikipedia.org/wiki/Andrew_M._Bruckner "Andrew M. Bruckner") (2008) \[2001\]. [*Elementary Real Analysis*](https://www.classicalrealanalysis.info/com/documents/TBB-AllChapters-Portrait.pdf) (PDF) (2nd ed.). Prentice Hall (originally; 2nd ed. self-republished by the authors). pp. A-4 – A-5. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4348-4367-8](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4348-4367-8 "Special:BookSources/978-1-4348-4367-8"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [1105855173](https://search.worldcat.org/oclc/1105855173). [OL](https://en.wikipedia.org/wiki/OL_(identifier) "OL (identifier)") [31844948M](https://openlibrary.org/books/OL31844948M). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0872.26001](https://zbmath.org/?format=complete&q=an:0872.26001).

[^18]: Halmos, Paul R. (1974). *Naive Set Theory*. Springer. pp. 30–33.

[^19]: Larson, Ron; Edwards, Bruce H. (2010). *Calculus of a Single Variable*. Cengage Learning. p. 19. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-538-73552-0](https://en.wikipedia.org/wiki/Special:BookSources/978-0-538-73552-0 "Special:BookSources/978-0-538-73552-0").

[^20]: Weisstein, Eric W. ["Map"](http://mathworld.wolfram.com/Map.html). *Wolfram MathWorld*. Retrieved 2019-06-12.

[^21]: Lang, Serge (1987). ["III §1. Mappings"](https://books.google.com/books?id=0DUXym7QWfYC&pg=PA43). *Linear Algebra* (3rd ed.). Springer. p. 43. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-96412-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-96412-6 "Special:BookSources/978-0-387-96412-6"). A function is a special type of mapping, namely it is a mapping from a set into the set of numbers, i.e. into, **R**, or **C** or into a field *K*.

[^22]: Apostol, T. M. (1981). *Mathematical Analysis* (2nd ed.). Addison-Wesley. p. 35. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-201-00288-1](https://en.wikipedia.org/wiki/Special:BookSources/978-0-201-00288-1 "Special:BookSources/978-0-201-00288-1"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [928947543](https://search.worldcat.org/oclc/928947543).

[^23]: [James, Robert C.](https://en.wikipedia.org/wiki/Robert_C._James "Robert C. James"); James, Glenn (1992). *Mathematics dictionary* (5th ed.). Van Nostrand Reinhold. p. 202. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-442-00741-8](https://en.wikipedia.org/wiki/Special:BookSources/0-442-00741-8 "Special:BookSources/0-442-00741-8"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [25409557](https://search.worldcat.org/oclc/25409557).

[^24]: [James & James 1992](#CITEREFJamesJames1992), p. 48

[^25]: [Gowers, Timothy](https://en.wikipedia.org/wiki/Timothy_Gowers "Timothy Gowers"); [Barrow-Green, June](https://en.wikipedia.org/wiki/June_Barrow-Green "June Barrow-Green"); [Leader, Imre](https://en.wikipedia.org/wiki/Imre_Leader "Imre Leader"), eds. (2008). *[The Princeton Companion to Mathematics](https://en.wikipedia.org/wiki/The_Princeton_Companion_to_Mathematics "The Princeton Companion to Mathematics")*. Princeton, New Jersey: Princeton University Press. p. 11. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1515/9781400830398](https://doi.org/10.1515%2F9781400830398). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-691-11880-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-691-11880-2 "Special:BookSources/978-0-691-11880-2"). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [j.ctt7sd01](https://www.jstor.org/stable/j.ctt7sd01). [LCCN](https://en.wikipedia.org/wiki/LCCN_(identifier) "LCCN (identifier)") [2008020450](https://lccn.loc.gov/2008020450). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [2467561](https://mathscinet.ams.org/mathscinet-getitem?mr=2467561). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [227205932](https://search.worldcat.org/oclc/227205932). [OL](https://en.wikipedia.org/wiki/OL_(identifier) "OL (identifier)") [19327100M](https://openlibrary.org/books/OL19327100M). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1242.00016](https://zbmath.org/?format=complete&q=an:1242.00016).

[^26]: *Quantities and Units - Part 2: Mathematical signs and symbols to be used in the natural sciences and technology*, p. 15. ISO 80000-2 (ISO/IEC 2009-12-01)

[^27]: Ivanova, O. A. (2001) \[1994\]. ["Injection"](https://www.encyclopediaofmath.org/index.php?title=Injection&oldid=30986). *[Encyclopedia of Mathematics](https://en.wikipedia.org/wiki/Encyclopedia_of_Mathematics "Encyclopedia of Mathematics")*. EMS Press.

[^28]:

[^29]: Ivanova, O. A. (2001) \[1994\]. ["Bijection"](https://www.encyclopediaofmath.org/index.php?title=Bijection&oldid=30987). *[Encyclopedia of Mathematics](https://en.wikipedia.org/wiki/Encyclopedia_of_Mathematics "Encyclopedia of Mathematics")*. EMS Press.

[^30]: Hartnett, Kevin (9 November 2020). ["Inside the Secret Math Society Known Simply as Nicolas Bourbaki"](https://www.quantamagazine.org/inside-the-secret-math-society-known-as-nicolas-bourbaki-20201109/). *Quanta Magazine*. Retrieved 2024-06-05.

[^31]: [Gödel 1940](#CITEREFGödel1940), p. 16; [Jech 2003](#CITEREFJech2003), p. 11; [Cunningham 2016](#CITEREFCunningham2016), p. 57

[^32]: Klev, Ansten (2019). "A comparison of type theory with set theory". In [Centrone, Stefania](https://en.wikipedia.org/wiki/Stefania_Centrone "Stefania Centrone"); Kant, Deborah; Sarikaya, Deniz (eds.). *Reflections on the Foundations of Mathematics: Univalent Foundations, Set Theory and General Thoughts*. Synthese Library. Vol. 407. Cham: Springer. pp. 271–292. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-030-15655-8\_12](https://doi.org/10.1007%2F978-3-030-15655-8_12). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-030-15654-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-030-15654-1 "Special:BookSources/978-3-030-15654-1"). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [4352345](https://mathscinet.ams.org/mathscinet-getitem?mr=4352345).
