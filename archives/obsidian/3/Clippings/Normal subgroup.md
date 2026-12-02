---
title: "Normal subgroup"
source: "https://en.wikipedia.org/wiki/Normal_subgroup"
author:
  - "[[Wikipedia]]"
published: 2001-11-16
created: 2026-09-02
description:
tags:
  - "clippings"
---

In [abstract algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra"), [[normal subgroup]]

Normal subgroups are important because they (and only they) can be used to construct [quotient groups](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") of the given group. Furthermore, the normal subgroups of ${\displaystyle G}$ are precisely the [kernels](https://en.wikipedia.org/wiki/Kernel_of_a_homomorphism "Kernel of a homomorphism") of [group homomorphisms](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") with [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") ${\displaystyle G,}$ which means that they can be used to internally classify those homomorphisms.

[Évariste Galois](https://en.wikipedia.org/wiki/%C3%89variste_Galois "Évariste Galois") was the first to realize the importance of the existence of normal subgroups.[^3]

## Definitions

A [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") ${\displaystyle N}$ of a group ${\displaystyle G}$ is called a **normal subgroup** of ${\displaystyle G}$ if it is invariant under [conjugation](https://en.wikipedia.org/wiki/Inner_automorphism "Inner automorphism"); that is, the conjugation of an element of ${\displaystyle N}$ by an element of ${\displaystyle G}$ is always in ${\displaystyle N.}$ [^4] The usual notation for this relation is ${\displaystyle N\triangleleft G.}$

### Equivalent conditions

For any subgroup ${\displaystyle N}$ of ${\displaystyle G,}$ the following conditions are [equivalent](https://en.wikipedia.org/wiki/Logical_equivalence "Logical equivalence") to ${\displaystyle N}$ being a normal subgroup of ${\displaystyle G.}$ Therefore, any one of them may be taken as the definition.

- The image of conjugation of ${\displaystyle N}$ by any element of ${\displaystyle G}$ is a subset of ${\displaystyle N,}$ [^5] i.e., ${\displaystyle gNg^{-1}\subseteq N}$ for all ${\displaystyle g\in G}$.
- The image of conjugation of ${\displaystyle N}$ by any element of ${\displaystyle G}$ is equal to ${\displaystyle N,}$ [^5] i.e., ${\displaystyle gNg^{-1}=N}$ for all ${\displaystyle g\in G}$.
- For all ${\displaystyle g\in G,}$ the left and right [cosets](https://en.wikipedia.org/wiki/Coset "Coset") ${\displaystyle gN}$ and ${\displaystyle Ng}$ are equal.[^5]
- The sets of left and right [cosets](https://en.wikipedia.org/wiki/Coset "Coset") of ${\displaystyle N}$ in ${\displaystyle G}$ coincide.[^5]
- Multiplication in ${\displaystyle G}$ preserves the equivalence relation "is in the same left coset as". That is, for every ${\displaystyle g,g',h,h'\in G}$ satisfying ${\displaystyle gN=g'N}$ and ${\displaystyle hN=h'N}$, we have ${\displaystyle (gh)N=(g'h')N.}$
- There exists a group on the set of left cosets of ${\displaystyle N}$ where multiplication of any two left cosets ${\displaystyle gN}$ and ${\displaystyle hN}$ yields the left coset ${\displaystyle (gh)N}$. (This group is called the *quotient group* of ${\displaystyle G}$ *modulo* ${\displaystyle N}$, denoted ${\displaystyle G/N}$.)
- ${\displaystyle N}$ is a [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") of [conjugacy classes](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") of ${\displaystyle G.}$ [^3]
- ${\displaystyle N}$ is preserved by the [inner automorphisms](https://en.wikipedia.org/wiki/Inner_automorphism "Inner automorphism") of ${\displaystyle G.}$ [^6]
- There is some [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") ${\displaystyle G\to H}$ whose [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") is ${\displaystyle N.}$ [^3]
- There exists a group homomorphism ${\displaystyle \phi :G\to H}$ whose [fibers](https://en.wikipedia.org/wiki/Fiber_(mathematics) "Fiber (mathematics)") form a group where the identity element is ${\displaystyle N}$ and multiplication of any two fibers ${\displaystyle \phi ^{-1}(h_{1})}$ and ${\displaystyle \phi ^{-1}(h_{2})}$ yields the fiber ${\displaystyle \phi ^{-1}(h_{1}h_{2})}$. (This group is the same group ${\displaystyle G/N}$ mentioned above.)
- There is some [congruence relation](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation") on ${\displaystyle G}$ for which the [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") is ${\displaystyle N}$.
- For all ${\displaystyle n\in N}$ and ${\displaystyle g\in G,}$ the [commutator](https://en.wikipedia.org/wiki/Commutator "Commutator") ${\displaystyle [n,g]=n^{-1}g^{-1}ng}$ is in ${\displaystyle N.}$
- Any two elements commute modulo the normal subgroup membership relation. That is, for all ${\displaystyle g,h\in G,}$ ${\displaystyle gh\in N}$ if and only if ${\displaystyle hg\in N.}$

## Examples

For any group ${\displaystyle G,}$ the trivial subgroup ${\displaystyle \{e\}}$ consisting of just the identity element of ${\displaystyle G}$ is always a normal subgroup of ${\displaystyle G.}$ Likewise, ${\displaystyle G}$ itself is always a normal subgroup of ${\displaystyle G.}$ (If these are the only normal subgroups, then ${\displaystyle G}$ is said to be [simple](https://en.wikipedia.org/wiki/Simple_group "Simple group").) [^7] Other named normal subgroups of an arbitrary group include the [center of the group](https://en.wikipedia.org/wiki/Center_(group_theory) "Center (group theory)") (the set of elements that commute with all other elements) and the [commutator subgroup](https://en.wikipedia.org/wiki/Commutator_subgroup "Commutator subgroup") ${\displaystyle [G,G].}$ [^8] [^9] More generally, since conjugation is an isomorphism, any [characteristic subgroup](https://en.wikipedia.org/wiki/Characteristic_subgroup "Characteristic subgroup") is a normal subgroup.[^10]

If ${\displaystyle G}$ is an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") then every subgroup ${\displaystyle N}$ of ${\displaystyle G}$ is normal, because ${\displaystyle gN=\{gn\}_{n\in N}=\{ng\}_{n\in N}=Ng.}$ More generally, for any group ${\displaystyle G}$, every subgroup of the *center* ${\displaystyle Z(G)}$ of ${\displaystyle G}$ is normal in ${\displaystyle G}$. (In the special case that ${\displaystyle G}$ is abelian, the center is all of ${\displaystyle G}$, hence the fact that all subgroups of an abelian group are normal.) A group that is not abelian but for which every subgroup is normal is called a [Hamiltonian group](https://en.wikipedia.org/wiki/Hamiltonian_group "Hamiltonian group").[^11]

A concrete example of a normal subgroup is the subgroup ${\displaystyle N=\{(1),(123),(132)\}}$ of the [symmetric group](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group") ${\displaystyle S_{3},}$ consisting of the identity and both three-cycles. In particular, one can check that every coset of ${\displaystyle N}$ is either equal to ${\displaystyle N}$ itself or is equal to ${\displaystyle (12)N=\{(12),(23),(13)\}.}$ On the other hand, the subgroup ${\displaystyle H=\{(1),(12)\}}$ is not normal in ${\displaystyle S_{3}}$ since ${\displaystyle (123)H=\{(123),(13)\}\neq \{(123),(23)\}=H(123).}$ [^12] This illustrates the general fact that any subgroup ${\displaystyle H\leq G}$ of [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup") two is normal.

As an example of a normal subgroup within a [matrix group](https://en.wikipedia.org/wiki/Matrix_group "Matrix group"), consider the [general linear group](https://en.wikipedia.org/wiki/General_linear_group "General linear group") ${\displaystyle \mathrm {GL} _{n}(\mathbf {R} )}$ of all invertible ${\displaystyle n\times n}$ matrices with real entries under the operation of matrix multiplication and its subgroup ${\displaystyle \mathrm {SL} _{n}(\mathbf {R} )}$ of all ${\displaystyle n\times n}$ matrices of [determinant](https://en.wikipedia.org/wiki/Determinant_(mathematics) "Determinant (mathematics)") 1 (the [special linear group](https://en.wikipedia.org/wiki/Special_linear_group "Special linear group")). To see why the subgroup ${\displaystyle \mathrm {SL} _{n}(\mathbf {R} )}$ is normal in ${\displaystyle \mathrm {GL} _{n}(\mathbf {R} )}$, consider any matrix ${\displaystyle X}$ in ${\displaystyle \mathrm {SL} _{n}(\mathbf {R} )}$ and any invertible matrix ${\displaystyle A}$. Then using the two important identities ${\displaystyle \det(AB)=\det(A)\det(B)}$ and ${\displaystyle \det(A^{-1})=\det(A)^{-1}}$, one has that ${\displaystyle \det(AXA^{-1})=\det(A)\det(X)\det(A)^{-1}=\det(X)=1}$, and so ${\displaystyle AXA^{-1}\in \mathrm {SL} _{n}(\mathbf {R} )}$ as well. This means ${\displaystyle \mathrm {SL} _{n}(\mathbf {R} )}$ is closed under conjugation in ${\displaystyle \mathrm {GL} _{n}(\mathbf {R} )}$, so it is a normal subgroup.[^1]

In the [Rubik's Cube group](https://en.wikipedia.org/wiki/Rubik's_Cube_group "Rubik's Cube group"), the subgroups consisting of operations which only affect the orientations of either the corner pieces or the edge pieces are normal.[^13]

The [translation group](https://en.wikipedia.org/wiki/Translation_group "Translation group") is a normal subgroup of the [Euclidean group](https://en.wikipedia.org/wiki/Euclidean_group "Euclidean group") in any dimension.[^14] This means: applying a rigid transformation, followed by a translation and then the inverse rigid transformation, has the same effect as a single translation. By contrast, the subgroup of all [rotations](https://en.wikipedia.org/wiki/Rotation "Rotation") about the origin is *not* a normal subgroup of the Euclidean group, as long as the dimension is at least 2: first translating, then rotating about the origin, and then translating back will typically not fix the origin and will therefore not have the same effect as a single rotation about the origin.

## Properties

- If ${\displaystyle H}$ is a normal subgroup of ${\displaystyle G,}$ and ${\displaystyle K}$ is a subgroup of ${\displaystyle G}$ containing ${\displaystyle H,}$ then ${\displaystyle H}$ is a normal subgroup of ${\displaystyle K.}$ [^15]
- A normal subgroup of a normal subgroup of a group need not be normal in the group. That is, normality is not a [transitive relation](https://en.wikipedia.org/wiki/Transitive_relation "Transitive relation"). The smallest group exhibiting this phenomenon is the [dihedral group](https://en.wikipedia.org/wiki/Dihedral_group "Dihedral group") of order 8.[^16] However, a [characteristic subgroup](https://en.wikipedia.org/wiki/Characteristic_subgroup "Characteristic subgroup") of a normal subgroup is normal.[^17] A group in which normality is transitive is called a [T-group](https://en.wikipedia.org/wiki/T-group_(mathematics) "T-group (mathematics)").[^18]
- The two groups ${\displaystyle G}$ and ${\displaystyle H}$ are normal subgroups of their [direct product](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups") ${\displaystyle G\times H.}$
- If the group ${\displaystyle G}$ is a [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") ${\displaystyle G=N\rtimes H,}$ then ${\displaystyle N}$ is normal in ${\displaystyle G,}$ though ${\displaystyle H}$ need not be normal in ${\displaystyle G.}$
- If ${\displaystyle M}$ and ${\displaystyle N}$ are normal subgroups of an additive group ${\displaystyle G}$ such that ${\displaystyle G=M+N}$ and ${\displaystyle M\cap N=\{0\}}$, then ${\displaystyle G=M\oplus N.}$ [^19]
- Normality is preserved under surjective homomorphisms;[^20] that is, if ${\displaystyle G\to H}$ is a surjective group homomorphism and ${\displaystyle N}$ is normal in ${\displaystyle G,}$ then the image ${\displaystyle f(N)}$ is normal in ${\displaystyle H.}$
- Normality is preserved by taking [inverse images](https://en.wikipedia.org/wiki/Inverse_image "Inverse image");[^20] that is, if ${\displaystyle G\to H}$ is a group homomorphism and ${\displaystyle N}$ is normal in ${\displaystyle H,}$ then the inverse image ${\displaystyle f^{-1}(N)}$ is normal in ${\displaystyle G.}$
- Normality is preserved on taking [direct products](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups");[^21] that is, if ${\displaystyle N_{1}\triangleleft G_{1}}$ and ${\displaystyle N_{2}\triangleleft G_{2},}$ then ${\displaystyle N_{1}\times N_{2}\;\triangleleft \;G_{1}\times G_{2}.}$
- Every subgroup of [index](https://en.wikipedia.org/wiki/Index_(group_theory) "Index (group theory)") 2 is normal. More generally, a subgroup, ${\displaystyle H,}$ of finite index, ${\displaystyle n,}$ in ${\displaystyle G}$ contains a subgroup, ${\displaystyle K,}$ normal in ${\displaystyle G}$ and of index dividing ${\displaystyle n!}$ called the [normal core](https://en.wikipedia.org/wiki/Normal_core "Normal core"). In particular, if ${\displaystyle p}$ is the smallest prime dividing the order of ${\displaystyle G,}$ then every subgroup of index ${\displaystyle p}$ is normal.[^22]
- The fact that normal subgroups of ${\displaystyle G}$ are precisely the kernels of group homomorphisms defined on ${\displaystyle G}$ accounts for some of the importance of normal subgroups; they are a way to internally classify all homomorphisms defined on a group. For example, a non-identity finite group is [simple](https://en.wikipedia.org/wiki/Simple_group "Simple group") if and only if it is isomorphic to all of its non-identity homomorphic images,[^23] a finite group is [perfect](https://en.wikipedia.org/wiki/Perfect_group "Perfect group") if and only if it has no normal subgroups of prime [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup"), and a group is [imperfect](https://en.wikipedia.org/wiki/Imperfect_group "Imperfect group") if and only if the [derived subgroup](https://en.wikipedia.org/wiki/Derived_subgroup "Derived subgroup") is not supplemented by any proper normal subgroup.

### Lattice of normal subgroups

Given two normal subgroups, ${\displaystyle N}$ and ${\displaystyle M,}$ of ${\displaystyle G,}$ their intersection ${\displaystyle N\cap M}$ and their [product](https://en.wikipedia.org/wiki/Product_of_subgroups "Product of subgroups") ${\displaystyle NM=\{nm:n\in N\;{\text{ and }}\;m\in M\}}$ are also normal subgroups of ${\displaystyle G.}$

The normal subgroups of ${\displaystyle G}$ form a [lattice](https://en.wikipedia.org/wiki/Lattice_(order) "Lattice (order)") under [subset inclusion](https://en.wikipedia.org/wiki/Subset_inclusion "Subset inclusion") with [least element](https://en.wikipedia.org/wiki/Least_element "Least element"), ${\displaystyle \{e\},}$ and [greatest element](https://en.wikipedia.org/wiki/Greatest_element "Greatest element"), ${\displaystyle G.}$ The [meet](https://en.wikipedia.org/wiki/Meet_(lattice_theory) "Meet (lattice theory)") of two normal subgroups, ${\displaystyle N}$ and ${\displaystyle M,}$ in this lattice is their intersection and the [join](https://en.wikipedia.org/wiki/Join_(lattice_theory) "Join (lattice theory)") is their product.

The lattice is [complete](https://en.wikipedia.org/wiki/Complete_lattice "Complete lattice") and [modular](https://en.wikipedia.org/wiki/Modular_lattice "Modular lattice").[^21]

## Normal subgroups, quotient groups and homomorphisms

If ${\displaystyle N}$ is a normal subgroup, we can define a multiplication on cosets as follows:

$$
{\displaystyle \left(a_{1}N\right)\left(a_{2}N\right):=\left(a_{1}a_{2}\right)N.}
$$

 This relation defines a mapping ${\displaystyle G/N\times G/N\to G/N.}$ To show that this mapping is well-defined, one needs to prove that the choice of representative elements ${\displaystyle a_{1},a_{2}}$ does not affect the result. To this end, consider some other representative elements ${\displaystyle a_{1}'\in a_{1}N,a_{2}'\in a_{2}N.}$ Then there are ${\displaystyle n_{1},n_{2}\in N}$ such that ${\displaystyle a_{1}'=a_{1}n_{1},a_{2}'=a_{2}n_{2}.}$ It follows that

$$
{\displaystyle a_{1}'a_{2}'N=a_{1}n_{1}a_{2}n_{2}N=a_{1}a_{2}n_{1}'n_{2}N=a_{1}a_{2}N,}
$$

 where we also used the fact that ${\displaystyle N}$ is a *normal* subgroup, and therefore there is ${\displaystyle n_{1}'\in N}$ such that ${\displaystyle n_{1}a_{2}=a_{2}n_{1}'.}$ This proves that this product is a well-defined mapping between cosets.

With this operation, the set of cosets is itself a group, called the [quotient group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") and denoted with ${\displaystyle G/N.}$ There is a natural [homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism"), ${\displaystyle f:G\to G/N,}$ given by ${\displaystyle f(a)=aN.}$ This homomorphism maps ${\displaystyle N}$ into the identity element of ${\displaystyle G/N,}$ which is the coset ${\displaystyle eN=N,}$ [^24] that is, ${\displaystyle \ker(f)=N.}$

In general, a group homomorphism, ${\displaystyle f:G\to H}$ sends subgroups of ${\displaystyle G}$ to subgroups of ${\displaystyle H.}$ Also, the preimage of any subgroup of ${\displaystyle H}$ is a subgroup of ${\displaystyle G.}$ We call the preimage of the trivial group ${\displaystyle \{e\}}$ in ${\displaystyle H}$ the **[kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)")** of the homomorphism and denote it by ${\displaystyle \ker f.}$ As it turns out, the kernel is always normal and the image of ${\displaystyle G,f(G),}$ is always [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to ${\displaystyle G/\ker f}$ (the [first isomorphism theorem](https://en.wikipedia.org/wiki/First_isomorphism_theorem "First isomorphism theorem")).[^25] In fact, this correspondence is a bijection between the set of all quotient groups of ${\displaystyle G,G/N,}$ and the set of all homomorphic images of ${\displaystyle G}$ ([up to](https://en.wikipedia.org/wiki/Up_to "Up to") isomorphism).[^26] It is also easy to see that the kernel of the quotient map, ${\displaystyle f:G\to G/N,}$ is ${\displaystyle N}$ itself, so the normal subgroups are precisely the kernels of homomorphisms with [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") ${\displaystyle G.}$ [^27]

[^1]: In other language: ${\displaystyle \det }$ is a homomorphism from ${\displaystyle \mathrm {GL} _{n}(\mathbf {R} )}$ to the multiplicative subgroup ${\displaystyle \mathbf {R} ^{\times }}$, and ${\displaystyle \mathrm {SL} _{n}(\mathbf {R} )}$ is the kernel. Both arguments also work over the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), or indeed over an arbitrary [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)").

[^2]: [Bradley 2010](#CITEREFBradley2010), p. 12.

[^3]: [Cantrell 2000](#CITEREFCantrell2000), p. 160.

[^4]: [Dummit & Foote 2004](#CITEREFDummitFoote2004).

[^5]: [Hungerford 2003](#CITEREFHungerford2003), p. 41.

[^6]: [Fraleigh 2003](#CITEREFFraleigh2003), p. 141.

[^7]: [Robinson 1996](#CITEREFRobinson1996), p. 16.

[^8]: [Hungerford 2003](#CITEREFHungerford2003), p. 45.

[^9]: [Hall 1999](#CITEREFHall1999), p. 138.

[^10]: [Hall 1999](#CITEREFHall1999), p. 32.

[^11]: [Hall 1999](#CITEREFHall1999), p. 190.

[^12]: [Judson 2020](#CITEREFJudson2020), Section 10.1.

[^13]: [Bergvall et al. 2010](#CITEREFBergvallHynningHedbergMickelin2010), p. 96.

[^14]: [Thurston 1997](#CITEREFThurston1997), p. 218.

[^15]: [Hungerford 2003](#CITEREFHungerford2003), p. 42.

[^16]: [Robinson 1996](#CITEREFRobinson1996), p. 17.

[^17]: [Robinson 1996](#CITEREFRobinson1996), p. 28.

[^18]: [Robinson 1996](#CITEREFRobinson1996), p. 402.

[^19]: [Hungerford 2013](#CITEREFHungerford2013), p. 290.

[^20]: [Hall 1999](#CITEREFHall1999), p. 29.

[^21]: [Hungerford 2003](#CITEREFHungerford2003), p. 46.

[^22]: [Robinson 1996](#CITEREFRobinson1996), p. 36.

[^23]: [Dõmõsi & Nehaniv 2004](#CITEREFDõmõsiNehaniv2004), p. 7.

[^24]: [Hungerford 2003](#CITEREFHungerford2003), pp. 42–43.

[^25]: [Hungerford 2003](#CITEREFHungerford2003), p. 44.

[^26]: [Robinson 1996](#CITEREFRobinson1996), p. 20.

[^27]: [Hall 1999](#CITEREFHall1999), p. 27.
