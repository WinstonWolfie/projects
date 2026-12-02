---
title: A Swift Introduction to Geometric Algebra
source: https://www.youtube.com/watch?v=60z_hpEAtD8
author:
  - "[[sudgylacmoe]]"
published: 2020-08-18
created: 2026-08-28
description: This video is an introduction to geometric algebra, a severely underrated mathematical language that can be used to describe almost all of physics.  This video was made as a presentation for my lab th
tags:
  - clippings
  - geometric-algebra
  - linear-algebra
---

![](https://www.youtube.com/watch?v=60z_hpEAtD8)

This video is an introduction to geometric algebra, a severely underrated mathematical language that can be used to describe almost all of physics. This video was made as a presentation for my lab that I work in. While I had the people there foremost in my mind when making this, I realized that this might be useful to the general public, so I also tried to make this useful to others as well.

This video was made using manim (https://github.com/ManimCommunity/manim), a math animation library.

Several things in this video were incorrectly simplified. Please watch the video before reading the rest of the description.

Before I get into the things that were incorrectly simplified, I need to state a few definitions. The grade of a k-vector is defined to be k. A blade is defined to be the outer product of vectors. A k-blade is a blade of grade k. Some of the terminology between linear algebra and geometric algebra can be confusing, such as the use of the terms vector space and dimension. Because multivectors form their own vector space, but we don't consider all of them to be vectors, some people use the term linear space instead of vector space. While we think of dimension in terms of spatial degrees of freedom, the mathematical definition means that the 3D geometric algebra shown here is actually eight-dimensional. This is part of the reason for the distinction between the terms grade and dimension.

The following are the things that I purposefully got wrong to make things simpler:

The biggest thing I glossed over is the distinction between blades and vectors. A lot of the ways that I described k-vectors intuitively actually only applied to k-blades, not k-vectors. For example, in four or more dimensions, all 2-blades can be represented as an oriented area, but not all 2-vectors can. I didn't mention this fact for two reasons: first, for a first look, the distinction is not that important. Second, the distinction doesn't even matter until you reach four or more dimensions. In three dimensions, all k-vectors are k-blades.

My use of the term basis was not quite right, and I should have used the term "orthonormal basis". I wanted this video to be understood by people who had learned about vectors in a physics class where they don't go into too much detail about the exact definitions a linear algebra class would give you, so I didn't want to use the term orthonormal. I tried to mitigate this somewhat by always using terms like "the basis" and assuming that it was known that I meant the standard orthonormal basis. Hopefully this doesn't cause any confusion.

I mentioned that the inner product can get complicated when generalized to generic blades. What I didn't mention is that there is a large amount of disagreement on what this generalization is. I've seen at least five different extensions of the inner product to higher-grade blades. I didn't mention this because it was not pertinent to the discussion. However, even though I didn't talk much about the inner and outer products in this video, they are essential to the usage of geometric algebra in many applications.

This wasn't necessarily wrong, but I assumed that space is Euclidean throughout the video. In some applications, especially in relativity, space is not Euclidean, and a few things aren't the same.

In general, the pseudoscalar for a geometric algebra is the highest-grade element, but this does not always square to -1. In the three main applications of geometric algebra (2D Euclidean space, 3D Euclidean space, and 4D Minkowski space), this does happen to be the case, but in general it is not true.

When I mentioned dividing vectors, I didn't mention the fact that when dividing, you have to "divide on the left" or "divide on the right" because multiplication is not commutative. I actually prefer just to divide by multiplying by the inverse, because then you don't have to worry about how you're dividing. I didn't mention this because I never mentioned inverses again after I introduced them.

Another issue with inverses is that while vectors have inverses, not all multivectors have inverses. Also, in other spaces, such as the Minkowski space used in relativity, even some vectors don't have inverses. Again, this was because I didn't really use inverses much after this.

This one is small, but we assumed several properties of the geometric product that we didn't prove or state, such as distributivity and associativity. To be precise, the set of multivectors along with addition and the geometric product forms an associative algebra. I defined the geometric product in a bit of a roundabout way and I couldn't find a good place to insert these facts. The kind of people this video is aiming at are those who don't know a lot of abstract algebra and so I assumed that they would assume associativity and distributivity.

Rotors actually have many different definitions, so don't always think of them as a complex exponential.

## Transcript

**0:00** · Have you ever been confused by how many different mathematical things are used in physics?

**0:04** · Such as complex numbers?

**0:06** · Or quaternions?

**0:08** · How about the confusingness that is the cross product, along with its friend, the curl?

**0:13** · What about spinors?

**0:14** · Matrices?

**0:16** · What if I told you that all of these things and more could be replaced by one simple idea, and all it required was to understand this expression, the product of two vectors.

**0:28** · This video is a quick introduction to geometric algebra, an incredibly powerful mathematical language that can be used to describe almost all of physics.

**0:39** · Before we start, there are a few things I need to get out of the way.

**0:43** · First, mathematically, geometric algebra is the same as a branch of math called Clifford algebra.

**0:49** · The reason it has a different name is because of its emphasis.

**0:53** · Clifford algebra focuses on abstract mathematical and algebraic properties, while geometric algebra focuses on geometric and physical applications.

**1:03** · Second, there is a lot of material to cover, and a lot of this might seem complicated to you.

**1:09** · Don't expect to understand everything right away.

**1:12** · My goal here is not to show you how to do geometric algebra, but to show you what can be done with geometric algebra.

**1:19** · If all you get out of seeing this is a sense of how amazing geometric algebra is, I've done my job.

**1:26** · Third, don't worry if you don't know a mathematical reference.

**1:30** · To help aid you in learning these concepts, and to show you the power of geometric algebra, I will often compare parts of geometric algebra with other parts of math and physics.

**1:41** · Most of the time this is not actually relevant, so if you haven't heard about quaternions or the Pauli spin matrices, don't fret it when I mention them, because they're not important here.

**1:52** · Finally, I will admit, some things here are incorrectly simplified.

**1:57** · To make this easier to understand, I will not mention a few of the complications that arise when trying to formulate geometric algebra.

**2:06** · Any time this happens, the error is minor and should not hinder future comprehension.

**2:11** · Please see the description for information on what these things are.

**2:15** · So here's how I'm going to present the basics of geometric algebra to you.

**2:20** · First, we will explore basic geometric ideas.

**2:23** · We all know what a vector is, but there are more things than just vectors.

**2:28** · We will first learn about these things.

**2:31** · Second, we will explore various kinds of products between these things, such as the dot product.

**2:38** · After this, we will look at what geometric algebra actually is, and will look at it specifically in two dimensions, and then in three dimensions.

**2:48** · Finally, we will look at one particular application of geometric algebra to electrodynamics, where we will look at Maxwell's equation.

**2:57** · To start off, let's look at scalars.

**3:00** · We usually think of scalars as a real number, or maybe a complex number.

**3:06** · They can be thought of as being zero-dimensional entities.

**3:10** · We know how to do various things with scalars.

**3:12** · We know how to add them.

**3:16** · We also know how to multiply two scalars.

**3:21** · We know how to do much more with scalars, but this is enough for our purposes.

**3:26** · Let's talk about vectors now.

**3:28** · They can be thought of as one-dimensional entities, or a number with a direction.

**3:33** · One important property of a vector is its magnitude, or length.

**3:38** · Something that's interesting about vectors is that we consider any two vectors that have the same length and direction as being equal.

**3:46** · We consider all of these vectors to be equal.

**3:50** · We know how to do various things with vectors as well, such as multiplying by a scalar.

**3:56** · We also know how to add vectors, by putting one vector on the end of the other.

**4:02** · Can we multiply vectors, like we can with scalars?

**4:06** · We'll come back to this soon.

**4:08** · One final important thing about vectors: we can describe any vector in terms of some basis, which is a set of vectors that spans all of space.

**4:18** · For instance, given this basis, you can represent the vector as a combination of these two basis vectors.

**4:25** · This should be enough about vectors for now.

**4:28** · At this point, a pattern seems to emerge.

**4:32** · We have a zero-dimensional object, called a scalar.

**4:35** · We also have a one-dimensional object, called a vector.

**4:39** · Is there some kind of two-dimensional object, or maybe even more higher-dimensional objects?

**4:45** · Just like how vectors are an oriented line, let's think of an oriented area.

**4:51** · Because this is like a two-dimensional vector, we will call this a bivector.

**4:57** · Like vectors, bivectors have a magnitude as well.

**5:01** · Whereas with a vector, the magnitude was the length of the vector, the magnitude of a bivector is its area.

**5:09** · Just like vectors, we consider any bivector with the same area and the same orientation to be the same bivector, such as this bivector.

**5:18** · However, that also means that this bivector and even this bivector are all equal to each other.

**5:26** · We can also multiply a bivector with a scalar, which causes the area of the bivector to be multiplied by that scalar.

**5:35** · Like vectors, we can add two bivectors, although it may be a bit hard to picture how it could be done.

**5:41** · Well, you just stick them together!

**5:45** · Now, you might be thinking, if the shape of a bivector doesn't matter, isn't this just like a scalar, since the area is the only thing that matters?

**5:54** · This is similar to the case of vectors in one dimension.

**5:58** · In one dimension, the vector only has one direction to point, and its length is the only thing that matters.

**6:04** · So, bivectors get a lot more interesting when you go to higher dimensions.

**6:10** · Here is a bivector in three dimensions.

**6:12** · Here is another.

**6:14** · Now, even though these two bivectors have the same magnitude, they are not equal because their orientation in 3D space is not the same, just like how two vectors with the same length but different orientation are not the same.

**6:29** · To add the two bivectors, you can morph them into equivalent bivectors that share a side and put those sides together.

**6:36** · Then, the result of the addition is the bivector shown here.

**6:40** · Now, if adding bivectors seems confusing to you, don't worry.

**6:44** · In a few moments, I'll show that while the geometric picture of bivector addition may be confusing, the calculations are much simpler.

**6:53** · Now, just like how we can describe vectors in terms of a basis, we can describe bivectors in terms of a basis as well.

**7:00** · The basis that is important for us is this one shown here.

**7:04** · Each represents an orthogonal plane in three-dimensional space, so there are three of them.

**7:09** · This bivector we have been looking at has this expansion in this basis.

**7:14** · The nice thing about talking about bivectors in terms of a basis is that it makes adding two bivectors trivial!

**7:21** · You just add the components, just like you do with vectors.

**7:25** · Why stop with two-dimensional bivectors?

**7:27** · Let's make an oriented volume!

**7:30** · We call this a trivector.

**7:32** · I won't go too into detail about trivectors because they act like bivectors in many ways.

**7:38** · Their magnitude is their volume, and they add in a way similar to bivectors.

**7:43** · Of course, we can keep increasing the dimension, making 4-vectors, 5-vectors, etc., but we don't need to worry about that here.

**7:51** · In general, a k-dimensional vector-like object is called a k-vector.

**7:57** · Now that we have discovered new geometric primitives, let's determine what kinds of products we can make with these.

**8:04** · This will culminate in one product called the geometric product, which is the heart of geometric algebra.

**8:10** · To start with, we will discuss the inner product, or dot product, between two vectors.

**8:16** · This should be familiar to you.

**8:18** · The inner product is the length of the projection of one vector onto the other.

**8:23** · This is also equal to the product of the cosine of the angle between them and the magnitude of the vectors.

**8:30** · We know a few facts about the inner product, such as commutativity, distributivity, and linearity.

**8:36** · It is interesting to note that the inner product of two vectors is a scalar.

**8:41** · It's actually possible to find the inner product between a vector and a bivector, or between any kinds of k-vectors, but this can get complicated and we don't need to go into it here.

**8:52** · The problem with the inner product is that it doesn't give enough information about the original vectors.

**8:59** · Flipping one vector around the other doesn't change the inner product, and in higher dimensions, there is even more freedom.

**9:06** · Is there some other kind of product that can fill in the missing information?

**9:10** · Before we move on, really quickly, the answer is NOT THE CROSS PRODUCT!

**9:16** · The cross product only works in three dimensions.

**9:19** · Our problem still exists in two dimensions, and in higher dimensions as well.

**9:24** · We need to find something else.

**9:26** · Let's start over.

**9:27** · Here's two vectors.

**9:29** · The inner product went from vectors down a dimension to scalars, so let's try to make an outer product, represented by this wedge symbol, that increases the dimension to a bivector.

**9:40** · What bivector should it be?

**9:42** · Well, let's just make the parallelogram made by the two vectors!

**9:46** · What is the orientation of the bivector?

**9:49** · The orientation is along the direction of the first vector listed, in this case, u.

**9:54** · If you swapped the two vectors, the orientation would be reversed.

**9:59** · This means that instead of being commutative like the inner product, the outer product is anticommutative.

**10:06** · However, the other properties of the inner product still hold, such as distributivity and linearity.

**10:13** · Like the inner product, there is an equation for the magnitude of this bivector.

**10:18** · The difference is that instead of using the cosine of the angle, it uses the sine of the angle.

**10:24** · One other thing to note about the outer product is what the outer product of two parallel vectors is.

**10:31** · What's the parallelogram made by these two vectors?

**10:33** · There isn't really any.

**10:35** · Thus, the outer product is zero.

**10:38** · Moreover, the outer product of any vector with itself is zero.

**10:44** · You can also do the outer product between a bivector and a vector.

**10:48** · This makes a trivector as shown here.

**10:51** · Like the inner product, you can do the outer product between any kinds of k-vectors.

**10:56** · However, if the arguments of an outer product overlap in some way, such as two parallel vectors, the result will be zero.

**11:04** · One nice thing about the outer product is that it now lets us specify the bivector basis in terms of the vector basis.

**11:12** · The normal vector basis is shown here, above this one just to let you see both at once.

**11:17** · If you look at this for long enough, you can see that each unit bivector is the outer product of two of the unit vectors.

**11:25** · Thus, people usually represent the unit bivectors as the outer product of the unit vectors.

**11:32** · Now, the outer product has the same problem as the inner product, in that it doesn't give enough information about the original vectors.

**11:40** · Maybe we could combine the inner product and the outer product in some way...

**11:45** · Why not just add them?

**11:47** · Now, there should be something nagging at you right now: the inner product is a scalar, and the outer product is a bivector.

**11:54** · How in the world do you add a scalar and a bivector?

**11:58** · Well, do we have to know?

**12:01** · When we use complex numbers, we don't let that stop us.

**12:04** · We just always add the two together even though we have no way of algebraically doing so.

**12:10** · Thus, I'll do the same here with scalars and bivectors.

**12:14** · I will also say that adding any kinds of k-vectors together is okay as well, following the same idea.

**12:20** · This sum of the inner and outer products is called the geometric product, and is written just like normal multiplication.

**12:28** · Even though this definition might seem strange and not that useful, this geometric product is the heart of geometric algebra.

**12:36** · To try to make sense of it, let's work with it for a bit.

**12:39** · First, let's consider the geometric product of a vector with itself.

**12:45** · We know the inner product of a vector with itself is the magnitude squared, and that the outer product of a vector with itself is zero, so a vector squared is just its magnitude squared.

**12:56** · This might not seem special, but consider this vector: When it is multiplied by u, it turns out that the result is one.

**13:04** · This means that we just found the inverse of u, and thus not only can we multiply vectors, we can divide them as well!

**13:12** · That's pretty neat.

**13:14** · Let's see what happens when you swap the order of the arguments in the geometric product.

**13:18** · The inner product is commutative, while the outer product is anticommutative, so here is the formula for the geometric product when the arguments are swapped.

**13:28** · Something interesting we can do with these two equations is to add and subtract them.

**13:33** · After a bit of work, we now have equations for the inner and outer products in terms of the geometric product!

**13:41** · Let's talk about the geometric product between the usual basis vectors next.

**13:45** · If we can figure out what the product does to the basis vectors, we could find the geometric product of any two vectors by writing them in terms of the basis vectors.

**13:55** · We already figured out what the geometric product of a vector with itself is, so the product of one of the basis vectors with itself is one.

**14:03** · What's the geometric product of two of the basis vectors that are different?

**14:08** · We know that the inner product of two orthogonal vectors is zero, so that's out.

**14:13** · Thus, the geometric product of two different basis vectors is simply their outer product.

**14:19** · Furthermore, because the outer product anticommutes, the geometric product of two different basis vectors anticommutes as well.

**14:27** · Because it is easier to write this way, the bivector basis is usually written as geometric products instead of outer products.

**14:35** · These two rules are essential for understanding the rest of the video.

**14:39** · We'll be using them often, so make sure you remember them.

**14:43** · Now, armed with the ability to find the geometric product of the basis vectors, we can write an explicit formula for the geometric product without mentioning the inner or outer products!

**14:55** · I will demonstrate the process on two generic 3D vectors, u and v.

**15:01** · We can find their product by distributing the components of the two vectors into nine terms, and then using our knowledge about the geometric product of the basis vectors to simplify.

**15:12** · First, any of the basis vectors squared is one, so these go away.

**15:17** · Next, we can swap any two of the basis vectors, at the cost of a minus sign.

**15:23** · Now, some parts of this are scalars, and other parts are bivectors.

**15:28** · Let's combine all of the scalar parts to one side and all of the bivector parts to the other.

**15:34** · We can also factor out the basis bivectors here to make it a bit simpler.

**15:39** · Thus, here is the formula for the geometric product of two vectors, but only in three dimensions.

**15:46** · It may seem complicated, but remember that you can always calculate it just by remembering the rules for the geometric product of the basis vectors instead of using this formula.

**15:57** · We can compare this formula to our original equation for the geometric product to get explicit equations for the inner and outer products in three dimensions.

**16:06** · Each equation contains a scalar part and a bivector part, so we can equate those to get equations for both the inner product and the outer product.

**16:15** · The inner product formula is nothing new, but it's nice to see that we get the right equation.

**16:21** · The outer product formula is new though...

**16:24** · or is it?

**16:25** · Actually, this looks similar to the cross product formula!

**16:29** · In three dimensions, there is a simple formula relating the outer product and the cross product, which I'll get to later.

**16:36** · The reason the outer product is better is that it extends to more dimensions and the derivation of the formula was much more natural than the formula for the cross product.

**16:45** · As we'll see soon, in applications, the outer product is simpler than the cross product conceptually.

**16:52** · Stepping back a bit, think about the process we used to multiply the two vectors.

**16:58** · Would that process only work for vectors?

**17:00** · Maybe we can extend the geometric product to more than just vectors, and we can multiply any kinds of k-vectors!

**17:07** · For example, let's perform this multiplication.

**17:11** · Here, we're multiplying the sum of a scalar and a bivector with a trivector.

**17:16** · How do we do that?

**17:18** · The same as before!

**17:19** · We distribute and then use our knowledge of the geometric product of the basis vectors.

**17:25** · Thus, we can find the geometric product of anything, not just vectors.

**17:31** · Now that we have explored the geometric product, we can finally start exploring geometric algebra itself.

### 2D Geometric Algebra

**17:38** · In linear algebra, we work with vectors.

**17:41** · In two dimensions, a vector has two components.

**17:44** · In geometric algebra, we work with multivectors.

**17:48** · A multivector is the sum of different kinds of vectors.

**17:52** · In two dimensions, the most general multivector is shown here, which has a scalar component, a, a vector component, b x hat plus c y hat, and a bivector component, d x hat y hat.

**18:05** · All together, a two-dimensional multivector has four components, not two.

**18:12** · Geometric algebra, mathematically, is the study of multivectors and the geometric product.

**18:18** · Our first order of business here in this two-dimensional land is to think about the bivectors.

**18:24** · As we discussed earlier, in two dimensions, bivectors are kind of stupid.

**18:29** · They only have one component, so they seem like scalars.

**18:33** · As we'll see in a moment, they do have a few differences, so we'll call them pseudoscalars.

**18:39** · We wil also give the unit pseudoscalar, x hat y hat, a new name: i.

**18:45** · What's so special about i?

**18:47** · And what makes it different from normal scalars?

**18:50** · The main distinguishing feature is how it multiplies with other objects.

**18:54** · Let's consider multipyling a vector by i.

**18:57** · Consider this vector, which is 2 x hat plus 3 y hat.

**19:02** · What happens if we multiply this by i?

**19:04** · We can work out the algebra of the product like usual.

**19:08** · In the end, multiplying by i ended up rotating the vector by a right angle.

**19:14** · Remember that the geometric product is not necessarily commutative, so let's see what happens if we multiply by i on the left.

**19:23** · So, multiplying by i on the left ends up rotating the vector by a right angle again, but this time in the opposite direction.

**19:32** · Now that we've seen how multiplying vectors by i works, let's consider multipyling i by itself.

**19:38** · We can calculate this product just like any of the other previous ones.

**19:45** · So, i squared is negative one.

**19:48** · Wait a second...

**19:49** · This equation looks familiar!

**19:51** · Yes, it turns out that imaginary numbers are actually pseudoscalars!

**19:56** · This is why i is used to represent the unit pseudoscalar.

**20:00** · Also, complex numbers are equivalent to the 2D multivectors that are the sum of a scalar and a bivector.

**20:08** · In fact, the geometric product of two of these multivectors is the same as the product between complex numbers!

**20:15** · In addition, as we saw earlier, multiplying a vector by i is the same thing as multiplying a complex number by i.

**20:23** · This fact holds in general, and multiplying a vector by a complex number acts like complex multiplication, rotating and scaling the vector.

**20:32** · This actually makes for a very simple way to perform rotations.

**20:36** · Say you want to rotate a vector v by an angle theta.

**20:40** · All we need to do is find the complex number that represents this rotation.

**20:44** · If you know your complex numbers, you know that this is e to the i theta.

**20:49** · Now, you might be freaking out about the fact that we're raising a number to a bivector power, but remember, bivectors are imaginary numbers, so we can raise a number to a bivector power the same way that we raise a number to an imaginary power.

**21:04** · Multiplying by this value rotates the vector by theta.

**21:08** · We can also try multiplying on the other side.

**21:11** · When we multiply on the left by e to the i theta, it ends up rotating the vector in the other direction, again by an angle of theta.

**21:20** · Remember that with complex multiplication, multiplying by the conjugate rotates in the opposite direction.

**21:26** · Thus, when multiplying a vector by a complex number on the right, it is the same as multiplying it on the left by the complex conjugate.

**21:35** · Now that we know what complex numbers are like in geometric algebra, let's return to the geometric product of two vectors.

**21:42** · Wait a minute, this is the sum of a scalar and a bivector, which together is a complex number!

**21:48** · What rotation does this represent?

**21:51** · Well, remember that much earlier, we found that the inner product is related to the cosine of the angle between the vectors, and that the outer product is related to the sine of the angle between the vectors.

**22:04** · After doing a little algebra, we find that the rotation specified by the product of two vectors is precisely the angle between the vectors!

**22:13** · It also scales by their magnitudes as well.

**22:16** · This finally gives us a concrete view of the geometric product of two vectors: it represents the action of rotating by the angle between them, and scaling by their magnitudes.

**22:27** · This gives us a new way to calculate rotations that doesn't even involve complex exponentials, sines, or cosines!

**22:35** · Say you wanted to rotate a vector w by the angle between two other vectors, u and v.

**22:41** · We just learned that the product of u and v is this rotation, in addition to scaling by the magnitudes of u and v.

**22:49** · However, if we normalize u and v, the scaling will go away.

**22:54** · Thus, the rotated vector is precisely w u hat v hat.

**23:00** · One final thing: consider the equation that we had found earlier for swapping the vectors in the geometric product: This equation is the same as when the vectors weren't swapped, except that the imaginary part is negative.

**23:13** · Wait a minute, this is actually the complex conjugate!

**23:17** · Swapping the order of two vectors is the same as finding the complex conjugate.

**23:22** · In addition, we found earlier that multiplying a vector on the right by a complex number is the same as multiplying on the left by its conjugate.

**23:30** · We can combine these two equations to determine that reversing the order of the product of the three vectors doesn't change it, and they both perform the same rotation on w.

**23:41** · Now, a word of warning: all of this was geometric algebra in two dimensions.

**23:47** · In higher dimensions, things work similarly, but a few things are slightly different.

**23:52** · Now, if you thought that the craziness was over, you are mistaken.

**23:57** · In two dimensions, we happened to describe complex numbers in the process.

**24:01** · In three dimensions, there is much, much more that some of us might recognize.

**24:07** · Let's go there next.

**24:09** · Two-dimensional geometric algebra looked at multivectors in two-dimensional space, which were composed of a scalar part, a vector part, and a bivector part.

**24:19** · In three-dimensional geometric algebra, we will look at multivectors in three-dimensional space, which have a scalar, vector, and bivector part like two-dimensional multivectors, but now there is a trivector part as well.

**24:32** · In two dimensions, the vector part had two components and the bivector part had one component, making for a total of four components in each multivector.

**24:42** · In three dimensions, the vector part has three components, the bivector part now has three components as well, and the trivector part has one component.

**24:51** · Thus, in a three-dimensional multivector, there are actually eight components.

**24:57** · Three-dimensional geometric algebra studies these objects.

**25:01** · Just like with bivectors in two dimensions, trivectors in three dimensions are kind of stupid, and again act somewhat like scalars.

**25:10** · In three dimensions, the trivectors are called the pseudoscalars, and the bivectors no longer have that name.

**25:16** · The unit pseudoscalar here is still called i.

**25:20** · Like before, i squared is negative one, so the trivectors can be thought of as the imaginary numbers.

**25:27** · However, in this case, they don't represent rotations.

**25:31** · What properties do the pseudoscalars have here?

**25:35** · First, in three dimensions, it turns out that i commutes with any multivector!

**25:41** · This fact is very useful, and it makes manipulating equations much simpler.

**25:46** · Let's now look at the product of vectors with i.

**25:49** · We can expand out the definition of i, the two xs cancel, and the result is a bivector.

**25:55** · This actually always works out this way, so that the product of a vector and i is a bivector.

**26:01** · But what bivector is it?

**26:03** · Let's look at the vectors and bivectors involved.

**26:07** · Looking at this picture, you can see that the vector x hat and the bivector y hat z hat are perpendicular to each other.

**26:14** · In fact, if you look at the orientation of everything involved, you'll notice that it follows the right hand rule, such that if you curl your fingers around the orientation of the bivector, your thumb will point in the direction of the vector.

**26:28** · In fact, this is true for any vector!

**26:32** · Also, if we multiply both sides of the equation by i, we see that multiplying a bivector by i turns it into a vector, but in accordance with the left hand rule because of the minus sign.

**26:43** · In fact, because bivectors can be represented by its normal vector in three dimensions, some people write a general 3D multivector like this, where it is just in terms of vectors and scalars.

**26:55** · I don't like it so much conceptually because you are confusing vectors with bivectors, but I'll use this notation at times because it is standard.

**27:04** · Actually, because vectors and bivectors are similar in three dimensions, some people call bivectors pseudovectors.

**27:11** · More on that in a moment.

**27:13** · First, I need to bring up something I mentioned earlier.

**27:16** · We found previously that in three dimensions, the outer product can be calculated in terms of components according to this formula.

**27:24** · The cross product can be found according to this formula.

**27:28** · These equations are very similar, except that one produces a vector, and the other produces a bivector.

**27:34** · Well, we just learned how to simply turn a vector into a bivector, and in fact, the outer product is simply i times the cross product!

**27:43** · You might be thinking, "Oh cool, so we don't really need the outer product if we can express it in terms of the cross product."

**27:50** · I would say it's the other way around: we don't need the cross product, and in fact, we have been held back by the cross product.

**27:58** · Every time we see a cross product in a physics equation, it should produce a bivector, not a vector.

**28:05** · For example, consider torque.

**28:08** · If you are pushing something with a force f to rotate it at a radius r, the torque is traditionally defined to be the cross product of these two vectors.

**28:17** · This causes the torque to point in a ridiculous direction that has nothing to do with the rotation.

**28:23** · Now watch what happens when the cross product is changed to an outer product.

**28:28** · In this case, the torque is this bivector.

**28:31** · We already know that bivectors represent rotations, so now the torque is a rotation object (as it should be), and it is oriented in the direction of rotation!

**28:40** · This is much better than representing torque as a vector that's not even in the plane of rotation.

**28:46** · Some of you may have gotten upset at me for using the terms "pseudovector" and "pseudoscalar" when they are already used in physics in another way.

**28:55** · Well, they're actually the same thing!

**28:58** · Every pseudovector in traditional terminology, such as angular momentum and the magnetic field, is actually a bivector, and every pseudoscalar in traditional terminology, such as magnetic flux, is actually a trivector.

**29:12** · The only reason we have been confusing them is because of a mathematical pun: the fact that the vector and pseudovector bases and the scalar and pseudoscalar bases have the same size.

**29:25** · Let's look at the product of the basis vectors.

**29:27** · We could leave these products as is, but these are bivectors, and we know that bivectors can be represented as i times a vector.

**29:35** · Let's figure it out.

**29:36** · We can multiply by a unit vector twice anywhere we want because that is equal to one.

**29:42** · After swapping around a couple of the vectors in the third equation, we see that each equation has x hat y hat z hat, or i.

**29:51** · So these are the products of the basis vectors.

**29:54** · Wait a second...

**29:55** · Along with the fact that each basis vector squared is one, This is exactly the equations that define the Pauli spin matrices!

**30:03** · Using the fact that the Pauli spin matrices are actually just the unit vectors in disguise, geometric algebra brings about a great number of simplifications to the mathematics of quantum mechanics, and it actually starts looking more similar to classical mechanics when rephrased in terms of geometric algebra.

**30:21** · Let's look at the basis bivectors next.

**30:24** · First off, like in two dimensions, all unit bivectors square to negative one.

**30:30** · What's the product of all of them?

**30:32** · Well, the y's cancel and the rest is just a unit bivector squared, so the result is negative one.

**30:38** · Wait a minute...

**30:40** · This is the equation that describes quaternion multiplication!

**30:43** · In three dimensions, a scalar plus a bivector is a quaternion, when in two dimensions it was a complex number.

**30:50** · The last thing we'll do here is look at three dimensional rotations.

**30:55** · I never felt good about three dimensional rotations until I learned the way to do it in geometric algebra.

**31:01** · It is similar to the two dimensional case, but there are a couple extra hiccups.

**31:05** · Let's start simple.

**31:06** · We want to rotate this vector by 90 degrees around the z axis.

**31:11** · For reference, the components of the vector we are trying to rotate from and the vector we are trying to rotate to are shown here in the bottom left.

**31:19** · Notice that only the x and y components change; the z component doesn't change at all.

**31:25** · Now, rotating around the z axis is the same as rotating in the xy plane.

**31:30** · We already handled rotating in the xy plane back when we were looking at two dimensions.

**31:36** · Thus, at first glance, it would seem that multiplying this by x hat y hat, which was i in that case, will rotate the vector.

**31:44** · Let's see what happens.

**31:48** · Well...it almost worked.

**31:50** · The x and the y coordinates got rotated correctly, but the z coordinate got turned into this trivector.

**31:56** · Let's try something else.

**31:58** · Remember how in two dimensions, multiplying on the left by the complex conjugate still did the same rotation?

**32:04** · Maybe this equation is mostly correct in three dimensions, except that the trivector won't pop up.

**32:09** · Remember that the complex conjugate is the same as swapping the vectors, so the conjugate of x hat y hat is y hat x hat.

**32:17** · Let's try using this equation instead to rotate.

**32:24** · Darn it, the same thing happened.

**32:26** · Well, almost the same thing.

**32:28** · The x and the y coordinates rotated correctly again, but the z coordinate got turned into a trivector again.

**32:35** · However, notice that the orientation of the trivector is the opposite of what it was last time.

**32:40** · Wait a minute...

**32:42** · If the z component was messed up in opposite ways in each case, maybe if we apply both at once, the problem will go away!

**32:49** · I won't go through all the details, but here's the result.

**32:53** · The z component is correct!

**32:55** · Success!

**32:56** · Oh wait a minute...

**32:57** · The x and y got messed up!

**32:59** · Oh, of course they did.

**33:01** · We rotated twice.

**33:03** · However, this is a great way to do a 180 degree rotation.

**33:07** · Let's look at this a bit closer and we may find a way to fix this last issue.

**33:12** · We know that x hat y hat is really just a quarter turn in the xy plane, so we can write it as a complex exponential.

**33:19** · If you think this equation looks funny, remember that x hat y hat works just like imaginary one, so we can calculate this like we do with complex numbers.

**33:28** · In the end, we did this quarter turn twice, making for a total rotation of one half turn.

**33:35** · Well, if we want the final rotation to be a quarter turn, let's just cut all the angles in half!

**33:41** · Let's try using an eigth of a turn for rotating instead of a quarter of a turn and see what happens.

**33:47** · Remember that on the left you need to use the conjugate.

**33:50** · There's a lot of tedious calculations in here that I'm going to skip, but this works!

**33:56** · That may have all seemed really complicated, but the gist of it is simple: To rotate a vector v by an angle theta in the plane I, where I is the unit bivector in that plane, You use the complex exponential with half of the angle.

**34:11** · The angle is cut in half because we have to rotate twice.

**34:15** · When used to represent a rotation in this way, this value is called a rotor.

**34:21** · Something nice about this equation is that it works in any dimension!

**34:25** · Notice one interesting thing about rotors: As we increase the angle of the rotation, the rotor doesn't spin as fast as the vector.

**34:34** · In fact, once we have completed a whole rotation, the rotor has only gone through half a rotation!

**34:40** · This is because the rotor is applied twice to the vector.

**34:44** · If we wanted to bring the rotor through a full rotation, we would have to do another rotation on the vector.

**34:50** · Wait a minute...

**34:52** · This looks like a spinor from quantum mechanics!

**34:55** · The way that spinors rotate is always said to be a part of so-called quantum weirdness, but in fact, it's just based on the fact that the best way to represent rotations involves applying the rotation twice.

**35:07** · I could keep going about rotations, but I'll stop here.

**35:11** · When you see people talking about geometric algebra, you may see descriptions such as "a unified mathematical language for the whole of physics" or "the most powerful and general language available for the development of mathematical physics".

### the most powerful and general language available for the development of mathematical physics.

**35:28** · I was a bit skeptical when I first heard these claims.

**35:31** · Sure, it's a nice mathematical tool that I'll keep in my toolbelt, but it can't be THIS good.

**35:38** · However...

**35:39** · my viewpoint changed entirely when I saw what geometric algebra did to Maxwell's equations.

**35:45** · For future reference, here are Maxwell's equations.

**35:48** · There are other ways to formulate Maxwell's equations, but this is the most well-known version.

**35:54** · Some of the other ones are simpler than this, but oftentimes they just hide the complexity in notation.

**36:00** · Okay, the geometric algebra version I am about to present might seem like it hides the complexity in notation as well, but I would argue that each new bit of notation makes perfect sense.

**36:12** · First, let's consider the differential operators included in Maxwell's equations.

**36:17** · There are two of them: The partial derivative with respect to time, and the gradient, which is the sum of the partial derivatives with respect to space.

**36:26** · We know from relativity that space and time are related, so it would be useful to combine these two operators.

**36:33** · Well, in geometric algebra, we can add scalars and vectors, so why not just add them?

**36:39** · Before you get confused by my use of the gradient symbol again, notice that the spacial gradient has a vector arrow, while the more general gradient does not.

**36:49** · One issue with this equation is that the units don't quite work out.

**36:53** · We can fix this by adding a factor of the speed of light to the time derivative.

**36:58** · Doing this may seem familiar if you've worked with relativity enough.

**37:02** · This combination also makes sense because we now just have the sum of four derivatives, so in the end it's pretty similar to the traditional gradient.

**37:11** · Next, let's consider the sources that create electric and magnetic fields.

**37:16** · There are two of them: The charge density, and the current.

**37:20** · It would be useful to combine these as well.

**37:23** · Just like before, we can just add them.

**37:25** · Actually, subtract them.

**37:27** · Don't worry about the minus sign.

**37:29** · Just like before, I used the same letter for both the vector part and the whole value.

**37:35** · Again, the current has a vector arrow, while the more general source does not.

**37:40** · This equation also has some units issues, which can again be fixed by adding a factor of c to the charge density.

**37:47** · Again, this combination is seen in relativity, so it's nothing new in physics.

**37:52** · It also gives an interesting interpretation of charge density as a current that is moving through time instead of space.

**38:00** · Finally, we want to combine the electric and magnetic fields in some way that makes sense.

**38:05** · Unlike before, we can NOT just add them.

**38:08** · The issue here is that both the electric field and magnetic field are vectors, and so their components mix.

**38:16** · However, remember that the magnetic field is usually defined through a cross product.

**38:21** · Thus, the magnetic field should actually be a bivector, not a vector.

**38:26** · Thus, our electromagnetic field will be the electric field plus the unit trivector, i, times the magnetic field.

**38:34** · Remember that i turns a vector into a bivector.

**38:38** · We have a unit problem again, but we can fix that with another strategically placed factor of c.

**38:45** · Some people actually call c B the magnetic field, so this factor of c is not too strangely placed.

**38:52** · This combination of the electric and magnetic fields should make sense.

**38:56** · The electric field is a vector, the magnetic field is a bivector, and this is the simplest way to combine them.

**39:03** · Anyway, we now have everything we need to describe Maxwell's equations with geometric algebra.

**39:10** · Are you ready?

**39:13** · That's it.

**39:14** · This is Maxwell's equation.

**39:17** · Not equations, plural, but equation, singular.

**39:21** · This one simple equation describes all electromagnetic phenomena.

**39:25** · And remember, we did not set out to get here.

**39:29** · We initially just wanted to multiply vectors, and the natural progression of things led us here.

**39:35** · Okay, I will admit, I cheated a bit.

**39:38** · This equation is using natural units.

**39:40** · In SI units, the equation changes slightly with a couple constants.

**39:44** · But still, this equation is incredibly simple.

**39:48** · To show that this is equivalent to the traditional set of four equations, first, we can expand out all of the definitions we made earlier.

**39:57** · Next, we can distribute this product on the left.

**40:01** · These two terms involving the gradient can be expanded in terms of our original definition of the geometric product.

**40:08** · This seems like a monster at this point, but by moving a few things around, something can be salvaged.

**40:14** · If you look at this equation, you can see that on the left-hand side, there is a scalar part, a vector part, a bivector part, and a trivector part, and on the right-hand side, there is a scalar part and a vector part.

**40:28** · There is also a bivector and trivector part on the right-hand side as well, but they are both zero.

**40:34** · For the whole expression to be equal, the scalar parts must be equal, the vector parts must be equal, and so on.

**40:42** · Thus, from this equation, we can make four new equations.

**40:48** · The first equation is Gauss' law!

**40:51** · In the second equation, let's deal with these constants.

**40:54** · First, divide everything by c.

**40:57** · c^2 is related to the electromagnetic constants, so we can substitute.

**41:02** · We can use the equation found earlier relating the outer product to the cross product, rearrange, and cancel the negatives.

**41:10** · We now have Ampere's law.

**41:12** · For the third equation, all we have to do is write the outer product in terms of the cross product, cancel the i, then rearrange.

**41:21** · We now have Faraday's law.

**41:23** · Finally, for the last equation, we can just cancel i c to get the last of the four equations.

**41:30** · Thus, the original equation is in fact equivalent to Maxwell's equations.

**41:36** · Now, you may be thinking, "okay, that's a nice looking equation, but you can't solve it in that form, right?

**41:44** · You would have to convert it to our old way to solve it!"

**41:47** · On the contrary, you can solve it in this form, and it's much easier!

**41:51** · The geometric product acts like normal multiplication in enough ways that you can do calculus with it.

**41:57** · Differential equations of this form can be solved through the use of a Green's function, if you've heard of them.

**42:03** · Here is a concrete, simple example.

**42:06** · Imagine that we are solving the equation for electrostatics in two dimensions, and consider some region R with no sources inside.

**42:15** · Then, when you work out the math of finding the Green's function and all that, the solution you get is this, which just so happens to be the Cauchy integral formula from complex analysis!

**42:26** · Okay, fine, I picked this simple case just to show that you get the Cauchy integral formula, but still, this method is very general and works for many cases, even in three dimensions.

**42:38** · It makes it much easier to get analytic solutions to Maxwell's equation.

**42:43** · The more I study geometric algebra, the more I start to agree with the quotes I showed earlier.

**42:49** · Geometric algebra should be the universal language of physics.

**42:53** · Not using it is like trying to use English words to speak Chinese.

**42:58** · I hope you have seen the reasons for this throughout the video.

**43:01** · First, geometric algebra is powerful.

**43:05** · It can be used to represent basically anything we want it to in physics.

**43:09** · Second, geometric algebra is simple, at least compared to the alternatives.

**43:15** · Third, because of the first two, geometric algebra makes connections between topics that previously seemed unrelated.

### Geometric Algebra makes connections

**43:22** · By being both simple and powerful, it is able to show how two different things, such as quaternions and spinors, are actually two sides of the same coin.

**43:32** · It also reveals many similarities between classical and quantum mechanics.

**43:37** · Fourth, geometric algebra makes many other things unecessary.

**43:42** · We wouldn't have to learn about complex numbers, quaternions, spinors, Pauli spin matrices, and more if we used geometric algebra.

**43:51** · This would make teaching significantly easier.

**43:54** · Finally, geometric algebra simplifies almost everything it touches.

**43:59** · I don't think you have to look any further than Maxwell's equation for evidence for that one.

**44:04** · If physicists started using geometric algebra for more things, I am sure that we would see huge advancements in our scientific knowledge.
