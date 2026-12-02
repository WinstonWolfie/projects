---
title: "Quaternion"
source: "https://en.wikipedia.org/wiki/Quaternion"
author:
  - "[[Wikipedia]]"
published: 2001-10-14
created: 2026-08-27
description:
tags:
  - "clippings"
---
{% raw %}

[[quaternion]]

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Cayley_Q8_multiplication_graph.svg/250px-Cayley_Q8_multiplication_graph.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley graph of the quaternion group Q 8 showing the six cycles of multiplication by i, j and k. (If the image is opened in the Wikimedia Commons by clicking twice on it, cycles can be highlighted by hovering over or clicking on them.)

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), the **quaternions** form a [number system](https://en.wikipedia.org/wiki/Number_system "Number system") similar to the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), with the usual [arithmetical operations](https://en.wikipedia.org/wiki/Arithmetical_operations "Arithmetical operations") of [addition](https://en.wikipedia.org/wiki/Addition "Addition"), [subtraction](https://en.wikipedia.org/wiki/Subtraction "Subtraction"), [multiplication](https://en.wikipedia.org/wiki/Multiplication "Multiplication"), and [division](https://en.wikipedia.org/wiki/Division_(mathematics) "Division (mathematics)"), but with four [real-number](https://en.wikipedia.org/wiki/Real_number "Real number") components instead of two. Unlike with the complex numbers, quaternion multiplication is not [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative"), meaning that the result of multiplying two quaternions depends on their order. Quaternions can be used to represent [vectors](https://en.wikipedia.org/wiki/Vector_(mathematics_and_physics) "Vector (mathematics and physics)") in [three-dimensional space](https://en.wikipedia.org/wiki/Three-dimensional_space "Three-dimensional space"), which provides a definition of the quotient of two vectors.[^9] [^10]

Quaternions were first described by the Irish mathematician and physicist [William Rowan Hamilton](https://en.wikipedia.org/wiki/William_Rowan_Hamilton "William Rowan Hamilton") in 1843,[^11] [^12] and in his honor the set of all quaternions is conventionally denoted by ${\displaystyle \mathbb {H} }$ or **H**. A generic quaternion is usually represented in the form

$$
{\displaystyle a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} ,}
$$

 where the coefficients a, b, c, d are real numbers, and 1, **i**, **j**, **k** are the *basis vectors* or *basis elements*.[^13]

Quaternions are used in [pure mathematics](https://en.wikipedia.org/wiki/Pure_mathematics "Pure mathematics"), but also have practical uses in [applied mathematics](https://en.wikipedia.org/wiki/Applied_mathematics "Applied mathematics"), particularly for [calculations involving three-dimensional rotations](https://en.wikipedia.org/wiki/Quaternions_and_spatial_rotation "Quaternions and spatial rotation"), such as in [three-dimensional computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics "3D computer graphics"), [computer vision](https://en.wikipedia.org/wiki/Computer_vision "Computer vision"), robotics, [magnetic resonance imaging](https://en.wikipedia.org/wiki/Magnetic_resonance_imaging "Magnetic resonance imaging") [^14] and [crystallographic texture](https://en.wikipedia.org/wiki/Texture_(crystalline) "Texture (crystalline)") analysis.[^15] They can be used alongside other methods of rotation, such as [Euler angles](https://en.wikipedia.org/wiki/Euler_angles "Euler angles") and [rotation matrices](https://en.wikipedia.org/wiki/Rotation_matrix "Rotation matrix"), or as an alternative to them, depending on the application.

As an abstract mathematical structure, quaternions form a four-dimensional [associative](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") [normed](https://en.wikipedia.org/wiki/Composition_algebra "Composition algebra") [division algebra](https://en.wikipedia.org/wiki/Division_algebra "Division algebra") over the real numbers, and therefore a ring, also a [division ring](https://en.wikipedia.org/wiki/Division_ring "Division ring") and a [domain](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)"). Because of their non-commutative multiplication, they do not form a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"). The quaternions are also a special case of a [Clifford algebra](https://en.wikipedia.org/wiki/Clifford_algebra "Clifford algebra"), [classified](https://en.wikipedia.org/wiki/Classification_of_Clifford_algebras "Classification of Clifford algebras") as ${\displaystyle \operatorname {Cl} _{0,2}(\mathbb {R} )\cong \operatorname {Cl} _{3,0}^{+}(\mathbb {R} ).}$

According to the [Frobenius theorem](https://en.wikipedia.org/wiki/Frobenius_theorem_(real_division_algebras) "Frobenius theorem (real division algebras)"), the algebra ${\displaystyle \mathbb {H} }$ is one of only two finite-dimensional [division rings](https://en.wikipedia.org/wiki/Division_ring "Division ring") containing a proper [subring](https://en.wikipedia.org/wiki/Subring "Subring") [isomorphic](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") to the real numbers; the other being the complex numbers. These rings are also [Euclidean Hurwitz algebras](https://en.wikipedia.org/wiki/Hurwitz's_theorem_(composition_algebras) "Hurwitz's theorem (composition algebras)"), of which the quaternions are the largest [associative algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") (and hence the largest ring). Further extending the quaternions yields the [non-associative](https://en.wikipedia.org/wiki/Non-associative_algebra "Non-associative algebra") [octonions](https://en.wikipedia.org/wiki/Octonion "Octonion"), which is the last [normed division algebra](https://en.wikipedia.org/wiki/Normed_division_algebra "Normed division algebra") over the real numbers. The next extension gives the [sedenions](https://en.wikipedia.org/wiki/Sedenion "Sedenion"), which have [zero divisors](https://en.wikipedia.org/wiki/Zero_divisor "Zero divisor") and so cannot be a normed division algebra.[^16]

The [unit quaternions](https://en.wikipedia.org/wiki/Unit_quaternion "Unit quaternion") give a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") structure on the [3-sphere](https://en.wikipedia.org/wiki/3-sphere "3-sphere") S <sup>3</sup> isomorphic to the groups [Spin(3)](https://en.wikipedia.org/wiki/Spin(3) "Spin(3)") and [SU(2)](https://en.wikipedia.org/wiki/SU(2) "SU(2)"), i.e. the [universal cover](https://en.wikipedia.org/wiki/Universal_cover "Universal cover") group of [SO(3)](https://en.wikipedia.org/wiki/SO(3) "SO(3)"). The positive and negative basis vectors form the eight-element [quaternion group](https://en.wikipedia.org/wiki/Quaternion_group "Quaternion group").

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/b3/Quaternion_2.svg/250px-Quaternion_2.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Graphical representation of products of quaternion units as 90° rotations in the planes of 4 -dimensional space spanned by two of {1, i, j k }. The left factor can be viewed as being rotated by the right factor to arrive at the product. Visually ⋅ = − ( ). In blue: 1 = (1/ plane) / red −

## History

![](https://en.wikipedia.org/wiki/File:Inscription_on_Broom_Bridge_(Dublin)_regarding_the_discovery_of_Quaternions_multiplication_by_Sir_William_Rowan_Hamilton.jpg)

Quaternion plaque on Brougham (Broom) Bridge, Dublin, which reads: Here as he walked by on the 16th of October 1843 Sir William Rowan Hamilton in a flash of genius discovered the fundamental formula for quaternion multiplication i 2 = j k = −1 & cut it on a stone of this bridge

Quaternions were introduced by Hamilton in 1843.[^17] Important precursors to this work included [Euler's four-square identity](https://en.wikipedia.org/wiki/Euler's_four-square_identity "Euler's four-square identity") (1748) and [Olinde Rodrigues](https://en.wikipedia.org/wiki/Olinde_Rodrigues "Olinde Rodrigues") ' [parameterization of general rotations by four parameters](https://en.wikipedia.org/wiki/Euler%E2%80%93Rodrigues_parameters "Euler–Rodrigues parameters") (1840), but neither of these writers treated the four-parameter rotations as an algebra.[^18] [^19] [^1] [Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") had discovered quaternions in 1819, but this work was not published until 1900.[^20] [^21]

Hamilton knew that the complex numbers could be interpreted as [points](https://en.wikipedia.org/wiki/Point_(geometry) "Point (geometry)") in a [plane](https://en.wikipedia.org/wiki/Plane_(mathematics) "Plane (mathematics)"), and he was looking for a way to do the same for points in three-dimensional [space](https://en.wikipedia.org/wiki/Space "Space"). Points in space can be represented by their coordinates, which are triples of numbers, and for many years he had known how to add and subtract triples of numbers. However, for a long time, he had been stuck on the problem of multiplication and division. He could not figure out how to calculate the quotient of the coordinates of two points in space. In fact, [Ferdinand Georg Frobenius](https://en.wikipedia.org/wiki/Ferdinand_Georg_Frobenius "Ferdinand Georg Frobenius") later [proved](https://en.wikipedia.org/wiki/Frobenius_theorem_(real_division_algebras) "Frobenius theorem (real division algebras)") in 1877 that for a division algebra over the real numbers to be finite-dimensional and associative, it cannot be three-dimensional, and there are only three such division algebras: ${\displaystyle \mathbb {R,C} }$ (complex numbers) and ${\displaystyle \mathbb {H} }$ (quaternions) which have dimension 1, 2, and 4 respectively.

The great breakthrough in quaternions finally came on Monday 16 October 1843 in [Dublin](https://en.wikipedia.org/wiki/Dublin "Dublin"), when Hamilton was on his way to the [Royal Irish Academy](https://en.wikipedia.org/wiki/Royal_Irish_Academy "Royal Irish Academy") to preside at a council meeting. As he walked along the towpath of the [Royal Canal](https://en.wikipedia.org/wiki/Royal_Canal "Royal Canal") with his wife, the concepts behind quaternions were taking shape in his mind. When the answer dawned on him, Hamilton could not resist the urge to carve the defining formula for the quaternions into the stone of [Brougham Bridge](https://en.wikipedia.org/wiki/Broom_Bridge "Broom Bridge") with his pocket knife:

$$
{\displaystyle \mathbf {i} ^{2}=\mathbf {j} ^{2}=\mathbf {k} ^{2}=\mathbf {i\;j\;k} =-1}
$$

Although the carving has since faded away, there has been an annual pilgrimage since 1989, called the *[Hamilton Walk](https://en.wikipedia.org/wiki/Hamilton_Walk "Hamilton Walk")*, for scientists and mathematicians who process from the [Dunsink Observatory](https://en.wikipedia.org/wiki/Dunsink_Observatory "Dunsink Observatory") to the Royal Canal bridge in remembrance of Hamilton's discovery.

On the following day, Hamilton wrote a letter to his friend and fellow mathematician, [J.T. Graves](https://en.wikipedia.org/wiki/John_T._Graves "John T. Graves"), describing the train of thought that led to his discovery. The letter was later published in a letter to the *[Philosophical Magazine](https://en.wikipedia.org/wiki/Philosophical_Magazine "Philosophical Magazine")*;[^11] Hamilton states:

> And here there dawned on me the notion that we must admit, in some sense, a fourth dimension of space for the purpose of calculating with triples... An electric circuit seemed to close, and a spark flashed forth.[^11]

Hamilton called a quadruple with these rules of multiplication a *quaternion*, and he devoted most of the remainder of his life to studying and teaching them. [Hamilton's treatment](https://en.wikipedia.org/wiki/Classical_Hamiltonian_quaternions "Classical Hamiltonian quaternions") is more [geometric](https://en.wikipedia.org/wiki/Geometry "Geometry") than the modern approach, which emphasizes quaternions' [algebraic](https://en.wikipedia.org/wiki/Algebra "Algebra") properties. He founded a school of "quaternionists", and he tried to popularize quaternions in several books. The last and longest of his books, *Elements of Quaternions*,[^22] was 800 pages long; it was edited by [his son](https://en.wikipedia.org/wiki/William_Edwin_Hamilton "William Edwin Hamilton") and published shortly after his death.

After Hamilton's death, the Scottish mathematical physicist [Peter Tait](https://en.wikipedia.org/wiki/Peter_Guthrie_Tait "Peter Guthrie Tait") became the chief exponent of quaternions. At this time, quaternions were a mandatory examination topic in Dublin. Topics in physics and geometry that would now be described using vectors, such as [kinematics](https://en.wikipedia.org/wiki/Kinematics "Kinematics") in space and [Maxwell's equations](https://en.wikipedia.org/wiki/Maxwell's_equations "Maxwell's equations"), were described entirely in terms of quaternions. There was even a professional research association, the [Quaternion Association](https://en.wikipedia.org/wiki/Quaternion_Association "Quaternion Association"), devoted to the study of quaternions and other [hypercomplex number](https://en.wikipedia.org/wiki/Hypercomplex_number "Hypercomplex number") systems.[^23]

From the mid-1880s, quaternions began to be displaced by [vector analysis](https://en.wikipedia.org/wiki/Vector_analysis "Vector analysis"), which had been developed by [Josiah Willard Gibbs](https://en.wikipedia.org/wiki/Josiah_Willard_Gibbs "Josiah Willard Gibbs"), [Oliver Heaviside](https://en.wikipedia.org/wiki/Oliver_Heaviside "Oliver Heaviside"), and [Hermann von Helmholtz](https://en.wikipedia.org/wiki/Hermann_von_Helmholtz "Hermann von Helmholtz"). Vector analysis described the same phenomena as quaternions, so it borrowed some ideas and terminology liberally from the literature on quaternions. However, vector analysis was conceptually simpler and notationally cleaner, and eventually quaternions were relegated to a minor role in mathematics and [physics](https://en.wikipedia.org/wiki/Physics "Physics"). A side-effect of this transition is that [Hamilton's work](https://en.wikipedia.org/wiki/Classical_Hamiltonian_quaternions "Classical Hamiltonian quaternions") is difficult to comprehend for many modern readers. Hamilton's original definitions are unfamiliar and his writing style was wordy and difficult to follow.

However, quaternions have had a revival since the late 20th century, primarily due to their utility in [describing spatial rotations](https://en.wikipedia.org/wiki/Quaternions_and_spatial_rotation "Quaternions and spatial rotation"). The representations of rotations by quaternions are more compact and quicker to compute than the representations by [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)"). In addition, unlike Euler angles, they are not susceptible to " [gimbal lock](https://en.wikipedia.org/wiki/Gimbal_lock "Gimbal lock") ". For this reason, quaternions are used in [computer graphics](https://en.wikipedia.org/wiki/Computer_graphics "Computer graphics"),[^24] [^2] [computer vision](https://en.wikipedia.org/wiki/Computer_vision "Computer vision"), [robotics](https://en.wikipedia.org/wiki/Robotics "Robotics"),[^26] [nuclear magnetic resonance](https://en.wikipedia.org/wiki/Nuclear_magnetic_resonance "Nuclear magnetic resonance") image sampling,[^14] [control theory](https://en.wikipedia.org/wiki/Control_theory "Control theory"), [signal processing](https://en.wikipedia.org/wiki/Signal_processing "Signal processing"), [attitude control](https://en.wikipedia.org/wiki/Spacecraft_attitude_control "Spacecraft attitude control"), [physics](https://en.wikipedia.org/wiki/Physics "Physics"), [bioinformatics](https://en.wikipedia.org/wiki/Bioinformatics "Bioinformatics"), [molecular dynamics](https://en.wikipedia.org/wiki/Molecular_dynamics "Molecular dynamics"), [computer simulations](https://en.wikipedia.org/wiki/Computer_simulation "Computer simulation"), and [orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics "Orbital mechanics"). For example, it is common for the [attitude control](https://en.wikipedia.org/wiki/Spacecraft_attitude_control "Spacecraft attitude control") systems of spacecraft to be commanded in terms of quaternions. Quaternions also have contributed to [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), because of their relationships with the [quadratic forms](https://en.wikipedia.org/wiki/Quadratic_form "Quadratic form").[^27]

### Quaternions in physics

Hamilton had introduced [biquaternions](https://en.wikipedia.org/wiki/Biquaternion "Biquaternion") in his *Lectures on Quaternions*, and these were used by [Ludwik Silberstein](https://en.wikipedia.org/wiki/Ludwik_Silberstein "Ludwik Silberstein") in 1914 to exhibit the [Lorentz transformations](https://en.wikipedia.org/wiki/Lorentz_transformation "Lorentz transformation") of [special relativity](https://en.wikipedia.org/wiki/Special_relativity "Special relativity").[^28] This representation of Lorentz transformations was also used by [Cornelius Lanczos](https://en.wikipedia.org/wiki/Cornelius_Lanczos "Cornelius Lanczos") in 1949.[^29]

The finding of 1924 that in [quantum mechanics](https://en.wikipedia.org/wiki/Quantum_mechanics "Quantum mechanics") the [spin](https://en.wikipedia.org/wiki/Spin_(physics) "Spin (physics)") of an electron and other matter particles (known as [spinors](https://en.wikipedia.org/wiki/Spinors "Spinors")) can be described using quaternions (in the form of the famous [Pauli spin matrices](https://en.wikipedia.org/wiki/Pauli_matrices "Pauli matrices")) furthered their interest; quaternions helped to understand how rotations of electrons by 360° can be discerned from those by 720° (the " [Plate trick](https://en.wikipedia.org/wiki/Plate_trick "Plate trick") ").[^30] [^31] As of 2018, their use has not yet overtaken [rotation groups](https://en.wikipedia.org/wiki/Orthogonal_group "Orthogonal group").[^3]

[W. K. Clifford](https://en.wikipedia.org/wiki/W._K._Clifford "W. K. Clifford") [^33] (1845 − 1879) introduced his algebras as a tensor product ("compound of algebras") of quaternion algebras (and its even sub-algebra), a concept introduced by [B. Peirce](https://en.wikipedia.org/wiki/Benjamin_Peirce "Benjamin Peirce") [^34] (1809 − 1880). [R. Lipschitz](https://en.wikipedia.org/wiki/R._Lipschitz "R. Lipschitz") [^35] (1832 − 1903) rediscovered independently the even subalgebra. In 1922, [C. L. E. Moore](https://en.wikipedia.org/wiki/Clarence_Lemuel_Elisha_Moore "Clarence Lemuel Elisha Moore") [^36] (1876 − 1931) was to call [Lipschitz](https://en.wikipedia.org/wiki/Rudolf_Lipschitz "Rudolf Lipschitz") ' algebras "hyperquaternions". The term "hyperquaternion" designates nowadays both the tensor product of ${\displaystyle n}$ quaternion algebras ${\displaystyle \mathbb {H} ^{\otimes n}}$ and its even subalgebra ${\displaystyle \mathbb {H} ^{\otimes n-1}\otimes \mathbb {C} }$.[^37]

Examples of hyperquaternions are: ${\displaystyle \mathbb {H} ,\mathbb {H} ^{\otimes 2}=\mathbb {H} \otimes _{\mathbb {R} }\mathbb {H} }$ (isomorphic to the Clifford algebra ${\displaystyle Cl_{3,1}\mathbb {(R)} }$ and to ${\displaystyle 4\times 4}$ real matrices ${\displaystyle M(4,\mathbb {R} )}$) leading to applications in [special relativity](https://en.wikipedia.org/wiki/Special_relativity "Special relativity"). Its even subalgebra is ${\displaystyle \mathbb {H} \otimes \mathbb {C} }$ ([biquaternions](https://en.wikipedia.org/wiki/Biquaternions "Biquaternions")).[^38] [^39]

Another example is ${\displaystyle \mathbb {H} ^{\otimes 3}=M(4,\mathbb {H} )}$ yielding a [quaternionic matrix](https://en.wikipedia.org/wiki/Quaternionic_matrix "Quaternionic matrix") and its even subalgebra ${\displaystyle \mathbb {H} ^{\otimes 2}\otimes _{\mathbb {R} }\mathbb {C} }$ ([Dirac algebra](https://en.wikipedia.org/wiki/Dirac_algebra "Dirac algebra")).[^40] [^41] [^42]

## Definition

A *quaternion* is an [expression](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)") of the form

$$
{\displaystyle a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} ,}
$$

where a, b, c, d, are real numbers, and **i**, **j**, **k**, are [symbols](https://en.wikipedia.org/wiki/Symbol_(mathematics) "Symbol (mathematics)") that can be interpreted as unit-vectors pointing along the three spatial axes. In practice, if one of a, b, c, d is 0, the corresponding term is omitted; if a, b, c, d are all zero, the quaternion is the *zero quaternion*, denoted 0; if one of b, c, d equals 1, the corresponding term is written simply **i**, **j**, or **k**.

A quaternion ${\displaystyle q=a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} }$, can be decomposed into its *scalar part* ⁠ ${\displaystyle a}$ ⁠ (sometimes *real part*) and its *vector part* ${\displaystyle q-a=b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} }$ (sometimes *imaginary part*). A quaternion that equals its real part (that is, its vector part is zero) is called a **scalar quaternion** (sometimes *real quaternion* or simply *scalar*), and is identified with the corresponding real number. That is, the real numbers are *embedded* in the quaternions.[^4] A quaternion that equals its vector part is called a **vector quaternion** (sometimes *right quaternion*).

Quaternions form a 4-dimensional [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") over the real numbers, with ${\displaystyle \left\{1,\mathbf {i} ,\mathbf {j} ,\mathbf {k} \right\}}$ as a [basis](https://en.wikipedia.org/wiki/Basis_(linear_algebra) "Basis (linear algebra)"), by the component-wise addition

$$
{\displaystyle {\begin{aligned}&(a_{1}+b_{1}\mathbf {i} +c_{1}\mathbf {j} +d_{1}\mathbf {k} )+(a_{2}+b_{2}\mathbf {i} +c_{2}\mathbf {j} +d_{2}\mathbf {k} )\\[3mu]&\qquad =(a_{1}+a_{2})+(b_{1}+b_{2})\mathbf {i} +(c_{1}+c_{2})\mathbf {j} +(d_{1}+d_{2})\mathbf {k} ,\end{aligned}}}
$$

and the component-wise scalar multiplication

$$
{\displaystyle \lambda (a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} )=\lambda a+(\lambda b)\mathbf {i} +(\lambda c)\mathbf {j} +(\lambda d)\mathbf {k} .}
$$

A multiplicative group structure, called the *Hamilton product*, denoted by juxtaposition, can be defined on the quaternions in the following way:

- The scalar quaternion 1 is the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element").
- The scalar quaternions commute with all other quaternions, that is *aq* = *qa* for every quaternion q and every scalar quaternion a. In algebraic terminology this is to say that the field of the scalar quaternions is the [*center*](https://en.wikipedia.org/wiki/Center_(ring_theory) "Center (ring theory)") of the quaternion algebra.
- The product is first given for the basis elements, and then extended to all quaternions by using the [distributive property](https://en.wikipedia.org/wiki/Distributive_property "Distributive property") and the center property of the scalar quaternions (see below for details). The Hamilton product is not [commutative](https://en.wikipedia.org/wiki/Commutative_property "Commutative property"), but is [associative](https://en.wikipedia.org/wiki/Associative_property "Associative property"), thus the quaternions form an [associative algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") over the real numbers.
- Additionally, every nonzero quaternion has an inverse with respect to the Hamilton product:
	$$
	{\displaystyle (a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} )^{-1}={\frac {1}{a^{2}+b^{2}+c^{2}+d^{2}}}\,(a-b\,\mathbf {i} -c\,\mathbf {j} -d\,\mathbf {k} ).}
	$$

Thus the quaternions form a [division algebra](https://en.wikipedia.org/wiki/Division_algebra "Division algebra").

### Multiplication of basis elements

<table align="right"><caption><a href="https://en.wikipedia.org/wiki/Multiplication_table">Multiplication table</a></caption><tbody><tr><td width="15">↓ × →</td><th width="15">1</th><th width="15"><b>i</b></th><th width="15"><b>j</b></th><th width="15"><b>k</b></th></tr><tr><th>1</th><td>1</td><td><b>i</b></td><td><b>j</b></td><td><b>k</b></td></tr><tr><th><b>i</b></th><td><b>i</b></td><td>−1</td><td><b>k</b></td><td>− <b>j</b></td></tr><tr><th><b>j</b></th><td><b>j</b></td><td>− <b>k</b></td><td>−1</td><td><b>i</b></td></tr><tr><th><b>k</b></th><td><b>k</b></td><td><b>j</b></td><td>− <b>i</b></td><td>−1</td></tr><tr><td colspan="5">Non-commutativity is emphasized by colored squares</td></tr></tbody></table>

The multiplication of the basis elements, **i**, **j**, and **k**, with 1 is defined by the fact that 1 is a [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity"). That is,

$$
{\displaystyle \mathbf {i} \,1=1\,\mathbf {i} =\mathbf {i} ,\qquad \mathbf {j} \,1=1\,\mathbf {j} =\mathbf {j} ,\qquad \mathbf {k} \,1=1\,\mathbf {k} =\mathbf {k} .}
$$

The remaining products that Hamilton used to define multiplication are:

$$
{\displaystyle \mathbf {i} ^{2}=\mathbf {j} ^{2}=\mathbf {k} ^{2}=\mathbf {i\;j\;k} =-1.}
$$

From these, the additional rules can be derived:

$$
{\displaystyle {\begin{aligned}\mathbf {i\,j} &=-\mathbf {j\,i} =\mathbf {k} ,\qquad \mathbf {j\,k} =-\mathbf {k\,j} =\mathbf {i} ,\qquad \mathbf {k\,i} =-\mathbf {i\,k} =\mathbf {j} .\end{aligned}}}
$$

### Center

The [*center*](https://en.wikipedia.org/wiki/Center_(ring_theory) "Center (ring theory)") of a [noncommutative ring](https://en.wikipedia.org/wiki/Noncommutative_ring "Noncommutative ring") is the subring of elements c such that *cx* = *xc* for every x. The center of the quaternion algebra is the subfield of scalar quaternions. In fact, it is a part of the definition that the scalar quaternions belong to the center. Conversely, if *q* = *a* + *b* **i** + *c* **j** + *d* **k** belongs to the center, then

$$
{\displaystyle 0=\mathbf {i} \,q-q\,\mathbf {i} =2c\,\mathbf {i} \mathbf {j} +2d\,\mathbf {i} \mathbf {k} =2c\,\mathbf {k} -2d\,\mathbf {j} ,}
$$

and *c* = *d* = 0. A similar computation with **j** instead of **i** shows that one has also *b* = 0. Thus *q* = *a* is a scalar quaternion.

The quaternions form a division algebra. This means that the non-commutativity of multiplication is the only property that makes quaternions different from a field. This non-commutativity has some unexpected consequences, among them that a [polynomial equation](https://en.wikipedia.org/wiki/Polynomial_equation "Polynomial equation") over the quaternions can have more distinct solutions than the degree of the polynomial. For example, the equation *z* <sup>2</sup> + 1 = 0, has infinitely many quaternion solutions, which are the quaternions *z* = *b* **i** + *c* **j** + *d* **k** such that *b* <sup>2</sup> + *c* <sup>2</sup> + *d* <sup>2</sup> = 1. Thus these [imaginary units](https://en.wikipedia.org/wiki/Imaginary_unit "Imaginary unit") form a [unit sphere](https://en.wikipedia.org/wiki/Unit_sphere "Unit sphere") in the three-dimensional space of quaternion vectors.

### Hamilton product

For two elements *a* <sub>1</sub> + *b* <sub>1</sub> **i** + *c* <sub>1</sub> **j** + *d* <sub>1</sub> **k** and *a* <sub>2</sub> + *b* <sub>2</sub> **i** + *c* <sub>2</sub> **j** + *d* <sub>2</sub> **k**, their product, called the **Hamilton product** (*a* <sub>1</sub> + *b* <sub>1</sub> **i** + *c* <sub>1</sub> **j** + *d* <sub>1</sub> **k**) (*a* <sub>2</sub> + *b* <sub>2</sub> **i** + *c* <sub>2</sub> **j** + *d* <sub>2</sub> **k**), is determined by the products of the basis elements and the [distributive law](https://en.wikipedia.org/wiki/Distributive_law "Distributive law"). The distributive law makes it possible to expand the product so that it is a sum of products of basis elements. This gives the following expression:

$$
{\displaystyle {\begin{alignedat}{4}&a_{1}a_{2}&&+a_{1}b_{2}\mathbf {i} &&+a_{1}c_{2}\mathbf {j} &&+a_{1}d_{2}\mathbf {k} \\{}+{}&b_{1}a_{2}\mathbf {i} &&+b_{1}b_{2}\mathbf {i} ^{2}&&+b_{1}c_{2}\mathbf {ij} &&+b_{1}d_{2}\mathbf {ik} \\{}+{}&c_{1}a_{2}\mathbf {j} &&+c_{1}b_{2}\mathbf {ji} &&+c_{1}c_{2}\mathbf {j} ^{2}&&+c_{1}d_{2}\mathbf {jk} \\{}+{}&d_{1}a_{2}\mathbf {k} &&+d_{1}b_{2}\mathbf {ki} &&+d_{1}c_{2}\mathbf {kj} &&+d_{1}d_{2}\mathbf {k} ^{2}\end{alignedat}}}
$$

Now the basis elements can be multiplied using the rules given above to get:[^17]

$$
{\displaystyle {\begin{alignedat}{4}&a_{1}a_{2}&&-b_{1}b_{2}&&-c_{1}c_{2}&&-d_{1}d_{2}\\{}+{}(&a_{1}b_{2}&&+b_{1}a_{2}&&+c_{1}d_{2}&&-d_{1}c_{2})\mathbf {i} \\{}+{}(&a_{1}c_{2}&&-b_{1}d_{2}&&+c_{1}a_{2}&&+d_{1}b_{2})\mathbf {j} \\{}+{}(&a_{1}d_{2}&&+b_{1}c_{2}&&-c_{1}b_{2}&&+d_{1}a_{2})\mathbf {k} \end{alignedat}}}
$$

### Scalar and vector parts

A quaternion of the form *a* + 0 **i** + 0 **j** + 0 **k**, where a is a real number, is called a *scalar quaternion* (sometimes *real quaternion*), and a quaternion of the form 0 + *b* **i** + *c* **j** + *d* **k**, where b, c, and d are real numbers, and at least one of b, c, or d is nonzero, is called a *vector quaternion* (sometimes *right quaternion*). For any quaternion *a* + *b* **i** + *c* **j** + *d* **k**, a is called its *scalar part* and *b* **i** + *c* **j** + *d* **k** is called its *vector part*. Even though every quaternion can be viewed as a vector in a four-dimensional vector space, it is common to refer to the vector part as vectors in three-dimensional space. With this convention, a vector is the same as an element of the vector space ${\displaystyle \mathbb {R} ^{3}.}$ [^5]

Hamilton also called vector quaternions *right quaternions* [^45] [^46] and real numbers (considered as quaternions with zero vector part) *scalar quaternions*.

If a quaternion is divided up into its scalar part and its vector part, that is,

$$
{\displaystyle \mathbf {q} =(r,\,{\vec {v}}),\ \mathbf {q} \in \mathbb {H} ,\ r\in \mathbb {R} ,\ {\vec {v}}\in \mathbb {R} ^{3},}
$$

then the formulas for addition, multiplication, and multiplicative inverse are

$$
{\displaystyle {\begin{aligned}(r_{1},\,{\vec {v}}_{1})+(r_{2},\,{\vec {v}}_{2})&=(r_{1}+r_{2},\,{\vec {v}}_{1}+{\vec {v}}_{2}),\\[5mu](r_{1},\,{\vec {v}}_{1})(r_{2},\,{\vec {v}}_{2})&=(r_{1}r_{2}-{\vec {v}}_{1}\cdot {\vec {v}}_{2},\,r_{1}{\vec {v}}_{2}+r_{2}{\vec {v}}_{1}+{\vec {v}}_{1}\times {\vec {v}}_{2}),\\[5mu](r,\,{\vec {v}})^{-1}&=\left({\frac {r}{r^{2}+{\vec {v}}\cdot {\vec {v}}}},\ {\frac {-{\vec {v}}}{r^{2}+{\vec {v}}\cdot {\vec {v}}}}\right)\end{aligned}}}
$$

where " ${\displaystyle {}\cdot {}}$ " and " ${\displaystyle \times }$ " denote respectively the [dot product](https://en.wikipedia.org/wiki/Dot_product "Dot product") and the [cross product](https://en.wikipedia.org/wiki/Cross_product "Cross product").

## Conjugation, the norm, and reciprocal

Conjugation of quaternions is analogous to conjugation of complex numbers and to transposition (also known as reversal) of elements of Clifford algebras. To define it, let ${\displaystyle q=a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} }$ be a quaternion. The **[conjugate](https://en.wikipedia.org/wiki/Conjugate_(algebra) "Conjugate (algebra)")** of q is the quaternion ${\displaystyle q^{*}=a-b\,\mathbf {i} -c\,\mathbf {j} -d\,\mathbf {k} }$. It is denoted by *q* <sup>∗</sup>, *q <sup>t</sup>*, ${\displaystyle {\tilde {q}}}$, or *q*.[^17] Conjugation is an [involution](https://en.wikipedia.org/wiki/Involution_(mathematics) "Involution (mathematics)"), meaning that it is its own [inverse](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"), so conjugating an element twice returns the original element. The conjugate of a product of two quaternions is the product of the conjugates *in the reverse order*. That is, if p and q are quaternions, then (*pq*) <sup>∗</sup> = *q* <sup>∗</sup> *p* <sup>∗</sup>, not *p* <sup>∗</sup> *q* <sup>∗</sup>.

The conjugation of a quaternion, in contrast to the complex setting, can be expressed with multiplication and addition of quaternions:

$$
{\displaystyle q^{*}=-{\tfrac {1}{2}}(q+\mathbf {i} \,q\,\mathbf {i} +\mathbf {j} \,q\,\mathbf {j} +\mathbf {k} \,q\,\mathbf {k} ).}
$$

Conjugation can be used to extract the scalar and vector parts of a quaternion. The scalar part of p is ⁠12⁠(*p* + *p* <sup>∗</sup>), and the vector part of p is ⁠12⁠(*p* − *p* <sup>∗</sup>).

The [square root](https://en.wikipedia.org/wiki/Square_root "Square root") of the product of a quaternion with its conjugate is called its [*norm*](https://en.wikipedia.org/wiki/Norm_(mathematics) "Norm (mathematics)") and is denoted ‖ *q* ‖ (Hamilton called this quantity the [*tensor* of *q*](https://en.wikipedia.org/wiki/Tensor_of_a_quaternion "Tensor of a quaternion"), but this conflicts with the modern meaning of " [tensor](https://en.wikipedia.org/wiki/Tensor "Tensor") "). In formulas, this is expressed as follows:

$$
{\displaystyle \lVert q\rVert ={\sqrt {qq^{*}}}={\sqrt {q^{*}q}}={\sqrt {a^{2}+b^{2}+c^{2}+d^{2}}}}
$$

This is always a non-negative real number, and it is the same as the Euclidean norm on ${\displaystyle \mathbb {H} }$ considered as the vector space ${\displaystyle \mathbb {R} ^{4}}$. Multiplying a quaternion by a real number scales its norm by the absolute value of the number. That is, if α is real, then

$$
{\displaystyle \lVert \alpha q\rVert =\left|\alpha \right|\,\lVert q\rVert .}
$$

This is a special case of the fact that the norm is *multiplicative*, meaning that

$$
{\displaystyle \lVert pq\rVert =\lVert p\rVert \,\lVert q\rVert }
$$

for any two quaternions p and q. Multiplicativity is a consequence of the formula for the conjugate of a product. Alternatively it follows from the identity

$$
{\displaystyle \det {\begin{pmatrix}a+ib&id+c\\id-c&a-ib\end{pmatrix}}=a^{2}+b^{2}+c^{2}+d^{2},}
$$

(where i denotes the usual [imaginary unit](https://en.wikipedia.org/wiki/Imaginary_unit "Imaginary unit")) and hence from the multiplicative property of [determinants](https://en.wikipedia.org/wiki/Determinant "Determinant") of square matrices.

This norm makes it possible to define the **distance** *d* (*p*, *q*) between p and q as the norm of their difference:

$$
{\displaystyle d(p,q)=\lVert p-q\rVert .}
$$

This makes ${\displaystyle \mathbb {H} }$ a [metric space](https://en.wikipedia.org/wiki/Metric_space "Metric space"). Addition and multiplication are [continuous](https://en.wikipedia.org/wiki/Continuous_function_(topology) "Continuous function (topology)") in regard to the associated [metric topology](https://en.wikipedia.org/wiki/Metric_space#Open_and_closed_sets,_topology_and_convergence "Metric space"). This follows with exactly the same proof as for the real numbers ${\displaystyle \mathbb {R} }$ from the fact that ${\displaystyle \mathbb {H} }$ is a normed algebra.

### Unit quaternion

A **unit quaternion** is a quaternion of norm one. Dividing a nonzero quaternion q by its norm produces a unit quaternion **U** *q* called the *[versor](https://en.wikipedia.org/wiki/Versor "Versor")* of q:

$$
{\displaystyle \mathbf {U} q={\frac {q}{\lVert q\rVert }}.}
$$

Every nonzero quaternion has a unique [polar decomposition](https://en.wikipedia.org/wiki/Polar_decomposition "Polar decomposition") ${\displaystyle q=\lVert q\rVert \cdot \mathbf {U} q,}$ while the zero quaternion can be formed from any unit quaternion.

Using conjugation and the norm makes it possible to define the [reciprocal](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of a nonzero quaternion. The product of a quaternion with its reciprocal should equal 1, and the considerations above imply that the product of ${\displaystyle q}$ and ${\displaystyle q^{*}/\left\Vert q\right\|^{2}}$ is 1 (for either order of multiplication). So the *[reciprocal](https://en.wikipedia.org/wiki/Reciprocal_(mathematics) "Reciprocal (mathematics)")* of q is defined to be

$$
{\displaystyle q^{-1}={\frac {q^{*}}{\lVert q\rVert ^{2}}}.}
$$

Since the multiplication is non-commutative, the quotient quantities *p q* <sup>−1</sup> or *q* <sup>−1</sup> *p* are different (except if p and q have parallel vector parts): the notation ⁠ *p* *q* ⁠ is ambiguous and should not be used.

## Algebraic properties

![](https://upload.wikimedia.org/wikipedia/commons/thumb/c/c0/Cayley_graph_Q8.svg/250px-Cayley_graph_Q8.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley graph of Q 8. The red arrows represent multiplication on the right by i, and the green arrows represent multiplication on the right by j.

The set ${\displaystyle \mathbb {H} }$ of all quaternions is a vector space over the real numbers with [dimension](https://en.wikipedia.org/wiki/Dimension_(vector_space) "Dimension (vector space)") 4.[^6] Multiplication of quaternions is [associative](https://en.wikipedia.org/wiki/Associative "Associative") and [distributive](https://en.wikipedia.org/wiki/Distributive_property "Distributive property") over [vector addition](https://en.wikipedia.org/wiki/Vector_addition "Vector addition"), but it is not [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative"). Therefore, the quaternions, ${\displaystyle \mathbb {H} ,}$ are a non-commutative, associative algebra over the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"). Even though ${\displaystyle \mathbb {H} }$ embeds multiple *copies* of the complex numbers, it is not itself an *[associative algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra")* over the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number").

Because it is possible to divide quaternions, they form a division algebra. This is a structure similar to a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") except that it admits non-commutative multiplication. *Finite-dimensional [associative division algebras](https://en.wikipedia.org/wiki/Associative_division_algebra "Associative division algebra")* over the real numbers are very rare: The [Frobenius theorem](https://en.wikipedia.org/wiki/Frobenius_theorem_(real_division_algebras) "Frobenius theorem (real division algebras)") states that there are exactly three. Those are ${\displaystyle \mathbb {R} ,}$ ${\displaystyle \mathbb {C} ,}$ and ${\displaystyle \mathbb {H} .}$ The [norm](https://en.wikipedia.org/wiki/Norm_(mathematics) "Norm (mathematics)") makes the quaternions into a [*normed algebra*](https://en.wikipedia.org/wiki/Composition_algebra "Composition algebra"), and normed division algebras over the real numbers are also very rare: [Hurwitz's theorem](https://en.wikipedia.org/wiki/Hurwitz's_theorem_(composition_algebras) "Hurwitz's theorem (composition algebras)") says that there are only four: ${\displaystyle \mathbb {R} ,}$ ${\displaystyle \mathbb {C} ,}$ ${\displaystyle \mathbb {H} ,}$ and ${\displaystyle \mathbb {O} }$ (the [octonions](https://en.wikipedia.org/wiki/Octonion "Octonion")). The quaternions are also an example of a [composition algebra](https://en.wikipedia.org/wiki/Composition_algebra "Composition algebra") and of a unital [Banach algebra](https://en.wikipedia.org/wiki/Banach_algebra "Banach algebra").

![](https://en.wikipedia.org/wiki/File:Quaternion-multiplication-cayley-3d-with-legend.png)

Three-dimensional graph of Q 8. Red, green and blue arrows represent multiplication by i, j, and k, respectively. Multiplication by negative numbers is omitted for clarity.

Because the product of any two basis vectors is plus or minus another basis vector, the set {±1, ± **i**, ± **j**, ± **k** } forms a group under multiplication. This [non-abelian group](https://en.wikipedia.org/wiki/Non-abelian_group "Non-abelian group") is called the quaternion group and is denoted Q <sub>8</sub>. The real [group ring](https://en.wikipedia.org/wiki/Group_ring "Group ring") of Q <sub>8</sub> is a ring ${\displaystyle \mathbb {R} [\mathrm {Q} _{8}]}$ which is also an eight-dimensional vector space over ${\displaystyle \mathbb {R} .}$ It has one basis vector for each element of ${\displaystyle \mathrm {Q} _{8}.}$ The quaternions are isomorphic to the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of ${\displaystyle \mathbb {R} [\mathrm {Q} _{8}]}$ by the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by the elements 1 + (−1), **i** + (− **i**), **j** + (− **j**), and **k** + (− **k**). Here the first term in each of the sums is one of the basis elements 1, **i**, **j**, and **k**, and the second term is one of basis elements −1, − **i**, − **j**, and − **k**, not the additive inverses of 1, **i**, **j**, and **k**.

## Quaternions and three-dimensional geometry

The vector part of a quaternion can be interpreted as a coordinate vector in ${\displaystyle \mathbb {R} ^{3};}$ therefore, the algebraic operations of the quaternions reflect the geometry of ${\displaystyle \mathbb {R} ^{3}.}$ Operations such as the vector dot and cross products can be defined in terms of quaternions, and this makes it possible to apply quaternion techniques wherever spatial vectors arise. A useful application of quaternions has been to interpolate the orientations of key-frames in computer graphics.[^24]

For the remainder of this section, **i**, **j**, and **k** will denote both the three imaginary [^47] basis vectors of ${\displaystyle \mathbb {H} }$ and a basis for ${\displaystyle \mathbb {R} ^{3}.}$ Replacing **i** by − **i**, **j** by − **j**, and **k** by − **k** sends a vector to its [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse"), so the additive inverse of a vector is the same as its conjugate as a quaternion. For this reason, conjugation is sometimes called the *spatial inverse*.

For two vector quaternions *p* = *b* <sub>1</sub> **i** + *c* <sub>1</sub> **j** + *d* <sub>1</sub> **k** and *q* = *b* <sub>2</sub> **i** + *c* <sub>2</sub> **j** + *d* <sub>2</sub> **k** their [dot product](https://en.wikipedia.org/wiki/Dot_product "Dot product"), by analogy to vectors in ${\displaystyle \mathbb {R} ^{3},}$ is

$$
{\displaystyle p\cdot q=b_{1}b_{2}+c_{1}c_{2}+d_{1}d_{2}.}
$$

It can also be expressed in a component-free manner as

$$
{\displaystyle p\cdot q=\textstyle {\frac {1}{2}}(p^{*}q+q^{*}p)=\textstyle {\frac {1}{2}}(pq^{*}+qp^{*}).}
$$

This is equal to the scalar parts of the products *pq* <sup>∗</sup>, *qp* <sup>∗</sup>, *p* <sup>∗</sup> *q*, and *q* <sup>∗</sup> *p*. Note that their vector parts are different.

The [cross product](https://en.wikipedia.org/wiki/Cross_product "Cross product") of p and q relative to the orientation determined by the ordered basis **i**, **j**, and **k** is

$$
{\displaystyle p\times q=(c_{1}d_{2}-d_{1}c_{2})\mathbf {i} +(d_{1}b_{2}-b_{1}d_{2})\mathbf {j} +(b_{1}c_{2}-c_{1}b_{2})\mathbf {k} .}
$$

(Recall that the orientation is necessary to determine the sign.) This is equal to the vector part of the product *pq* (as quaternions), as well as the vector part of − *q* <sup>∗</sup> *p* <sup>∗</sup>. It also has the formula

$$
{\displaystyle p\times q=\textstyle {\tfrac {1}{2}}(pq-qp).}
$$

For the [commutator](https://en.wikipedia.org/wiki/Commutator#Ring_theory "Commutator"), \[*p*, *q*\] = *pq* − *qp*, of two vector quaternions one obtains

$$
{\displaystyle [p,q]=2p\times q,}
$$

which gives the commutation relationship

$$
{\displaystyle qp=pq-2p\times q.}
$$

In general, let p and q be quaternions and write

$$
{\displaystyle {\begin{aligned}p&=p_{\text{s}}+p_{\text{v}},\\[5mu]q&=q_{\text{s}}+q_{\text{v}},\end{aligned}}}
$$

where *p* <sub>s</sub> and *q* <sub>s</sub> are the scalar parts, and *p* <sub>v</sub> and *q* <sub>v</sub> are the vector parts of p and q. Then we have the formula

$$
{\displaystyle pq=(pq)_{\text{s}}+(pq)_{\text{v}}=(p_{\text{s}}q_{\text{s}}-p_{\text{v}}\cdot q_{\text{v}})+(p_{\text{s}}q_{\text{v}}+q_{\text{s}}p_{\text{v}}+p_{\text{v}}\times q_{\text{v}}).}
$$

This shows that the noncommutativity of quaternion multiplication comes from the multiplication of vector quaternions. It also shows that two quaternions commute if and only if their vector parts are collinear. Hamilton [^48] showed that this product computes the third vertex of a spherical triangle from two given vertices and their associated arc-lengths, which is also an algebra of points in [Elliptic geometry](https://en.wikipedia.org/wiki/Elliptic_geometry "Elliptic geometry").

Unit quaternions can be identified with rotations in ${\displaystyle \mathbb {R} ^{3}}$ and were called [versors](https://en.wikipedia.org/wiki/Versor "Versor") by Hamilton.[^48] Also see [Quaternions and spatial rotation](https://en.wikipedia.org/wiki/Quaternions_and_spatial_rotation "Quaternions and spatial rotation") for more information about modeling three-dimensional rotations using quaternions.

See [Hanson](https://en.wikipedia.org/wiki/Andrew_J._Hanson "Andrew J. Hanson") (2005) [^49] for visualization of quaternions.

## Matrix representations

Just as complex numbers can be [represented as matrices](https://en.wikipedia.org/wiki/Matrix_representation_of_complex_numbers "Matrix representation of complex numbers"), so can quaternions. There are at least two ways of representing quaternions as matrices in such a way that quaternion addition and multiplication correspond to matrix addition and [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"). One is to use 2 × 2 complex matrices, and the other is to use 4 × 4 [real](https://en.wikipedia.org/wiki/Real_number "Real number") matrices. In each case, the representation given is one of a family of linearly related representations. These are [injective](https://en.wikipedia.org/wiki/Injective_function "Injective function") [homomorphisms](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") from ${\displaystyle \mathbb {H} }$ to the [matrix rings](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") M(2,**C**) and M(4,**R**), respectively.

### Representation as complex 2 × 2 matrices

The quaternion *a* + *b* **i** + *c* **j** + *d* **k** can be represented using a complex 2 × 2 matrix as

$$
{\displaystyle {\begin{bmatrix}{\phantom {-}}a+bi&c+di\\-c+di&a-bi\end{bmatrix}}.}
$$

This representation has the following properties:

- Constraining any two of b, c, and d to zero produces a representation of complex numbers. For example, setting *c* = *d* = 0 produces a diagonal complex matrix representation of complex numbers, and setting *b* = *d* = 0 produces a real matrix representation.
- The norm of a quaternion (the square root of the product with its conjugate, as with complex numbers) is the square root of the [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") of the corresponding matrix.
- The scalar part of a quaternion is one half of the [matrix trace](https://en.wikipedia.org/wiki/Matrix_trace "Matrix trace").
- The conjugate of a quaternion corresponds to the [conjugate transpose](https://en.wikipedia.org/wiki/Conjugate_transpose "Conjugate transpose") of the matrix.
- By restriction this representation yields a [group isomorphism](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") between the subgroup of unit quaternions and their image [SU(2)](https://en.wikipedia.org/wiki/SU(2) "SU(2)"). Topologically, the [unit quaternions](https://en.wikipedia.org/wiki/Unit_quaternion "Unit quaternion") are the 3-sphere, so the underlying space of SU(2) is also a 3-sphere. The group SU(2) is important for describing [spin](https://en.wikipedia.org/wiki/Spin_(physics) "Spin (physics)") in quantum mechanics; see [Pauli matrices](https://en.wikipedia.org/wiki/Pauli_matrices "Pauli matrices").
- There is a strong relation between quaternions and [Pauli matrices](https://en.wikipedia.org/wiki/Pauli_matrices "Pauli matrices"). The 2 × 2 complex matrix above can be written as ${\displaystyle a\,I+b\,i\,\sigma _{3}+c\,i\,\sigma _{2}+d\,i\,\sigma _{1},}$ so in this representation the quaternion units {1, **i**, **j**, **k** } correspond to ${\displaystyle \left\{I,i\,\sigma _{3},i\,\sigma _{2},i\,\sigma _{1}\right\}}$ = ${\displaystyle \left\{I,\sigma _{1}\,\sigma _{2},\sigma _{3}\,\sigma _{1},\sigma _{2}\,\sigma _{3}\right\}}$. Multiplying any two Pauli matrices always yields a quaternion unit matrix, all of them except for −1. One obtains −1 via **i** <sup>2</sup> = **j** <sup>2</sup> = **k** <sup>2</sup> = **i j k** = −1; e.g. the last equality is
	$$
	{\displaystyle \mathbf {i\;j\;k} =\sigma _{1}\,\sigma _{2}\,\sigma _{3}\,\sigma _{1}\,\sigma _{2}\,\sigma _{3}=-1.}
	$$

The representation in M(2,**C**) is not unique: A different convention, that preserves the direction of cyclic ordering between the quaternions and the Pauli matrices, is to choose

$$
{\displaystyle 1\mapsto \mathbf {I} ,\quad \mathbf {i} \mapsto -i\,\sigma _{1}=-\sigma _{2}\,\sigma _{3},\quad \mathbf {j} \mapsto -i\,\sigma _{2}=-\sigma _{3}\,\sigma _{1},\quad \mathbf {k} \mapsto -i\,\sigma _{3}=-\sigma _{1}\,\sigma _{2},}
$$

This gives an alternative representation,[^50]

$$
{\displaystyle a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} \mapsto {\begin{bmatrix}a-d\,i&-c-b\,i\\c-b\,i&{\phantom {-}}a+d\,i\end{bmatrix}}.}
$$

### Representation as real 4 × 4 matrices

Using 4 × 4 real matrices, that same quaternion can be written as

$$
{\displaystyle {\begin{aligned}\left[{\begin{array}{rrrr}a&-b&-c&-d\\b&a&-d&c\\c&d&a&-b\\d&-c&b&a\end{array}}\right]&=a\left[{\begin{array}{rrrr}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{array}}\right]+b\left[{\begin{array}{rrrr}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{array}}\right]\\[10mu]&\qquad +c\left[{\begin{array}{rrrr}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{array}}\right]+d\left[{\begin{array}{rrrr}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{array}}\right].\end{aligned}}}
$$

However, the representation of quaternions in M(4,ℝ) is not unique. For example, the same quaternion can also be represented as

$$
{\displaystyle {\begin{aligned}\left[{\begin{array}{rrrr}a&d&-b&-c\\-d&a&c&-b\\b&-c&a&-d\\c&b&d&a\end{array}}\right]&=a\left[{\begin{array}{rrrr}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{array}}\right]+b\left[{\begin{array}{rrrr}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{array}}\right]\\[10mu]&\qquad +c\left[{\begin{array}{rrrr}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{array}}\right]+d\left[{\begin{array}{rrrr}0&1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&1&0\end{array}}\right].\end{aligned}}}
$$

There are 48 distinct matrix representations of this form, in which one of the matrices represents the scalar part and the other three are all skew-symmetric. More precisely, there are 48 sets of quadruples of matrices with these symmetry constraints, such that a function sending 1, **i**, **j**, and **k** to the matrices in the quadruple is a [homomorphism](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism"), that is, it sends sums and products of quaternions to sums and products of matrices.[^51] In this representation, the conjugate of a quaternion corresponds to the [transpose](https://en.wikipedia.org/wiki/Transpose "Transpose") of the matrix. The fourth power of the norm of a quaternion is the [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") of the corresponding matrix. The scalar part of a quaternion is one quarter of the matrix trace. As with the 2 × 2 complex representation above, complex numbers can again be produced by constraining the coefficients suitably; for example, as block diagonal matrices with two 2 × 2 blocks by setting   *c* = *d* = 0.

Each 4 × 4 matrix representation of quaternions corresponds to a multiplication table of unit quaternions. For example, the last matrix representation given above corresponds to the multiplication table

| ↓ × → | a | d | −b | −c |
| --- | --- | --- | --- | --- |
| a | a | d | −b | −c |
| −d | −d | a | c | −b |
| b | b | −c | a | −d |
| c | c | b | d | a |

which is isomorphic, through ${\displaystyle \{a\mapsto 1,\ b\mapsto i,\ c\mapsto j,\ d\mapsto k\},}$ to

| ↓ × → | 1 | **k** | − **i** | − **j** |
| --- | --- | --- | --- | --- |
| 1 | 1 | **k** | − **i** | − **j** |
| − **k** | − **k** | 1 | **j** | − **i** |
| **i** | **i** | − **j** | 1 | − **k** |
| **j** | **j** | **i** | **k** | 1 |

Constraining any such multiplication table to have the identity in the first row and column and for the signs of the row headers to be opposite to those of the column headers, then there are 3 possible choices for the second column (ignoring sign), 2 possible choices for the third column (ignoring sign), and 1 possible choice for the fourth column (ignoring sign); that makes 6 possibilities. Then, the second column can be chosen to be either positive or negative, the third column can be chosen to be positive or negative, and the fourth column can be chosen to be positive or negative, giving 8 possibilities for the sign. Multiplying the possibilities for the letter positions and for their signs yields 48. Then replacing 1 with a, **i** with b, **j** with c, and **k** with d and removing the row and column headers yields a matrix representation of *a* + *b* **i** + *c* **j** + *d* **k**.

## Lagrange's four-square theorem

Quaternions are also used in one of the proofs of Lagrange's four-square theorem in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), which states that every nonnegative integer is the sum of four integer squares. As well as being an elegant theorem in its own right, Lagrange's four square theorem has useful applications in areas of mathematics outside number theory, such as [combinatorial design](https://en.wikipedia.org/wiki/Combinatorial_design "Combinatorial design") theory. The quaternion-based proof uses [Hurwitz quaternions](https://en.wikipedia.org/wiki/Hurwitz_quaternion "Hurwitz quaternion"), a subring of the ring of all quaternions for which there is an analog of the [Euclidean algorithm](https://en.wikipedia.org/wiki/Euclidean_algorithm "Euclidean algorithm").

## Quaternions as pairs of complex numbers

Quaternions can be represented as pairs of complex numbers. From this perspective, quaternions are the result of applying the [Cayley–Dickson construction](https://en.wikipedia.org/wiki/Cayley%E2%80%93Dickson_construction "Cayley–Dickson construction") to the complex numbers. This is a generalization of the construction of the complex numbers as pairs of real numbers.

Let ${\displaystyle \mathbb {C} ^{2}}$ be a two-dimensional vector space over the complex numbers. Choose a basis consisting of two elements 1 and **j**. A vector in ${\displaystyle \mathbb {C} ^{2}}$ can be written in terms of the basis elements 1 and **j** as

$$
{\displaystyle (a+b\,i)1+(c+d\,i)\mathbf {j} .}
$$

If we define **j** <sup>2</sup> = −1 and *i* **j** = − **j** *i*, then we can multiply two vectors using the distributive law. Using **k** as an abbreviated notation for the product *i* **j** leads to the same rules for multiplication as the usual quaternions. Therefore, the above vector of complex numbers corresponds to the quaternion *a* + *b i* + *c* **j** + *d* **k**. If we write the elements of ${\displaystyle \mathbb {C} ^{2}}$ as ordered pairs and quaternions as quadruples, then the correspondence is

$$
{\displaystyle (a+bi,\,c+di)\leftrightarrow (a,\,b,\,c,\,d).}
$$

## Square roots

### Square roots of −1

In the complex numbers, ${\displaystyle \mathbb {C} ,}$ there are exactly two numbers, i and − *i*, that give −1 when squared. In ${\displaystyle \mathbb {H} }$ there are infinitely many square roots of minus one: the quaternion solution for the square root of −1 is the unit [sphere](https://en.wikipedia.org/wiki/Sphere "Sphere") in ${\displaystyle \mathbb {R} ^{3}.}$ To see this, let *q* = *a* + *b* **i** + *c* **j** + *d* **k** be a quaternion, and assume that its square is −1. In terms of a, b, c, and d, this means

$$
{\displaystyle {\begin{aligned}a^{2}-b^{2}-c^{2}-d^{2}&=-1,{\vphantom {x^{|}}}\\[3mu]2ab&=0,\\[3mu]2ac&=0,\\[3mu]2ad&=0.\end{aligned}}}
$$

To satisfy the last three equations, either *a* = 0 or b, c, and d are all 0. The latter is impossible because *a* is a real number and the first equation would imply that *a* <sup>2</sup> = −1. Therefore, *a* = 0 and *b* <sup>2</sup> + *c* <sup>2</sup> + *d* <sup>2</sup> = 1. In other words: A quaternion squares to −1 if and only if it is a vector quaternion with norm 1. By definition, the set of all such vectors forms the unit sphere.

Only negative real quaternions have infinitely many square roots. All others have just two (or one in the case of 0).[^7]

#### As a union of complex planes

Each [antipodal pair](https://en.wikipedia.org/wiki/Antipodal_points "Antipodal points") of square roots of −1 creates a distinct copy of the complex numbers inside the quaternions. If *q* <sup>2</sup> = −1, then the copy is the [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of the function

$$
{\displaystyle a+bi\mapsto a+bq.}
$$

This is an [injective](https://en.wikipedia.org/wiki/Injective_function "Injective function") [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") from ${\displaystyle \mathbb {C} }$ to ${\displaystyle \mathbb {H} ,}$ which defines a field [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") from ${\displaystyle \mathbb {C} }$ onto its [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)"). The images of the embeddings corresponding to +q and −q are identical.

Every non-real quaternion generates a [subalgebra](https://en.wikipedia.org/wiki/Subalgebra "Subalgebra") of the quaternions that is isomorphic to ${\displaystyle \mathbb {C} }$, and is thus a planar subspace of ${\displaystyle \mathbb {H} }$: write q as the sum of its scalar part and its vector part:

$$
{\displaystyle q=q_{s}+{\vec {q}}_{v}.}
$$

Decompose the vector part further as the product of its norm and its [versor](https://en.wikipedia.org/wiki/Versor "Versor"):

$$
{\displaystyle q=q_{s}+\lVert {\vec {q}}_{v}\rVert \cdot \mathbf {U} \,{\vec {q}}_{v}=q_{s}+\|{\vec {q}}_{v}\|\,{\frac {{\vec {q}}_{v}}{\|{\vec {q}}_{v}\|}}.}
$$

(This is not the same as ${\displaystyle q_{s}+\lVert q\rVert \cdot \mathbf {U} q.}$) The versor of the vector part of q, ${\displaystyle \mathbf {U} {\vec {q}}_{v},}$ is a right versor with –1 as its square. A straightforward verification shows that

$$
{\displaystyle a+bi\mapsto a+b\mathbf {U} {\vec {q}}_{v}}
$$

 defines an injective [homomorphism](https://en.wikipedia.org/wiki/Algebra_homomorphism "Algebra homomorphism") of [normed algebras](https://en.wikipedia.org/wiki/Normed_algebra "Normed algebra") from ${\displaystyle \mathbb {C} }$ into the quaternions. Under this homomorphism, q is the image of the complex number ${\displaystyle q_{s}+\lVert {\vec {q}}_{v}\rVert i.}$

As ${\displaystyle \mathbb {H} }$ is the [union](https://en.wikipedia.org/wiki/Union_(set_theory)#Arbitrary_unions "Union (set theory)") of the images of all these homomorphisms, one can view the quaternions as a [pencil of planes](https://en.wikipedia.org/wiki/Pencil_of_planes "Pencil of planes") intersecting on the [real line](https://en.wikipedia.org/wiki/Real_line "Real line"). Each of these [complex planes](https://en.wikipedia.org/wiki/Complex_plane "Complex plane") contains exactly one pair of [antipodal points](https://en.wikipedia.org/wiki/Antipodal_points "Antipodal points") of the sphere of square roots of minus one.

#### Commutative subrings

The relationship of quaternions to each other within the complex subplanes of ${\displaystyle \mathbb {H} }$ can also be identified and expressed in terms of commutative [subrings](https://en.wikipedia.org/wiki/Subring "Subring"). Specifically, since two quaternions p and q commute (i.e., *p q* = *q p*) only if they lie in the same complex subplane of ${\displaystyle \mathbb {H} ,}$ the profile of ${\displaystyle \mathbb {H} }$ as a union of complex planes arises when one seeks to find all commutative subrings of the quaternion [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)").

### Square roots of arbitrary quaternions

Any quaternion ${\displaystyle \mathbf {q} =(r,\,{\vec {v}})}$ (represented here in scalar–vector representation) has at least one square root ${\displaystyle {\sqrt {\mathbf {q} }}=(x,\,{\vec {y}})}$ which solves the equation ${\displaystyle ({\sqrt {\mathbf {q} }})^{2}=(x,\,{\vec {y}})^{2}=\mathbf {q} .}$ Looking at the scalar and vector parts in this equation separately yields two equations, which when solved gives the solutions

$$
{\displaystyle {\sqrt {\mathbf {q} }}={\sqrt {(r,\,{\vec {v}})}}=\pm \left({\sqrt {{\tfrac {1}{2}}{\bigl (}\|\mathbf {q} \|+r{\bigr )}}},\ {\frac {\vec {v}}{\|{\vec {v}}\|}}{\sqrt {{\tfrac {1}{2}}{\bigl (}\|\mathbf {q} \|-r{\bigr )}}}\right),}
$$

where ${\textstyle \|{\vec {v}}\|={\sqrt {{\vec {v}}\cdot {\vec {v}}}}}$ is the norm of ${\displaystyle {\vec {v}}}$ and ${\textstyle \|\mathbf {q} \|={\sqrt {\mathbf {q} ^{*}\mathbf {q} }}={\sqrt {r^{2}+\|{\vec {v}}\|^{2}}}}$ is the norm of ${\displaystyle \mathbf {q} .}$ For any scalar quaternion ${\displaystyle \mathbf {q} }$, this equation provides the correct square roots if ${\textstyle {\vec {v}}/\|{\vec {v}}\|}$ is interpreted as an arbitrary unit vector.

Therefore, nonzero, non-scalar quaternions, or positive scalar quaternions, have exactly two roots, while 0 has exactly one root (0), and negative scalar quaternions have infinitely many roots, which are the vector quaternions located on ${\displaystyle \{0\}\times S^{2}{\bigl (}{\sqrt {-r}}{\bigr )}}$, i.e., where the scalar part is zero and the vector part is located on the [2-sphere](https://en.wikipedia.org/wiki/N-sphere "N-sphere") with radius ${\displaystyle {\sqrt {-r}}.}$

## Functions of a quaternion variable

![](https://en.wikipedia.org/wiki/File:Quaternion_Julia_x=-0,75_y=-0,14.jpg)

The Julia sets and Mandelbrot sets can be extended to the Quaternions, but they must use cross sections to be rendered visually in 3 dimensions. This Julia set is cross sectioned at the x y plane.

Like functions of a [complex variable](https://en.wikipedia.org/wiki/Complex_variable "Complex variable"), functions of a quaternion variable suggest useful physical models. For example, the original electric and magnetic fields described by Maxwell were functions of a quaternion variable. Examples of other functions include the extension of the [Mandelbrot set](https://en.wikipedia.org/wiki/Mandelbrot_set "Mandelbrot set") and [Julia sets](https://en.wikipedia.org/wiki/Julia_set "Julia set") into 4-dimensional space.[^55]

### Exponential, logarithm, and power functions

A function of a quaternion can be defined from a power series with real coefficients. For example, given a quaternion,

$$
{\displaystyle q=a+b\,\mathbf {i} +c\,\mathbf {j} +d\,\mathbf {k} =a+\mathbf {v} ,}
$$

the exponential is computed as [^56]

$$
{\displaystyle \exp(q)=\sum _{n=0}^{\infty }{\frac {q^{n}}{n!}}=e^{a}{\biggl (}{\cos \|\mathbf {v} \|}+{\frac {\mathbf {v} }{\|\mathbf {v} \|}}\sin \|\mathbf {v} \|{\biggr )},}
$$

and the logarithm is [^56]

$$
{\displaystyle \ln(q)=\ln \|q\|+{\frac {\mathbf {v} }{\|\mathbf {v} \|}}\arccos {\frac {a}{\|q\|}}.}
$$

It follows that the polar decomposition of a quaternion may be written

$$
{\displaystyle q=\|q\|e^{\varphi {\hat {n}}}=\|q\|{\bigl (}{\cos(\varphi )+{\hat {n}}\,\sin(\varphi )}{\bigr )},}
$$

where the [angle](https://en.wikipedia.org/wiki/Angle "Angle") ${\displaystyle \varphi }$ [^8]

$$
{\displaystyle a=\|q\|\,\cos(\varphi )}
$$

and the unit vector ${\displaystyle {\hat {n}}}$ is defined by:

$$
{\displaystyle \mathbf {v} ={\hat {n}}\|\mathbf {v} \|={\hat {n}}\|q\|\,\sin(\varphi ).}
$$

Any unit quaternion may be expressed in polar form as:

$$
{\displaystyle q=\exp {({\hat {n}}\varphi )}.}
$$

The [power](https://en.wikipedia.org/wiki/Power_(mathematics) "Power (mathematics)") of a quaternion raised to an arbitrary (real) exponent x is given by:

$$
{\displaystyle q^{x}=\|q\|^{x}e^{{\hat {n}}x\varphi }=\|q\|^{x}{\bigl (}\cos(x\varphi )+{\hat {n}}\sin(x\varphi ){\bigr )}.}
$$

### Geodesic norm

The [geodesic distance](https://en.wikipedia.org/wiki/Great-circle_distance "Great-circle distance") *d* <sub>g</sub> (*p*, *q*) between unit quaternions p and q is defined as:[^58]

$$
{\displaystyle d_{\text{g}}(p,q)=\lVert \ln(p^{-1}q)\rVert .}
$$

and amounts to the absolute value of half the angle subtended by p and q along a [great arc](https://en.wikipedia.org/wiki/Arc_(geometry) "Arc (geometry)") of the S <sup>3</sup> sphere. This angle can also be computed from the quaternion [dot product](https://en.wikipedia.org/wiki/Dot_product "Dot product") without the logarithm as:

$$
{\displaystyle d_{\text{g}}(p,q)={\arccos }{\bigl (}2(p\cdot q)^{2}-1{\bigr )}.}
$$

## Three-dimensional and four-dimensional rotation groups

The word " [conjugation](https://en.wikipedia.org/wiki/Conjugation_(group_theory) "Conjugation (group theory)") ", besides the meaning given above, can also mean taking an element a to *r a r* <sup>−1</sup> where r is some nonzero quaternion. All [elements that are conjugate to a given element](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") (in this sense of the word conjugate) have the same real part and the same norm of the vector part. (Thus the conjugate in the other sense is one of the conjugates in this sense.) [^59]

Thus the multiplicative group of nonzero quaternions acts by conjugation on the copy of ${\displaystyle \mathbb {R} ^{3}}$ consisting of quaternions with real part equal to zero. Conjugation by a unit quaternion (a quaternion of absolute value 1) with real part cos(*φ*) is a rotation by an angle 2 *φ*, the axis of the rotation being the direction of the vector part. The advantages of quaternions are:[^60]

- Avoiding [gimbal lock](https://en.wikipedia.org/wiki/Gimbal_lock "Gimbal lock"), a problem with systems such as Euler angles.
- Faster and more compact than matrices.
- Nonsingular representation (compared with Euler angles for example).
- Pairs of unit quaternions represent a rotation in [4D](https://en.wikipedia.org/wiki/Four-dimensional_space "Four-dimensional space") space (see *[Rotations in 4-dimensional Euclidean space: Algebra of 4D rotations](https://en.wikipedia.org/wiki/Rotations_in_4-dimensional_Euclidean_space#Algebra_of_4D_rotations "Rotations in 4-dimensional Euclidean space")*).

The set of all unit quaternions ([versors](https://en.wikipedia.org/wiki/Versor "Versor")) forms a 3-sphere *S* <sup>3</sup> and a group (a [Lie group](https://en.wikipedia.org/wiki/Lie_group "Lie group")) under multiplication, [double covering](https://en.wikipedia.org/wiki/Covering_space#Properties "Covering space") the group ${\displaystyle {\text{SO}}(3,\mathbb {R} )}$ of real orthogonal 3×3 [matrices](https://en.wikipedia.org/wiki/Orthogonal_matrix "Orthogonal matrix") of [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") 1 since *two* unit quaternions correspond to every rotation under the above correspondence. See [plate trick](https://en.wikipedia.org/wiki/Plate_trick "Plate trick").

The image of a subgroup of versors is a [point group](https://en.wikipedia.org/wiki/Point_groups_in_three_dimensions "Point groups in three dimensions"), and conversely, the preimage of a point group is a subgroup of versors. The preimage of a finite point group is called by the same name, with the prefix **binary**. For instance, the preimage of the [icosahedral group](https://en.wikipedia.org/wiki/Icosahedral_group "Icosahedral group") is the [binary icosahedral group](https://en.wikipedia.org/wiki/Binary_icosahedral_group "Binary icosahedral group").

The versors' group is isomorphic to SU(2), the group of complex [unitary](https://en.wikipedia.org/wiki/Unitary_matrix "Unitary matrix") 2 × 2 matrices of [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") 1.

Let A be the set of quaternions of the form *a* + *b* **i** + *c* **j** + *d* **k** where a, b, c, and d are either all [integers](https://en.wikipedia.org/wiki/Integer "Integer") or all [half-integers](https://en.wikipedia.org/wiki/Half-integer "Half-integer"). The set A is a ring (in fact a [domain](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)")) and a [lattice](https://en.wikipedia.org/wiki/Lattice_(group) "Lattice (group)") and is called the ring of Hurwitz quaternions. There are 24 unit quaternions in this ring, and they are the vertices of a [regular 24 cell](https://en.wikipedia.org/wiki/24-cell "24-cell") with [Schläfli symbol](https://en.wikipedia.org/wiki/Schl%C3%A4fli_symbol "Schläfli symbol")  {3,4,3}. They correspond to the double cover of the rotational symmetry group of the regular [tetrahedron](https://en.wikipedia.org/wiki/Tetrahedron "Tetrahedron"). Similarly, the vertices of a [regular 600 cell](https://en.wikipedia.org/wiki/600-cell "600-cell") with Schläfli symbol  {3,3,5}  can be taken as the unit [icosians](https://en.wikipedia.org/wiki/Icosian "Icosian"), corresponding to the double cover of the rotational symmetry group of the [regular icosahedron](https://en.wikipedia.org/wiki/Regular_icosahedron "Regular icosahedron"). The double cover of the rotational symmetry group of the regular [octahedron](https://en.wikipedia.org/wiki/Octahedron "Octahedron") corresponds to the quaternions that represent the vertices of the [disphenoidal 288-cell](https://en.wikipedia.org/wiki/Disphenoidal_288-cell "Disphenoidal 288-cell").[^61]

## Quaternion algebras

The Quaternions can be generalized into further algebras called *quaternion algebras*. Take F to be any field with characteristic different from 2, and a and b to be elements of F; a four-dimensional unitary associative algebra can be defined over F with basis 1, **i**, **j**, and **i j**, where **i** <sup>2</sup> = *a*, **j** <sup>2</sup> = *b* and **i j** = − **j i** (so **(i j)** <sup>2</sup> = − *a b*).

Quaternion algebras are isomorphic to the algebra of 2×2 matrices over F or form division algebras over F, depending on the choice of a and b.

## Quaternions as the even part of Cl3,0(ℝ)

The usefulness of quaternions for geometrical computations can be generalised to other dimensions by identifying the quaternions as the even part ${\displaystyle \operatorname {Cl} _{3,0}^{+}(\mathbb {R} )}$ of the Clifford algebra ${\displaystyle \operatorname {Cl} _{3,0}(\mathbb {R} ).}$ This is an associative multivector algebra built up from fundamental basis elements [*σ* <sub>1</sub>, *σ* <sub>2</sub>, *σ* <sub>3</sub>](https://en.wikipedia.org/wiki/Pauli_matrices "Pauli matrices") using the product rules

$$
{\displaystyle \sigma _{1}^{2}=\sigma _{2}^{2}=\sigma _{3}^{2}=1,}
$$

$$
{\displaystyle \sigma _{m}\sigma _{n}=-\sigma _{n}\sigma _{m}\qquad (m\neq n).}
$$

If these fundamental basis elements are taken to represent vectors in 3D space, then it turns out that the *reflection* of a vector r in a plane perpendicular to a unit vector w can be written:

$$
{\displaystyle r^{\prime }=-w\,r\,w.}
$$

Two reflections make a rotation by an angle twice the angle between the two reflection planes, so

$$
{\displaystyle r^{\prime \prime }=\sigma _{2}\sigma _{1}\,r\,\sigma _{1}\sigma _{2}}
$$

corresponds to a rotation of 180° in the plane containing *σ* <sub>1</sub> and *σ* <sub>2</sub>. This is very similar to the corresponding quaternion formula,

$$
{\displaystyle r^{\prime \prime }=-\mathbf {k} \,r\,\mathbf {k} .}
$$

Indeed, the two structures ${\displaystyle \operatorname {Cl} _{3,0}^{+}(\mathbb {R} )}$ and ${\displaystyle \mathbb {H} }$ are [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic"). One natural identification is

$$
{\displaystyle 1\mapsto 1,\quad \mathbf {i} \mapsto -\sigma _{2}\sigma _{3},\quad \mathbf {j} \mapsto -\sigma _{3}\sigma _{1},\quad \mathbf {k} \mapsto -\sigma _{1}\sigma _{2},}
$$

and it is straightforward to confirm that this preserves the Hamilton relations

$$
{\displaystyle \mathbf {i} ^{2}=\mathbf {j} ^{2}=\mathbf {k} ^{2}=\mathbf {i\,j\,k} =-1.}
$$

In this picture, so-called "vector quaternions" (that is, pure imaginary quaternions) correspond not to vectors but to [bivectors](https://en.wikipedia.org/wiki/Bivector "Bivector") – quantities with [magnitudes](https://en.wikipedia.org/wiki/Magnitude_(mathematics) "Magnitude (mathematics)") and [orientations](https://en.wikipedia.org/wiki/Orientation_(mathematics) "Orientation (mathematics)") associated with particular 2D *planes* rather than 1D *directions*. The relation to complex numbers becomes clearer, too: in 2D, with two vector directions *σ* <sub>1</sub> and *σ* <sub>2</sub>, there is only one bivector basis element *σ* <sub>1</sub> *σ* <sub>2</sub>, so only one imaginary. But in 3D, with three vector directions, there are three bivector basis elements *σ* <sub>2</sub> *σ* <sub>3</sub>, *σ* <sub>3</sub> *σ* <sub>1</sub>, *σ* <sub>1</sub> *σ* <sub>2</sub>, so three imaginaries.

This reasoning extends further. In the Clifford algebra ${\displaystyle \operatorname {Cl} _{4,0}(\mathbb {R} ),}$ there are six bivector basis elements, since with four different basic vector directions, six different pairs and therefore six different linearly independent planes can be defined. Rotations in such spaces using these generalisations of quaternions, called [rotors](https://en.wikipedia.org/wiki/Rotor_(mathematics) "Rotor (mathematics)"), can be very useful for applications involving [homogeneous coordinates](https://en.wikipedia.org/wiki/Homogeneous_coordinates "Homogeneous coordinates"). But it is only in 3D that the number of basis bivectors equals the number of basis vectors, and each bivector can be identified as a [pseudovector](https://en.wikipedia.org/wiki/Pseudovector "Pseudovector").

There are several advantages for placing quaternions in this wider setting:[^62]

- Rotors are a natural part of geometric algebra and easily understood as the encoding of a double reflection.
- In geometric algebra, a rotor and the objects it acts on live in the same space. This eliminates the need to change representations and to encode new data structures and methods, which is traditionally required when augmenting linear algebra with quaternions.
- Rotors are universally applicable to any element of the algebra, not just vectors and other quaternions, but also lines, planes, circles, spheres, rays, and so on.
- In the [conformal model](https://en.wikipedia.org/wiki/Conformal_geometric_algebra "Conformal geometric algebra") of Euclidean geometry, rotors allow the encoding of rotation, translation and scaling in a single element of the algebra, universally acting on any element. In particular, this means that rotors can represent rotations around an arbitrary axis, whereas quaternions are limited to an axis through the origin.
- Rotor-encoded transformations make interpolation particularly straightforward.
- Rotors carry over naturally to [pseudo-Euclidean spaces](https://en.wikipedia.org/wiki/Pseudo-Euclidean_space "Pseudo-Euclidean space"), for example, the [Minkowski space](https://en.wikipedia.org/wiki/Minkowski_space "Minkowski space") of [special relativity](https://en.wikipedia.org/wiki/Special_relativity "Special relativity"). In such spaces rotors can be used to efficiently represent [Lorentz boosts](https://en.wikipedia.org/wiki/Lorentz_boost "Lorentz boost"), and to interpret formulas involving the [gamma matrices](https://en.wikipedia.org/wiki/Gamma_matrices "Gamma matrices").

For further detail about the geometrical uses of Clifford algebras, see [Geometric algebra](https://en.wikipedia.org/wiki/Geometric_algebra "Geometric algebra").

## Brauer group

The quaternions are "essentially" the only (non-trivial) [central simple algebra](https://en.wikipedia.org/wiki/Central_simple_algebra "Central simple algebra") (CSA) over the real numbers, in the sense that every CSA over the real numbers is [Brauer equivalent](https://en.wikipedia.org/wiki/Brauer_equivalent "Brauer equivalent") to either the real numbers or the quaternions. Explicitly, the [Brauer group](https://en.wikipedia.org/wiki/Brauer_group "Brauer group") of the real numbers consists of two classes, represented by the real numbers and the quaternions, where the Brauer group is the set of all CSAs, up to equivalence relation of one CSA being a [matrix ring](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") over another. By the [Artin–Wedderburn theorem](https://en.wikipedia.org/wiki/Artin%E2%80%93Wedderburn_theorem "Artin–Wedderburn theorem") (specifically, Wedderburn's part), CSAs are all matrix algebras over a division algebra, and thus the quaternions are the only non-trivial division algebra over the real numbers.

CSAs – finite dimensional rings over a field, which are [simple algebras](https://en.wikipedia.org/wiki/Simple_algebra "Simple algebra") (have no non-trivial 2-sided ideals, just as with fields) whose center is exactly the field – are a noncommutative analog of [extension fields](https://en.wikipedia.org/wiki/Extension_field "Extension field"), and are more restrictive than general ring extensions. The fact that the quaternions are the only non-trivial CSA over the real numbers (up to equivalence) may be compared with the fact that the complex numbers are the only non-trivial finite field extension of the real numbers.

[^1]: [Bradley & Sandifer (2007)](#CITEREFBradleySandifer2007), p. 193 mention [Wilhelm Blaschke](https://en.wikipedia.org/wiki/Wilhelm_Blaschke "Wilhelm Blaschke") 's claim in 1959 that "the quaternions were first identified by L. Euler in a letter to Goldbach written on 4 May 1748," and they comment that "it makes no sense whatsoever to say that Euler 'identified' the quaternions in this letter... this claim is absurd." [^19]

[^2]: *[Tomb Raider](https://en.wikipedia.org/wiki/Tomb_Raider_(1996_video_game) "Tomb Raider (1996 video game)")* (1996) is often cited as the first mass-market computer game to have used quaternions to achieve smooth three-dimensional rotations.[^25]

[^3]: A more personal view of quaternions was written by [Joachim Lambek](https://en.wikipedia.org/wiki/Joachim_Lambek "Joachim Lambek") in 1995. He wrote in his essay *If Hamilton had prevailed: Quaternions in physics*: "My own interest as a graduate student was raised by the inspiring book by Silberstein". He concluded by stating "I firmly believe that quaternions can supply a shortcut for pure mathematicians who wish to familiarize themselves with certain aspects of theoretical physics." [^32]

[^4]: More properly, the [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") of real numbers is isomorphic to a unique [subring](https://en.wikipedia.org/wiki/Subring "Subring") of the quaternions. The field of complex numbers is also isomorphic to three subsets of quaternions.[^43]

[^5]: The vector part of a quaternion is a [pseudovector](https://en.wikipedia.org/wiki/Pseudovector "Pseudovector") or *axial vector*, not an ordinary or [polar vector](https://en.wikipedia.org/wiki/Polar_vector "Polar vector").[^44] A polar vector can be represented in calculations (for example, for rotation by a "quaternion similarity transform") by a vector quaternion, with no loss of information, but the two should not be confused. The axis of a "binary" (180°) rotation quaternion corresponds to the direction of the represented polar vector in such a case.

[^6]: For comparison, the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number"), ${\displaystyle \mathbb {N} ,}$ [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), ${\displaystyle \mathbb {Q} ,}$ and [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"), ${\displaystyle \mathbb {R} ,}$ all have dimension 1; the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), ${\displaystyle \mathbb {C} ,}$ have dimension 2; and the [octonions](https://en.wikipedia.org/wiki/Octonion "Octonion") ${\displaystyle \mathbb {O} ,}$ have dimension 8.

[^7]: The identification of the square roots of minus one in ${\displaystyle \mathbb {H} }$ was given by Hamilton [^52] but was frequently omitted in other texts. By 1971 the sphere was included by Sam Perlis in his three-page exposition included in *Historical Topics in Algebra* published by the [National Council of Teachers of Mathematics](https://en.wikipedia.org/wiki/National_Council_of_Teachers_of_Mathematics "National Council of Teachers of Mathematics").[^53] More recently, the sphere of square roots of minus one is described in [Ian R. Porteous](https://en.wikipedia.org/wiki/Ian_R._Porteous "Ian R. Porteous") 's book *Clifford Algebras and the Classical Groups* (Cambridge, 1995) in proposition 8.13.[^54]

[^8]: Books on applied mathematics, such as Corke (2017) [^57] often use different notation with *φ*:= ⁠12⁠ *θ* — that is, [another variable](https://en.wikipedia.org/wiki/Change_of_variables "Change of variables") *θ* = 2 *φ*.

[^9]: [Hamilton, W.R.](https://en.wikipedia.org/wiki/William_Rowan_Hamilton "William Rowan Hamilton") (1853). [*Lectures on Quaternions*](https://archive.org/details/bub_gb_TCwPAAAAIAAJ). Dublin, EI: Hodges & Smith. p. [60](https://archive.org/details/bub_gb_TCwPAAAAIAAJ/page/n188). quaternion quotient lines tridimensional space time

[^10]: [Hardy, A.S.](https://en.wikipedia.org/wiki/Arthur_Sherburne_Hardy "Arthur Sherburne Hardy") (1881). *Elements of Quaternions*. Ginn, Heath, & Co. p. 32.

[^11]: Hamilton described quaternions in a letter to [John Graves](https://en.wikipedia.org/wiki/John_T._Graves "John T. Graves"), 17 October 1843. It was published in [Hamilton (1844)](#CITEREFHamilton1844).

[^12]: Rozenfelʹd, Boris Abramovich (1988). [*The history of non-euclidean geometry: Evolution of the concept of a geometric space*](https://books.google.com/books?id=DRLpAFZM7uwC&pg=PA385). Springer. p. 385. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-96458-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-96458-4 "Special:BookSources/978-0-387-96458-4").

[^13]: Curtis, Morton L. (1984), *Matrix Groups* (2nd ed.), New York: [Springer-Verlag](https://en.wikipedia.org/wiki/Springer-Verlag "Springer-Verlag"), p. 10, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-96074-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-96074-6 "Special:BookSources/978-0-387-96074-6")

[^14]: Mamone, Salvatore; Pileio, Giuseppe; Levitt, Malcolm H. (2010). ["Orientational Sampling Schemes Based on Four Dimensional Polytopes"](https://doi.org/10.3390%2Fsym2031423). *Symmetry*. **2** (3): 1423–1449. [Bibcode](https://en.wikipedia.org/wiki/Bibcode_(identifier) "Bibcode (identifier)"):[2010Symm....2.1423M](https://ui.adsabs.harvard.edu/abs/2010Symm....2.1423M). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.3390/sym2031423](https://doi.org/10.3390%2Fsym2031423).

[^15]: Kunze, Karsten; Schaeben, Helmut (November 2004). "The Bingham distribution of quaternions and its spherical radon transform in texture analysis". *Mathematical Geology*. **36** (8): 917–943. [Bibcode](https://en.wikipedia.org/wiki/Bibcode_(identifier) "Bibcode (identifier)"):[2004MatGe..36..917K](https://ui.adsabs.harvard.edu/abs/2004MatGe..36..917K). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1023/B:MATG.0000048799.56445.59](https://doi.org/10.1023%2FB%3AMATG.0000048799.56445.59). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [55009081](https://api.semanticscholar.org/CorpusID:55009081).

[^16]: Smith, Frank (Tony). ["Why not sedenion?"](https://web.archive.org/web/20240114134612/https://www.tony5m17h.net/sedenion.html). Archived from [the original](http://www.tony5m17h.net/sedenion.html) on 14 January 2024. Retrieved 8 June 2018.

[^17]: See [Hazewinkel, Gubareni & Kirichenko 2004](#CITEREFHazewinkelGubareniKirichenko2004), p. [12](https://books.google.com/books?id=AibpdVNkFDYC&pg=PA12)

[^18]: [Conway & Smith 2003](#CITEREFConwaySmith2003), p. [9](https://books.google.com/books?id=E_HCwwxMbfMC&pg=PA9)

[^19]: Bradley, Robert E.; Sandifer, Charles Edward (2007). [*Leonhard Euler: Life, work and legacy*](https://books.google.com/books?id=75vJL_Y-PvsC&pg=PA193). Elsevier. p. 193. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-444-52728-8](https://en.wikipedia.org/wiki/Special:BookSources/978-0-444-52728-8 "Special:BookSources/978-0-444-52728-8").

[^20]: Pujol, J. (2012). ["Hamilton, Rodrigues, Gauss, quaternions, and rotations: A historical reassessment"](https://projecteuclid.org/journals/communications-in-mathematical-analysis/volume-13/issue-2/Hamilton-Rodrigues-Gauss-Quaternions-and-Rotations-a-Historical-Reassessment/cma/1349803591.full). *[Communications in Mathematical Analysis](https://en.wikipedia.org/wiki/Communications_in_Mathematical_Analysis?action=edit&redlink=1 "Communications in Mathematical Analysis (page does not exist)")*. **13** (2): 1–14 – via projecteuclid.org.

[^21]: [Gauss, C.F.](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") (c. 1819). "Mutationen des Raumes" \[Transformations of space\]. In Martin Brendel (ed.). [*Carl Friedrich Gauss Werke*](https://books.google.com/books?id=aecGAAAAYAAJ&pg=PA357) \[*The works of Carl Friedrich Gauss*\]. Vol. 8. Prof. Stäckel of Kiel, Germany (article edited by). Göttingen, DE: Königlichen Gesellschaft der Wissenschaften \[Royal Society of Sciences\] (published 1900). pp. 357–361 – via Google.

[^22]: [Hamilton, W.R.](https://en.wikipedia.org/wiki/William_Rowan_Hamilton "William Rowan Hamilton") (1866). [Hamilton, W.E.](https://en.wikipedia.org/wiki/William_Edwin_Hamilton "William Edwin Hamilton") (ed.). [*Elements of Quaternions*](https://archive.org/details/elementsofquater00hamiuoft). London: Longmans, Green, & Co.

[^23]: [The Quaternion Association](https://mathshistory.st-andrews.ac.uk/Societies/Quaternion/) at [MacTutor History of Mathematics archive](https://en.wikipedia.org/wiki/MacTutor_History_of_Mathematics_archive "MacTutor History of Mathematics archive")

[^24]: Shoemake, Ken (1985). ["Animating rotation with quaternion curves"](https://www.cs.cmu.edu/~kiranb/animation/p245-shoemake.pdf) (PDF). *Computer Graphics*. **19** (3): 245–254. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1145/325165.325242](https://doi.org/10.1145%2F325165.325242). Presented at [SIGGRAPH](https://en.wikipedia.org/wiki/SIGGRAPH "SIGGRAPH") '85.

[^25]: Bobick, Nick (July 1998). ["Rotating objects using quaternions"](https://www.gamedeveloper.com/programming/rotating-objects-using-quaternions). *Game Developer*.

[^26]: McCarthy, J.M. (1990). [*An Introduction to Theoretical Kinematics*](https://books.google.com/books?id=glOqQgAACAAJ). MIT Press. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-262-13252-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-262-13252-7 "Special:BookSources/978-0-262-13252-7").

[^27]: Hurwitz, A. (1919). *Vorlesungen über die Zahlentheorie der Quaternionen*. Berlin, DE: J. Springer. [JFM](https://en.wikipedia.org/wiki/JFM_(identifier) "JFM (identifier)") [47.0106.01](https://zbmath.org/?format=complete&q=an:47.0106.01). — concerning [Hurwitz quaternions](https://en.wikipedia.org/wiki/Hurwitz_quaternion "Hurwitz quaternion")

[^28]: [Ludwik Silberstein](https://en.wikipedia.org/wiki/Ludwik_Silberstein "Ludwik Silberstein") (1914) [*The Theory of Relativity*](https://archive.org/details/theoryofrelativi00silbrich/page/n7/mode/2up) via [Internet Archive](https://en.wikipedia.org/wiki/Internet_Archive "Internet Archive")

[^29]: [Cornelius Lanczos](https://en.wikipedia.org/wiki/Cornelius_Lanczos "Cornelius Lanczos") (1949) *The Variational Principles of Mechanics*, [University of Toronto Press](https://en.wikipedia.org/wiki/University_of_Toronto_Press "University of Toronto Press") [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-8020-1743-6](https://en.wikipedia.org/wiki/Special:BookSources/0-8020-1743-6 "Special:BookSources/0-8020-1743-6")

[^30]: Huerta, John (27 September 2010). ["Introducing the quaternions"](http://math.ucr.edu/~huerta/introquaternions.pdf) (PDF). Retrieved 8 June 2018 – via [U.C. Riverside](https://en.wikipedia.org/wiki/University_of_California,_Riverside "University of California, Riverside") (math.ucr.edu).

[^31]: Wood, Charlie (6 September 2018). ["The strange numbers that birthed modern algebra"](https://www.quantamagazine.org/the-strange-numbers-that-birthed-modern-algebra-20180906/). *Abstractions* (blog). Quanta Magazine.

[^32]: Lambek, J. (1995). "If Hamilton had prevailed: Quaternions in physics". *[The Mathematical Intelligencer](https://en.wikipedia.org/wiki/The_Mathematical_Intelligencer "The Mathematical Intelligencer")*. Vol. 17, no. 4. pp. 7–15. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF03024783](https://doi.org/10.1007%2FBF03024783).

[^33]: Clifford, W.K. (1878). "Applications of Grassmann's Extensive Algebra". *American Journal of Mathematics*. **1** (4). The Johns Hopkins University Press: 350–358. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2369379](https://doi.org/10.2307%2F2369379). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2369379](https://www.jstor.org/stable/2369379)./

[^34]: Peirce, B. (1881). "Linear associative algebra". *American Journal of Mathematics*. **4** (1). Johns Hopkins University: 221–226. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2369153](https://doi.org/10.2307%2F2369153). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2369153](https://www.jstor.org/stable/2369153).

[^35]: Lipschitz, R. (1880). "Principes d'un calcul algébrique qui contient comme espèces particulières le calcul des quantités imaginaires et des quaternions". *C. R. Acad. Sci. Paris* (in French). **91**: 619–621, 660–664.

[^36]: Moore, C.L.E. (1922). "Hyperquaternions". *Journal of Mathematics and Physics*. **1** (2): 63–77. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1002/sapm19221263](https://doi.org/10.1002%2Fsapm19221263).

[^37]: Girard, P.R.; Clarysse, P.; Pujol, R.; Goutte, R.; Delachartre, P. (2018). "Hyperquaternions: a new tool for physics". *Advances in Applied Clifford Algebras*. **28** (3) 68. Springer: 1–14. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/s00006-018-0881-8](https://doi.org/10.1007%2Fs00006-018-0881-8).

[^38]: Girard, P. R. (2007). *Quaternions, Clifford algebras and relativistic physics*. Springer Science & Business Media. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-7643-7791-5](https://doi.org/10.1007%2F978-3-7643-7791-5). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-7643-7790-8](https://en.wikipedia.org/wiki/Special:BookSources/978-3-7643-7790-8 "Special:BookSources/978-3-7643-7790-8").

[^39]: Gürlebeck, K.; Sprössig, W. (1997). *Quaternionic and Clifford calculus for physicists and engineers*. New York: John Wiley & Sons. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-471-96200-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-471-96200-7 "Special:BookSources/978-0-471-96200-7").

[^40]: Girard, P.R.; Clarysse, P.; Pujol, R.; Delachartre, P. (2025). ["Hyperquaternionic unitary symplectic groups: A unifying tool for physics"](https://hal.science/hal-05172172). *Advances in Applied Clifford Algebras*. **35** (40) 40. Springer. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/s00006-025-01402-w](https://doi.org/10.1007%2Fs00006-025-01402-w).

[^41]: Gürlebeck, K.; Habetha, K.; Sprössig, W. (2016). *Application of holomorphic functions in two and higher dimensions*. Springer. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-0348-0964-1](https://doi.org/10.1007%2F978-3-0348-0964-1). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-0348-0962-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-0348-0962-7 "Special:BookSources/978-3-0348-0962-7").

[^42]: Sprössig, W. (2020). "Some new aspects in hypercomplex analysis". In Breaz, Daniel; Rassias, Michael Th. (eds.). *Advancements in Complex Analysis: From Theory to Practice*. Springer. pp. 497–518. [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2006.16386](https://arxiv.org/abs/2006.16386). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-030-40120-7](https://doi.org/10.1007%2F978-3-030-40120-7). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-030-40119-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-030-40119-1 "Special:BookSources/978-3-030-40119-1").

[^43]: [Eves (1976](#CITEREFEves1976), p. 391)

[^44]: Altmann, Simon L. (1986). *Rotations, Quaternions, and Double Groups*. Clarendon Press. Ch. 12. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-19-855372-2](https://en.wikipedia.org/wiki/Special:BookSources/0-19-855372-2 "Special:BookSources/0-19-855372-2"). [LCCN](https://en.wikipedia.org/wiki/LCCN_(identifier) "LCCN (identifier)") [85013615](https://lccn.loc.gov/85013615).

[^45]: [Hamilton, W.R.](https://en.wikipedia.org/wiki/William_Rowan_Hamilton "William Rowan Hamilton") (1866). "Article 285". [*Elements of Quaternions*](https://archive.org/details/bub_gb_fIRAAAAAIAAJ). Longmans, Green, & Company. p. [310](https://archive.org/details/bub_gb_fIRAAAAAIAAJ/page/n381).

[^46]: [Hardy, A.S.](https://en.wikipedia.org/wiki/Arthur_Sherburne_Hardy "Arthur Sherburne Hardy") (1881). *Elements of Quaternions*. Ginn, Heath, & Co. p. 65.

[^47]: Gibbs, J. Willard; Wilson, Edwin Bidwell (1901). [*Vector Analysis*](https://archive.org/details/vectoranalysisa00wilsgoog). Yale University Press. p. [428](https://archive.org/details/vectoranalysisa00wilsgoog/page/n452). right tensor dyadic

[^48]: [Hamilton, W.R.](https://en.wikipedia.org/wiki/William_Rowan_Hamilton "William Rowan Hamilton") (1844–1850). ["On quaternions or a new system of imaginaries in algebra"](http://www.maths.tcd.ie/pub/HistMath/People/Hamilton/OnQuat/). David R. Wilkins collection. *[Philosophical Magazine](https://en.wikipedia.org/wiki/Philosophical_Magazine "Philosophical Magazine")*. [Trinity College Dublin](https://en.wikipedia.org/wiki/Trinity_College_Dublin "Trinity College Dublin").

[^49]: ["Visualizing Quaternions"](https://web.archive.org/web/20071227231029/http://www.cs.indiana.edu/~hanson/quatvis/). Morgan-Kaufmann/Elsevier. 2005. Archived from [the original](http://www.cs.indiana.edu/~hanson/quatvis/) on 2007-12-27. Retrieved 2007-01-01.

[^50]: [Altmann (1986)](#CITEREFAltmann1986), p. 212, eqn 5.

[^51]: Farebrother, Richard William; Groß, Jürgen; Troschke, Sven-Oliver (2003). ["Matrix representation of quaternions"](https://doi.org/10.1016%2Fs0024-3795%2802%2900535-9). *Linear Algebra and Its Applications*. **362**: 251–255. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/s0024-3795(02)00535-9](https://doi.org/10.1016%2Fs0024-3795%2802%2900535-9).

[^52]: Hamilton, W.R. (2009) \[First published 1899\]. *Elements of Quaternions* (2nd ed.). Cambridge University Press. p. 244. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-108-00171-7](https://en.wikipedia.org/wiki/Special:BookSources/978-1-108-00171-7 "Special:BookSources/978-1-108-00171-7").

[^53]: Perlis, Sam (1971). ["Capsule 77: Quaternions"](https://archive.org/details/historicaltopics0000nati/page/38/mode/2up). *Historical Topics in Algebra*. Historical Topics for the Mathematical Classroom. Vol. 31. Reston, VA: [National Council of Teachers of Mathematics](https://en.wikipedia.org/wiki/National_Council_of_Teachers_of_Mathematics "National Council of Teachers of Mathematics"). p. 39. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-87353-058-3](https://en.wikipedia.org/wiki/Special:BookSources/978-0-87353-058-3 "Special:BookSources/978-0-87353-058-3"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [195566](https://search.worldcat.org/oclc/195566).

[^54]: [Porteous, Ian R.](https://en.wikipedia.org/wiki/Ian_R._Porteous "Ian R. Porteous") (1995). "Chapter 8: Quaternions". [*Clifford Algebras and the Classical Groups*](https://www.maths.ed.ac.uk/~v1ranick/papers/porteous3.pdf) (PDF). Cambridge Studies in Advanced Mathematics. Vol. 50. Cambridge: [Cambridge University Press](https://en.wikipedia.org/wiki/Cambridge_University_Press "Cambridge University Press"). p. 60. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1017/CBO9780511470912.009](https://doi.org/10.1017%2FCBO9780511470912.009). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-55177-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-55177-9 "Special:BookSources/978-0-521-55177-9"). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1369094](https://mathscinet.ams.org/mathscinet-getitem?mr=1369094). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [32348823](https://search.worldcat.org/oclc/32348823).

[^55]: Barrallo, Javier (2010). "Expanding the Mandelbrot Set into Higher Dimensions". [*Bridges Pécs*](http://archive.bridgesmathart.org/2010/bridges2010-247.pdf) (PDF). Tessellations Publishing.

[^56]: Särkkä, Simo (June 28, 2007). ["Notes on Quaternions"](https://web.archive.org/web/20170705123142/http://www.lce.hut.fi/~ssarkka/pub/quat.pdf) (PDF). *Lce.hut.fi*. Archived from [the original](http://www.lce.hut.fi/~ssarkka/pub/quat.pdf) (PDF) on 5 July 2017.

[^57]: Corke, Peter (2017). *Robotics, Vision, and Control – Fundamental Algorithms in MATLAB*. [Springer](https://en.wikipedia.org/wiki/Springer_Publishing "Springer Publishing"). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-319-54413-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-319-54413-7 "Special:BookSources/978-3-319-54413-7").

[^58]: Park, F.C.; Ravani, Bahram (1997). ["Smooth invariant interpolation of rotations"](https://doi.org/10.1145%2F256157.256160). *ACM Transactions on Graphics*. **16** (3): 277–295. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1145/256157.256160](https://doi.org/10.1145%2F256157.256160). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [6192031](https://api.semanticscholar.org/CorpusID:6192031).

[^59]: Hanson, Jason (2011). "Rotations in three, four, and five dimensions". [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[1103.5263](https://arxiv.org/abs/1103.5263) \[[math.MG](https://arxiv.org/archive/math.MG)\].

[^60]: Günaşti, Gökmen (2016). [*Quaternions Algebra, Their Applications in Rotations and Beyond Quaternions*](http://www.diva-portal.org/smash/get/diva2:535712/FULLTEXT02) (BS). Linnaeus University.

[^61]: ["Three-Dimensional Point Groups"](https://www.classe.cornell.edu/~dms79/xrd/xtallography/Three-Dimensional%20Point%20Groups.htm). *www.classe.cornell.edu*. Retrieved 2022-12-09.

[^62]: ["Quaternions and Geometric Algebra"](https://web.archive.org/web/20080908073855/http://www.geometricalgebra.net/quaternions.html). *geometricalgebra.net*. Archived from [the original](http://www.geometricalgebra.net/quaternions.html) on 2008-09-08. Retrieved 2008-09-12. See also: Dorst, Leo; Fontijne, Daniel; Mann, Stephen (2007). [*Geometric Algebra for Computer Science*](https://web.archive.org/web/20080908073807/http://www.geometricalgebra.net/index.html). [Morgan Kaufmann](https://en.wikipedia.org/wiki/Morgan_Kaufmann "Morgan Kaufmann"). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-12-369465-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-12-369465-2 "Special:BookSources/978-0-12-369465-2"). Archived from [the original](http://www.geometricalgebra.net/index.html) on 2008-09-08. Retrieved 2008-09-12.
{% endraw %}
