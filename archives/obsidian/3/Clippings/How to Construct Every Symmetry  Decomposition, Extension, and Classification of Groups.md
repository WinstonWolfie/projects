---
title: How to Construct Every Symmetry | Decomposition, Extension, and Classification of Groups
source: https://www.youtube.com/watch?v=n-YrdmlcNQ4
author:
  - "[[EpsilonDelta]]"
published: 2023-11-14
created: 2026-10-16
description: Group is a mathematical abstraction used to describe symmetry. In this video, we introduce the theory of groups, group decomposition and extension, and computational aspects as to why classifying all
tags:
  - clippings
  - group-theory
---

![](https://www.youtube.com/watch?v=n-YrdmlcNQ4)

Group is a mathematical abstraction used to describe symmetry. In this video, we introduce the theory of groups, group decomposition and extension, and computational aspects as to why classifying all finite groups is impossible.

Links:

Video that introduces sporadic groups

Why Do Sporadic Groups Exist?: https://youtu.be/dxRf3vHbuoA?si=Qmty8N2AxtCAeNmF

Video that explains both algebraic and topological aspect of the spin group

Dirac's belt trick, Topology, and Spin ½ particles: https://youtu.be/ACZC\_XEyg9U?si=ciFOB\_pBuwbfGSsH

Video for understanding the geometry of unit quaternions

Visualizing quaternions (4d numbers) with stereographic projection: https://youtu.be/d4EgbgTm0Bg?si=oLDF-Z1qAiPU\_JQH

Video that constructs the spin group as SU(2) axiomatically

The biggest misconception about spin 1/2: https://youtu.be/lPr5v7mwq34?si=2mlcSMMmqt5yzWU7

Entire video series on spinors

Spinors for Beginners: https://youtube.com/playlist?list=PLJHszsWbB6hoOo\_wMb0b6T44KM\_ABZtBs&si=LsHC304d0kijwBxv

Eilenberg and Maclane's original paper on group extensions with non-Abelian normal subgroup

Group Extensions with a non-Abelian Kernel: https://shorturl.at/ryFLZ

And here are some resources to learn more about group extension:

ncatlab: https://ncatlab.org/nlab/show/group+extension

groupprops: https://groupprops.subwiki.org/wiki/Group\_extension\_problem

Chapters:

00:00 Intro

01:21 Examples of Groups

02:50 Equivalent Groups

05:32 Abstract Definition of a Group

07:22 Definition of Isomorphism

08:24 Automorphism Group

10:28 Decomposition of Groups

14:48 Finite Simple Groups

17:07 Infinite Group Cannot Be Factored

18:33 Group Extension

19:18 Direct Product / Classification of Abelian Groups

24:14 Semidirect Product

26:51 Non-split Extensions

31:45 What is Cohomology

35:37 Why Classification of Groups is So Hard

36:32 Isomorphism Testing Algorithm

39:02 Status on Classification of Groups

39:46 Classification of Groups of Order 16

42:42 Asymptotic Group Theory

43:32 Chemistry Analogy

44:45 Outro

Music🎵:

No.3 Morning Folk Song – Esther Abrami https://youtu.be/EErgdu1SWM8?si=91iK46U7gkS4eeWB

Corrections:

0:37 60 = 2 × 2 × 3 × 5

## Transcript

### Intro

**0:02** · A group is a collection of a certain symmetry, such as all the rotational symmetry of a cube, or every symmetry of a hexagon, or all the rigid body transformations that preserve shapes and distances.

**0:14** · And the first two are finite groups, and the last one is an infinite group.

**0:18** · And for any finite groups, they uniquely decompose into simplest building blocks that we call simple groups by Jordan Hölder theorem.

**0:26** · And this is very much like how any natural numbers can uniquely factor into prime numbers.

**0:31** · And we do know exactly what all the finite simple groups are.

**0:35** · So why can't we just recombine them to make all finite groups?

**0:38** · In this video we aim to answer these questions.

**0:42** · First main question is, what does it exactly mean for a group to factor into smaller groups?

**0:47** · which is a fairly easy problem.

**0:49** · And the much harder problem is, How do we multiply them back to recover the bigger group?

**0:54** · And as a generalization, what are all possible ways to combine any two groups together to make a bigger group?

**1:00** · And this is called the group extension problem.

**1:02** · And in order to tackle it, we need some advanced abstract machinery such as group cohomology.

**1:08** · And we will see some basic geometric intuition behind what those are.

**1:12** · And by end of this video, you will be convinced why classifying all finite groups is so hard despite knowing all the simple building blocks.

### Examples of Groups

**1:21** · A cyclic group of order 4 is a collection of all rotational symmetry on a square.

**1:27** · And the order four here means there's exactly four different symmetry in this group.

**1:32** · And there is a bigger group, the dihedral group of order eight, which is the group of all symmetry on a square, including ones that do not preserve the orientation.

**1:41** · Since it is a symmetry on a square, it's commonly written as D4.

**1:45** · But group theorists will usually call it D8.

**1:49** · And since the cyclic group is a smaller group inside the dihedral group, C4 is a subgroup of D8, denoted with the less than symbol.

**1:58** · Next group is the symmetric group of degree 5, which is the group that represents permutation of any 5 objects.

**2:05** · And this group has D8 as a subgroup.

**2:08** · In order to see that, this group has S4 as a subgroup, where S4 is the group of permutation of four objects.

**2:15** · And there is a smaller group inside that corresponds to the four corners of a square.

**2:20** · Next, we have special affine orthogonal group of dimension 2, which is the group of all two dimensional rotation and translation.

**2:29** · But it's actually really hard to find it online by this name because of this abomination.

**2:34** · But lucky for us, It has an alternate name, special Euclidean group.

**2:39** · And if we want a bigger group including reflection as well, we get the Euclidean group.

**2:44** · And the name comes from the fact that this group preserves congruence of two shapes in Euclidean geometry.

### Equivalent Groups

**2:50** · We saw plenty of examples of groups, and we want to talk about classifying them.

**2:55** · So we need a notion of equivalence of two groups.

**2:58** · So let's start by looking at this example.

**3:01** · Earlier I said SAO is the group of rotation and translation, and affine means translation.

**3:08** · So without the word affine, special orthogonal group is the group of rotation.

**3:13** · And let's see why it has this name.

**3:16** · Special means that a determinant of a matrix equals one.

**3:19** · and orthogonal matrix is a matrix if multiplied to its transpose, you get the identity matrix.

**3:25** · And the name really has nothing to do with rotation.

**3:28** · And as for what a unitary matrix is, it's a complex matrix such that if you multiply to its conjugate transpose, you get the identity.

**3:35** · But since one dimensional matrix is just the scalar, conjugate transpose is just conjugate.

**3:41** · and z times z conjugate is just the absolute value square of z.

**3:45** · So at first glance, these two groups are very different.

**3:49** · But with some matrix analysis, we can conclude that any special orthogonal matrix has to be a rotation matrix.

**3:56** · And as for the right side, this is just the set of all unit complex numbers.

**4:01** · They technically are different groups acting on two different objects, two real dimension and one complex dimension respectively.

**4:08** · But they effectively describe the same symmetry.

**4:11** · So we can consider them to be equivalent groups.

**4:15** · Now what about SO(2,Z)?

**4:18** · If we don't explicitly write out what number system we are working with, we typically assume that the word orthogonal matrix as something that makes sense over the real numbers.

**4:27** · and similarly, unitary matrix as something that makes sense over the complex numbers.

**4:32** · and SO(2,Z) is a group of rotation matrix over the integers.

**4:37** · And the first rotation matrix that is integer valued is the 90° rotation.

**4:42** · And you can get the entire group by repeated multiplication of it.

**4:46** · And exactly at the fourth power, you get the identity And this is exactly like the cyclic group of order 4, where r is the 90° rotation, and the powers of it gives you the entire group.

**4:58** · Then how about multiples of three on a clock?

**5:01** · 3 hour represents 90° rotation, and you can hit every group element by repeatedly adding 3.

**5:08** · And the reason I wrote 3 inside the bracket is to differentiate numbers on a clock versus the regular integers, which was used for repeated addition.

**5:16** · And this cycles back to zero every fourth addition.

**5:20** · So we found several different ways to represent rotational symmetry of a square.

**5:25** · This equivalence of groups is called isomorphism.

**5:28** · and in order to really define it, we need to formally define what a group is.

### Abstract Definition of a Group

**5:33** · So the modern abstract definition of a group is a set equipped with one binary operation such that it is associative, it has an identity element, and every element has an inverse element.

**5:46** · And one may ask, what does this definition have to do anything with symmetry?

**5:51** · Let's demonstrate it using the general linear group, which is the set of all invertible matrices.

**5:57** · Matrices are these abstract objects that has this funny way of multiplying.

**6:01** · And one may ask, why do we have such a weird multiplication rule?

**6:05** · But they are representations of linear transformations.

**6:09** · And the matrix multiplication corresponds to combining two consecutive transformation into a single transformation.

**6:16** · And the symmetry this group preserves is the invariance of dimension and parallel lines, meaning two-dimensional space stays two-dimensional, and any two parallel lines will stay parallel.

**6:27** · And the symmetry it preserves technically is called group action as opposed to abstract groups.

**6:32** · and for this specific group, the object that it acts on is the two-dimensional space.

**6:38** · Just like how numbers are abstract notion of quantity, abstract groups are abstraction of some symmetry preserving actions.

**6:45** · and we know by experience that the right side is much more computation friendly, and is more applicable in a more general context.

**6:53** · As for the three rules, since any group represents some symmetry preserving actions, they are functions.

**7:00** · And any function compositions have to be associative.

**7:03** · And as for the identity property, doing nothing preserves the symmetry.

**7:08** · And as for the inverse property, undoing a symmetry preserves a symmetry.

**7:14** · It should be clear by now why we have this abstract definition of a group.

**7:18** · And this allows us to formally define what a group isomorphism is.

### Definition of Isomorphism

**7:23** · Let phi be a function between two groups G and H such that phi is bjective, and phi preserves the group operation.

**7:30** · Then we say phi is an isomorphism.

**7:33** · And bijection is a type of function where every element is matched off one-to-one, so we can draw the arrow backwards to create the inverse function.

**7:42** · And as for preserving the operation, Suppose a\*b is equal to c on the left side, then phi of a \* phi of b is equal to phi of c on the right side.

**7:52** · And any two groups that has an isomorphism is said to be isomorphic.

**7:57** · Earlier we said that SO(2) and U(1) are isomorphic groups.

**8:02** · And the isomorphism is pretty obvious.

**8:04** · And to see that this indeed preserves the operation, if you multiply two rotation matrices, you get another rotation matrix where angles are added.

**8:13** · And if you multiply any two unit complex numbers, angles are added as well.

**8:18** · So this function indeed preserves the operation, and it is an isomorphism.

### Automorphism Group

**8:24** · Now every group should obviously be isomorphic to itself by the identity isomorphism.

**8:29** · But very frequently, there are more interesting ways a group can be isomorphic to itself.

**8:34** · And these self-isomorphisms are called automorphisms.

**8:38** · And as an interesting example, let's take a look at C10, and it's easier to look at integers mod 10 instead, which is isomorphic to C10.

**8:47** · And this group is generated by one, meaning repeated addition of one gives you the entire group.

**8:53** · If we instead repeatedly add by two, then it makes a five cycle, so the subgroup generated by two is isomorphic to C5.

**9:03** · Now if we count by threes, we get a full 10 cycle.

**9:07** · And it is because 10 and 3 are relatively prime to each other.

**9:11** · And there are four such numbers.

**9:14** · And these numbers will give us every automorphism of C10.

**9:19** · So for example, sigma 3 is a function that takes 1 to 3, 2 to 6, and so on.

**9:25** · And the set of every automorphism of C10 is written as Aut of of C10.

**9:30** · And Aut of any group is also a group.

**9:34** · It is a collection of all group structure preserving permutations, so it is a subgroup of all permutations, which is the symmetric group on C10, which is a particular representation of S10, which is the group of permutation of any 10 objects.

**9:50** · Now how does the automorphism group of C10 behave?

**9:54** · If we multiply by three two consecutive times, it is same as multiplying by nine.

**9:59** · And sigma cubed is like multiplying by 27, which is same as multiplying by seven since we are circling back to zero every 10 steps.

**10:08** · And at the fourth power, we multiply by 81 which is the identity isomorphism.

**10:14** · So Aut of C10 is generated by sigma 3, and it cycles every four steps, so it's isomorphic to C4.

**10:22** · Automorphism groups are very important for extension problem as we will see later in this video.

### Decomposition of Groups

**10:29** · So back to dihedral groups, is there a canonical way to describe every element?

**10:35** · It has a rotational subgroup that is cyclic, So we will use powers of r to describe them.

**10:40** · And we will use the letter s to describe one of the reflection.

**10:44** · Then reflections about any other axes can be described by first doing s then rotating.

**10:50** · So each of these can be described as powers of r times s.

**10:54** · And since group operation is like function composition, the first action is on the right side.

**11:00** · So D8 is generated by r and s, meaning every element can be written as a repeated operation of r and s.

**11:08** · Since D8 is a group made of rotations and reflections, It decomposes into two groups for each distinct types of action, which are C2 and C4 respectively.

**11:20** · And if we can break a group into two distinct types of symmetry like this, we say that the decomposition is split.

**11:27** · But this is not a complete decomposition since C4 is not a simple group.

**11:32** · C4 does not have a split decomposition.

**11:35** · So we have to formally introduce quotient groups.

**11:38** · C4 has a subgroup generated by r^2, which is a two cycle.

**11:43** · So we can break the group into that subgroup, and all the stuff that are one rotation more than that subgroup.

**11:49** · And these equalized subsets are called cosets.

**11:53** · Now we can choose one element from each coset to represent them.

**11:57** · And this is the quotient group of C4 by the subgroup generated by r^2.

**12:02** · And this is a pretty abstract definition so let's try to understand it intuitively.

**12:08** · One way we can think about it is having two needles for one and r squared, and we can multiply by r, and it will cycle back every two steps.

**12:16** · And another way we can think about it is to wrap them up in a circle every two steps, so that each coset gets glued up into one object.

**12:24** · And this is very much like modular arithmetic.

**12:28** · The quotient group is generated by the congruence class r, and it makes two cycle.

**12:34** · And this is formally what it means to decompose a group, which is to factor them into a subgroup and its quotient.

**12:40** · So D8 factors into three copies of C2.

**12:44** · But there is a slight problem since we are not allowed to take quotient by just any subgroup.

**12:50** · And let's take a look at what that means with the first decomposition.

**12:54** · We have a subgroup of reflection, and we have four cosets of the subgroup.

**12:58** · And if these cosets are to be a group, every element in each coset should be congruent to each other.

**13:04** · But we will demonstrate that it fails.

**13:07** · So 1 times the second coset is the second coset, and s times the second coset is the set sr and srs.

**13:15** · And let's see what this set is.

**13:18** · Rotating then reflecting is same as reflecting first then rotating the opposite way.

**13:24** · And r inverse the same as rotating 3 times.

**13:27** · And we will make a substitution for each sr.

**13:31** · And s times s is the identity.

**13:33** · So this is the coset represented by r cubed.

**13:36** · So this is like saying 1 times r is equal to r and r^3 at the same time because we made a false assumption that 1 and s can be treated like congruent objects.

**13:46** · And this really shows that we can't just take quotient by any subgroup.

**13:51** · So in our first decomposition, it's got to be the C4 that we can take the quotient by.

**13:56** · And we call such subgroups normal written as a triangle less than.

**14:00** · And of course the other piece is the quotient.

**14:04** · And once we complete the factorization, pieces that cannot factor anymore are called simple.

**14:09** · And to see what that means, the trivial group is normal in every group, which is a group made up of one element, the identity.

**14:17** · And dividing by the trivial subgroup is like not dividing at all.

**14:21** · And every group is normal in itself.

**14:23** · And taking the quotient by itself is like gluing every single element into one.

**14:28** · And we call a group that is only divisible by itself or one a simple group.

**14:33** · And it is very much like prime numbers, which are numbers that are only divisible by itself and one.

**14:38** · And we know an infinite family of simple groups, which are all the prime cyclic groups.

**14:44** · And we actually know what every single finite simple groups are.

### Finite Simple Groups

**14:49** · At the very right are all the prime cyclic groups, but there are many many more.

**14:54** · The ones above are infinite family of groups that fit into a nice pattern, just like the infinite family of cyclic groups.

**15:00** · And there are ones that don't belong to an infinite family, and we call them sporadic groups.

**15:06** · And two of the biggest sporadic groups are called the baby monster and the monster.

**15:12** · And it took combined efforts of hundreds of mathematicians with over 10,000 pages of publications to finally prove that the list that we saw was the complete list of finite simple groups.

**15:23** · And the implication of this is that something so fundamental to everyday things like symmetry is so rich and complicated that even classifying all the basic building blocks of symmetry was ridiculously difficult.

**15:36** · The first non-cyclic simple group has the order of 60.

**15:39** · And the one after has 168.

**15:42** · And the next two are the same types of groups as the ones above.

**15:46** · And as for what these groups are, S5 is the permutation of any five objects, and each of these permutations are compositions of pairwise swaps.

**15:56** · Then the alternating group is the subgroup of the symmetric group of permutations made with exactly even number of swaps.

**16:03** · And symmetric group has order n factorial, and exactly half of them are even swaps.

**16:08** · And alternating groups of degree five and higher are all simple groups.

**16:13** · Now as for the other type, it is the special linear group as we have seen before, which are matrices with determinant one.

**16:20** · And F2 is the field of order two, which is just the integers mod 2.

**16:25** · And F8 is the field of order eight which is the three dimensional number over F2, where this new imaginary number alpha satisfies this cubic equation.

**16:34** · And if this doesn't make too much sense, this is very similar to how the complex numbers are two-dimensional extension of the real numbers, where this new imaginary number i satisfy this quadratic equation.

**16:47** · Now as for an example of a sporadic group, the smallest one has an order of 7920.

**16:52** · And it would take an entire video to explain what it is.

**16:55** · So I will leave this video on the topic in the description below.

**17:00** · Earlier I mentioned how every finite group can uniquely decompose into simple groups.

**17:04** · But why can't we for infinite groups?

### Infinite Group Cannot Be Factored

**17:07** · Let's take the Euclidean group as an example, which is the group of all continuous translation, rotation, and reflection.

**17:14** · Then we can split this into reflection, and translation and rotation.

**17:19** · Then we can split rotation and translation.

**17:23** · Then we can split two-dimensional translation into two copies of one-dimensional translation.

**17:28** · And this is as far as our basic intuition goes for split decomposition.

**17:33** · Now let's just take a look at one piece of R.

**17:36** · Then we can divide out by the integers.

**17:39** · And as for what R mod Z is, it is like the real numbers wrapped into a circle every one step.

**17:45** · So it is isomorphic to the rotational symmetry of a circle.

**17:49** · Now we can take the quotient of the integers by the evens.

**17:52** · And 2Z is isomorphic to Z since they both describe the translational symmetry for some fixed intervals.

**18:00** · And as for SO(2), we can mod out by the group generated by 180° rotation which is a two cycle.

**18:07** · And the quotient is isomorphic to a circle since it's just gluing the antipodes of a circle, which turns two loops into one loop.

**18:16** · So for infinite groups, we saw that it is possible for both normal subgroup and the quotient group to be isomorphic to the original group.

**18:24** · So this allows us to factor infinitely many times.

**18:27** · So in general, infinite groups cannot be uniquely decomposed into simple groups.

### Group Extension

**18:33** · So this pretty much is the complete theory of group decomposition, which boils down to normal subgroups and quotient groups.

**18:40** · And now we want to look at group extension problem, which is about how to multiply two groups to make bigger groups.

**18:47** · And this is orders of magnitude more difficult than factoring.

**18:51** · A good analogy is that computing derivative is very easy, while its inverse problem of undoing a derivative is orders of magnitude more difficult.

**18:59** · And there are many problems out there that are easily solvable by following a basic algorithm, while its inverse problem is significantly more difficult and requires a lot more theory as well as trial and error.

**19:11** · And the group extension problem is very much like this.

**19:15** · And we just have to introduce one technique at a time.

### Direct Product / Classification of Abelian Groups

**19:18** · And the very first extension is the direct product written with the cross symbol.

**19:22** · And taking a repeated direct product with itself is written as powers.

**19:27** · And it simply as just the entry-wise group operation just like how vector addition works.

**19:32** · So the group of symmetry of two-dimensional translation is a direct product of two copies of one-dimensional translation.

**19:40** · Now as for a non-example, The dihedral group is not the direct product of Cn and C2.

**19:46** · And in order to see this, let's try multiplying these two elements.

**19:51** · If we temporarily ignore the parentheses and the commas, and think of them as rotations and reflections like before, reading right to left, then we can swap s and r^b by inverting r^b.

**20:04** · This shows that the operation is not entrywise.

**20:06** · So it is not a direct product.

**20:09** · Direct product is not the right extension for making dihedral groups, but it is very useful for a very important class of groups called abelian groups which are all the commutative groups.

**20:20** · The direct product of any two abelian groups is also abelian, so we can make every finite abelian group just with the direct product and cyclic groups.

**20:30** · First, C2 cross C3 is isomorphic to C6.

**20:34** · And I learned the first proof of this from my fourth grade teacher.

**20:40** · If I make a two cycle with one hand and a three cycle with the other hand, then it makes a six cycle.

**20:48** · And the explicit isomorphism is to send the order pair 1 mod 2 and 1 mod 3 to 1 mod 6.

**20:55** · And similarly we can show that C4 times C3 is isomorphic to C12 since if we make a square with one arm and triangle with the other, it indeed makes a 12 cycle.

**21:07** · I'm going to have to spare you from watching me dance this time since I just don't have the hand eye coordination to do this right.

**21:13** · But maybe you can try.

**21:15** · Similarly C105 can be split into C15 and C7, which can be further split into C3, C5, and C7.

**21:25** · And we can do this business as long as two numbers are relative prime to each other.

**21:30** · Then how about C2 cross C2 versus C4 which are both groups of order four?

**21:37** · Think of the first one as two independent arms moving up and down, while the other one is making a square with one arm.

**21:44** · And if you move just one arm up and down, you get a two cycle.

**21:48** · And if you shake the other one, you get a two cycle as well.

**21:52** · And if you shake both of them at the same time, you still get a two cycle.

**21:56** · And doing nothing is obviously one cycle.

**21:59** · And the number of times we repeatedly apply the group operation on an element before getting the identity is called an order of an element.

**22:06** · And it is written with an absolute value.

**22:10** · In any case, there is no element of order four in C2 cross C2 so it is not cyclic.

**22:16** · So these two groups are not isomorphic.

**22:20** · So up to isomorphism, there are two abelian groups of order four.

**22:24** · And using similar reasoning, there are three abelian groups of order 27.

**22:29** · And this is equivalent to integer partition problem.

**22:33** · For example there are two abelian groups of order prime square since there are two ways to partition the integer two.

**22:40** · And there are three abelian groups of order prime cube since there are three partitions of three.

**22:45** · Then there would be five abelian groups of order prime to the fourth power.

**22:49** · Then how many different abelian groups are there of order 400?

**22:55** · Well first we want to find how many distinct groups there are of order 25 and 16.

**23:02** · And since powers of two and powers of five are relatively prime to each other, We can take the direct product for each one of these combination to get the complete classification of abelian groups of order 400.

**23:14** · This in essence is how we can classify abelian groups of any finite order.

**23:19** · And furthermore we can make a complete list of all finite abelian groups up to isomorphism.

**23:25** · And it is some amount of direct product copies of C2, and some C4, and some C8, and so on and so forth for all powers of two.

**23:34** · And we can take direct products for powers of three as well.

**23:37** · And powers of five.

**23:39** · And any prime powers so on and so forth.

**23:42** · And this essentially is the complete classification of finite abelian groups up to isomorphism.

**23:49** · And we know exactly what simple groups make up any finite abelian group, which are all the prime cyclic groups.

**23:55** · But we still haven't answer the question of what type of group extension we need to build them back from simple groups.

**24:02** · We know what the cross means, but what is the dot?

**24:05** · It is an example of a non-split extension.

**24:08** · And to fully understand what this means, We need to first understand what a split extension is.

### Semidirect Product

**24:14** · The direct product is an example of a split extension.

**24:18** · and there is a generalization of it which is called the semi-direct product, which are all the split extensions.

**24:24** · and before we formally define what it is, let's take a look at this example.

**24:29** · The special Euclidean group, made of translations and rotations, splits into the group of translation and the group of rotation.

**24:36** · So we want to find out how the group operation works.

**24:40** · And it's much easier to see how they compose if we know what it acts on, which is a two-dimensional vector.

**24:45** · And the big B acts on the vector by multiplication, then little b acts by addition.

**24:51** · Then we can apply big A then little a.

**24:54** · Then we can rearrange it a bit and get the formula for the group of operation.

**25:00** · And this is precisely what a semi-direct product is: It's almost like the direct product but the right group can potentially act on the left group.

**25:09** · And for this example, The rotation group acts on the translation group by matrix multiplication.

**25:15** · And the function phi describes how the right group acts on the left group.

**25:20** · The right group's action on the left can't just shuffle the left group randomly.

**25:24** · It has to act in a way that preserves the symmetry, which is the original group structure of N.

**25:30** · And the collection of all such action is a subgroup of the automorphism group of the left Notice how I use the letter N for the left group.

**25:39** · And it is because it plays the role of the normal subgroup once we take the product.

**25:44** · And H plays the role of the quotient.

**25:47** · NOw as for a finite example, the dihedral group is a semi-direct product of Cn and C2.

**25:54** · And to see what the phi is, we just need middle two terms.

**25:57** · And the reflection acts on the rotation by inverting the rotation.

**26:03** · Now in general, non-trivial semi-direct product for two groups is not unique.

**26:08** · And let's take C8 and C2 for example.

**26:12** · The first semi-direct product is the direct product, which is corresponding to the trivial action.

**26:17** · And the second is the dihedral group, which the s's action on r is by inversion.

**26:22** · And there are two more semi-direct products for each possible way C2 can act on C8.

**26:28** · In general, every possible split extension between two groups is determined by finding out all possible ways H can act on N, which can be computed by this convenient formula.

**26:39** · And I already introduced a lot of abstract definitions already.

**26:42** · So I will talk about what this means in another video regarding homomorphism and isomorphism theorems.

**26:49** · so now, we are ready to talk about non-split extensions, which is denoted with the dot symbol.

### Non-split Extensions

**26:55** · and as long as the left group is abelian, the group operation can be written as a fairly short formula, which is almost like the semi-direct product, but with one more thing being multiplied.

**27:06** · For example over the real numbers 2.5 + 2.6 is equal to 5.1.

**27:12** · So it cannot be the case that R is isomorphic to Z cross R mod Z since 0.5 + 0.6 just circles back to 0.1.

**27:21** · And this isn't something that can be resolved with semi-direct products either since we need to capture the information about how 0.5 and 0.6 together overflows.

**27:30** · And the overflow needs to be carried over to the left operation.

**27:33** · So we can define the operation so that the function f equals 1 if there is an overflow.

**27:39** · And we can construct R as a non-split extension of the integers and the circle.

**27:45** · And this carryover function is how we can construct any cyclic groups as well.

**27:50** · So for example (0,1) + (0,1) is equal to (1,0) since the right group overflows every two cycle, and we can carry 1 to the left.

**27:59** · And we can repeatedly add by (0,1) and it will cycle back every eight steps since the left group goes back to zero every four cycle.

**28:07** · so (0,1) indeed generates the entire group, and it makes an 8 cycle, which tells us that the product is isomorphic to C8.

**28:16** · Now can we look at a non-split extension with a non-trivial action?

**28:21** · Let a be the generator of the left group C4, and let b be the generator of C2 acting on C4 just like the dihedral group, by inverting a.

**28:32** · Lastly when b completes its two cycle, it carries over, not one, but two steps for the left group.

**28:40** · As for what this group is, let's relabel a and b with i and j.

**28:45** · And since i to the 4th power is equal to 1, We could label i square to be -1.

**28:51** · And we can relabel i inverse to be the negative of i, And call j times i to be negative k.

**28:58** · And this should look a bit more familiar.

**29:01** · This is the quaternion group of order 8, which is made up of plus and minus 1, i, j, and k.

**29:09** · Now one important question that we can ask is, what is the dimension that this group can act on?

**29:14** · For example, any cyclic groups are subgroups of two-dimensional rotations.

**29:19** · And any dihedral groups are subgroups of two-dimensional rotations and reflections.

**29:24** · The quaternion group is not a subgroup of the group of 3 dimensional rotations.

**29:29** · And it's not even a subgroup of all invertible 3 dimensional matrices, which is the biggest 3 dimensional matrix group.

**29:35** · So this group needs at least 4 dimensions.

**29:38** · But there is a weird way to force this group to be in 3 dimension, which gives rise to one of the most well-known non-split extension.

**29:47** · This group is naturally a subgroup of all quaternion of length one, which is isomorphic to the special unitary group of 2 complex dimensions, which is isomorphic to to the spin group of dimension 3, which is a non-split extension of C2 by the 3D rotation group.

**30:04** · This is the group that represents the spin states of an electron.

**30:08** · And you may have heard that an electron needs to rotate 720° to return to its original state.

**30:13** · But in a typical course in quantum mechanics, they typically use SU(2) to teach the concept.

**30:19** · And when I was learning quantum mechanics for the first time, I wasn't able to make the connection how two complex dimensions have anything to do with 3D spin.

**30:27** · So let's talk about this group from the perspective of non-split extension.

**30:32** · In a regular 3D rotation group, we can represent any element by choosing an axis of rotation and the angle of rotation.

**30:40** · And if we apply 180° rotation twice, then it should go back to the identity.

**30:45** · Then over the non-split extension, if we make 180° rotation twice, then we made a complete revolution.

**30:52** · So we can carry over that information to C2 to represent being out of phase.

**30:57** · So over the non-split extension, we will need to make two full revolution in order to go back to the original state.

**31:04** · This indeed is a very interesting group, So I could talk hours about this group and its topological properties and its applications to quantum mechanics.

**31:12** · But that would lead us too far off on a tangent.

**31:15** · So I will leave links to few videos in the description below dedicated to various aspects of this group.

**31:21** · Just like how we can determine every phi by finding all the ways H can act on N, we can determine every f by finding the second cohomology group of H on N with the associated group action of H on N, and whatever in the world that is, it would require hundreds of hours of graduate level abstract algebra even to define what it is.

**31:41** · But maybe we can get some informal intuition behind what it is.

### What is Cohomology

**31:45** · So let's temporarily go off on a tangent, and try defining the square root function for complex numbers.

**31:52** · Let the horizontal plane represent the complex number z, And the height represent the real part of the square root.

**31:59** · Technically the output should have 2 dimension as well.

**32:01** · But it's very hard to visualize four dimensions, so we will just look at the real output.

**32:07** · For the positive real numbers, we know what the square root function looks like.

**32:11** · And for the negative real numbers, the square root is purely imaginary, so the real part is zero.

**32:18** · Now there is a unique way to analytically extend the square root function for the rest of the upper half plane.

**32:24** · And there is a unique analytic continuation for the lower half that agrees with the negative real axis.

**32:30** · And once we make the full circle, the function fails to be globally analytic.

**32:34** · And we ended up at the other branch of the square root.

**32:38** · And we need to loop around one more time with local analytic continuation in order to go back to where we started.

**32:45** · This essentially is what a cohomology is: It is a measure of how much a local property fails to generalize globally.

**32:52** · And we needed to glue two layers together in order to fix it up.

**32:56** · There are variety of different cohomology theories that pop up all over different branches of mathematics.

**33:02** · And roughly speaking, they are all about measuring exactly how a desired local property fails to generalize to a global property.

**33:10** · This topological intuition is how we can think about non-split extensions.

**33:16** · So let's first consider C2 cross C4.

**33:18** · And we can think of this as lattice on a torus.

**33:22** · And we can draw arrows of different color for each time we multiply by any of the generators.

**33:28** · And this is called the Cayley graph, and it is a useful way to turn a group into a topological object.

**33:35** · Now we can put each group element on a face of this strip.

**33:39** · And if we walk along the top side or the bottom side, then we will complete a cycle in four steps.

**33:45** · But if we introduce a twist, then the same walk will now take eight cycle.

**33:50** · But if we introduce another twist, then it is same as no twist at all.

**33:55** · And this is reflected in the second cohomology group of C4 over C2.

**34:00** · And the extension corresponding to one twist, which we originally thought of as carrying over one to the left group is a cyclic group of order eight.

**34:09** · And the extension corresponding to two twist is same as carrying over two to the left group.

**34:14** · But 2 is equal to 0 over C2, so there is no carryover.

**34:18** · And the cohomology group captures how many distinct twists or equivalently how many different carryover functions there could exist.

**34:26** · A slightly more interesting is the extension of C4 by C4.

**34:31** · If we introduce one twist, then we can walk on all 16 sides.

**34:36** · And if we twist it one more time, then the longest walk is an 8 cycle.

**34:42** · Now three twist is equivalent to a -1 twist, so you can walk on all 16 sides.

**34:48** · And of course the fourth twist is same as no twist, so it is same as the split extension.

**34:54** · Non-split extension as we have covered so far in this video was first invented by Eilenberg and MacLane in their 1942 paper.

**35:02** · And you may recognize their name for the invention of category theory.

**35:06** · In fact, the theory of group extension was the very motivation behind it.

**35:11** · But we only looked at the case where the left group N is abelian, and if N is non-abelian, the construction of non-split extension is significantly more difficult, and I cannot cover it in this video.

**35:23** · but in principle it is similar to the abelian case.

**35:27** · A little more than four years after their first paper, Eilenberg and MacLane came up with the way to make it work for non-abelian groups, and I will leave a link to the paper in the description below.

### Why Classification of Groups is So Hard

**35:39** · So we covered all the basis, and in theory, we can create every single finite group from simple groups through group extensions.

**35:46** · So what's preventing us from classifying all finite groups?

**35:51** · Well, as the order of two groups increase, the number of non-equivalent extensions between them grows extremely fast.

**35:58** · And we have to consider the extensions where the other one plays the role of the normal subgroup.

**36:02** · And the hardest part is, Any of these different extensions could be isomorphic to each other.

**36:07** · And there is no systematic way to check which combination is.

**36:11** · And it gets even harder as we iterate more extensions.

**36:15** · It is possible for these two extensions to be isomorphic despite the intermediate extension between G1 and G2 is different.

**36:22** · And of course we can change the way that we can associate and commute our extensions, and the number of combinations grow with the possibility that any of these being isomorphic to each other.

### Isomorphism Testing Algorithm

**36:32** · And testing isomorphism between two groups is very expensive computationally.

**36:37** · For example, we saw that C4 and Aut of C10 are isomorphic to each other.

**36:42** · And the naive algorithm is to check if the multiplication looks the same in some permutation.

**36:48** · There are n factorial ways to shuffle up the table, And the actual comparison of the table requires computations of quadratic order.

**36:56** · Of course this is a pathetic algorithm and we can make significant improvements.

**37:02** · If a group is made up of three copies of cyclic groups, then this group can be written with at most three generators.

**37:09** · And a symmetric group needs only two generators.

**37:13** · So this would be a ridiculously large group, But we only need at most five generators to represent every element in the group.

**37:21** · Now suppose we want to compare this group against another group G' of the same order, then we can just choose to look at a 5x5 subtable.

**37:32** · There are n choose 5 ways to choose a subtable, and five factorial ways to assign the generators to each row.

**37:38** · And this is same as five element permutation on n objects.

**37:44** · Now, as for the number of generators of a group, It is at most log base 2 of n.

**37:49** · And in order to see this, a group that has as many generators as possible relative to its order must be made up of cyclic groups of order 2.

**37:58** · And since k is very small with respect to n, nPk grows at the same rate as n^k.

**38:05** · So we have an approximate formula for how many permutations of subtables we have to compare against the k generators.

**38:12** · Now, to actually check for isomorphism, we have to look at the whole table, which is on the order of n squared computation for each permutation.

**38:21** · And we can combine the big-O expression, and combine the exponents.

**38:25** · But two is just the constant, so it is frequently written this way.

**38:29** · So we brought a factorial time algorithm to a subexponential time algorithm, which is a significant improvement.

**38:36** · And this is called the Tarjan's algorithm for group isomorphism.

**38:39** · But it still is very expensive.

**38:42** · There has been some minor improvements over the years, and the research really picked up in the recent few decades due to the rise of fast computers.

**38:50** · And there even are some polynomial time algorithms for very specific types of groups.

**38:55** · But in general isomorphism testing is still a non-polynomial time problem, and is very costly to compute.

### Status on Classification of Groups

**39:02** · The very first sequence on OEIS is the number of groups of order n.

**39:07** · And the groups of each order are classified up to isomorphism in a fairly non-systematic way using computers.

**39:13** · And if we go down the sequence, the list ends at 2047.

**39:18** · And that is because 2048 is a power of 2.

**39:21** · And we have seen in the abelian case that the number of distinct groups grow for each prime power, but not so much for mixing different primes.

**39:28** · And similar story holds for general groups.

**39:31** · So we know that there's only one group of order 2, which is C2.

**39:35** · And two groups of order 4, both of which are abelian.

**39:38** · And five groups of order 8, and three of them are abelian, and the other two, we have constructed them through group extensions.

### Classification of Groups of Order 16

**39:46** · Now as for groups of order 16, there are 14 of them, and the diversity really starts to blow up.

**39:52** · There are five abelian groups of order 16, and 2 groups that can be constructed as a direct product of a group of order 8 with C2.

**40:00** · And 3 groups that we constructed using semi-direct product on C8 by C2.

**40:06** · And there are 2 more that can be constructed using semi-direct product on abelian groups.

**40:11** · Now there's only two more left to go.

**40:13** · And they are particularly interesting so let's take a closer look.

**40:18** · Next one is called the generalized quaternion group of order 16, which can be generated with square root of i and j.

**40:24** · And their multiplication rule follows from regular quaternions.

**40:28** · And this group can be constructed as a non-split extension of Q8 by C2.

**40:33** · And we can think of C2 serving as the double cover on the cycle generated by i, meaning it turned what was originally a four cycle into an eight cycle.

**40:43** · Now the last one is a semi-direct product of Q8 by C2.

**40:48** · And there are other semi-direct products between these two, but they are isomorphic to the ones that are already on the list.

**40:55** · Now we have to define how C2 acts on Q8, and the action is the most obvious one, which is by inverting whatever it is in Q8.

**41:04** · So for example, (i,r) × (i,r) would be i × (-i) and r^2.

**41:11** · But i × (-i) is equal to 1 and r^2 is equal to 1, So this is the identity element.

**41:17** · And similarly (j,r)^2 and (k,r)^2 are both equal to the identity.

**41:23** · Now (i,r) × (j,r) is equal to (-k,1), and the operation between them is anti-commutative.

**41:32** · And same story holds for any pair of (i,r), (j,r), and (k,r).

**41:37** · Now this is isomorphic to the Pauli group, which shows up frequently in quantum computing.

**41:42** · And it is generated by the Pauli matrices, and each of these square to the identity.

**41:47** · And if we multiply any two different ones, it is anti-commutative, and they multiply to the matrix representation of a standard unit quaternion.

**41:56** · And if this feels like it's out of order, it's because Pauli matrices used in physics and the matrix representation of quaternions used in mathematics were developed independently.

**42:06** · And it is too much to ask for them to pick one convention, considering how they can't even agree on something basic causing unnecessary confusion for many students.

**42:16** · So we have every single group of order 16, And they really have nothing in common other than the fact that they are built from four copies of C2.

**42:25** · And it gets worse as we go up in power.

**42:28** · The number of groups for each power is classified up to 1024 by computers, but we don't really know too much about them other than the fact that they are repeated extensions of C2.

**42:38** · And as for how many different groups of order 2048 there is, we may never know.

### Asymptotic Group Theory

**42:44** · Higman provided an asymtotic lower bound on how many groups there are of prime power order.

**42:49** · And Sims strengthened the statement to an equality.

**42:52** · And this shows that the number of groups for each prime power grows at the rate of exponent cube, which is ridiculously fast.

**42:59** · And to compute the exact number, we have to construct unfathomably large amount of non-equivalent extensions, then eliminate the isomorphic ones among them.

**43:09** · Now the number of groups of order 1024 is more than 99% of all groups of order up to 2,000.

**43:16** · So it is conjectured that almost all groups have an order of power of 2.

**43:20** · And the study of these types of behavior is called asymptotic group theory.

**43:24** · And maybe I will make a video on it later.

**43:27** · So by now, it should be obvious why classification of groups is so hard.

### Chemistry Analogy

**43:32** · And a good analogy is that simple groups are like the elements, which are the building blocks of every chemical.

**43:37** · Then the group theory is like the entire chemistry.

**43:41** · We know all the elements, and even the ones that are not found in nature, we can predict their behaviors using quantum mechanics.

**43:49** · And we have a fairly good idea how any of these atoms can combine and interact with each other.

**43:54** · But it would be absurd to say we know all of chemistry.

**43:59** · Then how would abelian groups fit into this picture?

**44:02** · Well if we restrict what building blocks we can use to a handful, and limit the ways that we can combine them, then the problem becomes easy enough.

**44:11** · So it would be like limiting the building blocks to just hydrogen and carbon.

**44:15** · And saturated, meaning only allow single bonds.

**44:18** · And acyclic, meaning cycles are not allowed.

**44:21** · Then we know exactly what the molecular formula would be, which purely depends on the number of carbons.

**44:27** · And classifying them up to isomerism would reduce to classifying how many quartic trees there are: Tree, meaning a connected graph without cycles.

**44:35** · And quartic, meaning each node can have at most four edges.

**44:39** · And we all know how complex the theory gets once we get rid of these restrictions.

### Outro

**44:46** · I originally intended to make a video on connections between groups and rings for my series on ring theory.

**44:52** · And I needed to make a short introduction to groups.

**44:55** · But I strayed too far off on a tangent and ended up making this video.

**44:59** · So I hope you enjoyed it.
