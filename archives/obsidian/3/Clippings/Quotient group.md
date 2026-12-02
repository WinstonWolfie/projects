---
title: "Quotient group"
source: "https://en.wikipedia.org/wiki/Quotient_group"
author:
  - "[[Wikipedia]]"
published: 2001-11-19
created: 2026-09-02
description:
tags:
  - "clippings"
---

In the branch of [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics") known as [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), a **quotient group** or **factor group** is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") obtained by aggregating similar elements of a larger group using an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") that preserves some of the group structure (the rest of the structure is "factored out").

For example, the [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") of [addition modulo *n*](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") can be obtained from the group of [integers](https://en.wikipedia.org/wiki/Integer "Integer") under addition by identifying elements that differ by a multiple of ${\displaystyle n}$ and defining a group structure that operates on each such class (known as a [congruence class](https://en.wikipedia.org/wiki/Congruence_class "Congruence class")) as a single entity.

For a [congruence relation](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation") on a group, the [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") is always a [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") of the original group, and the other equivalence classes are precisely the [cosets](https://en.wikipedia.org/wiki/Coset "Coset") of that normal subgroup. The resulting quotient is written ⁠ ${\displaystyle G\,/\,N}$ ⁠, where ${\displaystyle G}$ is the original group and ${\displaystyle N}$ is the normal subgroup. This is read as '⁠ ${\displaystyle G{\bmod {N}}}$ ⁠', where ${\displaystyle {\text{mod}}}$ is short for [modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"). (The notation ⁠ ${\displaystyle G\,/\,H}$ ⁠ should be interpreted with caution, as some authors (e.g., Vinberg [^1]) use it to represent the left cosets of ${\displaystyle H}$ in ${\displaystyle G}$ for *any* subgroup ${\displaystyle H}$, even though these cosets do not form a group if ${\displaystyle H}$ is not normal in ⁠ ${\displaystyle G}$ ⁠. Others (e.g., Dummit and Foote [^2]) use this notation to refer only to the quotient group, with the appearance of this notation implying that ${\displaystyle H}$ is normal in ⁠ ${\displaystyle G}$ ⁠.)

Much of the importance of quotient groups is derived from their relation to [homomorphisms](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism"). The [first isomorphism theorem](https://en.wikipedia.org/wiki/Isomorphism_theorems#First_isomorphism_theorem "Isomorphism theorems") states that the [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of any group ${\displaystyle G}$ under a homomorphism is always [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") to a quotient of ⁠ ${\displaystyle G}$ ⁠. Specifically, the image of ${\displaystyle G}$ under a homomorphism ${\displaystyle \varphi :G\rightarrow H}$ is isomorphic to ${\displaystyle G\,/\,\ker(\varphi )}$ where ${\displaystyle \ker(\varphi )}$ denotes the [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra)#Group_homomorphisms "Kernel (algebra)") of ⁠ ${\displaystyle \varphi }$ ⁠.

The [dual](https://en.wikipedia.org/wiki/Duality_(mathematics) "Duality (mathematics)") notion of a quotient group is a [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup"), these being the two primary ways of forming a smaller group from a larger one. Any normal subgroup has a corresponding quotient group, formed from the larger group by eliminating the distinction between elements of the subgroup. In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), quotient groups are examples of [quotient objects](https://en.wikipedia.org/wiki/Quotient_object "Quotient object"), which are [dual](https://en.wikipedia.org/wiki/Dual_(category_theory) "Dual (category theory)") to [subobjects](https://en.wikipedia.org/wiki/Subobject "Subobject").

## Definition and illustration

Given a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") ${\displaystyle G}$ and a subgroup ⁠ ${\displaystyle H}$ ⁠, and a fixed element ${\displaystyle a\in G}$, one can consider the corresponding left [coset](https://en.wikipedia.org/wiki/Coset "Coset"): ⁠ ${\displaystyle aH:=\left\{ah:h\in H\right\}}$ ⁠. Cosets are a natural class of subsets of a group; for example consider the [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") ${\displaystyle G}$ of [integers](https://en.wikipedia.org/wiki/Integer "Integer"), with [operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") defined by the usual addition, and the subgroup ${\displaystyle H}$ of even integers. Then there are exactly two cosets: ⁠ ${\displaystyle 0+H}$ ⁠, which are the even integers, and ⁠ ${\displaystyle 1+H}$ ⁠, which are the odd integers (here we are using additive notation for the binary operation instead of multiplicative notation). The quotient group ${\displaystyle G/H}$ is thus ${\displaystyle \{0+H,1+H\}}$, a two-element group isomorphic to ${\displaystyle \mathbb {Z} /2\mathbb {Z} }$.

For a general subgroup ⁠ ${\displaystyle H}$ ⁠, it is desirable to define a compatible group operation on the set of all possible cosets, ⁠ ${\displaystyle \left\{aH:a\in G\right\}}$ ⁠. This is possible exactly when ${\displaystyle H}$ is a normal subgroup, see below. A subgroup ${\displaystyle N}$ of a group ${\displaystyle G}$ is normal [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") the coset equality ${\displaystyle aN=Na}$ holds for all ⁠ ${\displaystyle a\in G}$ ⁠. A normal subgroup of ${\displaystyle G}$ is denoted ⁠ ${\displaystyle N}$ ⁠.

### Definition

Let ${\displaystyle N}$ be a normal subgroup of a group ⁠ ${\displaystyle G}$ ⁠. The quotient group ${\displaystyle G\,/\,N}$ is defined to be the set of all left cosets of ${\displaystyle N}$ in ⁠ ${\displaystyle G}$ ⁠, i.e. ⁠ ${\displaystyle G\,/\,N=\left\{aN:a\in G\right\}}$ ⁠,[^3] with the group operation defined as ⁠ ${\displaystyle (aN)(bN)=(ab)N\ \forall \ a,b\in G}$ ⁠. It can be shown that this operation satisfies all of the [group axioms](https://en.wikipedia.org/wiki/Group_axioms "Group axioms").

As ${\displaystyle N}$ is a normal subgroup of ${\displaystyle G}$, the left and right cosets of ${\displaystyle N}$ in ${\displaystyle G}$ are the same, and so ${\displaystyle G\,/\,N}$ could equivalently have been defined to be the set of all right cosets of ${\displaystyle N}$ in ⁠ ${\displaystyle G}$ ⁠. Since the identity element ⁠ ${\displaystyle e\in N}$ ⁠, ⁠ ${\displaystyle a\in aN}$ ⁠.

To avoid contradiction, this definition requires that ${\displaystyle (ab)N}$ is the same when ${\displaystyle aN}$ or ${\displaystyle bN}$ are constructed using different elements of ${\displaystyle G}$, i.e. if ⁠ ${\displaystyle aN=xN}$ ⁠ and ⁠ ${\displaystyle bN=yN}$ ⁠, then ⁠ ${\displaystyle (ab)N=(xy)N}$ ⁠. This can be shown to always be true when ${\displaystyle N}$ is a normal subgroup as follows:${\textstyle (ab)N=a(bN)=a(yN)=a(Ny)=(aN)y=(xN)y=x(Ny)=x(yN)=(xy)N.}$ where ⁠ ${\displaystyle a,b,x,y\in G}$ ⁠. This proof is only valid for normal subgroups, as it uses the property ⁠ ${\displaystyle yN=Ny}$ ⁠.

This shows that the operation is well-defined when ${\displaystyle N}$ is a normal subgroup. The definition however *required* that ${\displaystyle N}$ be a normal subgroup. This is because the group operation is *only* well-defined for normal subgroups.

To show this, first assume that the group operation is well defined, i.e. that if ${\displaystyle xN=aN}$ and ${\displaystyle yN=bN}$ for any ⁠ ${\displaystyle x,y,a,b\in G}$ ⁠, then ⁠ ${\displaystyle (ab)N=(xy)N}$ ⁠.

Now take any ${\displaystyle n\in N}$ and ⁠ ${\displaystyle g\in G}$ ⁠. Using the property of cosets that ⁠ ${\displaystyle nN=N=eN}$ ⁠, we have: ⁠ ${\displaystyle gN=(eg)N=(eN)(gN)=(nN)(gN)=(ng)N}$ ⁠.

Using ${\displaystyle gN=(ng)N}$, we have ⁠ ${\displaystyle N=(g^{-1}ng)N}$ ⁠, and so ⁠ ${\displaystyle g^{-1}ng\in N,\;\forall \,n\in N,g\in G}$ ⁠, meaning that ${\displaystyle N}$ must be a normal subgroup of ${\displaystyle G}$. As such, the group operation is only well-defined if ${\displaystyle N}$ is a normal subgroup.

[[quotient group]]

## Motivation for the name "quotient"

The quotient group ${\displaystyle G\,/\,N}$ can be compared to [division of integers](https://en.wikipedia.org/wiki/Integer_division "Integer division"). When dividing 12 by 3 one obtains the result 4 because one can regroup 12 objects into 4 subcollections of 3 objects. The quotient group is the same idea, although one ends up with a group for a final answer instead of a number. In general groups have more structure than an arbitrary collection of objects: in the quotient ⁠ ${\displaystyle G\,/\,N}$ ⁠, therefore the group structure is used to form a natural "regrouping". These are the cosets of ${\displaystyle N}$ in ⁠ ${\displaystyle G}$ ⁠. Because we started with a group and normal subgroup, the final quotient contains more information than just the number of cosets (which is what regular division yields), but instead has a group structure itself.

## Examples

### Even and odd integers

Consider the group of [integers](https://en.wikipedia.org/wiki/Integer "Integer") ${\displaystyle \mathbb {Z} }$ (under addition) and the subgroup ${\displaystyle 2\mathbb {Z} }$ consisting of all even integers. This is a normal subgroup, because ${\displaystyle \mathbb {Z} }$ is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"). There are only two cosets: the set of even integers and the set of odd integers, and therefore the quotient group ${\displaystyle \mathbb {Z} \,/\,2\mathbb {Z} }$ is the cyclic group with two elements. This quotient group is isomorphic with the set ${\displaystyle \left\{0,1\right\}}$ with addition modulo 2; informally, it is sometimes said that ${\displaystyle \mathbb {Z} \,/\,2\mathbb {Z} }$ *equals* the set ${\displaystyle \left\{0,1\right\}}$ with addition modulo 2.

**Example further explained...**

Let ${\displaystyle \gamma (m)}$ be the remainders of ${\displaystyle m\in \mathbb {Z} }$ when dividing by ⁠ ${\displaystyle 2}$ ⁠. Then, ${\displaystyle \gamma (m)=0}$ when ${\displaystyle m}$ is even and ${\displaystyle \gamma (m)=1}$ when ${\displaystyle m}$ is odd.

By definition of ⁠ ${\displaystyle \gamma }$ ⁠, the kernel of ⁠ ${\displaystyle \gamma }$ ⁠, ⁠ ${\displaystyle \ker(\gamma )=\{m\in \mathbb {Z}$ ⁠, is the set of all even integers.

Let ⁠ ${\displaystyle H=\ker(\gamma )}$ ⁠. Then, ${\displaystyle H}$ is a subgroup, because the identity in ⁠ ${\displaystyle \mathbb {Z} }$ ⁠, which is ⁠ ${\displaystyle 0}$ ⁠, is in ⁠ ${\displaystyle H}$ ⁠, the sum of two even integers is even and hence if ${\displaystyle m}$ and ${\displaystyle n}$ are in ⁠ ${\displaystyle H}$ ⁠, ${\displaystyle m+n}$ is in ${\displaystyle H}$ (closure) and if ${\displaystyle m}$ is even, ${\displaystyle -m}$ is also even and so ${\displaystyle H}$ contains its inverses.

Define ${\displaystyle \mu$ as ${\displaystyle \mu (aH)=\gamma (a)}$ for ${\displaystyle a\in \mathbb {Z} }$ and ${\displaystyle \mathbb {Z} /H}$ is the quotient group of left cosets; ⁠ ${\displaystyle \mathbb {Z} /H=\{H,1+H\}}$ ⁠.

Note that we have defined ⁠ ${\displaystyle \mu }$ ⁠, ${\displaystyle \mu (aH)}$ is ${\displaystyle 1}$ if ${\displaystyle a}$ is odd and ${\displaystyle 0}$ if ${\displaystyle a}$ is even.

Thus, ${\displaystyle \mu }$ is an isomorphism from ${\displaystyle \mathbb {Z} /H}$ to ⁠ ${\displaystyle \mathrm {Z} _{2}}$ ⁠.

### Remainders of integer division

A slight generalization of the last example. Once again consider the group of integers ${\displaystyle \mathbb {Z} }$ under addition. Let ⁠ ${\displaystyle n}$ ⁠ be any positive integer. We will consider the subgroup ${\displaystyle n\mathbb {Z} }$ of ${\displaystyle \mathbb {Z} }$ consisting of all multiples of ⁠ ${\displaystyle n}$ ⁠. Once again ${\displaystyle n\mathbb {Z} }$ is normal in ${\displaystyle \mathbb {Z} }$ because ${\displaystyle \mathbb {Z} }$ is abelian. The cosets are the collection ⁠ ${\displaystyle \left\{n\mathbb {Z} ,1+n\mathbb {Z} ,\;\ldots ,(n-2)+n\mathbb {Z} ,(n-1)+n\mathbb {Z} \right\}}$ ⁠. An integer ${\displaystyle k}$ belongs to the coset ⁠ ${\displaystyle r+n\mathbb {Z} }$ ⁠, where ${\displaystyle r}$ is the remainder when dividing ${\displaystyle k}$ by ⁠ ${\displaystyle n}$ ⁠. The quotient ${\displaystyle \mathbb {Z} \,/\,n\mathbb {Z} }$ can be thought of as the group of "remainders" modulo ⁠ ${\displaystyle n}$ ⁠. This is a [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") of order ⁠ ${\displaystyle n}$ ⁠.

### Complex integer roots of 1

![](https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Normal_subgroup_illustration.svg/250px-Normal_subgroup_illustration.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The cosets of the fourth roots of unity N in the twelfth roots of unity G.

The twelfth [roots of unity](https://en.wikipedia.org/wiki/Roots_of_unity "Roots of unity"), which are points on the [complex](https://en.wikipedia.org/wiki/Complex_number "Complex number") [unit circle](https://en.wikipedia.org/wiki/Unit_circle "Unit circle"), form a multiplicative abelian group ⁠ ${\displaystyle G}$ ⁠, shown on the picture on the right as colored balls with the number at each point giving its complex argument. Consider its subgroup ${\displaystyle N}$ made of the fourth roots of unity, shown as red balls. This normal subgroup splits the group into three cosets, shown in red, green and blue. One can check that the cosets form a group of three elements (the product of a red element with a blue element is blue, the inverse of a blue element is green, etc.). Thus, the quotient group ${\displaystyle G\,/\,N}$ is the group of three colors, which turns out to be the cyclic group with three elements.

### Real numbers modulo the integers

Consider the group of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") ${\displaystyle \mathbb {R} }$ under addition, and the subgroup ${\displaystyle \mathbb {Z} }$ of integers. Each coset of ${\displaystyle \mathbb {Z} }$ in ${\displaystyle \mathbb {R} }$ is a set of the form ⁠ ${\displaystyle a+\mathbb {Z} }$ ⁠, where ${\displaystyle a}$ is a real number. Since ${\displaystyle a_{1}+\mathbb {Z} }$ and ${\displaystyle a_{2}+\mathbb {Z} }$ are identical sets when the non- [integer parts](https://en.wikipedia.org/wiki/Integer_part "Integer part") of ${\displaystyle a_{1}}$ and ${\displaystyle a_{2}}$ are equal, one may impose the restriction ${\displaystyle 0\leq a<1}$ without change of meaning. Adding such cosets is done by adding the corresponding real numbers, and subtracting 1 if the result is greater than or equal to 1. The quotient group ${\displaystyle \mathbb {R} \,/\,\mathbb {Z} }$ is isomorphic to the [circle group](https://en.wikipedia.org/wiki/Circle_group "Circle group"), the group of [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") of [absolute value](https://en.wikipedia.org/wiki/Absolute_value "Absolute value") 1 under multiplication, or correspondingly, the group of [rotations](https://en.wikipedia.org/wiki/Rotation "Rotation") in 2D about the origin, that is, the special [orthogonal group](https://en.wikipedia.org/wiki/Orthogonal_group "Orthogonal group") ⁠ ${\displaystyle \mathrm {SO} (2)}$ ⁠. An isomorphism is given by ${\displaystyle f(a+\mathbb {Z} )=\exp(2\pi ia)}$ (see [Euler's identity](https://en.wikipedia.org/wiki/Euler's_identity "Euler's identity")).

### Matrices of real numbers

If ${\displaystyle G}$ is the group of invertible ${\displaystyle 3\times 3}$ real [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)"), and ${\displaystyle N}$ is the subgroup of ${\displaystyle 3\times 3}$ real matrices with [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") 1, then ${\displaystyle N}$ is normal in ${\displaystyle G}$ (since it is the [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") of the determinant [homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism")). The cosets of ${\displaystyle N}$ are the sets of matrices with a given determinant, and hence ${\displaystyle G\,/\,N}$ is isomorphic to the multiplicative group of non-zero real numbers. The group ${\displaystyle N}$ is known as the [special linear group](https://en.wikipedia.org/wiki/Special_linear_group "Special linear group") ⁠ ${\displaystyle \mathrm {SL} (3)}$ ⁠.

[[quotient group]]

### Integer multiplication

Consider the multiplicative group ⁠ ${\displaystyle G=(\mathbb {Z} _{n^{2}})^{\times }}$ ⁠. The set ${\displaystyle N}$ of ⁠ ${\displaystyle n}$ ⁠th residues is a multiplicative subgroup isomorphic to ⁠ ${\displaystyle (\mathbb {Z} _{n})^{\times }}$ ⁠. Then ${\displaystyle N}$ is normal in ${\displaystyle G}$ and the factor group ${\displaystyle G\,/\,N}$ has the cosets ⁠ ${\displaystyle N,(1+n)N,(1+n)2N,\;\ldots ,(1+n)n-1N}$ ⁠. The [Paillier cryptosystem](https://en.wikipedia.org/wiki/Paillier_cryptosystem "Paillier cryptosystem") is based on the [conjecture](https://en.wikipedia.org/wiki/Conjecture "Conjecture") that it is difficult to determine the coset of a random element of ${\displaystyle G}$ without knowing the factorization of ⁠ ${\displaystyle n}$ ⁠.

## Properties

The quotient group ${\displaystyle G\,/\,G}$ is [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") to the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group") (the group with one element), and ${\displaystyle G\,/\,\left\{e\right\}}$ is isomorphic to ⁠ ${\displaystyle G}$ ⁠.

The [order](https://en.wikipedia.org/wiki/Group_order "Group order") of ⁠ ${\displaystyle G\,/\,N}$ ⁠, by definition the number of elements, is equal to ⁠ ${\displaystyle \vert G:N\vert }$ ⁠, the [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup") of ${\displaystyle N}$ in ⁠ ${\displaystyle G}$ ⁠. If ${\displaystyle G}$ is finite, the index is also equal to the order of ${\displaystyle G}$ divided by the order of ⁠ ${\displaystyle N}$ ⁠. The set ${\displaystyle G\,/\,N}$ may be finite, although both ${\displaystyle G}$ and ${\displaystyle N}$ are infinite (for example, ⁠ ${\displaystyle \mathbb {Z} \,/\,2\mathbb {Z} }$ ⁠).

There is a "natural" [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective") [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") ⁠ ${\displaystyle \pi :G\rightarrow G\,/\,N}$ ⁠, sending each element ${\displaystyle g}$ of ${\displaystyle G}$ to the coset of ${\displaystyle N}$ to which ${\displaystyle g}$ belongs, that is: ⁠ ${\displaystyle \pi (g)=gN}$ ⁠. The mapping ${\displaystyle \pi }$ is sometimes called the *canonical projection of ${\displaystyle G}$ onto ⁠ ${\displaystyle G\,/\,N}$ ⁠*. Its [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") is ⁠ ${\displaystyle N}$ ⁠.

There is a bijective correspondence between the subgroups of ${\displaystyle G}$ that contain ${\displaystyle N}$ and the subgroups of ⁠ ${\displaystyle G\,/\,N}$ ⁠; if ${\displaystyle H}$ is a subgroup of ${\displaystyle G}$ containing ⁠ ${\displaystyle N}$ ⁠, then the corresponding subgroup of ${\displaystyle G\,/\,N}$ is ⁠ ${\displaystyle \pi (H)}$ ⁠. This correspondence holds for normal subgroups of ${\displaystyle G}$ and ${\displaystyle G\,/\,N}$ as well, and is formalized in the [lattice theorem](https://en.wikipedia.org/wiki/Lattice_theorem "Lattice theorem").

Several important properties of quotient groups are recorded in the [fundamental theorem on homomorphisms](https://en.wikipedia.org/wiki/Fundamental_theorem_on_homomorphisms "Fundamental theorem on homomorphisms") and the [isomorphism theorems](https://en.wikipedia.org/wiki/Isomorphism_theorem "Isomorphism theorem").

If ${\displaystyle G}$ is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), [nilpotent](https://en.wikipedia.org/wiki/Nilpotent_group "Nilpotent group"), [solvable](https://en.wikipedia.org/wiki/Solvable_group "Solvable group"), [cyclic](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") or [finitely generated](https://en.wikipedia.org/wiki/Generating_set_of_a_group "Generating set of a group"), then so is ⁠ ${\displaystyle G\,/\,N}$ ⁠.

If ${\displaystyle H}$ is a subgroup in a finite group ⁠ ${\displaystyle G}$ ⁠, and the order of ${\displaystyle H}$ is one half of the order of ⁠ ${\displaystyle G}$ ⁠, then ${\displaystyle H}$ is guaranteed to be a normal subgroup, so ${\displaystyle G\,/\,H}$ exists and is isomorphic to ⁠ ${\displaystyle \mathrm {C} _{2}}$ ⁠. This result can also be stated as "any subgroup of index 2 is normal", and in this form it applies also to infinite groups. Furthermore, if ${\displaystyle p}$ is the smallest [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") dividing the order of a finite group, ⁠ ${\displaystyle G}$ ⁠, then if ${\displaystyle G\,/\,H}$ has order ⁠ ${\displaystyle p}$ ⁠, ${\displaystyle H}$ must be a normal subgroup of ⁠ ${\displaystyle G}$ ⁠.[^4]

Given ${\displaystyle G}$ and a normal subgroup ⁠ ${\displaystyle N}$ ⁠, then ${\displaystyle G}$ is a [group extension](https://en.wikipedia.org/wiki/Group_extension "Group extension") of ${\displaystyle G\,/\,N}$ by ⁠ ${\displaystyle N}$ ⁠. One could ask whether this extension is trivial or split; in other words, one could ask whether ${\displaystyle G}$ is a [direct product](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups") or [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") of ${\displaystyle N}$ and ⁠ ${\displaystyle G\,/\,N}$ ⁠. This is a special case of the [extension problem](https://en.wikipedia.org/wiki/Extension_problem "Extension problem"). An example where the extension is not split is as follows: Let ⁠ ${\displaystyle G=\mathrm {Z} _{4}=\left\{0,1,2,3\right\}}$ ⁠, and ⁠ ${\displaystyle N=\left\{0,2\right\}}$ ⁠, which is isomorphic to ⁠ ${\displaystyle \mathrm {Z} _{2}}$ ⁠. Then ${\displaystyle G\,/\,N}$ is also isomorphic to ⁠ ${\displaystyle \mathrm {Z} _{2}}$ ⁠. But ${\displaystyle \mathrm {Z} _{2}}$ has only the trivial [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism"), so the only semi-direct product of ${\displaystyle N}$ and ${\displaystyle G\,/\,N}$ is the direct product. Since ${\displaystyle \mathrm {Z} _{4}}$ is different from ⁠ ${\displaystyle \mathrm {Z} _{2}\times \mathrm {Z} _{2}}$ ⁠, we conclude that ${\displaystyle G}$ is not a semi-direct product of ${\displaystyle N}$ and ⁠ ${\displaystyle G\,/\,N}$ ⁠.

## Quotients of Lie groups

If ${\displaystyle G}$ is a [Lie group](https://en.wikipedia.org/wiki/Lie_group "Lie group") and ${\displaystyle N}$ is a normal and (topologically) closed [Lie subgroup](https://en.wikipedia.org/wiki/Lie_subgroup "Lie subgroup") of ⁠ ${\displaystyle G}$ ⁠, the quotient ${\displaystyle G\,/\,N}$ is also a Lie group. In this case, the original group *${\displaystyle G}$* has the structure of a [fiber bundle](https://en.wikipedia.org/wiki/Fiber_bundle "Fiber bundle") (specifically, a [principal ⁠ ${\displaystyle N}$ ⁠-bundle](https://en.wikipedia.org/wiki/Principal_bundle "Principal bundle")), with base space ${\displaystyle G\,/\,N}$ and fiber ⁠ ${\displaystyle N}$ ⁠. The dimension of ${\displaystyle G\,/\,N}$ equals ⁠ ${\displaystyle \dim G-\dim N}$ ⁠.[^5]

Note that the condition that ${\displaystyle N}$ is closed is necessary. Indeed, if ${\displaystyle N}$ is not closed then the quotient space is not a [T1-space](https://en.wikipedia.org/wiki/T1-space "T1-space") (since there is a coset in the quotient which cannot be separated from the identity by an [open set](https://en.wikipedia.org/wiki/Open_set "Open set")), and thus not a [Hausdorff space](https://en.wikipedia.org/wiki/Hausdorff_space "Hausdorff space").

For a non-normal Lie subgroup ⁠ ${\displaystyle N}$ ⁠, the space ${\displaystyle G\,/\,N}$ of left cosets is not a group, but simply a [differentiable manifold](https://en.wikipedia.org/wiki/Differentiable_manifold "Differentiable manifold") on which ${\displaystyle G}$ acts. The result is known as a [homogeneous space](https://en.wikipedia.org/wiki/Homogeneous_space "Homogeneous space").

[^1]: Vinberg, Ė B. (2003). *A course in algebra*. Graduate studies in mathematics. Providence, R.I: American Mathematical Society. p. 157. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-3318-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-3318-6 "Special:BookSources/978-0-8218-3318-6").

[^2]: [Dummit & Foote (2003](#CITEREFDummitFoote2003), p. 95)

[^3]: Lang, Serge (2002). *Algebra* (Rev. 3rd ed.). New York: [Springer Science+Business Media](https://en.wikipedia.org/wiki/Springer_Science+Business_Media "Springer Science+Business Media"). p. 14. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9781461265511](https://en.wikipedia.org/wiki/Special:BookSources/9781461265511 "Special:BookSources/9781461265511").

[^4]: [Dummit & Foote (2003](#CITEREFDummitFoote2003), p. 120)

[^5]: John M. Lee, Introduction to Smooth Manifolds, Second Edition, theorem 21.17
