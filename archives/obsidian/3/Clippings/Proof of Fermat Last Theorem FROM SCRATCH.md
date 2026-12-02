---
title: "Proof of Fermat Last Theorem FROM SCRATCH"
source: "https://www.youtube.com/watch?v=9f-hGSh8lF0"
author:
  - "[[쉽게 풀어보는 수학이론]]"
published: 2026-07-17
created: 2026-08-26
description: "Download PDF used in the video: https://drive.google.com/drive/folders/1Yt3MUcYmDb-w86wWnuT-yW2vRDSRiUXd?usp=share_linkFeel free to use and share, but please credit me and include a link to the orig"
tags:
  - clippings
  - poverty
---

![](https://www.youtube.com/watch?v=9f-hGSh8lF0)

Download PDF used in the video: https://drive.google.com/drive/folders/1Yt3MUcYmDb-w86wWnuT-yW2vRDSRiUXd?usp=share\_link

Feel free to use and share, but please credit me and include a link to the original source.

Q. How rigorously does this video treat Fermat’s Last Theorem?

Fermat’s Last Theorem follows from the modularity theorem together with Ribet’s theorem. Wiles proved the part of the modularity theorem that was needed at the time which is the semistable case.

The goal of this video is to explain, in the language of mathematics, why these results imply Fermat’s Last Theorem. However, it DOES NOT prove major results such as the modularity theorem or Ribet’s theorem themselves. In one sentence, this video explains how what Wiles proved ultimately led to a proof of Fermat’s Last Theorem.

Q. Does this video contain Wiles’s complete proof?

No. Please refer to the first answer above. Wiles’s proof is extraordinarily difficult. Far too technical and extensive to be fully presented in a video like this. Instead, this video focuses on the mathematical framework surrounding the proof and the chain of ideas that connects Wiles’s work to Fermat’s Last Theorem.

Q. Will I really understand the proof of Fermat’s Last Theorem after watching this video?

In theory, yes. In practice, however, it will not be easy to understand everything simply by watching this video once.

I recommend using the video as a roadmap. Whenever you encounter an unfamiliar concept, you can pause and study it separately before returning to the video.

One piece of advice: rather than trying to understand every single detail, focus first on the overall story. Failing to follow the proof of one particular theorem or not understanding one example does not necessarily prevent you from understanding the broader argument.

Q. What background knowledge do I need?

This video was made primarily for viewers who are familiar with mathematics at roughly the high school level.

It uses concepts such as functions, equations, polynomials, vectors, greatest common divisors, basic calculus, complex numbers, and mathematical induction. However, you do not need to be completely comfortable with every one of these topics before starting.

There is no single prerequisite that you absolutely must satisfy in order to watch the video. Even if your mathematical background is limited, you can still follow the overall story and use the video as a guide for deciding what to study next.

Q. What should I do if I find an error?

Please let me know in the comments or by email. Corrections, questions, and constructive feedback are always welcome.

※ If this is your first introduction to the subject, I highly recommend the following book. It was also the source I consulted most frequently while making this video: Hellegouarch, Y. (2001). Invitation to the Mathematics of Fermat-Wiles. Academic Press.

Special Thanks to people who helped me: Dodam Hong, Yeongbin Kwon, Donghwa Kim

My email: belikewater050412@gmail.com

Chapter 1. Basics

0:00 Introduction

5:19 Basic set/number theory

17:01 Proof of FLT for n = 3

27:49 Proof of FLT for n = 4

38:59 Basic Calculus and Complex Analysis

Chapter 2. Linear Algebra

1:07:03 Matrices, Linear Systems, and Determinants

1:40:28 Vector Spaces, Basis, and Dimension

2:02:27 Linear Transformations, Eigenvalues, Inner Products, and the Spectral Theorem

Chapter 3. Abstract Algebra

2:44:50 Groups, Homomorphisms, and Group Actions

3:36:07 Rings, Fields, Ideals, and Unique Factorization

4:16:53 Field Extensions and Galois Theory

4:37:32 Galois Representations, Ramification, and Frobenius

4:54:08 p-adic Valuations and p-adic Numbers

Chapter 4. Elliptic Curves

5:13:30 Projective Geometry and the Definition of Elliptic Curves

5:30:52 The Group Law on Elliptic Curves

5:38:44 Reduction Modulo p, Point Counting, and Frobenius

5:46:45 Torsion Points, Tate Modules, and Galois Representations

6:18:21 Invariants, Minimal Models, Semistability, L-functions, and the Conductor

Chapter 5. Modular Forms

6:38:21 The Eta Function, Modular Group, and Modular Forms

7:07:36 Spaces of Modular Forms and the Petersson Inner Product

7:14:59 Hecke Operators and Hecke Forms

7:48:27 L-functions, Newforms, and Galois Representations

Chapter 6. The Endgame

8:03:02 Four Clues Connecting Elliptic Curves and Modular Forms

8:22:40 The Modularity Theorem and Galois Representations

8:31:10 Serre, Ribet, and the Frey Curve

8:48:36 The Final Proof of Fermat’s Last Theorem

## Transcript

### Introduction

**0:00** · This is going to be a long journey, but if you stick with me, I promise that you will see the absolute peak of human intellect.

**0:06** · \[music\] Even if all you know is high school math, I will take you to the point where you can understand how the proof of Fermat's Last Theorem actually works. When people try to learn Fermat's Last Theorem, there are usually two kinds of materials.

**0:17** · \[music\] The first kind is too easy. It spends 20 minutes in the margin story. Fermat wrote something in a book. Mathematicians struggled for hundreds of years. Wiles worked in secret. Fine. And then when the mathematics should actually begin, everything suddenly get replaced by metaphors. Oh, an elliptic curve is a donut. Modular form is some kind of symmetry. And the \[music\] next thing you see is Wiles crying. The second kind is complete opposite.

**0:40** · It's serious mathematics, but ordinary people cannot understand \[music\] it. It literally starts from "Oh, let's look at this residual Galois representation." But like, what the hell is a residual Galois representation, right? \[music\] So, here are some easy ones. Elliptic curve is a donut. Wiles worked in secret. Modular form is a symmetry. Hardest problems in the world. Most famous one. Fermat wrote something. 350 years of myth. A legendary proof. And these are the hard ones.

**1:10** · \[music\] So, we have these two extremes. On one side, a beautiful story but no real mathematics. On the other side, real mathematics but locked behind years of background. And between that, \[music\] there's nothing. And I wanted to fix this. I wanted to build a ladder between them. So, I bought this for like five bucks.

**1:40** · \[music\] Fermat's Last Theorem is not legendary because of its margin story.

**1:48** · \[music\] It's legendary because its proof is so important and so incredibly beautiful. And that \[music\] proof is so elegant to be buried under these cheap popular stories. So, this video starts from high school mathematics. It literally starts from what is a matrix? What is a multi-variable function? And from there, I will build the mathematical tool needed for Fermat's \[music\] Last Theorem step-by-step. Think about explaining the quadratic formula to an elementary school student.

**2:15** · You don't need to teach \[music\] every single thing from middle school to high school. You teach exactly what is needed. Completing a square, square roots, basic equation manipulations. And that's what CEA is exactly doing. I will assume you only know high school mathematics. And from there, I will introduce the pieces we need one by one.

**2:33** · Everything. Last October, I made the Korean version of the video and it went viral. People talking about it spread through online communities. And most importantly, \[music\] there were people who understood the proof through my video. People who had always thought Fermat's Last Theorem was out of reach. For the first time, the proof made sense to them. And that was exactly what I wanted to do. After that, I started thinking about what I could improve.

**2:57** · Are there parts I wanted to cut or add?

**3:00** · And more than anything, I wanted to make this in English so that more people could watch it.

**3:04** · \[music\] So, I posted the idea on Reddit and people were basically like, "Do it." This video is designed top-down. Every one of the 200 slides is there for a reason.

**3:16** · For example, the spectral theorem appears early in the video. Why? Because later, we need it when we talk about Hecke forms forming a basis of spaces of modular forms. Why do we need to study partial derivatives? Because we need them to detect singular points on elliptic curves. And why do singular points matter? Because they are connected to reduction types and reduction type eventually \[music\] connects to L-functions and conductors.

**3:36** · So, almost every slide is foreshadowing something that will matter later on the proof. Nothing is there without a reason.

**3:43** · This video has six chapters. Chapter one is basics. Here, we start with basic ideas that will keep appearing throughout the video. Modulo, Euler's functions, common mathematical notations and abbreviations. And we will go over the proof of Fermat's Last Theorem for n equals 3 and n equals 4. Chapter 2 is linear algebra and chapter 3 is abstract algebra. These two chapters are basically the entrance gate. We need them before we seriously talk about elliptic curves and modular forms.

**4:11** · We also touch on Galois theory because later Galois representation will be one of the most important objects in the video. Now, Fermat's Last Theorem can be seen as a consequence of modularity theorem.

**4:23** · \[music\] So, in a way this entire video is built towards understanding the modularity theorem. Roughly speaking, it says that two completely different mathematical objects, elliptic curves and modular forms, are related. They're connected together. \[music\] So, chapter 4 is about elliptic curves and chapter 5 we talk about modular forms. And chapter 6 is the end game. This is where everything we built finally comes back. Everything that we planned earlier starts paying off here.

**4:53** · For me, this is the most exciting and overwhelming chapter because this is where we finally use everything to prove Fermat's Last Theorem.

**5:00** · So, let's begin.

**5:02** · Chapter 1 is basics. In this chapter, we learn the really basic things. Modulo, Euler's formula, the complex plane, the terms and abbreviations that will keep appearing throughout the video. And we will also prove some n equals 3 and 4 cases of Fermat's Last Theorem.

### Basic set/number thoery

**5:19** · So, let's start off by common number sets. Uh you probably already know what these number systems are. You know, natural numbers, integers, rational numbers, real numbers, and complex numbers. So, these are not new ideas. So, I'm not going to be like explaining what is a what is integers and spend time on that. That's not the point here.

**5:37** · The point here is to just get used to the notation. So, first, this n um with a little stroke here or uh here. Uh this stroke is distinguished between other large numbers n, okay? This denotes the set of natural numbers. So, um yeah, this is our natural numbers.

**5:56** · So, 1 2 3 4 5 6 7 8 uh such numbers are in this set. So, uh if I write something like uh x in n, you should immediately know that, "Oh, you're talking about uh natural numbers n, okay?"

**6:09** · Uh Z denotes the set of integers. Z came from the German word Zahlen. Zahlen means uh basically numbers in German. So, uh this set uh like 7 34 uh minus 3 are in this set.

**6:23** · And Q is the set of rational numbers. Uh obviously, rational numbers looks like this. And uh real numbers, real numbers uh we write it like this, R. And C, the biggest set, is the set of complex numbers. So, like 1 + i, 3 - 4i are in this set. Uh using this notation, we can also write the inclusion relationship between these sets. Um because natural numbers are a subset of integers, and all integers are rational numbers, uh which is in real numbers, and the biggest set is complex numbers.

**6:58** · So, like this.

**7:01** · Cartesian product. So, for set A and B, the Cartesian product A product B is defined as the ordered pair A {comma} B, where A comes from the set A and B comes from the set B. So, this product sign may look like it has something to do with multiplication, but it actually uh doesn't. Like, it's not like you actually uh multiply two sets. It is a definition of how to make a new set from given two sets.

**7:26** · So, um for instance, uh if I take A as the set of 1 2, and B set of 3 4 5. What is A product B?

**7:39** · So, this is a new set of element 13 14 15 23 24 25. So, in total of six elements. So, the first component comes from A and the second component comes from B.

**7:57** · How about A \* A?

**8:01** · Um actually, I can also write this as A squared using the exponent like this. It's a set of 11 12 uh 21 22. Okay.

**8:15** · Uh so, so like for example, R squared, this is uh a two-dimensional plane, right?

**8:23** · Cartesian plane.

**8:25** · Because uh it's a set of ordered pair X and Y, where X and Y are real numbers. So, you will see so many of this Cartesian product notation if you open any undergraduate or graduate-level math textbooks. So, you want to get used to this.

**8:43** · Before we go further, I wanted to quickly introduce some symbols and abbreviations that will appear throughout the lecture. These are basically shortcuts. Um mathematicians use them all the time. I use them all the time to save time and make statements clearer. So, first, this upside-down A looking thingy, which is actually an upside-down A, means for all. So, if I write something like for all X in R you can think of it as oh, we are looking at all each all each one of real numbers, okay?

**9:14** · Uh and this reflected E thing means there exists. So, I can write something like there exist X which is a real number uh such that I don't know, X squared equal to um this is true because X exists as square root 2, right?

**9:37** · And this two dot and equal sign means uh it's defined as something. So, if I write A is defined as B, this does not mean that A and B are same. This is different to an equal sign. It means that we are defining A as B, okay?

**9:57** · And WLOG here means without loss of generality. Um so, what does that actually mean by without loss of generality? Um suppose we're looking at integers XYZ. So, we know that XYZ is an integer, and we also know that XYZ, the product of them, is even. And this is all we know about XYZ.

**10:19** · And uh notice that XYZ is symmetric, right?

**10:24** · And because XYZ are integer and XYZ is even, we know that at least one of XYZ is even, right? So, in this kind of situation, we write without loss of generality, uh Z is even. So, we don't know which one of XYZ is even, but we uh know that even number exist among XYZ, right? So, we just name that even number as Z, because XYZ are symmetric. Uh and this ST means such that.

**10:54** · Uh it's it's a shortcut for such that. So, instead of writing the full such that, we write s.t. Okay? And WTS means want to show, and ETS means enough to show. So, suppose we are in some complicated situations involving an integer n. So, n is integer.

**11:11** · And we want to show that n squared is even. Uh we want to prove that n squared is even. So, it's we want to show that n square is even, right? But since n is integer, we can just show that n itself is even, right? So, uh So, we can write we It's enough to show that n is even.

**11:41** · And uh before we go on, we can write Fermat's theorem using these uh symbols and abbreviations. So, uh for n greater or equal to 3, there does not exist x, y, z which is which are integers such that x to the power of n plus y to the n equals z to the n. Of course, uh x, y, z is not zero.

**12:11** · Now, let's talk about divisibility and congruence. These are extremely basic ideas in number theory, but they appear everywhere. So, I want to fix the notation carefully. Um so, first, this a uh bar b means that a divides b. Equivalently, there exists k such that b equals ak. Of course, k here is an integer. Um so, uh easy. 3 divides 6, right? 6 is a multiple of 3. Uh and uh I don't know. 17 divides uh 68.

**12:44** · Uh 100 divides 2,000. And uh a bar {slash} b means that a does not divide b. So, 4 does not divide 9, and I don't know. 18 does not divide 50. And lastly, for integer a and b and n uh natural number, we write a n uh three line b modulo n. This means that n divides a minus b.

**13:17** · Um the standard way to read this is a is congruent to b modulo n, but in this lecture, I'll just read a is equal to b modulo n cuz it's uh simpler, okay?

**13:28** · And this is equivalent to saying a and b has the same remainder when divided by n, okay? So, let's look at some examples.

**13:36** · 17 is congruent to 32 modulo 5. This is because the difference between 17 and 32, um it's 15, and 15 is divisible by 5. And also, 17 and 32 has the same remainder 2 when divided by 5, okay?

**13:57** · Another examples would be 15 = 29 modulo 7.

**14:06** · Because um the difference between 15 and 29, it's 14, right? And 14 is a multiple of 7. And this is also because 15 and 29 has uh remainder 1 when divided by 7, okay?

**14:22** · [[Greatest common divisor]]s. So, you know what greatest common divisor is. So, this is just a notation. For integers a and b, the greatest common divisor of a and b is denoted by like this, gcd (a, b). And sometimes, I'll just uh don't write the gcd, I'll just write (a, b), something like this. So, for example, the gcd of 24 and 36 = 12. Uh gcd of 28 and 49 is equal to 7.

**14:55** · And uh gcd of 17 and uh 32 = 1, which means that they're coprime or primitive, okay?

**15:08** · And these below three properties, these are more of a technique that we'll be using when we prove the case n = 3 and n = 4 of the Fermat's Last Theorem right after.

**15:19** · And these properties can be proved rigorously using elementary number theory, but I'm not going to prove every single one of them here. For our purpose, we can just understand them intuitively, okay?

**15:31** · Uh so, first, if A and C has no common factor, uh if A and C is coprime, then the GCD of AB and C is equal to that of BC.

**15:42** · Um so, why does this hold?

**15:45** · Uh suppose we are computing the GCD of AB and C, but since A and C is coprime, meaning that they has no common factor, uh A does not do anything here, right?

**15:57** · Because A and C does not share any common factor. So, we can just ignore the A and look at the GCD of B and C.

**16:04** · All right?

**16:05** · Um again, this is not meant to be a rigorous proof. I'm just saying this to give you the basic feeling of this, okay?

**16:10** · Uh second, for any integer K, uh the GCD of A and B is equal to that of A and B minus AK. This is because if I denote uh the GCD of A, B as D, uh D also divides B minus AK, right?

**16:27** · Because D divides both A and B, so that B has to divide B minus AK. And the last one, if A and B are coprime and A divides BC, then A divides C. Uh this is very similar to the first one.

**16:41** · This is because because A and B is coprime, it means that no common factor is shared between A and B, right? So, in this divisibility, B does not do anything here, which means that we can just wipe out the B and look at C. So, we write A divides C. Now, we are going to prove Fermat's Last Theorem for n equals 3. And to do that, we need one lemma.

### Proof of FLT for n = 3

**17:06** · And what is a lemma? So, a lemma is basically a supporting theorem. It's not usually the final result we want, but it's smaller result that help us prove the main theorem. For now, we will take this lemma as given and not prove this right now. And later, we will prove this using something called a unique factorization domain in abstract algebra part. So, what does this lemma say?

**17:28** · Uh let P and Q be coprime integers such that P squared plus 3 Q 3 Q squared equals S cubed. So, P squared plus 3 Q squared is a perfect cube, okay?

**17:42** · Then, there exist coprime integers U and V such that this equation holds. So, let's take this lemma as given and prove the N equals 3 case of the Fermat's Last Theorem. So, we want to prove that there exist no integers such that X cubed plus Y cubed equals Z cubed, right? Of course, XYZ is non-zero.

**18:04** · And if I make a substitution here, I'll write Z prime as minus Z. So, we get X squared plus Y Sorry, X cubed plus Y cubed plus Z prime cubed equals zero, right?

**18:22** · And to me, this equation looks more symmetric and easy to handle than this equation. So, how about we just start from this equation and show that this equation has no solution, right?

**18:35** · Um so, we start from this equation X cubed plus Y cubed plus Z cubed equals zero. And we will show that this equation this equation has no non-trivial solution. So, let's assume that XYZ satisfies \[clears throat\] this equation, right?

**18:53** · Uh so, XYZ is not zero. And we can also assume that XYZ are pairwise coprime or primitive because we can just divide by their common divisor if there is a solution to this equation, okay?

**19:08** · So, XYZ are pairwise coprime. And uh we are going to look at the parity on each side. Uh notice that X, Y, and Z cannot be all odd numbers because if they were all odds, um the left-hand side would be odd and it doesn't make sense cuz the right-hand side is even. So, we know that at least one of X, Y, and Z is even.

**19:35** · But since X, Y, and Z are pairwise coprime, exactly one of X, Y, and Z is even, right? So, without loss of generality, we let that even number be Z. And X, Y, and Z, we know that they are odds. So, since X and Y are odd numbers, X + Y and X - Y are both even. So, we can write them as uh 2U, 2V for some integers U and V.

**20:04** · And um so uh if I solve this, we have X as U + V and Y as U - V.

**20:13** · And we also know that U and V has different parity, right?

**20:17** · U, V different parity.

**20:23** · So, one is an odd and one is even cuz if they had the same parity, X and Y would be both even numbers, uh which is a contradiction to the fact they're coprime, right?

**20:34** · And we also know that U and V is coprime because their greatest common divisor should uh uh cuz their greatest common divisor should divide both X and Y, so the GCD of U and V equals one. So, we put this into the original equation, uh which we get Z cubed equals U + V squared uh cubed + U - V cubed.

**21:01** · And this is 2U cubed uh + 6 UV squared. So, this is 2U U squared plus 3V squared. And from now on, we will going to focus on the greatest common greatest common divisor of 2U and U squared plus 3V squared. So, 2U U squared plus 3V squared.

**21:27** · And uh we know that U squared plus 3V squared here, uh this is an odd number because U and V have different parity, right?

**21:35** · And since there's a two in the left side, we can just wipe out the two. Uh remember the property we just studied? So, this becomes U and U squared plus 3V squared. And I'm going to subtract U uh from the right-hand side by U times. Uh which means that we can uh delete this U squared. So, it becomes U and 3V squared.

**21:58** · And since U and V are coprime, this is either one or three, right? They're uh U and V doesn't share any common factors. Okay, so we go case by case. Uh first the case where they are coprime. So, we know that these two factors are coprime. And uh since these two factors are coprime and their product is a perfect cube, each factors of 2U and U squared plus 3V squared should be a cube by itself.

**22:27** · Uh the reason is that the prime factors cannot be divided between the uh shared two sides, right? So, 2U and U squared plus 3V squared should be both a perfect cube. So, 2U I'll write as uh R cubed for some R and U squared plus 3V squared as uh S cubed for some R and S. So, we know that R and S uh they're coprime, okay?

**23:00** · So, uh from this equation, uh this is familiar, right? This is from the lemma, so we can use the lemma here.

**23:08** · Which gives us U equals E E squared minus 9 F squared for some E and F and V as 3 F E squared minus F squared. And if I put these two into this equation, we also get S and S is actually E squared plus 3 F squared, okay?

**23:38** · And so R squared here, R squared is 2 U, so 2 E. If I factorize this latter factor, we have E plus 3 F E minus 3 F, okay?

**23:55** · And we can also know that 2 E, 2 plus 3 F, 2 minus 3 F are all pairwise coprime.

**24:02** · So, how do you know this? For example, if we look at the GCD of 2 E and E plus 3 F E and F has different parity cuz if they had the same parity, U and V should be all even number and that cannot be happening, so E and F are all E and F has different parity, which means that we can ignore the two on the left side, so this becomes E E plus 3 F.

**24:28** · If I subtract E from this side, becomes E and 3 F and E cannot be multiple of 3 cuz if E is a multiple of 3, U and V would be all multiple of 3.

**24:41** · So, this is one. And likewise, we can show that 2 E, E plus 3 F and E minus 3 F shares no common factors. So, we use the property we used here same as here. So, since these three factors are coprime and their product is a perfect cube.

**24:59** · Uh each of them should be a perfect cube. So, -2e = k cube for some k and uh e + 3f I'll write it as uh l cube and e - 3f as m cube. Uh so, if I add these together, we get k's cube + l cube + m cube = 0. Also, one thing, uh the absolute value of c cube equals uh where is c? C is here.

**25:30** · So, z cube = -2u and u squared + 3v squared and these are here. So, this is uh same as r cube s cube, right? r cube s cube and r cube here is equal to k cube l cube m cube, right? So, this is equal to uh r k l m cube. So, this is uh strictly uh greater than uh k or l or m, okay?

**26:06** · So, what have we actually done from this argument?

**26:09** · So, um we started by assuming that there exist a non-trivial integer solution to this equation. So, x cube + y cube + z cube = 0. And from this solution through these arguments, we constructed another solution of the same type. k squared uh k cube + l cube + m cube = 0. So, we made k l m from x y z.

**26:35** · So, we made k So, we made k l m from x y z, right?

**26:43** · Um but the important point is that the new solution k l m is strictly smaller than the original solution x y z, right?

**26:51** · Uh you can see it from here. Z is uh strictly greater than K or L or M. More precisely, if the original solution had some nonzero integer Z, Z here, uh then we produce another solution which the corresponding value M has strictly smaller absolute value. So, um suppose that we do the same thing to KLM, right?

**27:12** · So, we make another solution.

**27:14** · And we do this again, make another solution. But as we do this, the solution keeps getting smaller and smaller, right? But this cannot go forever because XYZ, KLM, they all should be integers. And uh because they cannot be an infinitely strictly decreasing sequence of positive integers, this cannot be happening, which is a contradiction. So, this means that there cannot be existing integer solution to this equation x³ + y³ + z³ = 0. So, we proved the n = 3 case by um dilemma.

### Proof of FLT for n = 4

**27:49** · Now, we're going to prove the FLT for n = 4. And to do that, we also need one lemma. This says, "No right triangle with integer sides can have an area that is a square." So, uh first, let's prove this lemma. So, um to prove this lemma, we assume that there exists a right triangle uh with integer sides and square area. So, the area is a square.

**28:17** · So, by the Pythagorean theorem, uh a² + b² = c². Um so, and here we're going to prove n = 4 case of the Fermat's Last Theorem. And before that, we will going to look at some lemma. This lemma says, "No right triangle with integer sides can have an area that is a square," right? So, um let's prove this lemma.

**28:42** · We assume that there exists a right triangle with integer sides uh with a square area. So, area S is a square. So, because this is a right triangle, we have a squared plus b squared equals c squared. And we also assume that a, b, c are pairwise coprime. a, b, c pairwise coprime.

**29:14** · And we will examine both sides of the equation by using what I call a modulo four table. So, what is modulo four table, right? So, um it looks like this. x modulo four, x squared modulo four. 0 1 2 3.

**29:33** · So, this table tells us that if x is 1 modulo 4, x squared is um I don't know, modulo 4, okay?

**29:41** · So, um if x is 1 modulo 4, it means that x is a form of 4k plus 1. And if I take a square, uh it becomes 16k squared plus 8k plus 1. And this is a multiple of 4, right? So, um this is actually equals to 1 modulo 4. So, this means that if I take x that is 1 modulo 4, the x squared is 1 modulo 4.

**30:07** · Uh and like this, I can fill out the uh blank part of this modulo four table. And it looks like this. 0 1 0 1. And um uh if a and b here are both odd numbers, means that they're either 1 or 3 modulo 4, then c squared would be 2 modulo 4, right? 1 plus 1 equals 2.

**30:32** · But no squared is 2 modulo 4, right? So, a and b uh at at least one of a and b should be an even number. And since a, b, c we assume that they are pairwise coprime, at exactly one of X, A, and B is an even number, and the others are all odd. So, without loss of generality, WLOG, uh we let A even, and we know that B and C is odd.

**31:02** · Uh and we can uh turn deform this equation into A / 2 squared equals C - B / 2 C + B / 2, okay?

**31:22** · And we know that these two are coprime.

**31:24** · And since the product of two coprime factors are perfect square, we know that these two are A square by itself, okay?

**31:32** · So, we write this as um I don't know, Q square, P square for some P and Q. And uh we know that P and Q, they are coprime. So, if I solve this, we get A = 2 PQ. Uh C = P square + Q square.

**31:57** · And we have B = P square - Q square, okay?

**32:02** · And the area, we know that area is a square. The area of the triangle is AB / 2, which is PQ.

**32:14** · P + Q and P - Q. And we know that P, Q, P + Q, P - Q are all uh coprime, pairwise coprime, right?

**32:23** · So, we will write P as X square, Q as Y square, P + Q as U square, P - V V square. Uh and we will focus on two Y square, 2 Y square equals 2 q and 2 q equals the difference of these two factors. So, u squared minus v squared, right? So, u plus v u minus v and um we know that u and v are pairwise coprime.

**32:58** · So, um uh the possible uh greatest common divisor of u plus v and u minus v is uh either one or two, right? But, since uh the left-hand side, we have 2 y squared, which is an even number, we can write this as um something like 2 r squared 4 s squared for some uh coprime r and s, okay?

**33:25** · So, now we're going to look at x squared.

**33:30** · x squared here, x squared is p and p equals uh adding these two and dividing into two. So, we have u squared plus v squared over two and this is actually uh squaring these two, adding this, uh and dividing by two. So, this is equals to um I don't know, r to the fourth plus uh 4 s to the fourth, right?

**34:00** · And uh the other hand, if we look at c here, c is uh c is p squared plus q squared, right?

**34:13** · And this is uh greater than p. And p was x squared.

**34:20** · So, of course, this is uh greater than x, okay? So, um what have we done here? So, we started from a b c here and we made another solution, right? R squared 2 S squared X that satisfies the same property, right? Uh this also satisfies the Pythagorean theorem and the um area of the associated right triangle is R squared S squared, which is a perfect square.

**34:48** · So, we make a new solution R squared 2 S squared X from the original solution.

**35:00** · A B C. And same thing, the solutions get uh smaller, right? So, if we continue this forever, uh the solution keeps getting smaller and smaller and this cannot be happening, right? Because there cannot be an infinitely strictly decreasing sequence of positive integers, right?

**35:17** · So, this leads to a contradiction, which means that this triangle uh cannot exist. So, we prove this lemma. So, we will prove the N equals 4 case of the Fermat's Last Theorem using the lemma we just proved.

**35:33** · Uh so, we start from X to the fourth plus Y to the fourth equals Z to the fourth. So, we assume that there exists a solution to this equation X Y Z. And we also uh assume that X Y Z are pairwise coprime. And here we will use the modulo 8 table.

**35:55** · So, X modulo 8 X to the fourth modulo 8. So, 0 1 2 3 4 5 6 7. So, how do we fill out this table? So, we use the property that um I know, A K plus T to the fourth is equal to T to the fourth modulo 8.

**36:21** · So, uh if I fill this equation, I I just uh compute the fourth power of these numbers and uh compute the remainder when divided by eight, okay? So, uh So, if I fill this up, this becomes 0 1 0 1 0 1 0 1, which actually means that you take an odd number and you take a fourth power and it's 1 mod 8 4 and every fourth power of even number is divided by 8, okay?

**36:51** · So, notice that X and Y cannot be um all odd because um if they were all odd, uh Z to the fourth will be 2 mod 8 and that cannot be happening. So, X and Y, at least one of X Y Z should X and Y should be even. So, the without loss of generality, um I'll assume that X is even and Y and Z odd.

**37:17** · So, we have X to the fourth equals Z squared plus Y squared Z squared minus Y squared.

**37:29** · And since X is even and since Z and Y are coprime, uh the greatest common divisor of these two should be either one or two, right?

**37:39** · So, I can write this as something like um 2 B to the fourth 8 8 to the power of fourth. Uh this is because we know that this is even number, right? And since this is a perfect uh power of fourth, uh X should be even, right? So, we have at least four twos in both sides. Uh Uh that's why we can write this uh like this. So, this is either 2 B fourth 8 8 fourth or 8 8 fourth 2 B to the fourth, okay?

**38:09** · So, um what do you get if we uh add this and divide it by two, we have 4 A to the fourth plus B to the fourth equals z squared, but this cannot happen because the solution 2a squared b squared z. Um if we make this a right triangle like this, 2a squared b squared z. We can make this a right triangle because of this equation. This satisfies the Pythagorean theorem.

**38:44** · And uh this uh area of this right triangle is a perfect square, but that cannot happen uh from my lemma. So, uh this is a contradiction, which means that we prove the n equals 4 case of the Fermat's Last Theorem.

**38:58** · Multivariable functions. So, you're probably already very familiar with functions of one variables. Uh for examples, f x uh if I define f x as x squared, it takes one variable x, right? And it gives one output, x squared. So, the input is one number and the output is also one number. But of course, we can also define functions with more than one inputs. For examples, a function that takes two variables, x {comma} y.

### Basic Calculus and Complex Analysis

**39:24** · And I can define f x {comma} y as, I don't know, um x y plus uh sine x uh cosine y plus y squared. I don't know, some weird function, but this actually works as a function. This is a valid, legit uh two variable functions.

**39:47** · And uh I can also define a functions with three variables. If I define f x {comma} y {comma} z as the square root of x squared plus y squared plus z squared, uh this denotes uh this means the distance from the origin to the point x {comma} y {comma} z on a third dimensional plane.

**40:09** · So, uh multivariable function, um nothing special. We won't going to be deep, just that the number of variable can be more than one in a function.

**40:19** · Now, once you have functions of several variables, we can also talk about derivatives. For a one variable functions, um how do we define derivatives? So, f prime x f prime x is defined by the limit when h goes to zero h f x + h f x, right? So, there's only one direction in which the input can change. Only x change here, right? So, um this means x changes by h here.

**40:54** · But, for a multivariable functions, for example, f x {comma} y equals um xy + x squared + y squared um there's several variables. Uh in this case, we have two variables, x and y. So, um how do we define derivatives when the number of the variables is more than one?

**41:17** · Uh So, we can ask what happens if only x changes here while y stays fixed. What happens if only y changes if we fix x, okay? And that is the idea of a partial derivatives. A partial derivative is just a derivative when we treat one variable as the actual variable and treat all the other variables as constants. So, we define partial derivative like this. This is the partial derivative of x with respect to xi.

**41:52** · So, um here only xi changes while other x1, x2 through xn stays fixed, right?

**42:04** · Um so, for example, if I define f x {comma} y as x cubed + y cubed + xy + I don't know sin x cosine y. If I take a partial derivative with respect to x, so uh this is called del x del f uh We assume that y is constant, okay? And only x is the variable.

**42:35** · So, we have 3x squared and this is variable, so it goes to zero plus y because y is a constant plus cosine x cosine y.

**42:48** · Uh we can also take partial derivative with respect to y and it's dy squared plus x minus sin x sin y. It works something like this. So, we will not actually compute partial derivatives in detail, but they will show up later when we talk about singular points and elliptic curves. So, I want to introduce the idea briefly here.

**43:17** · This is a Taylor series. We will not use it constantly, but it appears a few times later. So, rather than leaving them as black box, I just wanted to briefly mention them here. So, a Taylor series is a way to represent a given function as an infinite polynomial. For example, uh the uh power function here e to the x is equal to 1 + x + x squared over 2 squared + x cubed over 3 factorial + blah blah blah. It goes on.

**43:44** · And if we take infinitely many terms here, uh it converges to e to the x. And uh but if we take only the small terms, for example, um if we take only the three terms here, this is a approximation of e to the power of x.

**44:02** · Um for example, if we look at this exponential function, uh the graph of e to x is it looks like this, right?

**44:11** · e to the x. If I only take the first term here, y = 1, and the graph will look like uh something like this. This y = 1. If I take uh the second term, 1 + x, this is actually a tangent at 0,1. It looks like this.

**44:30** · If I take uh the three term, it will get closer to e to the x. And as we include more and more terms, this polynomial will get closer to e to the x. And eventually, uh it will be the same if I take uh infinitely many terms, okay?

**44:49** · So, here are some uh famous Taylor series for famous functions. So, e to the x, sin x, cos x, uh ln 1 + x. So, you do not need to memorize everything written here. Later, when Taylor series shows up, you can just think, "Right, we something like this." and accept it from there. e to the i theta and Euler's function.

**45:09** · So, e to the pi i + 1 = 0. You've seen this formula, right? This is often called one of the most beautiful formulas in mathematics. And the reason is that uh it contains so many uh important constants in one tiny equation. So, we have Euler's constant here, natural constant e, pi, and i. i is the index in complex number, and one.

**45:34** · One is called a multiplicative identity, which means that you take any number, multiply it by one, and it gets the same number back. And zero is the additive identity. But behind this famous formula, there is a more general formula, and this is called a Euler's formula. This says that for any real number theta, e to the i theta = cos theta + i sin theta.

**45:57** · So, if we take theta as pi, we get e to the i pi equals cosine pi equals minus one and sine pi equals zero. So, this is equal to minus one. And if I take this minus one and move it to the left-hand side, this becomes the beautiful Euler's formula, whatever.

**46:16** · Now, depending on how you build the theory, you can approach this formula in slightly different ways, but for our purpose, it's perfectly fine to think of it as a definition. So, what does it mean to even put an imaginary number in the exponent, right? It doesn't mean to like multiply by i times. That doesn't make any sense. So, this definitions tells us how to do when we see a complex number in exponent.

**46:41** · And this definition is not arbitrary, meaning that it's designed to fit perfectly with the exponential function we already know. And if you know the Taylor series, this definition matches very well with the Taylor series. So, let's see. Uh Taylor series of the power function e to the x equals 1 + x + x squared over 2 factorial x cubed over 3 factorial x fourth over 4 factorial and so on.

**47:11** · Uh originally, this is only meant for real numbers, right?

**47:15** · But, um how about we just uh plug in x equals i theta, right? Because like, why not? So, let's just do it.

**47:24** · e to the i theta So, if I take x equals i theta we have i theta minus theta squared over 2 squared uh and minus theta cubed over 3 factorial i, right?

**47:46** · And plus theta to the fourth over 4 factorial and uh it goes on. plus theta to the fifth 5 factorial I minus uh plus theta to the sixth six factorial Uh this is actually minus and it goes on. And uh if I simplify this by taking out the I term here uh it becomes one minus theta squared over two factorial. I will take the uh even uh terms out.

**48:27** · theta to the fourth four factorial minus theta to the sixth six factorial etc. etc. plus I will take out the I on the odd uh number terms. So, theta minus theta cubed over three factorial plus theta to the fifth over five factorial and it goes on. And this is actually Taylor series of cosine theta.

**49:00** · And this is a Taylor series for sine theta. So, it's equal to cosine theta plus I sine theta. So, you can see that this definition uh matches perfectly with the Taylor series we just saw. So, uh let's look at this formula and maybe we can plug in some famous uh theta. So, uh if I take theta as uh 2 pi we have e to the 2 pi I equals cosine 2 pi equals 1 and I sine 2 pi equals 0. So, we have 1.

**49:33** · And uh we also uh computed that e to the pi I equals minus 1, right?

**49:40** · If I take theta as some pi over six pi over six I equals cosine pi over six equals uh square root three over two and sine pi over six equals one over two I. So, it's it's like this. And also, if I take theta as theta plus two pi so e i theta plus two pi cosine theta plus two pi and sine theta plus two pi are all equal to just cosine theta and sine theta, right?

**50:11** · Because this is a periodic function with period two pi. So, this is equal to cosine theta plus I sine theta. And again, this is equal to e to the I theta. So, we know that if we view this e to the I theta as a function of theta, this has a period of two pi, right?

**50:32** · So uh e to the I don't know uh pi over three I uh you can take any number and it's actually equals to e to the pi over three plus two pi I and e to the pi over three plus four pi I and it goes on.

**50:55** · So, in general, we know that e to the I theta is equal to e to the I theta plus two n pi when n is a natural number. Now, let's look at the nth root of unity. The phrase sounds a little bit fancy, but the idea is simple. We are looking for complex number such that the power z to the power of equals one.

**51:19** · For example, if n we take n equals two and we are solving z squared equals one.

**51:29** · So, we know that z is simply either one or minus one, okay?

**51:35** · Uh now, in general, the equation z to the n equals one is same as z to the n minus one equals zero. And we know that this is a nth degree equation.

**51:48** · So, over the complex numbers, we expect exactly n roots. And indeed, the n roots are given by this formula. So, how does this formula work?

**51:57** · So, we are looking at z such that z to the n equals 1.

**52:04** · And 1, we know that 1 is equal to e to the 2 pi i k, right?

**52:11** · So, here we take the 1 over nth power on each side and we get z equals e to the 2 pi i k over n. Of course, here k k could be any uh integer.

**52:28** · So, if we write this explicitly and plug the values of k, um first, if I take k equals 0, it becomes 1. Of course, 1 is a solution to this equation, right? And if I take k equals 1, uh 2 pi i over n.

**52:46** · Okay?

**52:47** · And k equals 2, 4 pi i over n. And it goes on until if I take k equals n minus 1, we have e to the 2 pi i n minus 1 divided by n. And if I take k equals n, we have e to the 2 pi i. If I take k as n plus 1, we have e to the 2 pi i n plus 1 over n.

**53:16** · And if we look at this uh power, it's actually 2 pi i plus 2 pi i over n, right? So, uh while k could be any integer, uh if we put every k here, uh this repeats because this one is the same as this e to the 2 pi i.

**53:36** · This value is same as this value uh because of the periodicity of e t i theta function. So, we restrict the uh range of k to 0 to n minus 1 and we can find all the values that we want to find. Okay? So, let's test this formula in small cases. Uh this actually works, right? So, if I take uh n equals 2, we know that the values we're looking for is 1 and the minus 1. Okay?

**54:02** · So, z to the k equals e to the i uh 2 pi k over 2 and this is equal to e to the pi i k. Okay?

**54:19** · So, if I take k equals 0, we have 1. And if I take k equals 1, we have e to the pi i equals minus 1. So, we found all these.

**54:29** · Um if I take n equals 3, uh first of all, without uh knowing this formula, if we just solve z cubed minus 1 equals 0, what do we get?

**54:42** · Uh we can factorize this into z minus 1, z squared plus z plus 1, right? So, the expected value is z equals 1 and uh minus 1 plus or minus uh root 3i over 2. So, we are looking for these three values. Okay?

**54:59** · So, if we uh use uh the formula z k equals e to the power of 2 pi i k over 3. So, if we take k equals 1, this this is 1. k equals 1, this is e to the 2 pi i over 3.

**55:23** · If I actually uh write this explicitly, it is i sin 2 pi over 3 plus cosine 2 pi over 3. And sin 2 pi over 3 is square root 2i. And cosine 2pi over 3 is minus 1 over 2.

**55:46** · If I take k equals 2, the value is e to the 4 pi i over 3. And if we compute this using the same method, we have minus square root 3 over 2i plus 1 over 2. So, we found the value that we are looking for. This gives exactly the same value as actually solving the equation. Now, let's talk about complex plane. So, what is a complex plane?

**56:14** · Um if you take any complex number, it has the form of x plus iy, right? So, it means that if you pick any complex number, this corresponds to two real numbers x {comma} y. And x {comma} y we can correspond to a point on a two-dimensional plane. So, this means that we can uh correspond any complex number into a point on a two-dimensional plane. And that two-dimensional plane, we call it a complex plane.

**56:45** · So, this is a complex plane. The horizontal line is real axis, and the vertical line is the imaginary axis. So, um if I take z equals I don't know, 4 plus 3i and we mark this z onto this complex plane. This is somewhere around uh here, where the real value is 3 and the uh imaginary part is 3. So, here we have z equals 3 4 plus 3i.

**57:15** · Um if I take z equals minus 1 plus 2i, it would would be somewhere around here, minus 1 2. This point is minus 1 plus 2i. And we can also do this kind of thing in complex plane. Uh for example, suppose we want to draw the set of complex number Z satisfying uh the absolute value of Z equals 1.

**57:40** · So, if I write Z as X + IY, the absolute value of Z is the square root of X squared + Y squared. And if this is equals 1, this means that X squared + Y squared equals 1. So, this is a unit circle with center in the origin. So, if I take if I collect every every complex number that has absolute value 1, this is on this unit circle.

**58:12** · How about the real part of Z equals 2?

**58:17** · Right? If I write Z as X + IY, the real part of Z is just X. So, this Z is on a vertical line here where uh the the point meeting the horizontal axis is 2, okay?

**58:36** · Now, let's connect this with what we just talked about, the nth root of unity. We said that the nth root of unity are uh Z to the K equals E to the 2 pi i k over n, and this is equal to i sin 2 pi i k over n + cosine i pi i k over n.

**59:03** · And if we uh plot this on the complex plane, the corresponding points will be cosine 2 pi i k over n and sine 2 pi i k over n, right? So, this will be on a unit circle, and the associated angle here would be this 2 pi i k 2 pi k over n. So, this point we plot it on the complex plane, it will be on the unit circle.

**59:35** · And the angle here, this would be 2πK over n.

**59:41** · And K ranges from 0 to n - 1. And here, as K changes from 0 to n - 1, these um n points divide the unit circle into equal n parts. So, what do I mean by this? If I take n equals 3, third root of unity will be e to the 2πiK over 3 when K equals 0, 1, and 2, right?

**1:00:10** · So, the associated angle will be uh of course on a complex plane with a unit circle. The angle would be uh 0 when K equals 0. And if I take K equals 1, the angle would be 2π over 3. So, it will be somewhere be here, right? This is 2π over 3. If I take K equals 2, uh the angle would be 4π over 3, and the point will be here.

**1:00:36** · Uh so, if I connect these three points, uh uh this is a This is a equilateral triangle, right?

**1:00:47** · And if I also take n equals 4, ZK equals e to the power of 2πiK over 4, right?

**1:01:00** · So, um if I take K equals 0, it will be this point uh this is actually 1, right? If I take K equals 1, uh the angle would be π over 2. This is this point uh this is i, right? i to the fourth equals 1.

**1:01:19** · And uh if I take K equals 3, it will be this point, this point you know is -1, and K equals uh Oh, this is k = 3. And if I take k = 3, this would be this point, and this would denote -1. Yeah, see what we got. This is a perfect square. So, geometrically, uh the nth root of unity, they're vertices of a regular n-gon sitting on a unit circle.

**1:01:42** · Now, let's briefly talk about complex functions and holomorphy. We're not going to go deeply into complex analysis here. The main point is very simple. Just like we can define functions of real variables, we can also define function whose input is a complex number, and its output is also a complex number.

**1:01:59** · For example, if I define z as a z squared, where z is a complex number, this works as a complex number. So, if I put something like um Of course, if I put real number, uh it would be the function that we are familiar with, y = x squared. And but this is a complex function, meaning that the input could be complex, right? So, if I put i, the value would be -1.

**1:02:28** · If I put f 1 + i, it would be 2i, right? So, this works just like the ordinary functions, except now the variables is complex. And we can also ask whether this function is differentiable. Uh for example, um in this case, actually, if f z = z squared, and if I differentiate it, uh we have the definition of differentiability here. f' z = 2z.

**1:03:02** · So, at least for polynomial-like functions, uh things behave very similarly to real calculus. But here's the tricky part. In complex analysis, differentiability is much stricter in uh than in real calculus. For this lecture, we do not need to master the full theory of complex analysis. Remember just two points. First is that complex function is a function. It works as a function.

**1:03:28** · And second, complex differentiability is a meaningful and a very strong condition, okay?

**1:03:35** · Fourier expansion of a complex function.

**1:03:38** · First, we have some mysterious periodic function. So, this is a periodic function, but we don't really know what this function is. We do not really know its properties yet. Uh we do not really know what its graph looks like. But, if we can express this function using the periodic functions we already well know, for example, sin Z sin Z, cosine Z, these are the functions uh these are periodic functions that we really well know, right?

**1:04:06** · Then this function, if we express this function using these familiar function, this function would become much easier to handle. So, that is the basic ideas of Fourier expansion. Can we build a unknown function out of these basic functions?

**1:04:25** · Now, in this slide, we have a complex function F that satisfies F Z + 1 = F Z. So, this is a periodic functions with period 1.

**1:04:36** · Um and this uh H here, uh this is the upper half plane of the complex plane. You don't have to digest the full thing here. It's just we were going to talk about it later when we talk about modular forms, okay?

**1:04:49** · So, anyways, F is a periodic function with period 1. And we already know a very simple functions with period 1.

**1:04:58** · Uh e to the 2 pi i Z This is a function with period 1, right?

**1:05:06** · Because uh this is equal to 2 pi i Z + 1. And of course, if Q is a periodic function with period 1, uh we will name this Q. Q is a periodic function, Q squared is a periodic function, Q cubed is a periodic function. Its power will be of course a periodic function of period 1. So, the idea is to express F with a sum of powers of Q.

**1:05:35** · And here we go. FZ, uh we express this with a power of Q like this when Q equals E to the 2 pi I Z. And there's actually a formula to compute these coefficients. Uh but we're not going to use the formula in this lecture. So, don't worry about coefficients calculation here. The important point is just that a periodic function can often be expressed as a sum of basic periodic building blocks.

**1:06:01** · Uh later when we study modular forms, this becomes extremely important because modular forms are also written using this kind of expansion. And in that context, we usually call it a Q expansion cuz we're using this uh Q very often uh E to the 2 pi I Z. For now, just remember that a function with period 1 can be expressed in this kind of Q expansion.

**1:06:23** · We call this a Q expansion, okay?

**1:06:28** · Chapter 2 is a linear algebra. Mathematics is calculation, yes, but before calculation, mathematics is also about structure. And from that point of view, linear algebra is where we build the foundation of that structure. Think about building a house. Linear algebra is like the steel frame. It's not always the part you see first, but without it, the whole building cannot stand.

**1:06:52** · The concepts you learn in this chapter, vectors, matrices, vector spaces, inner products, and so on, will become the solid foundation for what becomes after. The first object we need is a The first object we need is a matrix. A matrix is just a rectangular array of scalars. Um here scalars you can just think of numbers.

### Matrices, Linear Systems, and Determinants

**1:07:17** · And this field F, this is a number set. You can just uh think of it as a number set where these scalars or numbers comes from.

**1:07:29** · Some examples.

**1:07:35** · This is a matrix and this is a 2 by 2 matrix because it has two rows, right? 1 2 and this has three columns uh two columns. 1 2. So this is a 2 by 2 matrix. Uh we write uh like this and we often write uh like this, 2 by 2 matrix. Then how about um this matrix? 1 2 4 7 I don't know -7 by 6.

**1:08:05** · This is a 2 by 3 matrix because it has one two rows and it has one two three columns. So this is a 2 by 3 matrix. This denotes the number of rows and this uh means the number of columns in the matrix.

**1:08:21** · Uh so in general m by n matrix A has m rows and n columns, okay?

**1:08:28** · Uh and the entry in the ith row and jth column is denoted by aij. Uh so for example, if I name this matrix A and um A 1 2 is the entries in first row second column, right? The first number it means rows and the second number it means that it comes from second column. So first row second column. First row second column. So A12 equals 2.

**1:08:58** · How about then A um 2 3?

**1:09:03** · A 2 3 is second row, third column, right? Second row, third column, so it's -6.

**1:09:11** · How about a 13?

**1:09:15** · A 13, so first row, third column, so four.

**1:09:19** · And how about a 32?

**1:09:22** · This doesn't exist because A is a 2 by 3 matrix. A doesn't have a third row. Now, in this slide, I wrote that the entries comes from a field F. So, what is a field? I said that it's a number set. A field, mathematically, is algebraic structure that we can add, subtract, multiply, and divide, of course by non-zero elements. But, don't worry about the definition of field right now.

**1:09:49** · We will talk about fields more carefully later. For now, you can just think of F as where the entries of the matrix or numbers comes from. In this lecture, most of the time, this F will be either R or C, meaning that we'll be only looking at matrices with entries from real numbers or complex numbers. For example, these two matrix or a matrix over R, right? Because the entries are real numbers.

**1:10:19** · Of course, this is a matrix over C, right?

**1:10:22** · Um but this matrix 1 + I -2i a square root 2i -7. This is a matrix over complex number. This is a matrix over C. Well, this matrix pi e 1 -6 over I don't know 3001. This is a matrix over R because the entries comes from real number. This is a matrix over C because the entries comes from complex number sets. We can define operations on matrix.

**1:10:56** · First, matrix addiction is very straightforward. If two matrices have the same size, then we can add them entry by entry. So, for example, uh if I were to add these two matrix, 1 2 3 4, this is a 2 by 2 matrix, and this is also a 2 by 2 matrix, same size. Uh that's why we can add them. So, how do we add? We add corresponding entries.

**1:11:23** · So, 2 + 1 3, 3 + 2 5, 4 + 3 7, and 1 + 4 5. So, the resulting matrix is also the same size as these two matrices, okay? And subtraction works basically the same. So, 1 3 7 4 minus um minus 3 2 0 7 If I compute this subtraction, it would be, of course, the same size. Uh 4 1 7 minus 3. It would be something like this.

**1:11:57** · Next is scalar multiplication. This means multiplying a matrix by a scalar.

**1:12:03** · See here, C is a scalar, uh just one numbers. So, you multiply one number on a matrix. So, how do you do this?

**1:12:11** · Um So, if I take any matrix, 1 2 3 4 5 8. So, this is a 2 by 3 matrix. If you take any scalar, um for example, minus 3, and if you multiply this scalar to this matrix, you multiply to every possible entries.

**1:12:30** · So, the resulting matrix would be the same size as this matrix, and it would be minus 3 minus 6 minus 9 minus 12 minus 15 minus 24. Uh it's very straightforward and easy. Um another example, 7 \* 1 7 9 minus 8.

**1:12:52** · it would be 749 63 minus 56. It works like this. Now, matrix multiplication is a little bit complicated. So, you might think matrix multiplication works like this. So, if I uh take 1 2 3 4 3 4 5 7 you might think that oh, if you uh multiply these two matrices, you uh multiply corresponding terms. So, 1 \* 3 3 2 4 8 15 24. But, matrix multiplication doesn't work like this.

**1:13:24** · So, this is not how it's done. Okay? So, to compute matrix multiplication AB the number of columns in A has to be same as the number of rows in B.

**1:13:37** · So, if A is a n by n matrix, then B should be some matrix of n by uh p matrix. So, these n are the same. Right?

**1:13:48** · N was the number of columns in A, and n was uh this n was number of rows in B. So, this two should be the same. And so, if I calculate this A product B, the resulting matrix is a m by p matrix.

**1:14:03** · M uh comes from here. It's the number of rows in the matrix A. And P is the number of columns in matrix B. Okay?

**1:14:13** · So, how do we actually compute this? So, the ith row of jth column of the resulting matrix AB um is computed like this.

**1:14:25** · Um so, this aik is the entry of the ith row of k ith row of A, right?

**1:14:37** · Ith row of A, and this bkj comes from jth column of B, right? So, we take I to both of A A and J's column of B and we multiply corresponding terms and add them. So, let's look at some examples.

**1:14:58** · 1 2 3 4 2 4 0 3 So, first of all, uh this I'll call this matrix A and call this matrix B. A is a 2 by 2 matrix and B is a 2 by 2 matrix. The number of columns in A is the same as number of rows in B. So, the resulting matrix would be 2 by 2 matrix and this matrix multiplication we can do it cuz uh staying 2, right?

**1:15:28** · Uh then um the resulting matrix should be 2 by 2 matrix and what about the first row first column entries of the resulting matrix? So, first row first column, we take first row from A, second first column from B. So, first row first column first row first column. So, 1 \* 2 + 2 \* 0. This is 2. First row second column of the resulting matrix. First row second column. So, 1 \* 4 2 \* 3.

**1:16:03** · If you add them, it's 10, right? Second row first column second row first column 6 + 0 6. Second row second column second row second column 12 + 12 uh equals 24. Okay, this works like this.

**1:16:18** · Um how about So, matrix A it's a 2 by 3 matrix, right?

**1:16:28** · Two rows, three columns. And matrix B is 3 by 2 matrix. Three rows and two column, right? So, A and B uh so, the number of columns in A is the same as number of rows in B. So, we can compute this matrix multiplication and the resulting matrix would end up being 2 by 2 matrix, right? This two comes from here, this two comes from here.

**1:16:53** · So, uh first row first column, first row first column. So, 3 + 8 3 8. \[snorts\] First row uh second column, first row second column, first row second column. 2 8 + 3 uh + 0. 2 - 8 + 0 - 6

**1:17:18** · Uh second row first column, second row first column. 12 + 20 6 So, is it 26?

**1:17:30** · 12 20 uh - 6 12 + 20 - 6. Uh yes, it's 26. Uh second row second column. 8 - 20 + 0. So, 8 - 20 = - 12.

**1:17:51** · And in general, matrix multiplication is not commutative, meaning that AB is not equals to BA. So, you cannot change the order of multiplication. But, uh the surprising thing is that matrix multiplication is associative, meaning that uh we can regroup the multiplication. Now, ABC equals A multiply the matrix multiplication BC.

**1:18:15** · So, this works.

**1:18:16** · Uh we will not go into proof this, but uh we can check that these uh hold, right?

**1:18:23** · Uh so, maybe we can pick any matrix ABC uh 2 by 2 matrix, 1 2 3 4.

**1:18:32** · I don't know. I'm choosing any random numbers, -2 3 -1 1 2, -2. Okay?

**1:18:40** · So, first we will going to compute this this first and this gives us uh -4. Uh 1 + 6 is 7. Second row, first column, -8. Second row, second column, so 3 + 12 is 15. And if you um do the multiplication one more time, we have our first row, first column, uh 18. Is it right? Uh I think it's right. First row, second column, -4 -14 -18. Second row, first column, uh 38.

**1:19:20** · Second row, second column, -38.

**1:19:24** · Okay.

**1:19:25** · So, uh now we will going to regroup this. Uh by doing these multiplication first.

**1:19:38** · Okay?

**1:19:39** · And it becomes Okay, we had 1 2 3 4 and 2 -2 uh 2 + 6 8 -2 -6 -8. And this is equal to 2 + 16. Oh, oh, it's 18. Oh. -2 uh 16. It's -18. 6 + 32 38 -6 -32. It's -38. So, it's the same. So, we check that matrix multiplication is associative. Some types of matrices.

**1:20:23** · First, a square matrix. What is a square matrix? A square matrix is a matrix where the number of rows equals the number of columns. So, uh generally, an n by n matrix is a square matrix. Number of row equals the number of columns. So, this is a square matrix. This is a 2 by 2 matrix, right? Same row, same column. And -7 6 uh 77 0 -6 1.

**1:20:55** · This is a 3 by 3 matrix, so this is a square matrix. And zero matrix. Zero matrix is a matrix where all entries are zero. And it acts as the addictive identity, which means that we can pick any matrix and add to the zero matrix, and we get the same matrix back. So, um for example, this is a 2 by 3 zero matrix.

**1:21:24** · And if we pick any other 2 by 3 matrix, 1 5 -6 0 1 2. And of course, because the all of the entries of the zero matrix are zero, this is equal to uh the matrix we picked, 0 1 2. Uh so, this is why we call zero matrix as the addictive identity. This zero matrix acts like the zero we see in ordinary number addiction.

**1:21:52** · Cuz zero you add to any number, you get the same number back. Uh same as the zero matrix, okay?

**1:21:58** · And what is a diagonal matrix? Diagonal matrix is a square matrix where all non-diagonal entries are zero. So, what does diagonal mean for a matrix? The entries um of a square matrix on this line is called uh the diagonal entries. Usually, when you say the diagonals of a matrix, we mean this diagonal, the top left to the bottom right. About the other diagonal, this we do not usually call this a diagonal of a matrix.

**1:22:29** · If we call diagonal of a matrix, we usually only mean this line, okay?

**1:22:37** · So, for a diagonal matrix, all the non-diagonal entries, the entries that are here, should be all zero. Some examples of uh diagonal matrix, 1 3 0 0. This is a diagonal matrix, right? Only the entries in the diagonal could be non-zero.

**1:23:00** · This is also diagonal matrix. This is a 3 by 3 diagonal matrix, okay?

**1:23:06** · And lastly, uh the identity matrix. The identity matrix is the n by n diagonal matrix with ones on the diagonal. And it acts as a multiplicative identity, which means that you pick any matrix, any square matrix, uh multiplying the identity matrix, uh does nothing to the matrix. So, for examples, the 2 by 2 identity matrix is the matrix 1 0 0 1.

**1:23:38** · And if you pick any 2 by 2 matrix, for example, a b c d, and multiply to the identity matrix, so 1 0 0 1, let's actually compute this. So, first row, first column, first row, second column, second row, first column, c and we have d. So, we got the same matrix back.

**1:23:56** · And even if you change the order of the multiplication, a, first row, second column, b, second row, first column, c, second row, second column, d, okay?

**1:24:16** · So, matrix multiplication is not commutative in general, right? But no matter what the matrix we take, multiplying by the identity gives the matrix itself, regardless of the order. So, that's why we call a identity matrix a multiplicative identity.

**1:24:32** · It acts like one in ordinary multiplication. In ordinary multiplication, you can take any number and multiply by one, and you get the same number back, right? Same as the identity matrix. You pick any matrix and multiply it by the identity, uh the order doesn't matter, you get the same matrix back.

**1:24:57** · Now, because we define matrix multiplication in such an awkward way, we can do something useful here. It allows us to write a whole system of linear equation in one compact form. For example, suppose we have a system like this. Uh we have X unknowns, so we want to find X1 through Xn, and we have m equations. So, um this is the first equation, this is the mth equation.

**1:25:26** · So, we can write this systems of linear equation like this, uh with this matrix multiplication here.

**1:25:34** · We collect all the coefficients of X, A, and make this one big matrix, and we put all the unknowns into one vertical matrix, and we make this uh X1 through Xn matrix, and we do the same with the Bs. And this matrix multiplication uh represents this systems of linear equations. So, how does this work?

**1:25:56** · So, let's look at this systems of linear equations. So, 2x + 3y + 5z = 7. Uh I'm making up uh any uh random equations = -3. x + 5y - 9z = 8. So, um if I write this as a matrix matrix multiplication, uh we take all the coefficients here.

**1:26:25** · So, 2 3 5 1 5 8 1 5 -9 and we make a vertical matrix. This vertical matrix is often called a column vector because this looks like a column, right? And we make it a uh unknown vertical uh matrix like this, a column vector.

**1:26:47** · Well, if you actually compute this, uh this is a 3 by 3 matrix. This is a 3 by 1 matrix. So, the result should be also a 3 by 1 matrix. So, first row, first column, 2x + 5y uh 3y plus 5z x + 4y + 8z x + 5y -9z And look at this. This is equal to this equation. So, this is equal to 7 -3 8.

**1:27:20** · So, if I name this big matrix as A and if I name this as um X, of course this X is different to this X. If I name this B, uh we can write this huge system of linear equation into just this one uh simple matrix multiplication, AX = B.

**1:27:41** · Um so, the natural question is that how do we solve this, right? We want to actually find the values of X, Y, Z. How do we How do we find this?

**1:27:51** · Um for ordinary numbers, if we have something like AX = B, of course when A is not 0, we divide both sides by A.

**1:28:02** · Uh it's equivalent to saying we multiply the reciprocals of A both sides, right?

**1:28:07** · So, we multiply 1 over A into both sides, right?

**1:28:13** · And since uh multiplication is associative, we can uh regroup this like this. And the reciprocals uh times the original value is just one, right? So, 1x = uh 1/AB. So, we found x as 1/A \* B, which is uh simply B over A, right?

**1:28:35** · Um so, here uh the key value is 1/A, right? 1/A, if you multiply with the A, you get one, which is the multiplicative inverse in ordinary multiplication. But, multiplicative uh identity in matrix multiplication uh was the identity matrix, right? So, we would want to find something, I don't know, but some matrix that satisfies AB = BA = I. We want to find this B for a given A.

**1:29:12** · And that is the idea of a inverse matrix. A square matrix A is invertible if an inverse matrix A - 1 exist such that AA - 1 = A - 1A = the identity matrix. Um for example, if A is given as this, uh 2 3 1 2, the inverse of A does exist, and it's 2 -3 -1 2.

**1:29:47** · Uh if you actually compute the multiplication, we know that this is an identity because 1 2 2 -3 -1 2 this is uh the 2 1 -6 + 6 is 0, 2 -2 0, -3 + 4 this is what? This is 2 by 2 identity matrix. And if you change the order of the multiplication, uh you get the same identity matrix. So, we know that these are in inverse relationship.

**1:30:17** · Um another example, if I take B as 1 1 1 0 1 1 1 0 1, B minus 1 exists, and it is 1 minus 0 1 0 1 minus 1 1 1. This is actually minus 1. These are in inverse relationship. So, you multiply these two matrices B minus 1 B, and it's equals to the two by two identity matrix. But, not every matrix is uh invertible, meaning that not every matrix has an inverse.

**1:30:57** · Like, a zero matrix. 0 0 0 0.

**1:31:02** · Is there an inverse to zero matrix? No, because you multiply any matrix to a zero matrix, and it's still zero matrix. This cannot be an identity matrix, right? So, not every matrix is invertible. Some matrices have inverse, other matrices don't, okay?

**1:31:23** · And using this, um we can actually solve the systems of linear equation we just uh saw. So, uh suppose there is a linear equations that looks like this, 2x + 3y equals um uh 13 x + 2y equals 8, okay? So, we want to solve this equation. Uh so, if we write this into matrix multiplication, this becomes 2 3 1 2 x y equals 13 8.

**1:32:02** · And we know the uh I inverse of this matrix, right? So, we multiply the inverse into both sides of uh this equation. So, the inverse is actually 2 -3 -1 2 and we multiply this to both sides. And because matrix multiplication is associative, uh we can compute this first, and we know that this is identity matrix cuz this is inverse of this matrix. So, this is I2.

**1:32:46** · But, if you multiply any matrix to a identity matrix, you get the same matrix back. So, this is the left-hand side is X, Y. And the right-hand side, oh, this is uh 13 8. The right-hand side If you compute the multiplication, uh 26 16 10 -13 + 16 3 Oh, this is actually 2. So, we have found X and Y, right? You put X = 2, Y = 3, and you know that this holds.

**1:33:18** · Now that we have learned about invertible matrix and inverse matrix, we want to find the inverse of given matrices. Let's start with the 2 by 2 case. So, we want to find the inverse of this matrix ABCD.

**1:33:31** · At this point, we don't even know that this matrix has an inverse, right? If ABCD are all zero, this matrix is not invertible, meaning that there uh does not exist any inverse, right?

**1:33:43** · So, um hopefully, we want to find matrix X Y Z W such that the multiplication of this is equal to the identity matrix like this. Uh so, if we actually um compute this X basically, we have XC X uh AX + BZ AY + BW CX + DZ CY + DW So, we have AX + BZ = 1. AY + BW = 0. CX + DZ = 0. And CY + DW = 1.

**1:34:35** · Um I'm going to multiply D on both sides of the first equation. So, ADX + BDZ = D. And uh multiply B in this equation. So, BCX + BDZ = 0. If I subtract these two, the BDZ uh disappears and we have AD - BC X = D. Oh, so we found X. X = of course, when AD - BC is not zero, is D over AD - BC. When AD - BC is not zero.

**1:35:22** · And we can apply the same thing to YZ W as well. And if you carry out all the computations, we get the result. The inverse matrix we are looking for is 1 / AD - BC uh D A - B - C.

**1:35:42** · Of course, AD - BC isn't zero. So, if AD - BC is non-zero, there exists a matrix There exists a inverse matrix that looks like this. And if AD - BC is zero, the matrix does not have an inverse, meaning that it's not invertible. Um so, AD - BC is the key quantity here.

**1:36:05** · It determines whether the inverse exists, right? So, we know that it's very important value for a 2 by 2 matrix. So, we denote this as a determinant of 2 by 2 matrix.

**1:36:17** · So, determinant of this matrix ABCD is AD - BC. Without even solving the equation, we can just compute AD - BC and determine whether if a 2 by 2 matrix has an inverse, right?

**1:36:35** · Now, what's interesting is that something similar exists for larger square matrices. For a 3 by 3 matrix or a 4 by 4 matrix in general n by n matrix, there's still a special number attached to the matrix, just like AD - BC, that determines whether the matrix is invertible or not. And that number is called the determinant. So, you can view determinant of a function as a function that goes from the set matrix to a number.

**1:37:06** · And saying that the matrix is invertible is the same as saying the determinant of a matrix is non-zero. And particularly, determinant AB actually separates into determinant A determinant B, uh which is a very good property. And for a 2 by 2 matrix like we derived here, the determinant is AD - BC.

**1:37:29** · Um in this lecture, we are not going to learn how to compute determinants for larger matrices bigger than two, and honestly, we are almost never going to compute them by hand. But you have to know that if determinant is zero, uh the matrix is not invertible, and if determinant is non-zero, A is invertible, meaning that there is an inverse for A. Before going further, let's fix some notations for matrices.

**1:37:51** · This is mostly for convenience. We're going to see matrices again and again later. So, instead of explaining the same thing every time, we give uh these sets standard names. So, first, this uh Mat n F, uh this is the set of all n by n matrices with entries in F. Um easy, uh just like what it says.

**1:38:13** · So, for example, Mat 2 um R, uh this contains matrices like um 2 3 -1 square root 7 pi 3 + square root 2 -7 3/4. Uh cuz uh they are all 2 by 2 matrices with entries from real numbers, okay?

**1:38:35** · And this GLnF thing, uh this GL is from general linear, okay? So, I will often call this a general linear group. This is the group or set of all invertible matrices in uh the n by n matrix, okay?

**1:38:53** · So, it's equivalent to saying uh that this is a collection of matrices with nonzero determinant, right?

**1:39:00** · So, um uh if we look at general linear uh 3 R, uh oh, general linear 2 R, 1 2 3 4. So, this matrix is invertible, meaning that this is an element of this uh set.

**1:39:20** · However, uh this matrix 2 4 5 10, this matrix is not an element of this general linear group because if you uh compute the determinant, it's zero, 20 -20. So, this is not a member of general linear group. This is a noninvertible the And among these uh general linear groups, particularly if you collect the matrix with determinant one, that is, this SLNF.

**1:39:50** · This is uh called special linear group. This is a subgroup of general linear group consisting of matrices with determinant one. So, um matrices like 3 5 2 7 is in special linear group. Uh because the determinant, if you compute this, 3 \* 5 - 2 \* 7, this is 1. You have determinant one. But, um 4 6 0 1. This matrix has determinant four, right? So, this is not a member of the special linear group.

### Vector Spaces, Basis, and Dimension

**1:40:28** · Earlier, I've said that one reason we study algebra is that mathematics is not only about numbers. A lot of mathematics is about structures. A vector space is one of the most important examples of such a structure. Um so, vector space.

**1:40:44** · At first, when you hear the word vector, you might think of arrows in the plane, right?

**1:40:49** · Uh you might heard it in a physics class. So, uh like 2 {comma} 1. This we call a vector. Or a arrows in third dimensional plane. So, 1 {comma} 2 {comma} 4. These kind of things we used to call them a vector.

**1:41:05** · But here, um we want to sort of generalize the terms of vector here uh mathematically, okay?

**1:41:14** · So, here we go. A vector space V over a field F is a set with addition and scalar multiplication satisfying these eight rules.

**1:41:25** · Um first of all, what is this addition and scalar multiplication?

**1:41:29** · Um it's an operation, right?

**1:41:33** · Addition here is a function from V product to V. It takes two vectors in V and add them and the result should again be an element of V.

**1:41:46** · And scalar multiplication it takes one value of V and one number and it gives a result in V. Okay?

**1:41:59** · So, if you take a scalar from field F number and a vector from V, then multiplying them should again gives us vector in V. Uh so, let's look at these eight rules that the vector space should satisfy. Uh first one and second one is about addition. Uh the addition defined a vector space has to satisfy uh commutativity and associativity.

**1:42:24** · But wait, wasn't addition always commutative and associative? Uh who doesn't know that A + B = B + A, right?

**1:42:32** · But actually, the addition here may not be the addition that we already familiar of. It's just a given operation whose name happens to be an addition, right? I earlier said that addition takes two vectors in V and uh gives one vectors in V, right?

**1:42:49** · So, uh if V is a set of real numbers and if I define A + B as some sort of weird crazy way like A to the power of B plus uh ETA B 72 uh power.

**1:43:10** · This is again in a real number set, right? So, this addition I define uh is actually can be an addition, right?

**1:43:19** · Cuz it takes two uh real numbers and it gives one real number back. So, of course, this addition does not satisfy these two, right?

**1:43:30** · So, if the addition that is defined on a vector space should define these two commutativity and associativity. That's That's what these two rules are telling here.

**1:43:43** · Okay?

**1:43:44** · And the third one is about there should be a zero in V. Uh we call this a zero vector. And uh it has to satisfy X + zero vector equals X for all X.

**1:43:56** · No matter what X you pick in V. Okay?

**1:43:59** · And rule number four says for every vector, every element in V, -X should exist in V such that X + -X should be zero. And zero here is the zero from the third rule. And number five and six is about scalar multiplication. 1 \* X should be X. And AB \* X should be same as A uh scalar multiplication B scalar multiplication X. And number seven and eight is about uh distributive law.

**1:44:32** · So, what are some examples of vector spaces?

**1:44:37** · Um first of all, R is a vector space. It's so obvious that it's a vector space, right? Because rule number one through rule number eight uh satisfies, right? C is also a vector space.

**1:44:53** · And uh uh R to the power of n is actually a vector space. Remember this was a a Cartesian product. And how do we define addition and multiplication here? Uh of course, R and C, the addition and multiplication is the operation that we are familiar of. And here Rn, the addition and multiplication defined like this. So, if you add X1 X2 blah blah blah Xn + Y1 Y2 blah blah Yn, uh you add corresponding entries.

**1:45:25** · X1 + Y1, X2 + Y2, blah blah blah, Xn + Yn. Uh, scalar multiplication, if you scalar multiplication A with any uh, vector or elements in Rn. Uh, this is defined as AX1, AX2, AX3, blah blah blah, AXn.

**1:45:52** · So, when we call arrows in the plane or arrows in three-dimensional space vectors, we were actually looking at a very special examples of vector spaces because R squared and R cubed is a vector space. So, element of these two sets like 1, 2, we call this a vector because this is a vector space, okay?

**1:46:17** · Um, some another examples of vector spaces, RX is a vector space. So, what is RX? This is a set of all polynomials with uh, real coefficient. So, how do you know that this set is a vector space? You check if this set satisfies rule number one through rule number eight. Uh, for example, rule number one asks if uh, if you add two polynomials and change the order, do you get the same result back? Yes, we do.

**1:46:55** · Like, uh, 1 + X + 3 + X squared equals 3 + X squared + 1 + X. It's so obvious, right?

**1:47:07** · So, like this, you check all the eight rules and this uh, we can call this a vector space, okay? Uh, and uh, set of all continuous functions, we write it as C0 uh, R. This is the set of all continuous functions. This is also vector space.

**1:47:27** · And also This is also vector space, right?

**1:47:36** · For example, rule number four, you pick any X. Is there a minus X in this set? Yes, because you pick like any matrix 3 4 5 8. And minus X minus 3 minus 4 minus 5 minus 8 are also in this set. So, rule number four satisfies.

**1:47:57** · Uh, but the set of natural numbers, this is not a vector space because while rule number one and rule number two might satisfies, zero is not in the set, right? And also if you pick any X, minus X is not in natural numbers. You pick three and minus three is not in N, right? So, N is not a vector space.

**1:48:24** · Now that we have defined vector spaces, we can learn about subspace. A subspace is basically a small vector space sitting inside a bigger vector space.

**1:48:34** · So, for example Um R is a subspace of C because R is subspace of C and both is a vector space. So, we call R is subspace of C. Okay?

**1:48:48** · And if I define W as all pairs of X {comma} Y where Y equals 2X. If you test this, we know that W is a vector space. And W is also a subspace of R squared. So, W is a subspace of R squared. But if I define W prime as the the of X {comma} Y where Y equals X plus one.

**1:49:20** · Is it a subspace of R squared?

**1:49:25** · Uh, first of all, this is obviously a subset of R squared. Uh, but is this a vector space? No, it's not a vector space because it does not have a zero vector in it, right? Zero {comma} zero is not in the set. Uh, so this is not a vector space, which means that we can't call this a subspace of R squared this cuz this is not even a vector space.

**1:49:51** · Um, some examples of subspaces uh P two R This is the set of all uh real coefficient polynomial with uh maximum degree two. Degree at most two. So, like 1 + X uh 3 + 3X + 5X squared is in the set, but um anything more than that degree is not in the set.

**1:50:30** · And uh uh this is also a vector space, so this is a subspace of uh P R. This was the set of all real coefficient polynomial, right?

**1:50:45** · Now, we are slowly moving towards the idea of a basis. Um, so what is a basis?

**1:50:51** · A basis is one of the most important ideas in linear algebra. Roughly speaking, a basis is a minimal set of building blocks for a vector space. For example, if we look at um R squared. Uh, one of bases for R squared is uh 1 {comma} 0 and 0 {comma} 1 because uh you can pick any element in R squared and uh you can make this a,b using these

**1:51:23** · two elements like this. So, uh we can build every elements in R squared using these only uh two elements. So, we call this a basis. Uh so, if you know the basis, then you can build every vectors in the space from those basis vectors and you can do it in a unique way. But before we can define basis properly, we need a few smaller concept. And the first one is linear combination.

**1:51:53** · So, a linear combination of vectors in a set S of V1 through VK is any vector U of the form uh A1V1 + A2V2 + blah blah blah AKVK, where A1 through AKs are numbers, okay?

**1:52:08** · So, for examples, um in R2, I'll pick uh any subset of vectors.

**1:52:17** · If I take S as 1,2 and 3,4, the linear combinations of S would be something like A 1,2 + B 3,4, okay?

**1:52:32** · So, is 5,8 linear combination of S?

**1:52:40** · We check if there exist A and B such that this equation holds. Um and actually, there is because uh if we take A equals 2 and B equals 1, this is 5,8. So, 5,8 is a linear combination of these two vectors.

**1:53:01** · However, um if we look at another example, if we you at vector space R squared, and if we take S as um 1 2 3 1 2 0 4 7 0 Um is 3 4 5 a linear combination of S?

**1:53:26** · Um No, we can't uh we can't because no matter how you uh combine these two vectors plus B 4 7 0 the third coordinate will always be zero, right? It cannot be five. Right? Um so 3 4 5 is not a linear combination of S.

**1:53:51** · So, we know what a linear combination is. We can now define what is a span. Um suppose we have a set of vectors uh S uh we will write S as V1 V2 through Vn. So, a total of vectors. Um the span of S denoted by this span S is the smallest subspace of V containing S. Um smallest subspace of V containing S.

**1:54:24** · Uh but what does it actually looks like?

**1:54:26** · Well, uh if a subspace contains um S V1 through Vn then it must also contains things like 2 V1 plus V2 or something like V1 minus 7 V2 plus 5 V3. Right? Uh because a subspace has to be closed under scalar multiplication and addition. Uh that's because subspace is also a vector space, right?

**1:54:55** · So, once this contain the original vectors V1 through Vk, uh it is forced to contain every possible linear combinations of them, right?

**1:55:08** · That means any subspace containing S must contain all vectors of the form A1V1 + A2V2 + blah blah blah AN VN where A uh 1 through AN is uh numbers or scalars. Now, the nice thing is that if you collect all these linear combinations, uh this forms a vector space.

**1:55:35** · Uh so, while the definition of span is the smallest subspace of V containing S, blah blah blah, you can just think of span of S as the collection of all the linear combinations of S.

**1:55:48** · So, we will now going to learn about linear independence and dependence. A set of vectors uh S uh containing V through VK, we call it linearly independent if the only solution to the equation uh A1V1 + A2V2 + blah blah A2VK = 0 is the trivial solution A1 through AK = 0. And if a set is not linearly dependent, we call them linearly dependent. Um so, uh let's look at some examples.

**1:56:20** · Uh in R squared is (1, 2) (1, 0) linearly independent? Um to know this, we make an equation. So, A1 (1, 2) + A2 (1, 0) and this is equal to A1 + A2 2 A1, right? And in order for this vector to be a zero vector A2 should be zero and A1 should be zero. So, the only solution to this equation is A1 A2 being uh both of being zero.

**1:56:59** · So, these two vectors are linearly dependent. Okay?

**1:57:04** · How about uh in R cubed?

**1:57:07** · Uh 1 2 3 1 3 5 2 5 8 These vectors are not linearly dependent, meaning that they are linearly dependent because this equation has another solution that A1 through AK uh being all zero because because there's a solution other than all A's being zero, right? In this case, we call that these vectors are linearly dependent.

**1:57:39** · Another example, um in RX Again, RX was the collection of all real coefficients of polynomial, right?

**1:57:49** · Uh if 1 + X X squared + X 2 + 3X + X squared linearly dependent or linearly dependent?

**1:58:01** · Uh it's linearly dependent because there's a solution that looks like this. This is -1 2 + 3X + X squared equals zero. Since there is a solution than all the A's being zero, we call these vectors linearly dependent. So, we finally define what is a basis and what is dimension. So, we finally define basis and dimension.

**1:58:34** · So, we want a set of vectors that can build the entire vector space by taking a linear combinations. For examples, uh we saw this before, R squared the basis of R squared uh so, one of many basis of R squared was 1,0 0,1.

**1:58:53** · Uh this could make the entire vector space R squared by taking linear combinations. For example, you take any vector from R squared, and this could be represented by a linear combination of these two vectors.

**1:59:08** · Like this.

**1:59:10** · Uh but we don't want this set to be unnecessarily large, right? Cuz we can put like any other vector 34,55 in the set. And we can still generate a,b using uh the three vectors, but this is redundant. We don't need these uh unnecessary vector, right? So, what we really want is a set that is large enough to generate the whole space, but small enough to contain only the necessary information. And that is the idea of a basis.

**1:59:41** · So, a basis for a vector space V should satisfies two conditions. First, it should be linearly independent. Uh and second, it has to span V. It has to make V, and it has to be small enough, uh compact and small enough, okay?

**2:00:00** · And the dimension of V we define as the number of vector in a basis.

**2:00:06** · Uh so, so some examples. Uh what are the basis and dimension of R cubed?

**2:00:14** · Uh the most common one would be 1,0,0, 0,1,0, 0,0,1. This is one basis of R cubed, and since the number of elements in the set is three, the dimension of this vector space is three. But basis is not unique, meaning that there could be other basis. Um For example, 0,1,0,1, 0,1,1, 1,0,1. This is also basis of R cubed. Uh this is linearly dependent and this also spans V. So this is also a basis for R cubed.

**2:01:01** · Um some other examples P2R This was a vector space of collections of all polynomials with real coefficients with degree at most two, right? The basis of this vector space would be something like 1 x x squared or maybe uh 7 x + x squared uh -x This is also basis for P2R. So the basis uh so the dimension of this vector space is three.

**2:01:36** · Um what about the basis and dimension of this vector space?

**2:01:42** · Uh the most easy basis would be this, right? So the dimension of this vector space is four. But you also have to know that dimension is well defined. In other words, a basis might be not unique but the number of elements in a basis is always fixed for a given vector space.

**2:02:08** · So it cannot happen like one basis of the same vector space has three elements and the another vector space has four elements. Then we can't dimension of a vector space, right? Uh that kind of things cannot happen. Which means that basis and dimension uh we can well define the two concepts. So far we have mostly talked about a single vector space. Now we move on to functions defined between distinct vector spaces.

### Linear Transformations, Eigenvalues, Inner Products, and the Spectral Theorem

**2:02:36** · So um T goes from V to W. This means that T takes a vector from vector space V and it gives a vector from vector space W. Uh but among all possible functions between these two vector spaces, some functions are especially nice and these are called linear transformation.

**2:02:58** · So, a linear combination is a function that goes from vector space V to vector space W that preserves vector space operations, which means that T CX + Y = CTX + TY. Uh so, um let's look at this equation.

**2:03:18** · If you put um X and Y = 0 and C = 1, what do we get?

**2:03:26** · Uh CT0 = uh T0 + T0.

**2:03:35** · So, uh we know that for uh you take any linear transformation and T0 = 0. This means that T takes uh zero vectors from V and sends it to the zero vector to W, right?

**2:03:51** · And now, I would put C = 1 in this equation. So, we get T X + Y = TX + TY. Uh then, I'll put Y as zero. We get T CX = um CTX + T0, but T0 = 0, so uh it's just CTX.

**2:04:22** · Notice that T preserves uh addition here and T preserves scalar multiplication here. And there were two operations defined in vector spaces, right? Scalar multiplication and addition. That's why here I wrote uh T preserves vector space operations. Okay? So, let's look at some examples. T that goes from R squared to R squared. And I will define T X {comma} Y as 2X 3Y.

**2:04:53** · Uh first off, this is obviously a function that is uh connecting these two vector spaces. But is it a linear transformation? To find out, we uh test if this satisfies this equation. So, T uh will pick any C and two vectors from R squared. C X1 X2 plus Y1 Y2.

**2:05:21** · Uh this is equal to CX1 plus Y1 CX2 plus Y2. Right?

**2:05:30** · And by definition of T, this is equals to 2CX1 plus 2Y1 3CX2 plus 3Y2. And this is equal to C 2X1 2X 2 plus uh 2Y1 2Y2. And this is uh actually equals to T X1 X2 plus T Y1 and Y2. So, comparing these uh two, this equation holds. So, we know that this is a linear transformation. Um some other examples of linear transformation.

**2:06:19** · T that goes from R squared to R T X {comma} Y equals I don't know. Uh minus Y uh minus Y. This is a linear transformation. And uh T from P2R R and uh T of X is defined as uh F 0. Uh this is also a linear transformation. You can check that if this uh definition of T satisfies this uh rule. Another example, T that goes from 2x2 matrix to R.

**2:07:09** · And I'll define T A B C D as A + D. This is also linear transformation. Uh but but if I define C T that goes from R squared to R squared and T X {comma} Y as uh X + 1 {comma} Y.

**2:07:33** · This is not a linear transformation because um can't find any counterexamples. Like T 1 {comma} 1 equals 2 {comma} 1, right? T and 0 {comma} 1 equals 0 {comma} 1 uh 1 {comma} 1. And if you add these two, um T 1 {comma} 2 should equal to the sum of these two, which is 3 {comma} 2, right?

**2:07:57** · But this uh doesn't hold. So this is not a linear transformation. Um similarly, if you define T that goes from R squared to R and you define T X {comma} Y as the product of the two, uh this is not a linear transformation. Kernel and image of a linear transformation.

**2:08:19** · So what is a kernel?

**2:08:21** · Kernel is the set of all vectors in V that are sent to zero vectors in W. And image of T is basically the set of all possible outcomes of the T, all possible outputs of T. Uh some examples. Consider the map that goes from R squared to R squared and T X, Y is defined as um X plus Y { 0.

**2:08:55** · Um if you test this, this is uh hey, this is a linear transformation, right?

**2:09:00** · Um so what is a kernel of this linear transformation?

**2:09:04** · So the kernel, we want this to be zero vector, right? 0, 0. Uh so the kernel of this linear transformation would be the collection of vectors satisfying X plus Y equals zero. So we can write this as vectors of the form minus X { X where X is real number.

**2:09:34** · And what is the image of this linear transformation?

**2:09:40** · Um actually the image looks like this, right? Any X, 0 form can be made by this linear transformation.

**2:09:56** · Some other examples.

**2:09:59** · Uh if I define T that goes from RX again real number a real coefficients polynomial to RX and I define TP as P prime.

**2:10:16** · So what is the kernel of this linear transformation? So we want P prime to be zero, which means that P has to be a constant function, right?

**2:10:27** · So, the kernel of T is uh a a constant.

**2:10:37** · And how about image?

**2:10:41** · Image of T.

**2:10:43** · Uh the image of T is actually RX itself, right?

**2:10:51** · Because the indefinite integral of uh any polynomial is still in RX. Now, we connect two ideas that we have already seen. We learn about matrices and we learn about linear transformations. Uh one important fact in linear algebra is that every linear transformation can be uniquely represented by a matrix once we choose a basis for V and W.

**2:11:19** · Um Of course, a linear transformation itself is not literally a matrix, right?

**2:11:24** · It was a function defined between two vector spaces. But if we choose a vector if we choose a basis for V and if we choose a basis for W, then we can describe the action of the linear transformation using a matrix. Um So, how does this work?

**2:11:45** · First, let's choose a basis for V and W. So, for V, I will choose a basis as V1, V2, uh blah blah blah VN. So, the dimension of V is N. For W, the basis would be something like uh W1, small W1, small W2 to WM. So, the dimension of the vector space W is M.

**2:12:12** · Um So, if I pick any vector from V, this can be uniquely represented by the linear combinations of the basis of V, right? So, it's like a1v1 + a2v2 + blah blah blah a n v n. So, if we look at uh So, if you apply the T linear transformation. So, if we apply T to V, what happens? a1v1 + a2v2 + blah blah blah a n v n.

**2:12:50** · Okay?

**2:12:52** · And since T is a linear transformation, we can split this and make it simple like this. a1 T v1 a2 T v2 a n T v n like this. And uh T was a linear transformation that sends a vector from V to a vector from W, right? So, T v1 through T v n is a member of W. This is a element of W.

**2:13:27** · And since we chose a basis for W, we can represent this T v1, T v2, T v n uh with the linear combination of the basis, right? So, a1 Um I will write b 11w1 + b 12w2 + blah blah b 1m w m, okay?

**2:13:57** · + a2 b 21w1 + b 22w2 + b 2m w m And if you go till the end, plus an bn1w1 + bn2w2 + all the way up to bn mw m.

**2:14:30** · Uh, so we want to simplify this and we want to look at uh particularly the coordinates or the coefficients of the w1s, w2s, w m, right?

**2:14:42** · And consider this matrix multiplication. Uh a1 a2 an Here we have b11 b21 b12 b22 b32 all the way up to b n2 1m b2m all the way up to bnm So here this is a um

**2:15:33** · m by n matrix and this is a n by 1 matrix and the result should be a n by 1 matrix and it would be the coefficients the collection of coefficients of w1s through wm, right?

**2:15:55** · You can compute this and for example the first entry will be something like a1b11 + a2b21 + blah blah blah + anbn1 and if you look at this, this is actually the coefficients of w1, right?

**2:16:13** · a1b11, a2b21, a n b n 1, okay?

**2:16:19** · So, we can actually treat this matrix as the matrix representing this linear transformation. Um if you look at some real world examples, t goes to from r cubed to r cubed. And if I define t x, y, z equals t x plus y, y plus z, z plus x, I can represent the t with matrix multiplication like this. So, you can say that this matrix represent this linear transformation.

**2:17:02** · So, if this feels too technical and complicated, you don't have to know all the details, but I need you to remember that the linear transformation can be represented as matrix once we choose a basis for v and w. Now, we're going to be looking at eigenvalues and eigenvectors. Suppose we have a linear transformation that goes from v to v. So, here the domain and the codomain are the same vector space.

**2:17:28** · An eigenvector is a special vector whose direction doesn't change under t. More precisely, uh the eigenvector is a vector such that t v equals lambda v for some scalar eigenvalue lambda. The direction of v does not change after applying t.

**2:17:51** · An eigenvector and eigenvalue uh generally comes as a pair. So, what I mean by that? Uh if v1 is an eigenvector of this linear transformation, there exists lambda one such that TV1 equals lambda one V1, right? So, the associated eigenvalue for V1 is lambda one. So, lambda one V1 and we can make a pair of them.

**2:18:15** · And there could be more than one eigenvector. So, this would be something as like lambda two V2. So, V2 and lambda two. And you can find these pairs. So, eigenvalues and eigenvectors comes in a pair like this. Some examples. T that goes from R squared to R squared. Consider TX,Y = 2X {comma} 3Y.

**2:18:46** · Um 1,0 is an eigenvector. Why?

**2:18:52** · Because if you apply T to 1,0, this becomes 2,0 and this is a multiple of 1,0. So, eigenvector here is this vector and eigenvalue here is two. And there's one more eigenvector to this linear transformation, which is 0,1. Because T 0,1 equals 0,3. And this is three times 0,1. So, 0,1 is an eigenvector and three is an eigenvalue. Um another examples, um T goes from C infinite R to C infinite R.

**2:19:34** · Um we haven't looked at this previously.

**2:19:36** · This is a vector space that contains infinitely differentiable functions, okay?

**2:19:43** · And I'll define T F as the derivative of F.

**2:19:50** · Um if I put EX the derivative of e x is e x, right?

**2:20:00** · So, um e x here, this is the item vector, and one is a eigen value. Uh e to the 3 x this is also eigen vector. And three here is the eigen value. Uh but if you put like any function, uh this normally doesn't work.

**2:20:25** · So, if you put t sin x, and the result is cosine x, and this is obviously not a multiple of sin x, right? So, sin x is not a eigen vector of this linear transformation. And we can also define eigen values and eigen vectors for a matrix similarly for what we did for a linear transformation.

**2:20:48** · So, if A is a n by n matrix, and if there exists a vector, uh a non-zero vector that is in F N, so this is a n by one uh matrix, column vector, that satisfies A V equals lambda V for some number lambda, V is called eigen vectors, and lambda is called eigen value. So, uh some examples.

**2:21:18** · If I take A as a 2 by 2 matrix, 7 2 - 4 1, uh 1 {comma} -1 is a eigen value of this matrix, uh eigen vector of this matrix. Because if you compute the matrix multiplication, we have 5 and -4 minus uh 1 equals -5. So, the direction did not change after applying the matrix multiplication. So, here 1 {comma} -1 is a uh eigen vector, and 5 is an eigen value.

**2:21:54** · Uh, actually, one more eigen vector to this matrix. One {comma} minus two is an eigen vector because uh, if you compute the multiplication, this is three minus four minus two six. So, this is a multiple of the vector one {comma} minus two. So, three here is an eigen value and one {comma} minus two is an eigen vector here. And we can also find eigen values and eigen vectors for three by three matrix.

**2:22:28** · Uh, if I take A prime equals eight minus minus 13 seven uh, three minus six five three minus nine eight uh, the vector one {comma} one {comma} one is a eigen vector for this matrix because if you compute the multiplication, uh, uh, you have two uh, two uh, third row first column, right? So, two. And this is a multiple of one one one.

**2:23:04** · So, here one one one is an eigen vector and two is an eigen value.

**2:23:09** · Now, the question is, how do we find the eigen value and eigen vector for a given matrix?

**2:23:16** · For given matrix A, we want to find lambda and V such that AV equals lambda V. Of course, uh, V is a column vector and lambda is a scalar and V is non-zero.

**2:23:33** · Right? Because in the uh, definition of eigen vector, uh, it says that eigen vector should not be a zero vector, okay?

**2:23:44** · Uh, and I will write the right side using the identity matrix like this. And I'll move this term to the left and uh factor out the V, so we have A minus lambda I V equals zero.

**2:24:07** · Um Wait.

**2:24:09** · Um in this equation, if A minus lambda I has an inverse, what happens?

**2:24:16** · If A minus lambda I has an inverse, we can uh multiply the inverse on both sides, which means that A minus lambda I minus one A minus lambda I V equals A minus lambda I zero. The right hand side is zero. And this is identity.

**2:24:36** · Right? So, IV equals V, and the right side is zero. So, V automatically becomes zero. But, we don't want V to be zero, right? So, we don't want A minus lambda I to have an inverse, meaning that we want A minus lambda I to be not invertible. And we had a special function to determine whether this matrix is invertible or not, and that was a determinant.

**2:25:04** · So, since we want A minus lambda I to be not invertible, we want the determinant of A minus lambda I equals zero. So, in order to find eigenvalues and eigenvectors of a given matrix A, we would solve this equation for lambda and find lambda such that determinant of A minus lambda I equals zero. So, uh this determinant A minus lambda I is generally a polynomial of lambda, and we call this the characteristic polynomial of A.

**2:25:42** · Okay, so the example we just saw A was equal to 7 2 - 4 1. Okay, so what is the characteristic polynomial of this matrix? So determinant A - lambda I equals determinant 7 - lambda 2 - 4 1 - lambda. And this is equal to AD - BC, right? So lambda square - 8 lambda + 7 + 8. So this is 15, right?

**2:26:18** · And this could be factorized into lambda 3 lambda - 5. So we have lambda equals 3 and 5. And this is actually the eigenvalue we uh we saw, right?

**2:26:30** · So this characteristic polynomial actually works for finding eigenvalue. Now let's talk about a slightly different quantity attached to a matrix. And this one is called the trace. Um the trace is much simpler than the determinant and it's only defined for square matrices. So um the trace of a n by n matrix A denoted by trace A is the sum of its diagonal entries. So this is very easy.

**2:26:59** · Uh we take all the entries in the diagonal and we just add them. So for example, if A is the matrix that looks like this. The trace of A is equal to 1 + 8. So this is 9. Uh if B is a 3 by 3 matrix 7 0 - 4. The trace of B uh we add 1 5 and - 4. So this is 2.

**2:27:34** · It's very easy.

**2:27:36** · Uh and this is how we compute a trace of a matrix. So, similar similar matrices. What it means by two matrices being similar. Let A and B, uh, be n by n matrices over a field F. And A is said to be similar to B if there exists an invertible n by n matrix P such that B equals, uh, inverse P A and P.

**2:28:03** · At first, this formula may look a little artificial, but the meaning is important. Similar matrices represent the same linear transformation, just written in different bases.

**2:28:15** · Uh, remember when you represent a linear transformation as a matrix, the matrix depends on the choice of bases, right?

**2:28:22** · We chose the basis for V and we chose the basis for W. So, the matrix changed because the coordinate system changed, but the underlying linear transformation is the same. And this is why similar matrices share many important properties. Uh, so if A and B are similar matrices, the determinant are the same and the traces are the same. And even they have the same characteristic polynomials and eigenvalues.

**2:28:52** · Um, so let's look at some examples. If A is a matrix of 2 1 0 3. B is a matrix of 3 2 0 2. We know that A and B are similar because there exists P such that, uh, this equation holds and P uh, looks like this. So, if you compute this, uh, you we know that A and B are similar.

**2:29:27** · Uh, and about the determinant of A and B, are they the same?

**2:29:31** · Yes, they are the same cuz they have both uh six as determinant.

**2:29:36** · And how about the trace?

**2:29:38** · Both matrices have five as the trace, right?

**2:29:42** · So, their traces are the same. And the characteristic polynomial um the characteristic polynomial of A is uh characteristic polynomial of A equals determinant two minus lambda one zero three minus lambda, right? And this is equal to lambda square minus five square uh plus six. Uh characteristic polynomial of B equals determinant three minus lambda two zero two minus lambda. And this is equal to lambda squared minus five lambda plus six. And this is the same.

**2:30:26** · When people talk about vectors in physics, they usually mean vectors in R squared or R cubed, right? So, that we can draw them as arrows. And once you have arrows, we can talk about their length and the angle between them. And whether two vectors are perpendicular, right?

**2:30:47** · A Cartesian plane if we pick um arrow three comma two the length of the arrow is uh square root 13. And the uh theta, right?

**2:30:59** · tangent theta is two over three. So, we can do this kind of geometric uh stuff here. So, all of this is usually done using the dot product. For example, in R to the N, the dot product is defined as um X1 X2 X3 XN dot Y1 Y2 blah blah YN equals X1 y one plus x two y two, plus all the way up to x n y n.

**2:31:36** · Using this, we can measure length because um we can define a length of a vector as a square root of the inner product uh like this, right?

**2:31:48** · And we say that two vectors are perpendicular if the inner product of them is zero. For example, uh in R squared, the vector um I don't know, two {comma} three is perpendicular to three {comma} minus two. We know this because if we take a dot product of these two vectors, this is six minus six and this is zero. So, we know that these two vectors are perpendicular each other.

**2:32:20** · So, dot product uh lets us talk about length, angle, and orthogonality. But now, we have seen the vector spaces was not always uh like R squared or R cubed, right? We have many other vector spaces. Anything could be a vector. So, it's not immediately clear what it means for like a polynomial to be perpendicular or what length of a function should be.

**2:32:44** · And that is why we introduced the idea of an inner product. An inner product is a function that takes um two vectors and it sends uh to a scalar. Uh in here, that is a complex number. So, you can think inner product as a generalized dot product. It's designed to let us talk about geometric ideas inside abstract vector spaces. So, for a function to be an inner product, it should satisfy these three rules.

**2:33:18** · Uh so, first, um x and y inner product of x and Y should equal to the conjugate of Y and X.

**2:33:25** · So here this is this bar denotes the complex conjugation. So for example, the complex conjugation of 3 + 2i is equal to 3 - 2i. You've seen this, right?

**2:33:39** · And second, inner product should be linear to the uh first coordinate. And rule number three says that if you inner product the same vector, it should be non-negative. And if the inner product of itself is zero, it means that X is zero. So if you have a valid inner product in a vector space, you call that vector space an inner product space. Inner product space is a vector space equipped with an inner product.

**2:34:12** · And the norm of a vector, uh you can think of norm as a generalization of length. The norm of a vector is defined as the square root of the inner product with itself. And two vectors, we call them orthogonal if the inner product is zero. And a orthonormal basis is a basis consisting of mutually orthogonal vectors of norm one.

**2:34:37** · So some examples of inner product spaces, uh the most common one would be the dot product in Rn. If X is a vector of X1, X2 through Xn, and Y, Y1, Y2 through Yn, the inner product of X and Y is equal to X1Y2, Y1X2Y2 plus blah blah XnYn. This is a valid inner product, and we know this because uh we can check the three rules we just saw.

**2:35:14** · And some examples of another inner product spaces If I take V as uh C minus pi to pi. This is the vector space of all continuous functions from minus pi to pi. And if I define the inner product of two functions as minus pi to pi integration This is an inner product. So, why is this an inner product? Uh first, we need to show that this is equal to conjugation of g {comma} f.

**2:36:00** · But this is obvious because uh uh fg is equal to gf by the definition, and we can take a conjugation, and it uh does not do anything because this is a real number, right?

**2:36:14** · And the second one, uh cf1 + f2 g it has to be equal to c inner product f1 g plus f2 g. Um and this also holds because you actually put cf1 + f2 into this. So, cf1 + f2 inner product g equals uh integration cf1 + f2 g dx, and this is equal to minus pi pi f1 g dx plus uh gets that here.

**2:37:00** · f2g dx, and this is equal to inner product of f1 and x, and this is equal to inner product of f2 and x. So, this holds. And number three is the result of an inner product is not negative and if this is zero, we need to show that f is zero.

**2:37:22** · And this is also obvious. Um if you um take the inner product with itself, this is of course non-negative. And if this is zero, we know that f is zero in this uh range, right? So, this is an inner product.

**2:37:46** · And using this, we can actually show that the function cosine x and sine x actually they are perpendicular in this vector space because if we compute this integral, this is sine x cosine x dx, right?

**2:38:09** · And this is equal to sine 2x over 2 dx. And uh this is um cosine 2x minus 4 minus pi pi and it equals zero. So, the inner product is zero, so we can say that the function sine x and cosine x, they are perpendicular in this vector space.

**2:38:40** · Direct sum of subspaces. Let W1 and W2 be subspaces of a vector space V and we write V equals W1 This This is the o plus sign. W1 o plus W2 if V equals W1 plus W2 and W1 and W2 only share zero vectors. So, what does that actually mean cuz we never define how to add between subspaces, right?

**2:39:03** · It's equivalent to saying every vector V can be written uniquely as V equals W1 plus W2, when W1 is an element of W2 and W2 is a member of W2. Um so, what does it actually means? Uh sometimes a vector space can be decomposed into several smaller pieces. It's like breaking one vector space into independent components.

**2:39:31** · Um for example, in R squared um so, any element of R squared is the form of X and Y, right? And this is the sum of X and 0 plus 0 and Y. Um so, R squared we can write it as a decomposition of two subspaces. 0 and Y when Y is a real number.

**2:40:09** · This set is a vector space itself, and this set is a vector space. And X and 0 here is an element of this vector space, and 0 and Y is an element of this vector space. And since X and Y uh can be written as the sum of these two, we can say that R squared can be decomposed into these two vector spaces. Another example would be um P2R.

**2:40:33** · Remember P2R?

**2:40:37** · Uh this was the vector space of polynomials uh with real coefficients whose degree was uh maximum two, okay?

**2:40:44** · And this is actually a decomposition of span one plus span X plus span X squared. Um this is pretty obvious because you pick any element in uh P2R and it looks like this A + BX + CX squared and A is a member of span one and BX is a member of span X and CX squared is an element of span X squared and the three vector space only shares zero vectors.

**2:41:19** · Um one last example, um R squared can be also decomposed into two vector spaces such that uh the first one is a form of X 1 {comma} -1 and the second one looks like this uh Y 1 {comma} 1 Y equals R.

**2:41:44** · First, um are these two vector spaces?

**2:41:47** · Yes, they are vector space. This is a vector space and this is a vector space.

**2:41:51** · And uh if you pick any element from R squared, can you write that element as a sum of these two uh vector space?

**2:41:59** · Uh yes, because uh if you pick X {comma} Y this is equal to X + Y over two 1 {comma} 1 + X - Y uh over two 1 {comma} -1. Uh so this is a member of this vector space and this is an element of this vector space. And we know that these two vector space only share zero vectors. So R squared can be decomposed into these two smaller subspaces.

**2:42:33** · And the last slide of linear algebra is spectral theorem.

**2:42:37** · And honestly, at this point it may feel a little bit unmotivated, uh but I want to put it here because it'll come back later in a very important way when we talk about uh modular forms. This theorem is called the spectral theorem or in this version uh simultaneous diagonalization. Um if you Google spectral theorem, you'll see so many people talking about different theorems and it's because it has many version of this. Um and we are looking at this particular version. Um the real idea is that suppose we have a finite dimensional inner product space, and we have several linear transformation acting on it.

**2:43:09** · If these transformations are all self-adjoint, self-adjoint means that um so we have an inner product because we are looking at an inner product space. Uh self-adjoint means that these two are the same. So inner product of TI X and Y equals inner product of X and TI Y for all uh X Y and V and all TIs. And um if the operators commute, it means that TI TJ equals TJ TI.

**2:43:40** · Uh you can think of commutativity, okay?

**2:43:43** · So if these transformations are all self-adjoint, and if they commute with each other, then we can choose one orthonormal basis that diagonalizes all of them at the same time. This theorem is very powerful because it tells us that under the right condition, many different operators can be understood using one common basis. Chapter 3 is abstract algebra. Here we go a little deeper into the world of algebra.

**2:44:10** · Remember what I said earlier? I said that the two main object of the video are elliptic curves and modular forms. And one of the most important facts about elliptic curves is that their points form a group. That's the reason why we can view elliptic curves algebraic objects. So in this chapter, we study that structure.

**2:44:28** · We start with groups, then we move on to rings and fields. These are the basic algebraic structure we need before uh elliptic curves start making sense. And finally, we also take a glimpse at Galois theory. This will become extremely important later because Galois representations are one of the most important object that connects between elliptic curves and modular forms.

### Groups, Homomorphisms, and Group Actions

**2:44:50** · Earlier, when we talked about vector spaces, we defined a mathematical structure specifying what kinds of object we have and what kinds of operations we can do with them. Now, we are going to define another important structure, which is called a group. But before defining a group, we need to clarify one basic idea first, and that is binary operation. So, binary operation star on a set is a function that assigns to each ordered pair a {comma} b of elements of s to some elements of s.

**2:45:21** · So, binary operation, you can just basically view it as a function that goes from s product s to s, when s is a set. And we call a binary operation associative if the regrouping of the elements does not change the result of the operation. And we call them commutative if a star b equals b star a.

**2:45:46** · The most common binary operations that we know would definitely be addition and multiplication, right? 3 + 4 = 7. This can be viewed as a function that assigns 3 {comma} 4 to 7. Same with the multiplication.

**2:46:02** · 4 \* 5 = 20, and this is same as we assign two ordered one ordered pair 4 {comma} 5 into the number 20, okay?

**2:46:13** · Um we can define any weird binary operations. For example, I can define binary operation star that goes from r squared to r such that a star b = a to the power of b uh plus sin a e to the power of b, something like this. Um and since this is still a real number, we can call this a binary operation.

**2:46:44** · Finally, we go over the definition of a group. So, what is a group?

**2:46:48** · A group is a set G with a binary operation satisfying three axiom. First, the binary operation should be associative, meaning that uh for every ABC, no matter what ABC we'll pick in G, A star B C has to be equal to A star BC, okay?

**2:47:13** · And second, there is an element E, uh we call this an identity element, such that E star A equals A star E equals A for all A in G. Uh this is called the identity element.

**2:47:27** · Identity element.

**2:47:32** · And for each elements of G, there is an element A minus one such that uh if you binary operation these two, you have E. So, this is called an inverse.

**2:47:45** · Okay?

**2:47:46** · And additionally, a group is called abelian if its operation is also commutative. And lastly, the number of elements in a group G is called its order and denoted by uh like this absolute value sign. So, what are some examples of group? Um this would be a group, the integer number set with addition.

**2:48:09** · Why is this a group? Uh first, is the binary operation well defined? Meaning that if you add two um integer, uh does it gives back an integer? Yes, you add two integers and it's of course an integer, right?

**2:48:24** · Uh and is the binary operation is the addition associative? Yes, addition is associative. And is there an element E such that E plus A equals A plus E equals A for all uh integer A. Yes, because uh we can take E as zero and this holds. So, identity element here is zero.

**2:48:52** · And third, for each integer in Z, is there an element A minus one such that A plus A minus one equals A minus one plus A equals uh identity element uh identity element here is zero, right? Uh but yes, A minus one exists because minus A exists in Z, right?

**2:49:12** · Like if you pick A equals three and minus three exists in Z. Uh so, we can call this Z with addition a group. Uh and particularly, this group is an abelian group because addition is commutative. Similarly, um Q with addition is also a group. R with addition, C with addition is also a group.

**2:49:40** · However, Q with multiplication is not a group because um let's see. First, is multiplicative associative? Yes, multiplication is associative. And is there element E such that E star A equals A star E equals A? Um yes, because we can take one uh one times A equals A times one equals A for all A in Q, right? But for each A in G, is there an inverse element?

**2:50:11** · Um no, because if you pick zero, zero has no inverse. Um there exists no such integer such that zero times B equals B times zero equals the identity one, right? So, for zero, um the inverse does not exist. So, we can't call this a group. However, Q with addition was a group, right? So, the distinction is very important. The same set can behave very differently depending on what operations we put on it.

**2:50:42** · Another examples would be Zn with addition. So, what is Zn here? Zn is basically a subset from zero to n minus one. Uh but the addition here is not the ordinary addition uh we know. So, in here we first add numbers and take the remainder modulo n. So, uh for example, in Z3 1 + 1 = 2.

**2:51:14** · 1 + 0 = 1, right? But 1 + 2 does not equals 3 because 3 is not in the set. We have to take the remainder modulo 3. So, 1 + 2 = uh 3 uh divided by 3 modulo is 0 in the set.

**2:51:32** · So, for example, um in Z5 with addition, is this a group? Uh yes, it's a group because the operation plus is associative and there is zero such that zero plus a equals a plus zero equals a. So, zero here is the identity element. And for each every element in Z5, an inverse exists.

**2:51:53** · For example, if you pick um one, four exists as an inverse because if you plus one and four and take remainder modulo 5, this is zero modulo 5, right?

**2:52:07** · Uh if you pick uh number like two, three is an inverse because 2 + 3 equals 3 + 2 equals zero modulo 5. So, in general, Zn with addition, uh this is of course addition and then taking the remainder modulo n, this is a group.

**2:52:28** · And using this Zn, we can make a new group uh for example, Z 3 product Z 4. Uh this is a Cartesian product. Here, how do we define addition? So, um this forms a group. And we define addition like this, A1 B1 plus A2 B2 equals So, A1 plus A2 uh we take a remainder divided by 3. So, A1 A2 modulo 3.

**2:53:04** · B1 plus B2 modulo 4. So, for example, if you add 1 {comma} 2 with uh 1 {comma} 3 you get 2 {comma} uh 5 modulo 4 equals 1. Another example is 2 {comma} 1 2 {comma} 2 plus uh 2 {comma} 3. This is equal to 1 because 2 plus 2 is 4 and 4 modulo 3 is 1. And 2 plus 3 equals 5 and 5 modulo 4 is 1.

**2:53:44** · So, this becomes 1 {comma} 1 and this is indeed uh again an element of Z3 uh product Z4. So, this addition is well defined here in the set. And since this is associative and there is an element identity element uh which is 0 {comma} 0.

**2:54:01** · And for each every element you pick here, there is an inverse. For example, you pick I don't know 2 {comma} 2 and what is an inverse element of this?

**2:54:11** · 1 {comma} 2 is an inverse element, right? 2 plus 1 modulo 3 equals 0. 2 plus 2 modulo 4 equals 0. So, this forms a group. And in general Zn product Zm is a group. And if you add more groups, for example, I don't know, Z N1 product Z N2 product Z N3 and so on and so on. This also forms a group.

**2:54:39** · And general linear group, remember general linear group?

**2:54:43** · Collection of matrices with um non-zero determinant, so collection of invertible matrices. So, you take a general linear group with multiplication, and this is still a group. Uh because first is multiplication well-defined? Yes, because you pick any two invertible matrices.

**2:55:07** · And you multiply them, the result is also invertible because determinant AB equals determinant A determinant B. And since A and B is in this group, uh determinant A and determinant B uh both is not zero, right? So, this is non-zero, which means that AB is also invertible. So, AB is still in the set, so multiplication here uh in this set is well-defined.

**2:55:34** · And we know that matrix multiplication is associative, and there is an identity element such that this holds, and for each A an inverse uh inverse here here is inverse matrix, right? And every element in here has an inverse matrix because uh literally it's a definition, right?

**2:55:55** · The general linear group, it was the set of um invertible matrices. And similarly, uh special linear group uh with multiplication is a group.

**2:56:09** · And remember uh nth roots of unity?

**2:56:13** · Uh if I define μn as the collection of complex numbers satisfying Z to the n equals 1. And if we take mu n and multiplication, this is still a group. Because first is multiplication well defined?

**2:56:29** · Yes, because if Z1 and Z2 are element of mu n, Z1 Z2 is also an element mu n because if we take this to the nth power, this becomes Z1 to the n Z2 to the n and this is equals to 1. So Z1 and Z2 Z1 Z2 is a element of mu n.

**2:56:55** · And we know that multiplication is associative and that is 1 identity element here. 1 to the power of n equals 1, so 1 is in this set. And for every Z in mu n, is there an inverse element?

**2:57:10** · Yes, because um 1 over Z is still in the set, right? So we can call this a group. When we talk about a group, technically we should specify both the set and the operation. So the honest notation would be something like this, set and the binary operation. But people do not always say them both time. If the operation is obvious, we usually just say the set.

**2:57:38** · For example, if I say R is a group, then you should immediately okay, they probably mean R with addition. Subgroup it's a very similar concept with subspace or subset. It's basically a smaller group sitting inside a larger group. So a subset H of a group G is called subgroup if H itself is a group under the operation of G and we write like this, H G. So some examples of subgroup, Z is a subgroup of Q.

**2:58:12** · Of course, the binary operation here is the addition.

**2:58:16** · Special linear group.

**2:58:20** · with matrix multiplication is subgroup of general linear group with multiplication. Because both are group itself under multiplication and special linear group is a subset of general linear group. Uh, that's why we can call this a subgroup of this group. Uh, another example would be mu 4 is a subgroup of mu 2 because these both are a group under multiplication and mu 4 is a subgroup of mu 2. Now, let's talk about cyclic groups.

**2:58:59** · The idea is very simple. Sometimes an entire group can be generated by just one element. That means if we start from one element and keep applying the given uh, binary operations and again and again so on and so on and eventually we get every element of a group. Uh, when this happens we call the group cyclic.

**2:59:25** · So, a group G is cyclic if it can be generated by a single element. Uh, and we write G equals um, this I don't know what to call this. A and this is all the collection of A to the N.

**2:59:39** · Um, here A to the N does not mean ordinary multiplication. It means applying the given uh, group operation repeatedly N times. So, uh, and A to the N, uh, this means means you apply the uh, binary operation N times. So, some examples of cyclic group, Z is cyclic uh, with generator one and also minus one because like if you pick seven seven is obtained by adding one seven times.

**3:00:13** · Um, another examples, uh, um Zn is also cyclic with generator 1 and -1. Uh however, um Z7 is also a cyclic group.

**3:00:27** · But other than 1 and -1, 3 can be also a generator because 3, uh if you add 3 one times it's 3, uh 3 two times it becomes 6, and you add 3 and it becomes uh 9 and 9 modulo 7 is 2, right?

**3:00:43** · 2 uh 2 + 3 5, 5 + 3 8, which is 1 modulo 7, and 1 + 3 = 4. Uh and 4 + 3 = 7, which is 0. And this is Z7. We got all the elements by just adding up 3. So, 3 is a generator of cyclic group Z7.

**3:01:05** · And μn is a cyclic group with generator 2π i n uh 2π i over n uh because the element of this group uh is a form of e to the 2π i n \* k, okay?

**3:01:26** · So, to understand the group, we need to understand how the elements interact under that operation. One way to do is to make an operation table. For example, let's look at Z3. So, Z3 we have uh three elements, 0, 1, and 2. 0 1 2. And let's make an operation table uh like this.

**3:01:55** · So, here uh the given operation was uh plus and you take the remainder modulo 3. So, 0 + 0 = 0, 0 + 1 1, 0 + 2 2. 1 + 0 1, 1 + 1 2, uh 1 + 2 = 3, but 3 mod 3 = 0, so this is 0.

**3:02:13** · Uh so 2 0 2 + 2 = 4 and 4 mod 3 = 1, okay?

**3:02:19** · Uh So this was a group under uh adding and then you take the remainder mod 3. And on the other hand, let's look at mu 3. Mu 3 was the group of third root of unity and it had three elements, 1 e to the power of 2 pi i over 3 e to the power of 4 pi i over 3. 1 i So let's make an operation table.

**3:02:59** · So this was a group under multiplication, so 1 \* 1 = 1. This is equal to 2 uh e to the 2 pi i over 3 e to the 4 pi i over 3. e to the 4 pi i i over 3 Um e to the 2 pi i, this is equals to 1.

**3:03:23** · e to the 4 pi i over 3 and e to the 6 pi i 3, this is 1 and e to the 8 pi i over 3 and this is equal to e to the 2 pi i over 3. So let's look at this table side by side.

**3:03:43** · Um if we match 0 from Z3 and 1 from mu 3 and 1 and e to the 2 pi i over 3 2 here and e to the 4 pi i over 3. What happens? So we match 0 here and 1. 1 here and e to the 2 pi i over 3. And two here we match with e to the 4 pi i over 3. So, we have zero here, here, and here, here.

**3:04:21** · And here um zero corresponds to one, right?

**3:04:25** · One, one, one, one, one. Oh, and uh there's one more zero here.

**3:04:39** · And one here.

**3:04:44** · One corresponds One corresponds to e to the 2 pi i over 3, so here, here, here, um and here. And lastly, um two here corresponds to e to the 4 pi i over 3. Two here, it's here, here, here, here, and here. We can find e to the 4 pi i over 3 here in the uh right table.

**3:05:19** · So, notice that the same color sets and same relative positions in the two table. So, we have red here, here, and blue, blue, and mint. If you erase all the number and just leave the color, the two tables would be completely same, right? But again, the two group has nothing in common. Uh Z3, it has zero, one, two as an element, and mu3, it even has a complex number as an element.

**3:05:45** · And this was a group under addition, and this was a group under multiplication. So, it's completely different group with completely different element, and completely different binary operations. But it has exactly the same structure.

**3:05:57** · So, the actual names of the elements does not matter in this case. What matters is how the elements combine and interact with each other. If two groups have the same operation structure after relabeling the elements, um they are called isomorphic. So, in this case we call these two groups isomorphic. So, we write Z3 is isomorphic to mu three.

**3:06:26** · Remember the examples we looked at?

**3:06:29** · We saw that Z3 and mu three was a different group, but we saw that they had the same structure. We So, we call them isomorphic. But how did we know? We drew two operations table, compared them, and matched the elements like this. So, we matched zero from Z3 side to one in mu three, and we matched one from Z three with e to the 2 pi i over three, and two with e to the 4 pi i over three.

**3:07:02** · And this And this matching can be viewed as a function. And from this matching or function, we know that these two groups are isomorphic. So, what conditions should this function satisfy?

**3:07:14** · So, um this is called an isomorphism. Isomorphism from a group G to group G prime is a function that goes from G to G prime that satisfies these conditions. First, uh phi should be bijection, meaning that it should be one-to-one correspondence. And second, phi preserves the operation.

**3:07:35** · Uh doing the operations in the original world and then sending the result is the same as sending the elements first and then doing the operations in the new world. So, the function doesn't randomly just match elements. It matches them in a way that respect the operations. The relative positions in the table were all the same. Remember, we we did the coloring.

**3:07:56** · So, an isomorphism is a structure-preserving bijection between groups. And if there exists a isomorphism between two groups, then we say the two groups are isomorphic. So, some examples of isomorphisms. C under addition is isomorphic to R squared.

**3:08:14** · How do you know? How do you know?

**3:08:16** · Because we can find an isomorphism. Phi a plus bi. If I define this phi to be a comma b, this is an isomorphism. Because first, is this function bijection? Is it one-to-one and onto? Yes, it is one-to- is is a bijection. And second, does this preserve the operations? Um so, let's see. Uh phi a1 plus b1i plus a2 plus b2i.

**3:08:48** · So, it's doing the operation first and then sending to R squared, right? And this is equal to phi a1 plus a2 plus b1 plus b2i, right? And by definition, this is a1 plus a2 comma b1 plus b2. And this is the same as a1 comma b1 plus a2 comma b2. And this is equal to phi a1 plus b1i plus phi a2 plus b2i. So, rule number two holds, which means that this preserves the operation.

**3:09:26** · Phi preserves the addition. So, we can call this uh isomorphism, and we know that uh C is isomorphic to R squared.

**3:09:36** · Um another example would be um R under addition is isomorphic to R plus, uh which is uh the positive real numbers under multiplication. This is also a group because we can define phi x = e to the power of x. Uh of course, phi goes from this group to this group. Um because because phi is a bijection and it preserves the operation. Well, why does it preserve the operation?

**3:10:06** · Cuz phi x1 + x2 = e to the x1 + x2, right? And this is equal to e to the x1 e to the x2, which is phi x1 phi x2. So, it satisfies. So, this is a isomorphism. Uh so, we know that these two groups are isomorphic.

**3:10:33** · And lastly, uh Z4 is isomorphic to uh mu4 because there's an isomorphism z phi that goes from Z 4 to mu4 such that phi k = uh i k. And this is an isomorphism. So, we know that these two are isomorphic. Uh in general, uh Zn is isomorphic to mu n.

**3:11:07** · Now that we have learned the idea of isomorphism, we can start thinking in a new way. If two groups are isomorphic, then structurally, they're the same, right? The symbols may be different, the elements may be different, the binary operations may be different, but as groups, they have the same structure.

**3:11:23** · So, naturally, we can ask, can we classify groups up to isomorphism? In other words, can we make a list of possible group structures where we do not distinguish groups that are essentially the same?

**3:11:37** · For general groups, this is extremely difficult, but for finitely generated abelian group, there has a beautiful answer. And this is called the fundamental theorem of finitely generated abelian group. So, for every finitely generated abelian group G, uh we haven't learned this finitely generated abelian group yet, but uh just think of this as um finite abelian group, okay?

**3:11:59** · So, this is isomorphic to a direct product of cyclic groups of the form that looks like this. So, every finitely generated abelian group is isomorphic to a direct product of cyclic group. So, for example, um we know nothing about G. Uh G is a group, and we know that G is abelian. And the order of G is 12.

**3:12:25** · But from this theorem, we can see that But from this theorem, we know that G has the structure of Z4 product Z3, or Z2 product Z2 product Z3. Because every uh finitely generated abelian group has the form of this structure. Now, we learn about cosets.

**3:12:49** · Suppose we have group G and a subgroup H. A coset is what we get when we take the subgroup H and shift it by an element of G. So, um it's a collection of all HAs when H is an element of H and A is a uh fixed uh element of G. So, you take every element of H, do the operation by A on the left, and collect all the result. Um for example, 5Z is is a subgroup of Z.

**3:13:19** · So, what are some cosets of 5Z?

**3:13:22** · If we take A equals 1 and make a coset using 1 and 5Z, this is um the collection of uh 1 6 11 16 blah blah.

**3:13:36** · And how about um 2 + 5 Z?

**3:13:40** · This is 2 7 uh 12 17 22 blah blah. And if we take, I don't know, um 11 11 + 5 Z. This is equal to -4 1 6 11 16 blah blah.

**3:14:01** · But this is the same as this set, right?

**3:14:03** · So, 1 + 5 Z is equal to 11 + 5 Z. And also it's equal to 6 + 5 Z. And we can also take uh uh 21, for example. 21 + 5 Z and blah blah blah.

**3:14:20** · So, the way we represent a coset is not unique. It depends on which representative we choose. So, 1 + 5 Z, we have this one big set, and we can choose one as a representative, and 11 as a representative, 6 as a as a representative, and 21 as a representative.

**3:14:36** · So, coset is usually not a subgroup, but the important thing is that they partition the subgroup. For example, um let's look at all the cosets of 5 Z. So, 1 + 5 Z is this set, 2 + 5 Z, and you also have 3 + 5 Z.

**3:14:52** · Uh which is basically all the natural numbers that has uh remainder 3 when divided modulo 5. So, -2 3 8 13 18 these kinds of numbers. And how about 4 + 5 Z?

**3:15:09** · -1 4 9 14 and 0 + 5 Z. This is just equal to 5 Z, multiples of 5. So, -10 -5 0 5 10 blah blah blah.

**3:15:28** · So, if you see here, notice that uh the cosets of 5Z partition Z, right?

**3:15:35** · Um if you drew a diagram here, 5Z, 5Z + 1, 5Z + 2, 5Z + 4, 5Z + uh 5, which is uh 5Z + 3, okay?

**3:15:58** · Like this. The cosets of 5Z is 5Z, 5Z + 1, 5Z + 2, 5Z + 3, 5Z + 4. They partition uh Z. Um and this happens all the time. For example, if I look at Z8, uh so uh G is Z8, and if I take the subgroup {0, 4}, this is a subgroup. Uh the coset of H, so we have H, and we have 1 + H, right? This is equals to {1, 5}.

**3:16:35** · And we also take two as a representative and make a coset that has two and six as an element, and 3 + H equals {3, 7}. And these four cosets of H partition the original group Z8. Another example, Z12, and uh if we take a coset {0, 4, 8}. H equals {0, 4, 8}.

**3:17:08** · And if we take element um 1, so 1 + H is equal to {1, 5, 9}, and 2 + H is {2, 6, 10}, and finally, you take three as a representative, you get {3, 7 11. So, these four cosets of the subgroup H forms a partition of the original group Z12. Just before we talked about cosets, if H was a subgroup of G and the cosets of H split the group G into disjoint pieces.

**3:17:46** · So, here we define G/N as the set of cosets made by subgroup N. Uh we read this G mod N. So, instead of looking at individual elements of G, we can also look at these larger pieces, which is uh cosets made by a certain subgroup. So, let's slow down a little bit and think about what Z mod 5Z is trying to do. So, Z mod 5Z.

**3:18:12** · So, this is a set of coset made by 5Z, which is 5Z, 5Z + 1. Of course, this 5Z + 1 is same as 5Z + 6, 5Z + 11. Uh it depends on the representative, right?

**3:18:28** · 5Z + 2, 5Z + 3, 5Z + 4. So, instead of treating uh 1 6 11 16 blah blah into different integers, we put them on one box, which is 5Z + 1.

**3:18:46** · In the same way, all integers with the same remainder modulo 5s are grouped into the same box. Just before we talked about cosets, if H is a subgroup of G and the cosets of H split the group G into disjoint pieces. So, here we define G/N as the set of cosets made by subgroup N. And we read this as uh G mod N.

**3:19:10** · So, instead of looking at individual elements of G, we can also look at these larger pieces. So, let's slow down a little and see uh what Z mod 5Z is trying to to So, Z mod 5Z is a set of uh cosets made by 5Z. So, 5Z, 5Z + 1, 5Z + 2, 5Z + 3, 5Z + 4. And we know that these five cosets uh split uh Z.

**3:19:42** · And of course, 5Z + 1 is equal to 5Z + 6 and 5Z Z + 11. It depends on what representative we choose. So, here its elements are not single numbers anymore.

**3:19:54** · So, instead of treating um 1, 6, 11, 16, -4 uh as different integers, we put them into one box and we name that 5Z + 1, right? Uh in the same way, all integers with the same remainder modulo 5 are grouped into the same box. For example, integers with uh 3 modulo 5 are in this box, integers with remainder 4 when divided by 5 are in this element 5Z + 4.

**3:20:21** · So, Z mod 5Z is basically the five remainder classes modulo 5. Now, this should feel very close to Z 5. In Z 5, we also uh only care about the remainders 0, 1, 2, 3, 4, right? So, we want these five cosets to behave like Z 5.

**3:20:46** · Um so, we feel like Z mod 5Z to be a group isomorphic to Z 5. We feel like 5Z is related to 0 and 5Z is 1 with 1, 5Z + with 2, and 5Z + 4 with 4.

**3:21:02** · But, if we want cosets to form a group, we need an operations between cosets, right? Uh to be a group, we need elements and operation. Uh we have elements here, but we never define operations between cosets, right?

**3:21:16** · Um so, how do we define operations between cosets?

**3:21:21** · The most natural idea would be if we have cosets AN and BN, we define the operation by multiplying your representatives. Uh, AB here is the representatives. So, 5Z, um, if we add 5Z plus, I don't know, 5Z plus 2 and 5Z plus 4, we define this operation by applying the operation to your representative of two cosets. So, 2 + 4 and we make a coset, uh, with the new representative. So, 2 + 4 = 1.

**3:22:01** · So, this, uh, equals 1 + 5Z. So, defining on operations between cosets like this, G mod N actually forms a group. And here, uh, Z mod 5Z is isomorphic to Z5. But here, I missed a little detail.

**3:22:20** · Uh, it says normal subgroup here, right?

**3:22:23** · So, what is a normal subgroup? Well, G mod N becomes a group if and only if N is a normal subgroup. But in this lecture, I'm not going to go deeply into what normal subgroup means.

**3:22:36** · Uh, the reason is that most of the examples that we use are actually normal anyway, so we don't have to really care about, uh, a group being normal. Now, let's go back to the idea of isomorphism. An isomorphism was a map between two groups that satisfies two conditions. First, it had to be a bijection. It had to be one-to-one and onto.

**3:22:58** · And second, it had to preserve the group structure, which means that, uh, phi A star B equals phi A star prime, uh, phi B. Now, the question is that what happens if we remove the bijection condition. And that we call it a homomorphism. So, homomorphism is a a map between groups that only preserves the group operation. So, only this formula holds. So, a homomorphism is a map that respects the structure of the group.

**3:23:29** · So, what are some examples of homomorphism? Of course, all isomorphisms are homomorphisms. And uh if we take phi that goes from Z to Z, and define phi n as 2n, this is a homomorphism cuz uh well, it might not be an isomorphism cuz it's not a bijection, but it preserves the group structure cuz phi n1 + n2 = 2n1 + 2n2, and this is 2n1 + 2n2, and this is phi n1 + phi n2.

**3:24:07** · How about if I define phi that goes from general linear group to uh uh without zero. So, this is a multiplicative group. And I'll define phi A as determinant A. This is a homomorphism because phi AB uh of course, A and B is an element of general linear group. Phi AB = uh determinant AB. And because determinant can be splitted like this, determinant A determinant B, this is phi A phi B.

**3:24:53** · So, it is called an homomorphism. Now that you've defined homomorphisms, we can define kernel and image again.

**3:25:01** · This is almost the same idea as we saw in linear transformations. So, for a linear transformation, the kernel was the set of vectors that get sent to zero. For a group homomorphism, the kernel is the set of group elements that get sent to the identity element. So, the collection of G that satisfies 5G = E prime. E prime is a identity element. And the image is the set of all possible outputs.

**3:25:30** · So, nothing special.

**3:25:32** · So, some examples. If I define 5 that goes from Z to C, I'll define 5N as 3N, what is the kernel and image? So, kernel 5 would be the collection of N such that 3N = 0. So, kernel would be just zero vector. And how about the image of 5? Image is the all possible outputs of 3N. So, it's a multiple of 3.

**3:26:08** · Which is 3Z.

**3:26:10** · And how about if I define 5 that goes from R squared to R, and I'll define 5(x,y) as x + y. The kernel would be the collection of (x,y) that satisfies x + y = 0. So, it will be a form of uh 1 and -1. So, x and y has the same absolute value, but different signs. So, A is real number.

**3:26:41** · How about image 5?

**3:26:45** · Actually, image, this can be any real number. If you pick any number, any real number, you can find (x,y) such that x + y equals that real number we picked. So, image 5 equals the set of real numbers.

**3:27:01** · So far, we have studied groups as object by themselves, but very often groups becomes useful because they act as something else. The elements of a group can be thought as a transformation of some set. And this idea is very important when it comes to Galois theories or modular forms. So, let's look at group actions and G set.

**3:27:23** · A set X is called a G set if there is a map, and this map is called a group action, and this map takes one elements through G, one elements from X, and it gives one elements back in X. And it has to satisfy the following. First, E star X should be same as X for all element in X. And second, this formula should hold for all G1, G2, and X.

**3:27:51** · So, some examples.

**3:27:53** · Identify G as the addictive group of integers and X as R. And I will define N star X equals N plus X.

**3:28:08** · First of all, is X a G set?

**3:28:12** · We should check if these two rule holds. First, identity element of this group is zero, right? Zero star X, is it X? Yes, because the definition of star is adding these two. This is equal to X. And second, this is equation holds.

**3:28:36** · Let's see.

**3:28:45** · So, N1 plus N2 star X, is it equal to N1 star G2 star X, so N2 star x. But, yes, this holds because star here is the same as addition, right? And, um, addition, the associative law holds because of uh, so obviously this works. So, we can call x a g set, and this uh, operation particularly is called a group action.

**3:29:20** · Another example, I will look at g uh, real number addictive group, and I will take x as uh, square. And, I will define uh, theta x {comma} y uh, with the matrix multiplication cosine theta minus sine theta sine theta cosine theta x y.

**3:29:47** · This is a very famous group action. If you check these two rules, you can see that this satisfies, which means that we can call x a g set, and this uh, theta function as a group action. Uh, this is actually a transformation of rotating x {comma} y by theta by the origin. So, what does it mean?

**3:30:07** · Uh, for example, I want to rotate the point uh, 2 {comma} 1 by, I don't know, 60°. And, we want to know the coordinates of this uh, rotated point. Uh, then uh, I put theta as 60° in this matrix multiplication. So, if I take uh, theta as 60° uh, cosine 60° equals 1 over 2 minus square root over 2 square root over 2 uh, 1 over 2.

**3:30:42** · And, x equals 2 and y equals 1. So, if I uh, compute the matrix multiplication, it becomes 1 minus square root over 2 square root three plus one over two. So, the new coordinates, the rotated coordinates, will be one minus square root over two, square root two over one over two. So, this is very useful.

**3:31:08** · So, a group action lets us study a group by watching how it moves or transforms elements of another set. And this is very important because many abstract group become much easier to understand when we see what they act on.

**3:31:24** · Now, once you have a group action, there's a very natural question we can ask. If we start from one element X, where can the group move it?

**3:31:32** · In other words, um if we have X, uh of course this is a element of the G set, and we let every element of G act on this X. So, X can be moved around. So, for example, if we take G2 and let G2 act on X, uh it means that we uh do the operations with G2 and X. And this is another element in X, right? So, X can be moved around using elements in G.

**3:32:02** · So, G1, it can be moved around here using GN, this could be moved around here, like G7. This X could be uh moved to another elements in X. So, if we collect all these possible outcomes, these set is called the orbit of X. So, if X is a G set, the orbit of X looks like this. All the possible collection of G star X for all G in G.

**3:32:32** · Uh this means take all group elements G, apply them to X, and collect all points you can reach. So, the orbit is a set of all positions that are reachable from X using the group action. Orbit is not the whole set X in general because it's the only part of X that's connected to X through the action of G. Some elements may be reachable from X, some may not be. Uh without further ado, let's look at some examples.

**3:32:58** · So, here is some group actions examples. Uh this is the examples we just saw. We know that this is a G group and this is a group action.

**3:33:06** · So, this coordinate plane denotes uh squared, which is a G set. So, if we pick any element from this coordinate So, where can this point move under the action of G?

**3:33:21** · So, the group action is shifting X coordinate by N. So, this point uh can be moved to this point.

**3:33:29** · And this point can be also moved to this point if you shift the X coordinate by two. And also, uh we can be moved to these kind of points. Right?

**3:33:41** · So, this infinitely many points uh this point forms a orbit uh that includes this point. And you can pick any point from the coordinate plane, and there is an orbit including that point. So, if we pick this point, this is the orbit that includes this point. Uh we pick this point, and there is an orbit for this point. So, here same color means same orbits. And the orbit can cover the whole set.

**3:34:27** · In other words, the set can be partitioned into orbit. Um if you do this fit infinitely many times, these orbits will fill up the entire coordinate plane, right?

**3:34:39** · And here, if we pick point X {comma} Y, the group action moves this point around the origin, right? So, as theta changes over all real numbers, the points moved around a circle because this point can be moved to this point and also this point and if I take theta as pi over two, this point can move to this point and also this point, this point, and so on. So, these these points lie on a circle like this.

**3:35:08** · So, the orbit that includes this point forms a circle around the center and the origin. And you can pick another point and the orbit that includes this point is also a circle.

**3:35:27** · Um another orbit.

**3:35:33** · If you pick this point, the orbit including the point will be like this. Infinitely many uh circles. So, if you do this infinitely many times, infinite many circles will cover the whole coordinate plane. So, the entire set is partitioned into orbit.

### Rings, Fields, Ideals, and Unique Factorization

**3:36:07** · Now, let's learn another algebraic structure. So far, we have talked about groups. A group is a set of one operation that had identity and inverse for all the elements. But now, we want to define a structure with two binary operation and that is called a ring. So, a ring is a set with two binary operations, so addition and multiplication, satisfying first, R has to be an abelian group under addition.

**3:36:35** · And the second one is about the associativity of the multiplication, and lastly the distributive law should hold. Like I said in the vector space, this addition and multiplication might not be the one that we are familiar of. Although the name is addition and multiplication, they can be defined in a weird way. So, some examples of ring. The most easiest one would be Z.

**3:36:59** · Uh Z is obviously ring, right? Because Z and addition is an abelian group. And we know that uh multiplication Z is is associative and distributive law of course holds. Uh Q is a ring. R is a ring. C is also a ring. Uh some non-obvious examples.

**3:37:26** · Uh the collection of n by n real entries matrices is a ring um because uh yes, it's an addictive abelian group. And in this uh group uh matrix multiplication is associative, and the distributive law also holds. So, this we can call this a ring. Uh and of course, Zn is also a ring.

**3:37:51** · This was a addictive group we saw, right?

**3:37:54** · Um here uh we define multiplication by multiplying and then remainder modulo n. So, for example, Z5, 3 \* 4 uh is 2 because this is 2 modulo 5 12 is 2 modulo 5. So, defining multiplication like this, Zn forms a ring uh because the multiplication is associative and uh the distributive law holds.

**3:38:22** · Uh Rx This was a set of polynomials with real coefficients, and this is also a ring because we know that it's an addictive abelian group. And um the associativity of multiplication holds and the distributive law holds. Uh you can check. Uh however, uh N and the set of natural numbers, this is not a ring. This is not even an addictive abelian group, so this is not a ring.

**3:38:57** · In a ring, we can add elements. So, take any element, for example, A, and we will add uh A to itself again and again. So, A plus A plus A plus A and it goes along.

**3:39:12** · So, what we want to know is that is there some positive integer N uh that adding any element A to itself N times always end up in zero?

**3:39:23** · So, the characteristic of R is the smallest positive integer N such that adding A N times equals zero. And if such a positive integer exist then we say that characteristic R equals N. And if no such positive integer exists, the characteristic is defined to be zero.

**3:39:44** · So, for example, uh in Q or R or Z or C, here we can add elements again and again and never end up in zero, right? You pick one and you add one and it kept uh getting bigger and bigger. Uh so, in this case, the characteristic of these kind of ring is zero.

**3:40:03** · But uh on the other hand, Zn, the characteristic of Zn uh is N because uh let's say, for example, in Z5, you pick any number and you add that five times and it becomes zero. Uh for example, you pick three and you add three five times and this is zero modulo five. Uh this is because 3 \* 5 = 0 mod 5. So, the characteristic of ring Zn = 0.

**3:40:42** · Uh how about the characteristic of Z2 product Z3?

**3:40:50** · Uh this one is tricky. If you take any element, um let's take uh (1, 1). Uh let's add (1, 1) uh by itself. So, uh if you add them two times, it becomes (2, 2), right? Uh it's (0, 2). And you add that three times, I just write this way. If you add it three times, it becomes (3, 3), which is uh (1, 0).

**3:41:23** · If you add it four times, this is uh (0, 1), right?

**3:41:32** · If you add it five times, uh it's (5, 5), and we have to take the remainder, so it's (3, no) (1, 2). And if you add it six times, (1, 1).

**3:41:47** · And this is uh (0, 0). So, finally, we got 0. So, the characteristic of uh Z2 product Z3 is 6 because if we take any element from Z2 product Z3, for example, (a, b), and if we um add it six times, uh this is 6a mod 2 \* 6b mod 3, right?

**3:42:11** · But, 6a mod 2 uh of course is 0, right?

**3:42:14** · And 6b mod 3, because 6b is divisible by 3, this is 0. So, the characteristic of Z2 product Z3, we know that six. Before moving on, let's quickly check three words in ring theory, which is commutative, unity, and unit. First, a ring is commutative if its multiplication is commutative. And a unity or identity is a multiplicative identity element, which is denoted by one.

**3:42:46** · So, some rings may not have a unity. So, technically, the existence of one is not always automatic from the definition of a ring. But, in most examples we deal with, uh the ring does have a unity, so you don't have to care much about the existence of a unity in a ring. And a unit is an element in a ring with unity that has a multiplicative inverse.

**3:43:13** · So, if A is in R, A is called unit unit if there exists B such that AB equals BA equals one. One here is the unity. Uh in this case, B is the inverse of A. Not every element in a ring is a unit.

**3:43:33** · Uh for example, Z, the only units are one and minus one, right?

**3:43:39** · Seven, for example, seven is not a unit unit because that does not exist um integer such that 7A equals one, right?

**3:43:49** · In Q, every number is a unit except for zero. Zero does not have a multiplicative inverse, right?

**3:43:58** · Uh how about Z9?

**3:44:03** · Is five is a unit? It's equivalent to asking, is there a multiplicative inverse to five? Yes, there is. Uh if you pick two, 5 \* 2 = 1 modulo 9. So, five is a unit. But, on the other hand, 3 is not a unit of Z9 because there does not exist any integer such that 3a = 1 modulo 9. This cannot be happening.

**3:44:33** · And before we move on, unit and unity have similar names and concepts, so they are easy to mix up. So, make sure you distinguish between the two.

**3:44:45** · Here's where things get a little bit complicated. The terms on the slides are closely related, so it's easy for them to get tangled up in your head. But, if we separate them carefully, it's not that bad. And in fact, it's pretty important. Um so, this slide is mainly here to understand two special kinds of ring, which is um integral domain and a field.

**3:45:07** · Um we're adding extra conditions to make more refined structures. Before that, we need to know what a zero divisor is. A zero divisor is a nonzero element a for which there exists a nonzero b such that ab = 0 in a ring. Um for example, in Z6, 2 is uh one of the zero divisors because 2 \* uh 3 = 0 here, right? So, 2 is a zero divisor, 3 is a zero divisor.

**3:45:40** · Um 6 in Z8 is also a zero divisor because uh 6 uh multiplied by 4 = 0 in Z8. Uh but, however, uh in Z6, if you pick uh something like 5, 5 is not a zero divisor because uh for an element to satisfy uh 5a = 0 in Z6, a has to be uh divided by 6, which means that a should be 0. So, 5 is not a zero divisor in the ring Z6.

**3:46:16** · And an integral domain is a commutative ring with unity that has no zero divisors. And an integral domain is a commutative ring with unity that has no zero \[clears throat\] divisors. So, what are some examples of integral domain? The most common one would be Z.

**3:46:35** · Z is obviously a commutative ring and has no zero divisors, right? Uh for an integer to satisfy AB equals zero, either A is zero or B is zero, right?

**3:46:46** · So, Z has no zero divisors, which means that Z uh is an integral domain. And a field is one of the most restrictive structures we will see. A field is a commutative ring with unity where every nonzero element is a unit. You can think of a field as a number system where addition, subtraction, multiplication, and divisions are all possible. Except, of course, division you can't do that.

**3:47:13** · So, what are some examples of a field?

**3:47:17** · Q is a field, right? Because Q is a commutative ring uh with every nonzero element is a unit, right? Zero is the only element that does not have a multiplicative multiplicative inverse in Q. Um Similarly, R is also a ring. And C is also a ring. And Z7 is also a ring. Uh this one is kind of uh tricky. Why is Z7 a ring? Uh we have to show that every nonzero element is a unit.

**3:47:49** · For example, uh is one a unit? Meaning that uh it's equivalent to asking, does one have a multiplicative inverse? Yes, because uh one itself is a multiplicative inverse. How about two?

**3:48:03** · Two has multiplicative inverse of four because if we put this two, this becomes one modulo seven.

**3:48:12** · How about three?

**3:48:13** · Uh is there an element such that 3x = 1 modulo seven?

**3:48:20** · Uh yes, because if we take five, 3 \* 5 = 15 and 15 is 1 modulo seven. This is one.

**3:48:30** · And how about uh six?

**3:48:34** · Six itself is the inverse because 6 \* 6 is 36 and 36 is 1 modulo seven. Okay, so every non-zero element in Z7 has a multiplicative inverse, which means that every non-zero element is a unit. And that's why we can call Z7 a field.

**3:48:53** · A finite field is exactly what the name means, a field with finitely many elements. So unlike Q or R or C, which have infinitely many elements, a finite field has only finitely many elements. For example, uh the field we just saw, Z7, Z7 is a finite field because it has only seven elements. Uh it's commutative ring with every non-zero element has a multiplicative inverse.

**3:49:18** · Um the good thing is that the ring theory says that if a field has finitely many elements, then the number of elements should be some power of prime P, uh where P is prime. And the field with P to the N elements is unique up to isomorphism. So structurally, there are only one fields that have uh P to the N elements.

**3:49:43** · So uh that can be fields with, I don't know, two, three, five, eight, uh nine, 11, 16 elements because nine is a product of prime, 16 is also a a power of prime. But there's no finite field uh with say like six elements or 10 elements because this is not a product of a prime. So, finite field with this many element cannot exist.

**3:50:14** · Now, we look at ideals. We defined quotient groups earlier. Remember? That the idea was this. We started with a group. We divided into cosets.

**3:50:25** · And we treat those cosets as elements of a new group, right? Now, we want to do the same thing similar for rings. But, to make that work, on the group side, we needed a special conditions on the subgroup. The condition was called normality. We did not go deeply into normal subgroups, but but anyway, we want to define a quotient like objects for ring, which will be later be called as a factor ring or a quotient ring.

**3:50:53** · But, again, we cannot just take any random subset. We need a special kind of subset that's compatible with ring operations. And that special kind of object is called an ideal here. So, an additive subgroup N of a ring R satisfying these properties saying that AN is again a subset of N and NB is also a subset of N for any AB and R. This is called an ideal.

**3:51:24** · And an ideal is called prime if AB in N means either A in N or B an element of N. So, these kind of ideals are called prime ideals. Let's look at some examples of ideals. First, if I take ring R as Z and the additive subgroup 6Z, 6Z is an ideal of Z. Because if we take any element from Z. So, A is any integer.

**3:52:00** · And if we multiply A to the left side or the right side of 6Z, this set is a subset of 6Z. This is because if we take any multiple of six and you multiply it by any integer, and that result is also a multiple of six. This is obvious. So, 6Z can be called as a ring of Z. And another example would be I'll take ring R as RX.

**3:52:35** · And N will be the ideal generated by X squared plus one. So, the multiples of factor X squared plus one is in the set. For example, X squared plus one X cubed plus 4X plus one. These kinds of polynomials are in the set.

**3:52:55** · So, is this an ideal? Yes, because if you take any polynomial and you multiply to the multiple of X squared plus one and it's still a multiple of X squared plus one. So, this is a ideal ideal of RX. However, if you take R as Z squared and if I take N as A {comma} A where A is Z.

**3:53:25** · This is an addictive subgroup of R, right? But this is not an ideal because um A plus A plus any element of R. For example, one {comma} two. This becomes A plus one, A plus two, right? This is not a element of N, right? So, this is not an ideal of R. And now some examples of prime ideal.

**3:53:54** · 5Z is an ideal of Z, right? Is it a prime ideal?

**3:54:06** · Yes, because if AB is in 5Z, A is either in 5Z or B is either in 5Z because if AB is a multiple of 5, either A is multiple of 5 or B is multiple of 5, right?

**3:54:24** · But um if you change this 5 to 6, 6Z is an ideal of Z, right? But 6Z is not a prime ideal of Z because uh for example, 12 is a multiple of 6, right?

**3:54:39** · And 12 is 12 is 3 \* 4. But 3 is not a multiple of 6 and 4 is not a multiple of 6, but 12 is a multiple of 6. So, 6Z is not a prime ideal of Z.

**3:54:56** · Now we can finally define a factor ring or also called as a quotient ring. The idea is very similar to what we did with quotient groups. For quotient groups, we took cosets and we treated those cosets as an element of a new group. Here we do the same thing, but now uh in different settings of a ring.

**3:55:14** · So, if I is an ideal of a ring R, we can form the factor ring R mod I. And its elements are of course the additive cosets A + I for I A in R, and the operations are defined as this. So, we add the representatives A + B when we add two cosets here. And when we uh multiply two cosets, it's defined as the new cosets made by uh the multiplying the representatives.

**3:55:43** · For quotient groups, we only needed to define one group operations for quotient rings, we need both addition and multiplication. And this is why I had to be an ideal. The ideal condition is what makes multiplication between cosets well-defined. Some examples of factor rings, uh for prime number P, Z mod PZ is a ring. So, for example, Z mod 7Z, here uh 1 + 6Z uh + 5 + 6Z is equal to 1 + 5 = 6.

**3:56:18** · Oh, it's 7Z.

**3:56:25** · So, 1 + 5 = 6, right? So, this is 6 + 7Z. And the multiplication, for example, 2 + 7Z multiplied by uh 4 + 7Z is you multiply the representatives. 2 \* 4 = 8, and 8 mod 7 = 1. So, it's 1 + 7Z.

**3:56:49** · And um if we take RX, and we take a quotient by the ideal generated by X squared + 1, this is also a ring. And the element would look something like uh X + 7 plus ideal X squared + 1. And actually, uh it is isomorphic to C, which is isomorphic to R squared. Uh we will not prove this, but uh fun fact. We've already seen polynomial rings a few times. For examples, RX is a ring.

**3:57:24** · QX is also a ring. And even CX can be a ring. Um in CX, um the elements are like 1 + I X cubed + X squared uh - 7I. It looks like this.

**3:57:38** · Okay.

**3:57:39** · So, now we are just making the idea explicit. So, the element in FX when F is a field looks like polynomials A0 + A1X + A2X ^ 2 + AN X to the N. Where the A's here are the coefficients of X is a element of X.

**3:58:04** · So, for example, this example here, this is a element of CX. And uh if I take this polynomial square root 7 + 5 X ^ 3 + 11 X to the 17, this is a element of RX, but this is not a element of QX because you have square root 7 here. So, we can add polynomials, subtract polynomials, and multiply polynomials, and we can still get polynomials with coefficients in half. That's why this is a ring.

**3:58:41** · And we can define the irreducibility of a polynomial. A polynomial is said to be irreducible over F if it cannot be factored into two lower degree non-constant polynomial in FX, and it's reducible if it's otherwise. So, for example, X ^ 2 - 4X + 3 uh FX, is this polynomial reducible or irreducible?

**3:59:10** · Uh this can be factored into lower degree non-constant polynomial, right? X 1 X - 3. And this polynomial is also a member of RX. So, this is irreducible over the field R.

**3:59:27** · Uh however, if I take GX X X ^ 2 + 1, is it irreducible or reducible?

**3:59:36** · Um this is first of all, this is irreducible over R, right? Because it cannot be factored into a lower degree polynomials. However, in C, it's reducible because this can be factored into X + I X - I. So, it depends on what field we are looking at.

**3:59:56** · So, we already know what divisibility means in integers, right? For example, 4 divides 24 and uh 51 divides 133, something like this. So, now we want to extend this idea from integers to more general rings. So, let R be a commutative ring and for AB elements in R, we write B bar A if there exists C in R such that A equals BC.

**4:00:24** · So, it's kind of like a generalization of the divisibility, okay? So, for examples, um X - 1 divides X squared - 1 in RX because there exists X + 1 such that the product of X + 1 and X - 1 equals \[clears throat\] X squared - 1. Okay? So, divisibility is not only over an integers.

**4:00:51** · Uh and in Z 7, surprisingly, 3 divides 4 because 3 \* 6 = 4 modulo 7. There exists 6 such that uh the product of 3 and 6 is equal to 4 modulo 7.

**4:01:13** · And let's Now, let's define another related word, which is associates. Two element AB in R associates if AB equals BU for some unit U. Uh remember unit?

**4:01:24** · Unit was the element that had multiplicative inverse, right?

**4:01:28** · And AB here, if they associate, they're considered equivalent in terms of divisibility.

**4:01:34** · Uh so, for example, in Z, 3 and -3 associates because 3 = -1 \* -3 and -1 was a unit on Z, right?

**4:01:48** · And in RX, the nonzero real constants are unit, right? So, x ^ 2 - 1 associates with I don't know uh 1/7 x ^ 2 + 1/7. And also, x ^ 2 + x + 1 associates with 2x ^ 2 + 2x + 1. These two associates.

**4:02:15** · So, we are still trying to generalize family divisibility ideas from integers to more general rings. In the integers, we know what prime numbers are. For example, like 2, 3, 5, 7, 11, they're they're prime numbers. But now, we're working in a more general ring or uh in an integral domain. So, we need to define carefully what it means for an element of D to behave like prime numbers. And there are two related notions here.

**4:02:43** · Uh number one, uh first of all, we're looking at D, which is an integral domain. A nonzero nonunit element P is irreducible if any factorization P = AB implies that either A or B is a unit. This definition is very similar to what I've seen at uh the definition of prime ideal. And second, a nonzero nonunit P is prime if P dividing AB implies P dividing A or P dividing B.

**4:03:17** · Uh so, for examples, in RX, let's look at polynomial x ^ 2 + 1.

**4:03:25** · Is x ^ 2 + 1 uh irreducible? Yes, it's irreducible because if you find a factorization x squared plus one in rx, um it's uh it's it's You can only find um these kind of factorizations with unit. This is a unit, right? And also, um this is a unit. So, we can say that fx equals x squared plus one is irreducible in rx.

**4:03:53** · Uh and is x squared one And is x squared plus one prime?

**4:04:00** · Um yes, it's prime because if x squared plus one divides some polynomial gx hx, this means that x squared plus one either divides gx or x squared plus one divides hx cuz x squared plus one cannot be uh divided into parts, right?

**4:04:24** · Another examples.

**4:04:26** · Uh ordinary prime numbers, 2 3 5 7 blah blah Are these numbers irreducible in z?

**4:04:35** · Yes, because uh let's say you pick seven and try to factorize seven. You can factorize like this. This is the only way. And one and minus one is a unit. Uh that's why seven is irreducible.

**4:04:49** · And is seven prime?

**4:04:52** · Yes, because if seven divides uh some product of an integer, uh either seven divides a or seven divides b. So, we can call seven prime here.

**4:05:05** · But these two concepts are not always the same. Let's take a look at this ring. Z uh root 5i and the definition of this ring is the linear combination of one and root 5i, which is a plus b square root 5i, where A and B are integers, okay?

**4:05:25** · And then we will look at element two from this ring. First of all, two is irreducible in this ring um because if you factor out if you try to factorize two, the only way is 2 \* 1 or uh -1 \* -2 and 2 and -1 is a unit here.

**4:05:44** · But but is two prime here?

**4:05:50** · Uh it's actually not because two divides six, right? And six is factorized into 1 + square root 5 I, 1 - square root 5 I, and two divides neither of them. So, two is not a prime in this ring. So, UFDs, an integral domain Now we're going to be looking at UFDs.

**4:06:16** · An integral domain D is a unique factorization domain or UFD if every nonzero non-unit element has a unique factorization into irreducible elements up to orders and units.

**4:06:30** · Um first of all, what does it mean by up to order and units here?

**4:06:35** · Um for example, uh let's say we factorize 24. \[clears throat\] Uh we could write two two two three and we can even write um I don't know, three -3 -2 two and two. So, up to orders and units means that in this kind of situations, we treat these two factorizations the same because two and -2 are associates and the factors only differs by units and by orders, so we uh treat these the same.

**4:07:08** · So, anyways, uh what are some examples of unique factorization domain?

**4:07:13** · The most uh famous one is Z. Z, you can factorize any integers and you have a unique factorization. For example, uh 1207 is factorized by 17 \* 21, and this is the only way, right? So, Z is a unique factorization domain. And QX QX is a unique factorization domain. RX is also a unique factorization domain. Uh as well as CX.

**4:07:47** · However, um Z square root 5i this is not a unique factorization domain. Because here, 6 is 2 \* 3, but this is also 1 + square root 3 i 1 - square root i. These two are different uh factorizations method. So, uh this is uh we can't call this a unique factorization domain. Now, we're finally going to prove the lemma we used when we prove the case n equals 3 of Fermat's Last Theorem.

**4:08:20** · We are going to look at the set Z omega. This is defined as the set of a + b omega where a and b are integers. And omega here is -1 + root 3i over 2. So, omega squared + omega + 1 = 0. So, this special set is called the Eisenstein integers. And the important fact is that is this is a unique factorization domain. So, here the factorization is unique.

**4:08:54** · Um now, I want to introduce a function called the norm. You can think of it as a way to measure the size of an element in this ring. Or very roughly, you can think of it as a generalized version of an absolute value. So, how do I define norm here?

**4:09:09** · Norm of a + b omega is defined as I will define as a squared minus ab plus b squared. And one good thing about norm is that norm alpha beta is norm alpha and beta. Um it means that if a divides b, uh it means that b equals some at for some t, right? So, norm b equals norm a norm t.

**4:09:42** · This means that if a divides b, norm a divides norm b. And since this is an integer, uh this is a divisibility uh in normal integers, right? So, um we have the property that if a divides b, norm a integer divides norm b.

**4:10:07** · So, knowing these, let's prove this lemma. First, we are going to factorize this. Uh we have s cubed equals p squared plus three q squared, right?

**4:10:18** · This is p plus square root i q p minus square root three i q. Now, our goal here is to show that these two factors are coprime. So, I'll put uh d I will denote d as the common divisor of these two. Uh it's not uh note that Keep in mind that it's not the greatest common divisor. It's just a a common divisor of these two.

**4:10:49** · So, if d divides both these two factors, d also divides two p. And d also divides the difference, which is two square root three i q, right?

**4:11:01** · And notice that any common divisor that does not come from two root three i would have to divide both p and q which is impossible by the primitive condition. Therefore, the only possible obstructions comes from the factor 2 square root 3 i. So, in order for us to show that these two factors are coprime, we just have to show that d is impossible at 2 square root 3 i.

**4:11:29** · And actually, we will split this problem and we will show that d equals 2 is impossible and d equals square root 3 i is impossible. Okay? And particularly, the square root 3 i equals 2 omega plus 1, right?

**4:11:47** · And 2 omega plus 1 equals omega minus omega squared because here omega squared plus omega plus 1 equals 0, right? And this is equal to omega 1 minus omega. But omega here, this is a unit because if you compute the norm here, this is 1.

**4:12:05** · So, we can just show that d equals 1 minus w is impossible. So, in conclusion, for order for us to show that these two factors are coprime, we show that d equals 2 is impossible and d equals 1 minus omega is impossible. So, first, if d equals 2, 2 divides p plus square root 3 i q, right? And square root i is equal to 2 omega plus 1.

**4:12:33** · So, 2 omega plus 1 q and this is equals to p plus q plus 2 q omega. And since 2 q omega is divisible by 2, p plus q is divided by q. So, p and q has same parity. But since p and q is coprime, we know that p and q is odd. So, um p squared plus 3 q squared equals s cubed. And here, we'll examine both sides by modulo 8.

**4:13:05** · And since the square of odd number is 1 modulo 8, the left-hand side, we know that's 4 modulo 8. Uh however, uh no cube is 4 modulo 8, right? Because 4 modulo 8 means that there that cube number is even. Uh and if you take a cube of every even number, uh it's a multiple of 8, so uh this is impossible, which is a contradiction. So, d being 2 is impossible.

**4:13:34** · And second case, uh we look at the case where d equals 1 minus omega. So, 1 minus omega uh must divide p plus square root i q. And this is equals to 2 q omega plus p plus q. And here we will use these properties, and you will uh look at the uh norm value.

**4:13:57** · Norm of 1 minus omega is uh 3, right?

**4:14:01** · So, 3 divides the norm of this is 2 q squared plus p plus q squared minus 2 q uh times p plus q.

**4:14:15** · And this is uh p squared and uh uh Is it Is it p plus 3 squared?

**4:14:26** · Yes, I think it's right. Uh since this is p plus 3 squared, p squared is divisible by 3, so p uh can be written in 3 p prime by some integer p prime. Uh so, we put this to this equation.

**4:14:42** · Uh since p is a multiple of 3, the right-hand side is a multiple of 3, so s is a multiple of 3. So, we put s s uh uh 3 s prime. So, we get 27 S prime cubed equals uh 9 P's prime squared plus 3 Q squared.

**4:15:07** · And if we divide both sides by 3, we have 9 S prime cubed equals 3 P prime squared plus Q squared. So, Q is a multiple of 3, but that's is a contradiction because P and Q has to be coprime, right? So, D B 1 - omega is also impossible, which means that these two are coprime.

**4:15:30** · And since the product of coprime factor is a perfect cube, and this is a unique factorization domain, these two factors should itself be a perfect cube.

**4:15:44** · So, I can put P plus root 3 I Q as some U plus square root I V cubed for some coprime U and V. And if you uh expand this, you have U cubed plus 3 U squared root 3 I V minus 9 U V squared minus 3 root 3 I V squared.

**4:16:19** · And this is U U squared minus 9 V squared plus 3 square root 3 I V U squared minus V squared. And if you compare both sides, you should know that P equals this and Q equals if you divide root 3 I, Q equals this. So, we prove dilemma.

### Field Extensions and Galois Theory

**4:16:53** · We have already seen that fields can sit inside larger fields, right? For example, Q is an R and R is in C and both are fields. So in this situation we say that the larger field is an extension field of the smaller field. And we often write it like this E / F.

**4:17:12** · This does not mean quotient, this means that F is a subfield of E. Uh in other words, E is an extension field of F. So we write something like uh Q is a subfield of R and C is an extension field of R, something like this. Now, there's one important number attached to a field extension and that is called a degree of a extension and we write it as um this. Uh E to dot F.

**4:17:45** · And this is defined to be the dimension of E as a vector space over V. So um what does that mean?

**4:17:53** · So for example, C C can be viewed as a vector space over R. Uh if you take any complex number, it's a form of A + Bi, right? And we know that A and B is uh real numbers. Uh so here it's like uh the basis is uh the these the set one and I and the dimension is two.

**4:18:25** · So the degree of this extension the degree is two here because the dimension of the vector space C uh defined over R is two.

**4:18:42** · Another example is the degree of the field extension that looks like this. Uh this Q parenthesis uh root 2 is actually the smallest field by uh putting root 2 into the rational number set, but you can just take it as like this, A + B root 2, where A and B are rational numbers. Uh in this situation, if you view Q root 2 as a vector space over Q, the dimension is 2, right?

**4:19:15** · Because the basis of this vector space is 1 and root 2. So, the degree of this field extension is 2.

**4:19:25** · Then how about this field extension, Q root 2 root 3 over Q? So, this is the smallest field we get when we put root 2 and root 3 into Q. So, um it looks like this, A + B root 2 + C root 3. We also have root 6, right? If you multiply these two, + D root 6, where A, B, C, D's are all rational numbers.

**4:19:52** · So, here, the basis of the vector space is 1, root 2, root 3, root 6, and the dimension is 4. So, the degree of this field extension uh is 4. Now, we look at algebraic and algebraically closed field. We are looking at field extension E over F. So, F is a subfield of F, and E E is a field extension of F.

**4:20:20** · An element alpha in E is called algebraic over F if it is a root of some non-zero polynomial who has coefficients in F.

**4:20:29** · So, some examples, uh is root 2 algebraic over Q?

**4:20:37** · Yes, it's algebraic over Q, because you can find a rational coefficients polynomial, x squared minus two.

**4:20:46** · And this has solution of square root two, right?

**4:20:51** · So, root two is is algebraic. So, root two is algebraic over Q.

**4:20:58** · Uh then how about pi?

**4:21:00** · Is it algebraic over Q?

**4:21:03** · Um it's not algebraic over Q because you cannot find any rational coefficients polynomial that has a pi as roots, right? However, it is algebraic over R because you can find uh easily find polynomial x minus pi. This is in RX and this has pi as roots, right?

**4:21:22** · So, pi is algebraic over R and it's not algebraic over Q.

**4:21:27** · Um another examples, um 1 + square root 5 over 2. Is it algebraic over R? Yes, of course it's algebraic over R, right?

**4:21:36** · Then is it algebraic over Q? Uh yes, it's algebraic over Q because we can find polynomials uh x squared minus x plus one uh in QX and this has uh this number as roots, right? So, this is algebraic over Q. And the extension E over F is called algebraic if every element of E is algebraic over F.

**4:22:01** · So, for example, R over Q is not algebraic because uh we can find E and pi or I don't know uh log two in R uh such that they're not algebraic over Q. So, we can't call this extension algebraic.

**4:22:17** · However, C over R is algebraic, right? Because you can find any numbers in complex numbers and there is a real coefficients polynomial that uh has those number we picked as roots, right?

**4:22:32** · And a field K is called algebraically closed it every non-constant polynomial in KX has a root in K. For examples, um Q or R, uh they're ring, but they're not algebraically closed because if you look at the polynomial X squared plus 1, this has coefficients in real number set or rational number set, right? But this doesn't have roots in them. So this uh fields are not algebraically closed.

**4:23:01** · However, C, C is algebraically closed because if you pick any uh complex number uh coefficients polynomial, like 1 plus X X to the fifth plus a square root 7 X 4 minus 7, and no matter how weird you make it, uh if it has a coefficients in complex numbers, this has a root in complex number. So C, uh we call it algebraically closed.

**4:23:31** · So overall, algebraic over F is about whether an element satisfies a polynomial equation over F. And algebraically closed is about whether field already contains roots of all non-constants polynomials over itself.

**4:23:46** · Ever seen those satisfying videos on YouTube, like perfectly cutting something, filling every gap, or organizing everything into the exactly right place? An algebraic closure is kind of like that, but for solving polynomial equations. A field may not contain all the roots of the polynomials. For example, in R, uh we can pick X squared plus 1 from RX, but the this polynomial does not have any roots in R. So what do we do? We move on to a larger field. We go to C.

**4:24:16** · And we have roots plus or minus I once you move to C. And once we move to C, something very nice happens. Every non-constant polynomial with complex coefficients has a root in C. Like I've said, we can make any polynomial with coefficients in C. For example, I X to the 7 plus X to the 6 plus square root 34 minus 2 I X plus 197 equals 0. This random equation has root in C.

**4:24:50** · So, in this case we call C an algebraic closure of F. So, what is an algebraic closure? An extension field F bar of F is called an algebraic closure of F if number one, the associated field extension is algebraic, meaning that you pick any element in the F bar and you have a F coefficient polynomial that has that number as a root. And second, F bar is algebraically closed. It means that every polynomial has a root in F bar.

**4:25:18** · And the really nice thing is that the existence of an algebraic closure is guaranteed. So, every field has an algebraic closure.

**4:25:25** · So, what is the algebraic closure of R?

**4:25:28** · Algebraic closure of R is C.

**4:25:32** · Now, let's think about the algebraic closure of Q. What is the algebraic closure of Q?

**4:25:38** · For example, we know that square root 2 or 1 plus I or minus root 34 plus 2 I are elements of Q bar. But E or pi or sin 1, these kind of number are not elements of Q bar. So, the algebraic closure of Q is somehow a little different from R or C. And this field Q bar will be very important soon.

**4:26:10** · Now, we are taking our first step towards the Galois theory. The basic idea of Galois theory is to study how the roots of equations can be moved around. Uh suppose we start with a polynomial with rational coefficients. For example, X squared minus 2 equals 0. This polynomial uh has no roots in Q.

**4:26:29** · So, we move on to a larger field. So, we move from Q to uh we can move to R or uh we can also move to uh Q square root 2. In this case, I'll take the Q square root 2. And once we move to Q root 2, uh we have two roots, plus or minus square root 2.

**4:26:47** · But from the point of Q, uh we cannot distinguish plus root 2 and minus root 2. Why? Because uh it satisfies both the same equation. So, you might ask, if you can't distinguish them, can we just like mix them up? Can we transform the larger field in a way that keeps the base field fixed, but moves the algebraic elements above it? So, let E over F be field extension. A field automorphism fixing F is an isomorphism that goes from E to E such that uh sigma A equals A for all A in F.

**4:27:19** · Um and the set of all such automorphism, if you collect all those uh automorphism, uh it forms a group and we denote by this automorphism E over F.

**4:27:30** · For example, um if you think about Q root 2, we can define phi A plus B root 2 as A minus B root 2. And this is a example of uh automorphism of this associated field extension. So, this phi is an element of this group. Uh why?

**4:27:50** · Because this phi fix uh any rational numbers. Yes, because phi A equals A if you put B equals 0. And this is a homomorphism, you can test it out, uh and it's an automorphism.

**4:28:03** · So, in this field extension, we extend from Q to Q root 2, right?

**4:28:11** · Uh what does what does this phi do? This phi fixes every element in this base field Q, while moving around the other elements outside of Q. But not any map can be a field automorphism. For example, let's look again at this field extension. So, we are looking at the extension Q root 2 over Q.

**4:28:34** · So, we will pick um one sigma from this automorphism group. Uh so, sigma a + b root 2, of course, a b are rational numbers here, equals sigma a + sigma b root 2. Because sigma is an automorphism, it means that it preserves the structure. It's also a homomorphism.

**4:28:56** · And uh sigma b root 2 equals sigma b sigma root 2 cuz it has to uh preserve the multiplication, uh right?

**4:29:07** · And sigma a and sigma b equals a + b. Why? Because a and b are rational numbers, and uh sigma has to fix all rational numbers. So, this is a + b sigma root 2. And what is sigma root 2? Let's think about sigma 2. Sigma 2 equals 2.

**4:29:25** · And 2 equals square root 2 squared. So, this is sigma square root squared. So, the only possible value of sigma root 2, it can only be uh root 2 or minus root 2. So, we know that there are only two elements on this uh automorphism group. Number one, uh the map that sends uh let's say phi one that sends a + b root 2 + a + b root 2. This is indeed a uh identity map.

**4:29:55** · And phi two, uh we send a + b root 2 to a minus b root 2.

**4:30:06** · Some other examples, if we take E as Q root 2 root 3. Again, this is the smallest field by uh putting root 2 and root 3 into the rational number set. and this was the form of A plus B root 2 plus C root 3 plus D root 6 where A, B, C, D are rational numbers. So, phi A plus B root 2 plus C root 3 plus D root 6.

**4:30:32** · If I define phi to be something like uh A minus B root 2 plus C root 3 minus D root 6, phi is a field automorphism of this field extension. Another example, if I take E as Q I, uh this is the collection of the form A plus Bi where A, B are rational numbers.

**4:30:58** · If I look at field extension that looks like this, and we look at the field automorphism of this field extension. So, um let's take phi from this group, and and if I define phi to be the map sending A plus Bi to A minus Bi, this is an element of this automorphism group because uh it fixes Q, right? If you uh put uh B equals 0, phi A equals A, and this is a field automorphism.

**4:31:26** · So, uh phi is an element of uh the collection of field automorphism of these associated field extension. We just defined automorphism E over F, and this was the set of all field automorphisms that goes from E to E that fix every element of the base field F. Now, when the extension EF is a Galois extension, um its Galois group we define as the automorphism of E over F.

**4:32:00** · So, we call it a Galois group of the field extension E over F and write it like this, Gal. Uh I'm not going to go deeply into the definition of Galois extension here. Uh roughly speaking, it's a field extension where the automorphisms are rich enough to capture the structures of the extensions properly. But for our purpose, the technical definition is not the main point cuz we're not studying the Galois theory of of its own sake.

**4:32:24** · The reason we are introducing this Galois group is that very soon we'll focus on one particular Galois group. And now we introduce the absolute Galois group. For arithmetic over Q, the most important Galois group looks like this.

**4:32:39** · This field extension Q to Q bar and GQ we define by the Galois group of this associated field extension. So, what was Q bar? Remember, this was the algebraic closure of Q and it had numbers like 1 + I, 3 + 2i, root 7, root 21 minus 6i. It had numbers like this, but it didn't have number like pi or e or sine 1, these kind of numbers.

**4:33:10** · So, this is a very interesting and complicated set. For example, if you take a look at this field extension, we were looking at a very small one extension, right? This this only had two possible automorphisms, right? But we are looking at algebraic numbers over Q at the same time. So, this group this group contains information from every finite Galois extension of Q. It's not a small group that we can just list by hand like this. So, it's a huge, subtle, and extremely rich group.

**4:33:40** · In modern number theory, this GQ absolute Galois group is one of the most central objects. We will not try to understand the full structure directly, but this group will keep appearing from now on. Now introduce a new structure called a module. So, what is a module? Let R be a ring and a R module is an abelian additive group together with an operations of scalar multiplication that satisfies these eight rules.

**4:34:07** · Um and because we know that M is a addictive abelian group, there are things that I want to write explicitly. First, the commutativity of addition. And associativity also holds. And because this is a group, identity element exists. Identity element exists in M such that you add any element you get the same element back. And for every X, there exists minus X minus X such that if you add together it becomes zero.

**4:34:48** · So, these rules At this point, this these eight rules should sound very familiar because these rules are almost exactly the same kind of rules we saw for vector spaces. So, what's the difference? The difference is the scalars. In a vector space, the scalars came from a field. So, we looked at complex number vector spaces. We looked at vector spaces over R. But here, R is a ring. So, in a module, the scalars come from a ring. So, a module is basically like a vector space but with scalars from a ring instead of a field.

**4:35:20** · So, some examples of modules. Z, this is a Z module. Of course, Z cannot be called a Z vector space because Z is not a field. But since Z is a ring, we can call Z a Z module. Zn is also Z module. Z mod nZ is also Z module. And Q is a Z module. R is a Z module. And of course, vector space V this is an F module.

**4:36:02** · And FX This is also F module. And R this is a R module. So a simple comparison between modules and vector spaces. The only difference in the definition of module compared to a vector spaces is uh where the scalars come from. For a module the scalars came from a ring and for a vector space scalars came from a field. So therefore every vector space is a module over a field.

**4:36:33** · And one important property is that module does not necessarily have a basis. Uh for example, Q was a Z module. And also R was a Z module.

**4:36:50** · But like how are we going to find basis for Q and R? Uh we can't find basis for Q and R if uh it's a Z module, right? So some modules does not have a basis, but there are modules that have a basis and we call those uh modules with basis as a free module. So some examples of free modules would be ZN. ZN is a Z module. And we can find a basis.

**4:37:26** · Uh this would be a basis of ZN. So uh ZN is a free module.

### Galois Representations, Ramification, and Frobenius

**4:37:32** · The absolute Galois group was too large and complicated for us to understand directly. It's not like uh Gal Q root 2 over Q. It's not like this true and we could just list the elements, see what they do. There's only two elements in it. So if we try to stare at the whole group directly, it's almost impossible to get a clear picture. So instead we do something more practical. We let G act on a more concrete object and we see what happens. You can see of this as taking a shadow of a huge object.

**4:38:02** · The original object is too complicated to see directly, but if it casts a shadow onto something more manageable, then we can study the shadow. In this case, the manageable object is usually a module. So, let M be R module. A Galois representation is a homomorphism that takes one element from the absolute Galois group and sends this to a automorphism group of M.

**4:38:27** · This means that for every element sigma in G, we assign an R module automorphism. So, rho is an automorphism. So, we send sigma to rho. So, sigma itself originally acts on algebraic numbers, right? Because sigma was an element of absolute Galois group. But, through the representation, we have sigma act on module M and sigma goes to rho and rho is a element of this automorphism group.

**4:38:54** · Um that's why it's so useful. We're translating the action of the huge group, the absolute Galois group, into automorphisms of a more concrete algebraic object. And if M is free of rank two, meaning that the basis of M equals two, then after choosing a basis, this happens.

**4:39:12** · This is because if M is free of rank two, this means that M is isomorphic to R squared, right? So, GQ goes to automorphism and this is isomorphic to automorphism R squared. And what's this? This is isomorphic to general linear group.

**4:39:37** · This is the point where the absolute Galois action becomes useful because this absolute Galois group, this is so hard and complicated to examine, but this Galois representation transform one element from GQ to a matrix that we well know. So, that is the basic idea of Galois representation.

**4:39:57** · For this slide, we do not need to spend much time. I just want you to know that there is a notion of isomorphic Galois representation. We will see this kind of language later, but we're not going to use the definition in any serious way right now. So, you can think of this slide as a piece of terminology. Just as matrices representing linear transformations can change when you change the basis, Galois representation can also be considered the same up to an appropriate change of basis. Uh from now, I'll just read the definition and we'll move on. So, two Galois representation row and row two are said to be isomorphic. Uh we write like this.

**4:40:33** · If there exists an invertible matrices P such that uh this holds. So, this is very similar to uh what we defined for a similar matrices. And I just want to introduce one more word that will appear later, and that is irreducible Galois representation. A Galois representation is called irreducible if it cannot be broken into a smaller representation acting on a proper subspace.

**4:40:55** · More precisely, a representation is irreducible if that if the vector space V contains no non-trivial subspaces that are stable under the action of all transformation in the image of V. So, the word irreducible here means that the representation cannot be decomposed into a smaller stable piece.

**4:41:18** · Um you don't need to digest this perfectly, and I do not expect you to just uh you don't you just need to know that we can define irreducibility of a Galois representation. For now, that's all we need. And later we could when we talk about uh Serre's conjecture and Rubet's theorem, the word irreducible will appear as one of the required condition, and that's why I'm introducing this right now.

**4:41:39** · From here, we need to introduce some slightly different ideas because we want to talk about uh something called a ramification. These idea will be used later, but we will not use them too deeply. So, if this part feels hard, do not get stuck on every detail. For now, it's enough to know that the rough picture in mind. Um in field extension of our representation, we can ask what happens at each prime.

**4:42:02** · If a prime is unramified, uh it means that uh it's a good case. It behaves cleanly. Uh but if a prime is ramified, then it's a bad case. Something more complicated is happening here, and we don't want ramification to be happening. I will only give a very shallow definition and will not go much deeper than that. Just uh just try to keep in mind that ramification is about detecting which primes behaves badly.

**4:42:27** · In the ordinary integers, uh prime numbers are the basic building blocks. For example, if you take any number, for example, 12 = 2² \* 3. Uh but when we move from a Q to a larger field K, the ordinary ration primes, or the prime that we are familiar with, 2 3 5 7, can behave in new ways. So, let K over Q be a field extension, and let OK be its ring of integers.

**4:42:55** · Uh this ring of integers this is a set of alphas that satisfies a monic polynomial uh with integer coefficients. You can think of OK as the analog of the inside number field K. Now, take a rational number or just a just prime number P, and inside OK, we'll look at the ideal POK. This ideal may no longer remain prime.

**4:43:27** · Instead, it factors into prime ideals in OK, uh like this. Here, PI to PJ are the prime ideals of OK, and the exponent EI we call the ramification index. So, the rational prime P may split into several prime ideals, and some of them may appear with multiplicity. For example, if P of K factors into something like P1 P2 cubed P3 uh squared blah blah blah, we have multiplicity here. The exponent is greater than one.

**4:43:59** · And that multiplicity we call it ramification. If every exponent uh is one, for example, if P of K is the form of something like uh P1 P2 P3, all the exponents one, then P is unramified in this extension. But if at least one exponent is bigger than one, like in this situation, then we say P is ramified in K.

**4:44:23** · Uh let's look at some examples. If we take K as QI, uh what is the ring of integers? The ring of integer equals ZI.

**4:44:33** · And here, if we take prime number P, what happens at three of K?

**4:44:38** · Uh three of K is a prime. However, if you take P equals two, two of K, these are collections of the numbers of the form 2A + 2BI, and this actually factors into the square of this prime ideal. So, we have a index greater than one. So, we say two is ramified in K.

**4:45:06** · If we take P equals five, five of K uh factors into uh the ideal generated by 2 + I and the ideal generated by 2 - I. So, here five is not ramified because the index are all one. Uh another example, if we take K as uh Q root 2, OK will be Z root 2.

**4:45:31** · And if we take P equals two, two of K, factors into the ideal generated by two a square. So, P equals two. So, two may be a prime number in rational numbers, but if we take two to the field of K, we say that two is ramified in K. These are some concepts we need in order to define ramification, not only for a field extension which you saw, but also for Galois representation.

**4:46:05** · So, let K over Q be a finite Galois extension, and let P be a prime ideal of OK lying over P. So, what does it mean by lying over P? It means that P appears in the factorization of P OK.

**4:46:21** · It's equivalent to saying that the intersection of prime ideal and Z equals the multiple of P, PZ. Now, since K over Q is Galois, the Galois group Galois K over Q acts on K. And in fact, it also acts on the prime ideals of OK. So, if we take one element sigma from this Galois group, this sends one prime ideal P to another prime ideal P prime.

**4:46:49** · Lying over the same P. But, some automorphisms preserve this particular prime ideal, which means that this sends the prime ideal to the exactly same prime ideal. And these automorphisms form the decomposition groups at P. So, we define this decomposition group as the collection of sigma that preserves P. So, this decomposition group DP is a subgroup of the Galois group that keeps the chosen prime prime ideal fixed. Now, why do you care about such subgroup?

**4:47:19** · Because if sigma keeps P fixed, then sigma acts naturally on the quotient OK over P, OK mod P.

**4:47:29** · And since P lies over P, the residue field contains the finite field Z mod PZ. So, this field we can see as extension field of Z mod PZ. So, the element in the decomposition group gives a natural homomorphism that goes to this Galois group. Uh how? We send a sigma from DP to a sigma prime in this scalar group.

**4:47:56** · We send sigma to sigma. So, how do we define sigma prime? We define very naturally. Sigma prime X + P We define it as sigma X + P. And the inertia group at this prime ideal we define as the kernel of this homomorphism, meaning that all the set of sigma that satisfies sigma X equals X modulo P for all X in OK. We have just defined the inertia group.

**4:48:31** · In the field extension setting, the inertia group measures what happens locally at a prime. Now, we transfer that language to Galois representation. What does our representation row to the IP? Now, since row sends elements of the absolute Galois group to matrices, right? Row was a Galois representation. Every element sigma in IP, the sigma gets sent to a matrix row sigma, and this is in general linear group 3.

**4:49:00** · And here, if every element of the inertia group is sent to the identity matrix, like this, then the representation then the representation does not detect any inertia at P. In that case, we call row is unramified at P. And if not, we say that row is ramified at P. So, this is definitely the most technical definition in this lecture. So, if you don't get all these decompositions or whatever, that's okay.

**4:49:27** · Um you can think of ramification as bad behavior and unramification as good behavior. And we don't want ramification to be happen at primes.

**4:49:36** · Now, we define the Artin conductor of a Galois representation. The Artin conductor and row of a representation row is a positive integer that precisely measures this ramification. And we define like this, uh, the product of L all L to the N all row. This N all row depends on the structure of the ramification at L.

**4:49:58** · If row is unramified at L, if row is unramified at L, N L row equals zero. So, L does not do anything to N row. But if row is ramified at L, then L does appears in the conductor, meaning that if N is divisible by L, it's ramified by L. So, N row is the integer that packages the ramification data of the representation.

**4:50:24** · It tells us where the representation is ramified and how seriously it's ramified at each prime. For examples, um, let's say the ramification uh, index Artin conductor of some Galois representation is 80. And 80 is 2 to the fourth times five.

**4:50:42** · So, other than two and five, we know that it's fine, meaning that it's unramified. For example, if I take prime 37, 37 is unramified at row. We know this because uh, we should only check the prime that divides the Artin conductor.

**4:50:57** · And we know that two, something very bad is happening because the uh, the N L is four, right? It means that it's very badly ramified. And at five, uh, we know that it's ramified, but it's not as bad as uh, two. Now, we look at Frobenius element. For a finite field F P to the F, this map is a field automorphism, and this is called the Frobenius automorphisms. Uh first of all, why is this an automorphism? Uh let's see.

**4:51:28** · Uh before we start this F P F, this has characteristic uh P. Let's just take that as given. Um we want to show that this is also a homomorphism, right? So, we want to show that this A + B P equals to modulo A to the P + B to the P modulo P.

**4:51:51** · And we also want to show that the P-th power of AB is equal to A to the P B to the P modulo P. Uh right off the bat, we know that this holds, right? But this is the problem, so why does this hold?

**4:52:08** · If we extend this, what happens? So, we have P 0 A P B 0 + P C 1 A P - 1 B 1 + blah blah blah P P - 1 A 1 B P - 1 + uh then the last term P P A 0 B P.

**4:52:34** · Um notice that these are all multiples of P because P C 1, P C 2, all the way up to through P C P - K is uh P C P - 1 is a multiple of P. So, we look at only these two terms, which is uh A to the P + B to the P. So, this is uh same as A to the P + B to the P uh modulo M.

**4:52:58** · Modulo P. Now, knowing this Frobenius automorphism, let K over Q be a Galois extension, and let P be a prime ideal above P. So, knowing this, let K over Q be a Galois extension and P be a prime ideal uh above P. This means that it's lying over P. And if P is unramified in this extension, then something very nice happens. The Frobenius automorphism on the residue field can be lifted to an element of a Galois group uh Galois K over Q.

**4:53:30** · And this element this element is particularly called the Frobenius element at uh the prime ideal P, and we write uh like this, Frob P. Uh the defining property is that after reducing modulo P, it acts just like the Frobenius automorphism. So, this Frobenius element is a Galois automorphism upstairs, but when we look at downstairs on the residue field, it becomes the familiar Frobenius automorphism, which is uh this.

**4:53:57** · For our purpose, we will not need to go deeply into this. Uh just remember that there is a special element of the Galois group, which is related to a Frobenius automorphism. Now, we're going to look at numbers through a new pair of sunglasses, and the sunglasses are made by prime number P. Usually, when we look at rational numbers, we care about size in ordinary sense. Uh for example, 100 is big, and 1 over 100 is small.

### p-adic Valuations and p-adic Numbers

**4:54:28** · But from the P-adic point of view, again, uh point of view of prime number P, we're not asking how large the number is in the usual sense. We are asking how much of the prime P is inside the number, and that's what the P-adic valuation measure. The P-adic valuation on Q is a function that connects Q and Z. For any nonzero rational number X, we can uniquely write X as P to the N uh times A over B, where N is an integer, and A and B does not have any uh P factor in it. We define VPX as N.

**4:55:00** · And by convention, we also define VP0 as infinity. Um so, some examples. 100.

**4:55:13** · What is v500?

**4:55:16** · v500 is 2 because if we factorize 100, it's uh 5 squared 2 squared, right? So, v500 is 2. How about v2?

**4:55:29** · 32 over 48. 37 over 48. 37 over 48 is equal to 37 over 3 uh times 2 to the minus 4. So, this is minus 4. How about v3 uh 54 uh 121. Uh This rational number is uh 121 over 2 times 3 to the minus 3. So, uh this value is minus 3.

**4:56:06** · So, this is uh how it works. And we have these two properties that the p-adic valuation uh satisfy. And the first one is vpxy equals vpx plus vpy. Uh this makes sense because when we multiply two rational numbers, the powers of p gets added. And the second one says that uh when we add two numbers, the power of p in the result is at least the smaller of uh two powers.

**4:56:35** · Once you have a p-adic valuation, we can turn it into a notion of distance. So, the p-adic absolute value of x is defined as uh the absolute value is p to power of minus vpx. And the p-adic metric is defined like this. So, the distance between x and y is the absolute value of the difference of x minus y.

**4:56:58** · So, here we define p-adic metric like this. So, the distance between x and y we define as the absolute value of the difference of x and Y. So, the p-adic metric is measuring closeness by congruence modulo high powers of p. So, if the difference of two numbers that many p is in in it they are considered close. For examples, um we take p equals 2 and let's measure the distance of 7 and 31.

**4:57:26** · Uh the distance equals 2 to the power of minus v2 the difference 24, right? And v2 24 is uh 3 because 24 is 8 \* 3. And this is equals to 1/8.

**4:57:42** · And how about the distance between 13 and 157?

**4:57:48** · This is equal to 2 minus v2 the difference is 124. And v2 124 is 4 because 120 144 is 16 \* 9. So, this is equal to 1/16. So, surprisingly, in these examples, uh the distance between 13 and 157 is closer than that of 7 and 31. Um another example, if we take p equals 3.

**4:58:18** · The distance between 61/27 and 2. How do you measure this? So, the distance d is 3 to the powers minus uh v3 the difference is uh 7 over 27. And v3 uh 7/27 is minus 3. So, this is 27. And finally, this metric satisfies a stronger versions of the triangle inequality.

**4:58:52** · Usually, uh when we say triangular inequality, we mean this x + y the absolute value is smaller than this. But for the p-adic absolute value, we have this inequality here, which is stronger than this. And this is called the stronger triangle inequality or non-Archimedean triangle inequality. And the most important thing is that the p-adic metric actually satisfies the conditions required to be a metric, meaning a distance function.

**4:59:24** · For a function d that connects two elements from X to the R. For this function to be a metric, uh it has to satisfy a few rules. Number one, uh the value, uh aka distance, should be non-zero. And number two, the distance of X and Y has to be same as the distance of Y and X. And lastly, uh the triangular uh inequality have to hold.

**4:59:58** · So, d X Z is smaller than d X Y plus d Y and Z. But, p-adic metric satisfies all these three rules. So, the p-adic metric is really a uh valid way or legitimate way to measure distance. Now, we want to understand how the ring Z mod P to the N Z, Z mod P to the N Z, are related to each other. For example, uh let's take P as five.

**5:00:30** · So, we have Z uh P to the four Z, P to the four Z equals 625 Z. We have Z mod 125 Z. If we take a square, we have Z mod 25 Z and Z mod five Z.

**5:00:48** · And in this direction, this goes forever. And these uh rings, they're not isolated objects cuz there's a natural way to move from larger modules to smaller modules. For example, suppose we have the element um 232 in Z mod 625Z. So, now I want to send this 232 to the lower level Z mod 125Z.

**5:01:13** · So, what should I do?

**5:01:14** · The most natural thing would be just take the remainder modulo 125. So, we take a remainder modulo 125 and it becomes 107. And now we do the same thing. We want to send 107 to Z mod 125Z.

**5:01:32** · So, the most natural thing we do is uh do the modulo 25. So, it becomes seven. And the same thing, if we send seven to Z mod 5Z, it becomes two. We take a remainder modulo five. So, what have we done? We just made maps that connects these rings.

**5:01:52** · And these maps are homomorphisms. Uh in general, if we define AN as Z mod PNZ, and there is a natural map uh phi n that goes from uh higher level to lower level for every uh natural numbers. And how do we compute this phi? Uh like we did here. So, phi n a equals we take the remainder modulo uh p to the n minus one.

**5:02:16** · So, this kind of system where the objects are connected by maps going downwards is called a projective system or an inverse system. Let's recall what we just built. We had rings Z mod PZ, Z mod P squared Z, Z mod P cubed Z, and we had homomorphisms that connects these rings. Now, let's take P equals two.

**5:02:46** · So, we have Z mod 2Z, Z mod 4Z, Z mod 8Z, Zmod16Z, and so on. And we have this uh homomorphism. The homomorphism that goes from Zmod4Z to Zmod2Z was take our remainder modulo 2. Uh remainder modulo 4, remainder modulo 8. Now, let's say we choose one in Zmod2Z.

**5:03:16** · Then we try to continue the choice upwards. So, uh previously we went downwards, right? Now, we are going the reverse direction. So, what numbers can be in Zmod4Z when we have one in Zmod2Z?

**5:03:28** · The choice shouldn't be uh arbitrary random cuz this element has to be compatible with the one in Zmod2Z, and it has to respect the homomorphisms here, right? So, what can go in the Zmod4Z slot? Well, it has to be reduced one modulo 2, right? So, the possible choice would be one or three modulo 4.

**5:03:48** · Uh I'll just choose three. Now, what can we put in Zmod8Z slot? It has to be reduced three modulo 4. So, the possible value will be three and seven. Uh let's choose three again. So, how about here, Zmod16Z? So, it has to be uh eight modulo three. So, three or 11 is a possible so I'll choose 11. And I can continue this forever and make a infinite uh sequence.

**5:04:14** · So, we will collect this infinite sequence we just made. So, 1 3 3 11 blah blah blah, and make it a set. So, we will collect these numbers and make an infinite sequence. So, 1 3 3 11 and so on. This is a infinite sequence, and we'll make a set that has these kinds of infinite sequence as an element, and we will call it ZP.

**5:04:45** · So, an element X in ZP is a sequence, infinite sequence, where each AN satisfies these rules. So, AN is equal to AN - 1 modulo PN - 1. Here, 1 is equal to 3 modulo 2, and 3 is equal to 3 modulo 4, and 3 is equal to 11 modulo 8.

**5:05:04** · Uh and one small warning before we move on, this notation ZP can be very confusing because it looks exactly same to the notation to the integer modulo P. So, integer modulo P uh 0 to P - 1. Uh but here, ZP means the P-adic integers. And for integer modulo P, we usually write FP or Z mod PZ instead of writing uh ZP. So, just keep the context in mind. Uh same-looking notation, but different objects.

**5:05:35** · So, if we pick one element from ZP, it was a infinite sequence that looks like this: A1, A2, A3, blah blah blah, where A1 was an element of ZP, A2 was an element of ZP squared, and AN was equal to AN - 1 modulo P to the N - 1.

**5:05:59** · And we can also define operations between elements of ZP. Uh we define additions and multiplication here uh component by component. So, if you add these two, it will be A1 + B1, A2 + B2, and the multiplication will look like this. Uh of course, here each operation is done inside uh Z mod uh P and Z. So, this is inside Z mod PZ.

**5:06:24** · This is done inside Z mod P squared Z, which means we have to take a remainder modulo P squared. Uh same in the multiplication side. So, at the Nth level, we add or multiply modulo P to the N. And the nice thing is that if we define addition and multiplication like this, not only is ZP is a ring, but ZP is an integral domain of characteristic zero.

**5:06:47** · And one more thing to mention here, do not confuse ZP with base P notation. They look related and they are related, but they're not the same thing. Uh base P notation is a way of writing ordinary numbers. Uh for example, decimal notation is base 10, uh binary operation is base two, and uh it's like that. But that's a notation system, but ZP is not a notation system. It's a whole new number system.

**5:07:13** · And this is why it's genuinely interesting. We are creating a new world uh where limits with respect to the p-adic metric make sense. And in this world, strange things can happen. Uh for example, x² + 1 = 0. This does not have root in R or uh Q or Z, right? But over ZP, it can have a solution. So, we take P = 5.

**5:07:44** · And if we look at x uh as 2 7 57 blah blah Uh and let's compute x² + 1. Uh so, one here one corresponds to 1 {comma} 1 {comma} 1 in ZP. So, if we uh take a square of x and add one, uh what it becomes? So, uh 2² + 1 modulo 5 = 0. And 7² 49 + 1 = 50, and 50 is 0 modulo 25, so 0.

**5:08:18** · And 57 ² + 1, I will not compute it here, but it's divisible by 125 and 0. And we can make this infinite sequence that satisfies uh x² + 1 = 0. So far, we have been looking at ZP. Now, we'll go one step further and introduce QP, uh the field of p-adic numbers. Uh this is another central number systems in p-adic theory. And uh there's two way to approach this.

**5:08:49** · Uh number one is the analytic view and number two is algebraic view. And let's look at the first analytic view first. Um step back for a second and think about rational numbers in Q. In calculus, we talk about Cauchy sequence.

**5:09:04** · A Cauchy sequence, uh roughly, it's a sequence whose terms gets closer and closer to each other. For example, if we keep approximating uh square root two by rational numbers, we get uh 1.4, 1.41, 1.414, and 1.414 and forever. So, the difference between terms gets smaller and smaller. But the limit, square root two, is not rational, where all these elements of the Cauchy sequence are rational, right? So, Q has a problem.

**5:09:35** · Some Cauchy sequences clearly wants to converge, but the limits are missing. For example, um if we look at this Cauchy sequence, 3.1, 3.14, 3.1415, 3.1415 uh 92, blah blah. These uh terms are all rational numbers, but its limit is we know that it's pi, but pi is not in rational numbers.

**5:10:02** · So, if we think this line as a collection of rational numbers, uh root two is not in this set, pi is not in this set, uh root seven, uh root and I don't know, pi plus one is not is not in this set, uh root uh 19 is not in this set. So, what we do? We fill all these missing gaps, like this. And that gives us the real numbers set.

**5:10:30** · In other words, R is the completion of Q with respect to the usual absolute value. But wait, when we talk about Cauchy sequences, we are talking about distance, right? And at that time, the distance was, of course, coming from the usual absolute value. But we have But now we have another distance function, which is the p-adic distance.

**5:10:50** · So we can do the same thing again. We take Q, but now we measure distance by using the p-adic metric. Then we add all the missing limits of p-adic Cauchy sequence. And that gives us QP. So analytically, QP is a completion of the rational numbers with respect to the p-adic metric. A second approach of QP is the algebraic view. It says QP is the field of fractions of the integral domain ZP.

**5:11:18** · So what is a field of fraction?

**5:11:20** · Field of fraction is a way to turn an integral domain into a field by formally allowing division. Uh so how can we turn an integral domain into a field? Um actually, you already know how to do it. We start from Z, and you know how to make Q.

**5:11:37** · So how did we do this? Uh we make a new set of two ordered pairs of integers, so A and B are integers, and B is not zero. So we want to uh represent A over B.

**5:11:53** · And we identify A {comma} B and C {comma} D same where if AD equals BC. And how do we add these numbers, and how do we multiply these numbers?

**5:12:07** · We define addition like this, AD plus BC over BD, and multiplication we define like this, AC BD. And this set under this multiplication and addition we define, this forms a field. So, now we do the same thing with ZP.

**5:12:32** · We make a set with define multiplication and addition like this, just like what we've done for the integers. And the field we obtain through these kinds of argument is called the field of fraction. And here's the really interesting part. These two constructions gives the same field, and we call that QP. One construction says complete Q using the p-adic metric, then we add all missing limits of p-adic Cauchy sequences. The other says take the field of fractions of CP, and we have used a method turning an integral domain into a field like this.

**5:13:05** · Uh so, they look like completely different constructs, but they leads to the same object, and that we call it a QP. Now, we are finally ready to study one of the two mountains of this video, elliptic curves. Elliptic curves are one of the most mysterious objects in modern mathematics. Even today, there huge open problems about them. So, without further ado, let's dive in.

### Projective Geometry and the Definition of Elliptic Curves

**5:13:30** · Before we define elliptic curves, we first need to talk about space where elliptic curves live. At first, we might try to work on the ordinary affine plane, uh square, or R squared. This is a Cartesian plane that we are familiar of.

**5:13:45** · So, this is the usual Cartesian plane, so we have points x {comma} y, but the affine plane has one annoying problems. It's that parallel lines never meet. For example, um two vertical line x = 1, x = 2, they never meet. These two lines, y = um I don't know, x + 3, y = x + 2, they never meet cuz they have the same tangent. If they are parallel, they never meet on a affine plane.

**5:14:16** · Uh but in algebraic geometry, we want a cleaner world. We want a setting where geometric statements have fewer exceptions. In particular, we want any two existing lines to meet at exactly one point. And to make this happen, we enlarge the affine plane by adding points at infinity. So, each direction of parallel lines gets its own points of infinity, and the collection of all those points of infinity form a line at infinity.

**5:14:44** · And the resulting space is called the projective space, projective plane, denoted by P squared, like this. So, the projective plane is like the affine plane, but completed by adding points at infinity. Some comparisons between affine plane and projective plane. On the affine plane side, parallel lines do not meet.

**5:15:05** · These two lines are parallel, so they do not meet. But, uh on the projective plane side, uh parallel lines meet at exactly one point, and that point is called the point at infinity. So, these these two parallel lines meet at this point, and I can take any two parallel lines, and it will meet at exactly one point here.

**5:15:26** · Uh two parallel lines, and it will exactly meet here at one point. And if you collect all these points of line at infinity, uh they form a line, and I will call that line the line at infinity.

**5:15:41** · So, how do you represent points in projective plane? In the affine plane, A2, the point is written like this, X {comma} Y. But, in the projective plane, we use homogeneous coordinates, and we have three variables. So, X {comma} Y {comma} Z. Um here, X, Y, Z cannot uh all be zero. So, 0 {comma} 0 {comma} 0 is impossible in projective plane. And there's this one important rule, uh it's that X {comma} Y {comma} Z is same as lambda X {comma} lambda Y {comma} lambda Z.

**5:16:14** · So, um for example, uh 1 {comma} 2 {comma} 3 in projective plane is exactly the same point as 4,8,12. And this is also same as 4, 2,4,6. Now, how does the ordinary affine plane sit inside the projective plane? If we have the affine point x,y, so this is in the affine plane. We send this point to x,y,1 in the projective plane.

**5:16:44** · And this point is of course same as lambda x, lambda y, lambda. So, the usual affine plane corresponds to the part of projective plane where z is not zero. Conversely, if z is not zero, z is not zero, and this point is same as x over z, y over z, 1, right?

**5:17:12** · And this point corresponds to x over z, y over z onto the affine plane. Now, if z equals zero on the projective plane, so this was the case where z equals not zero. And if z equals zero on the projective plane, those are points of infinity. Now, let's see why parallel lines meet at points of infinity. So, now let's take a line at an affine plane. So, we have y equals mx + b. So, this line is in the affine plane.

**5:17:47** · Now, to put this line in a projective space, we homogenize the equation, meaning that we'll put y as y over z, and we will put x over z in the place of x. And this becomes y equals mx + bz. So, after homogenizing, we get the projective line which sits inside the projective plane. And we can set Z equals zero cuz this is a line in the projective plane.

**5:18:18** · If we take Z equals zero, Y equals MX. So, this uh line goes through 1 {comma} M {comma} 0. So, every line of the form Y equals MX + B, this line's uh goes through the point 1 {comma} M {comma} 0 on the projective plane, and this is the line to infinity.

**5:18:40** · Now that we have the projective plane and the homogeneous coordinates X {comma} Y {comma} Z, we want to define curves inside the projective space. In the affine plane, this is easy uh because for example, we can just uh write Y = X ^ 2, and this uh forms a curve in the affine plane.

**5:18:58** · But, in the projective plane, we have to be more careful because uh for example, suppose we have F X {comma} Y {comma} Z as X ^ 3 + Y Y ^ 2 - XYZ.

**5:19:14** · So, if we look at the curve uh F = 0, 2 {comma} 4 {comma} 3 is in this curve, right? Because 8 + 16 - uh 24 = 0. But, 2 {comma} 4 {comma} 3, this is equals to 4 {comma} 8 {comma} 3 because we can rescale, right? And if we put this 4 {comma} 8 {comma} 3 in this equation again, 64 + 64 192, this is not zero. So, this kind of thing cannot happen in projective plane.

**5:19:46** · And the reason is that this has degree mix. This has degree three, degree two, degree three. So, to define a curve properly in the projective plane, we need a homogeneous polynomial with same degree. That means that every terms uh have to have the same degree. For example, we have to define curve like this. So, x squared. So, this has degree two. So, all the other terms also have to have degree two. So, for example, this is a well-defined homogeneous polynomial of degree two.

**5:20:21** · So, in the projective plane, curves are defined by homogeneous polynomial equations. So, we're talking about projective curves defined in projective planes. We want to determine the shapes or the types of the curve, how it behaves, you know, or how it looks. Roughly speaking, a smooth point is a point where the curve behaves like a nice curve. And a singular point is a point where something goes wrong.

**5:20:45** · So, the points in the projective plane, uh we call that a singular points of the curve f if the partial derivative of f with with respect to all variables x, y, z equals zero. And a point that is not singular is called non-singular. And a curve with no singular point, which is called is called uh smooth.

**5:21:07** · So, for our purpose, the exact computation here, the uh partial derivative is not the main point. We're not going to like spend time on checking singularity by calculating partial derivative by our hand. But, you have to remember the concepts of singular points and smooth curves because the distinction will matter because an elliptic curve uh must be smooth.

**5:21:25** · So, here are some examples of smooth and singular curves. A curve on the left, if you see, this is a smooth curve because it uh behaves nicely. It has no sharp points, no self-intersection. So, uh it's good at every point. But, the curve on the right is singular. At this particular point, uh the curve fails to be smooth because it has a bad point where the usual tangent behavior is breaks down. So, this point is called a singular point, and since this curve has this singular point, uh this curve is not smooth. It's singular.

**5:21:57** · Now, finally, the definition of elliptic curve. Elliptic curve is a smooth cubic defined over the field K with at least one point. Uh so, two uh rules elliptic curves have to satisfy. First, it has to have at least one K rational points. K rational points means that uh the coordinates are defined over the field K.

**5:22:22** · And second, it has to be a smooth curve, meaning that singular points are not allowed on an elliptic curve. Now, let's look at some examples. Uh first example would be y squared z equals x cubed minus x z squared. Uh is this an elliptic curve? Yes, it's an elliptic curve because, first of all, does it have at least one point? Yes, 0 {comma} 1 {comma} 0 is in one point. So, this we can call it a elliptic curve defined over Q. And second, is it a smooth curve?

**5:22:52** · Uh I'm not going to do the computation here, but if you check, it is smooth. So, this is a well-defined elliptic curve.

**5:23:00** · Now, this is written in projective coordinates, right? And uh let's look at the affine chart. Uh meaning that we put z equals 1. So, if you put z equals 1, uh we have y squared equals x cubed minus x. So, this curve sits inside the affine plane where this curve is on the projective plane. This means that uh here we're looking at the part of the projective plane where z uh is not zero.

**5:23:27** · In other words, we're excluding the line at infinity. And another example of elliptic curve, y squared z equals x cubed plus x z squared plus z cubed. This is also an elliptic curve because, again, 0 {comma} 1 {comma} 0 is in this curve, so at least one point. And if you uh check and do the computations, it's smooth.

**5:23:52** · And this curve sits inside the projective plane. So, if you send this to a affine plane, meaning that you put Z equals 1, we get Y squared equals X cubed plus X plus 1. So, this is a part of this curve excluding the lines at infinity, and we can draw it on the affine plane.

**5:24:12** · And after moving the points at infinity, meaning that we put Z equals 1, an elliptic curve can be described by an affine equation, which is so. And it's a fundamental theorem that every elliptic curve over a field K is birationally equivalent to a planar curve given by Weierstrass equation.

**5:24:31** · Here, the word Weierstrass is a German word, so in German you pronounce W as the V sound in English, and this R sound should not come from the mouth, it should come from the throat. So, it has to be something like Weierstrass, Weierstrass. I know this because I'm learning German at the moment, and German is one of the most hardest thing I've ever learned. I think it's harder than elliptic curves and modular forms.

**5:24:56** · Anyways, so this long Weierstrass equation looks like this. And if the characteristic of the field is not 2 or 3, we can always simplify this equation by a change of variable to the short Weierstrass equation that looks like this. So, first of all, what does birationally equivalent means?

**5:25:15** · Here, birationally equivalent means that two curves are essentially same from the viewpoint of rational functions. So, we are not saying that the equations looks identical, but we are saying that after ignoring a small number of exceptional points, the curves can be converted back and forth using rational functions.

**5:25:32** · So, the most general form is this long Weierstrass equation right here. This has no exceptions. And if you Google elliptic curve, the first thing you see will be the short Weierstrass equation, and this works with quite good generality because the field the characteristic if it's not 2 or 3, we can use the short Weierstrass equation.

**5:25:51** · So, uh for example, if I take elliptic curve y squared plus y equals x cubed minus x squared, if I define elliptic curve E2 be big Y squared equals 4 x cubed minus 3 over 3 x plus 19 over 27, these two elliptic curves are birationally equivalent.

**5:26:18** · Uh If I take a y equals to y plus 1 and big X equals x minus 1 over 3, and if you plug these in, you will see that E1 and E2 are the same. Now, let's draw some typical elliptic curves and see how it looks.

**5:26:35** · The first one is y squared equals x cubed minus x. And because the left-hand side is not negative, we know that this is only defined where the right-hand side is not negative. So, let's first uh draw this y uh cube x cube x cubed minus x thing, and uh using this, we will draw this elliptic curve. Uh This graph looks like this because this has roots in 0, minus 1, and 1.

**5:27:00** · So, this elliptic curve is defined here where the right-hand side is not negative. And And notice that we can divide this elliptic curves into two part. We can draw y equals square root x cubed minus x, and then uh uh reflect it to draw the lower half. So, if you draw this square root x cubed minus x, this will be something like this um considering the uh shape of the graph.

**5:27:37** · And if you also draw the lower half uh by reflecting this, this will look like something like this. And let's look at this one. Uh this says y squared equals x cubed minus x plus one. So, uh similarly, let's first draw y equals x cubed minus x plus one and see how it looks.

**5:27:58** · Um so, uh if we take derivative, y's uh prime equals 3 x uh squared minus one. Yeah, so uh we know that the local minima or local maxima is happening at x equals uh plus or minus one over square root three.

**5:28:16** · So, if you put uh one over square root three here, uh we have uh nine over two square root three over nine. And if you put minus one over square root three, we have uh nine plus two square root over nine. And since this is positive, if we draw the shape of this graph, it will be something like this.

**5:28:43** · So, if we take a square root of this uh graph in this range of x, and then we uh reflect it to draw the lower half, this E2 elliptic curve will look like this. So, the upper half will be uh not exactly same, but similar with this shape we draw. So, it will be something like this. And the lower half, if you reflect this, this will look like this.

**5:29:08** · So, these are how elliptic curves generally looks like in a fine plane. There's one point we have been hiding so far. When you draw an elliptic curve using an affine equation like let's say a short Weierstrass equation, so x cubed plus ax plus b, we are only looking at the affine part of the curve, right? But the actual elliptic curve lives in projective plane. So, we should really look at this projective equation.

**5:29:33** · And the projective equation of this will be y squared z equals x cubed plus a x z squared plus b z cubed. Now, let's ask what happens at the line of infinity. Uh the line of infinity is z equals zero. So, let's plug z equals zero and see what happens. So, if we plug z equals zero in the projective equation, we have zero equals x cubed. So, x is zero.

**5:30:10** · So, the only possible value on line at infinity is zero {comma} y {comma} zero, which is same as zero {comma} one {comma} zero by the rescaling. So, the full elliptic curve is not just the affine plane we saw in xy plane. It's the affine curve together with this one extra point. And we call these points the point at infinity.

**5:30:32** · So, from now on, we'll usually draw and discuss elliptic curves in the affine plane, uh cuz that's where most of the points we can see are located. But, technically, an elliptic curve is defined in the projective plane. So, whenever we talk about affine planes, we should also remember one extra point, this point at infinity, in the projective plane.

### The Group Law on Elliptic Curves

**5:30:52** · Our goal from now is to turn the points on elliptic curves into a group. And to have a group, what do we need? First, we need a set. Uh this part easy cuz we can take any elliptic curves and uh its points already form a set. But, a set alone is not a group. We also need an operation. So, now the question is, how should we define additions of points? We cannot just define it however we want.

**5:31:16** · For example, we cannot define uh 1 {comma} 2 plus 3 {comma} 4 equals uh 4 {comma} 6. Uh because if even if 1 {comma} 2 and 3 {comma} uh 4 lie on an elliptic curve, there's no guarantee that 4 {comma} 6 also lies on the same elliptic curve. So, we need a more geometric way to define addition. So, this is how we do it.

**5:31:38** · If there's an elliptic curve that looks like this, and I will choose point A from here, point B. So, we want to add point A and B. And in order to do that, first, we draw a line that passes through A and B. So, this line will go through and it will meet at exactly one other points with an elliptic curve. And we will call that point R here.

**5:32:04** · And from there, we will draw a line that goes through R and O. O is the line of infinity.

**5:32:11** · In the projective plane, a line that passes through O corresponds in the affine plane to a vertical line. A vertical line that goes through the point 0, 1, 0. The point of infinity in the projective plane is X is equal to ZZ, right? And if we take this into the affine world, it becomes X equals Z cuz we put Z equals 1. That's why the line that goes through the points of infinity in the affine plane is corresponds to the line X equals Z.

**5:32:44** · So, the line that goes is through R and O will look like this, a vertical line. And this vertical line will also meet with the elliptic curve at some point. And it's here. It's It's actually reflection through the R because this graph is symmetric to the X axis. And I will define this point as A plus B.

**5:33:12** · So, we will draw a line that goes through A B and find another intersection point that the line meets with the elliptic curve. And we will name that point R. And we will also draw a line that goes through R and O. And that another intersection point with the line and the elliptic curves, we will define that points as A plus B. And this is how the addition and elliptic curve works. Now, one thing we still have to worry about is the associativity of the addition we defined. If this addition is large, really going to make the points of the elliptic curves into group. Then we need these to be the same.

**5:33:44** · So, A plus B plus C equals A plus B plus C. And this is not obvious from the geometric construction. A rigorous proof of the associativity of the addition law uses basic algebraic geometry, especially facts about intersections of curves in a projective plane. And we will not going to go through that proof in detail. Instead, we'll verify visually by drawing the constructions step by step.

**5:34:09** · So, I picked any arbitrary point A, B, and C on this elliptic curve. And we'll compute these two and check if they are the same. Uh so, first, here, uh we have to compute A plus B. So, we first draw a line that goes through A, B. And this line will look like this. So, this is the first intersection point. This point we call A R.

**5:34:33** · Then we draw a vertical line that goes through this point. Uh this is vertical because um the vertical line goes through the point in infinity. And this intersection point, this was A plus B, okay?

**5:34:49** · And now we have to define these two points, C and A plus B. So, we first draw a line that passes these uh two dots. And the intersection point with the elliptic curves will be here, this point. And now we draw another vertical line that goes through this point. And this point, this point is what we're looking for. A plus B plus C.

**5:35:22** · So, on the right side, we will first uh add B and C. So, I'll draw the line that goes through BNC and the intersection point will be here.

**5:35:33** · And I will draw a vertical line. Uh actually, in this case, uh since this graph is symmetric to the x-axis, uh drawing a vertical line and uh making an intersection is same as just uh reflecting this through the x-axis, but um but we will just go over all the steps, okay? So, we will draw a vertical line that passes through this uh intersection point and this point. This point will be B + C.

**5:36:00** · And now, we will uh add these two points, B + C and A. So, we draw a vertical line that goes through this. Uh A and B + C, and this is the intersection point. And we will uh again draw a vertical line that goes through this point. And it will be somewhere around here. So, this point is A + B + C.

**5:36:36** · And these two points, they look like it's in the same position. So, these two are the same. So, we have set operations and associativity. Two more things that we need is whether this every point has an inverse and does the identity exist. Uh so, first, let's look at the identity element. Uh the identity element of an elliptic curve is the point of infinity, 0 {comma} 1 {comma} 0. So, it's right over here at the vertical directions.

**5:37:07** · Uh so, if we add these two points, so we draw a line that passes through these lines, and it will meet uh at here at the elliptic curve. This is the point R. And we will again draw a line that passes through R and O. And the intersection that the line with the elliptic curve is P here. So, P + O = P. O acts as the identity here.

**5:37:35** · And now, let's look at the inverse. If we're looking at elliptic curves that are symmetric through the x-axis, for example, short Weierstrass equation, which we are looking at right now. The inverse is geometrically the reflection through the x-axis at that case. So, if we were to add P and minus P, we draw a line that passes through the two points. And the third intersection point will be this points, the points at infinity.

**5:38:07** · And since the reflection of O is still an O, it means that P + - P = O, the infinity. So, inverse exists for every points in the elliptic curve. So, the conclusion is that the points on a given elliptic curves form a group, an abelian group actually, cuz the addition is commutative. So, an elliptic curve is no longer just a geometric object. It is also an algebraic objects because its points carry a group structure.

**5:38:37** · This is what makes elliptic curves so fascinating. It's where geometry and algebra meet together. Now, we want to look at elliptic curves through the lens of prime number P. Suppose we have an elliptic curve over Q by an equation with integer coefficients. For example, if we take an elliptic curve y² = x³ + 6x + 11. Now, choose a prime number, say P = 5.

### Reduction Modulo p, Point Counting, and Frobenius

**5:39:09** · From now on, we want to look at these equations over the finite field 5 or it's isomorphic to Z mod 5Z.

**5:39:20** · Now, here's the important point. Over Z mod 5Z or Z5, there are only five possible values, right? 0 1 2 3 4. So, unlike an elliptic curve defined over Q, this is not a continuous curve in the plane. It's a finite set of points where we can literally plug in the values of X and check whether there exists a value of Y satisfies the equation.

**5:39:40** · So, if we look at elliptic curves over the finite field 5, uh, which is equivalent to saying looking at this elliptic curve modulo 5, Y squared equals X squared plus 6X plus 11 modulo 5. Only finitely many points are possible.

**5:39:58** · So, the points on this curve modulo F5 is 0 1 0 4 2 1 2 4 3 1 3 4 4 2 4 3. For example, with 4, 3, if you plug this in, Y squared, 3 squared equals uh, 4 cubed plus 24 plus 11. Uh, this is 9. If you compute this, this is 64 plus 24, which is 88 plus 11, 99. And this is equal modulo 5.

**5:40:35** · So, 4, 3 are in this is in this curve. So, reduction modulo P turns the curve into a finite object. Instead of drawing a continuous curve, we can count actual points on FP. Uh, that's why reduction modulo P is so useful. It lets us take an elliptic curve over Q and study it through finite arithmetic. Now, this is the important point. Reduction modulo P is not just copying the same curve into a smaller world.

**5:41:02** · Some geometric properties may change after reduction. For example, uh, remember how we defined singular points? A point is singular when all the relevant partial derivatives vanish at that point. Now, suppose one of those partial derivatives gives the number five uh over Q, that's not zero. So, the partial derivative does not vanish. But, if we reduce modulo five, uh we're looking at Z5. So, in the reduced world, the same value becomes a zero.

**5:41:30** · This means that a curve that was smooth over Q can be become singular after reduction modulo P. In other words, a singular points that did not exist before can appear after reduction. So, let E be an elliptic curve over Q uh given by a minimal Weierstrass equation P. We will learn what this minimal Weierstrass equation means after. And let E bar be a curve reduced modulo P.

**5:41:54** · If E bar is still smooth, we say that E has good reduction at P. And if E bar has singular point with distinct tangent, we say that E has multiplicative reduction at P. And if E bar has singular points with a repeated tangent, we say E has addictive reduction. So, the first scenario where E bar is smooth, this is the best. Uh you do the reduction and still smooth.

**5:42:19** · And if E bar has singular points, meaning that E bar has bad reduction, uh these two.

**5:42:25** · To give you the feeling of it, multiplicative reduction is uh still bad, but it's better than addictive reduction. And addictive reduction is the last thing you want to happen. This is um uh bad, okay?

**5:42:38** · And uh these pictures here are only for visual references. They're not literally what the reduced curves looks like over uh FP, cuz after reduction modulo P, we are working on a finite field, and there are only finitely many points. So, the curve is not a continuous uh curve that we can draw smoothly on a plane like this. Now, we're working over a finite field.

**5:42:58** · Suppose our elliptic curve is defined over FQ. So, we are looking at elliptic curve reduction modulo uh Q.

**5:43:06** · Uh this curve has only finitely many elements. So, it makes sense to ask how many points does this elliptic curve have over the field Fq?

**5:43:16** · We write this numbers like this. The number of points over Eq. Um, let's think about this very naively. Suppose the curve is given by the short Weierstrass equation y squared equals x cubed plus ax plus b. And there are exactly q possible values for x because we are looking at uh, Fq. There are exactly q possible values of x because x has to be an element of Fq.

**5:43:45** · So, in principle, we can plug in every uh, q values of uh, x one by one. For each x, the right-hand side x cubed plus axp is again a element of Fq. Then we ask how many y's satisfy this once we have this value. Um, sometimes there can be no solution for y.

**5:44:05** · And sometimes there are exactly one solution when the right-hand side is zero. And sometimes there are two solutions when the right-hand side is a non-zero square. So, for each x, the number of possible y value are zero, one, or two.

**5:44:22** · Now, without proving anything, let's make a very rough guess. Maybe on average, each x values gives about one point. So, if each of the q possible x values gives on one point on average, we expect about uh, q times one equals q affine points. But an elliptic curve is projective. That means we have to also consider the points at infinity.

**5:44:45** · So, after considering the uh, points at infinity, we might expect this number of points to be somewhere around q plus one. And surprisingly, this rough guess is actually not that far from the truth. Hasse's theorem says that the number of points over a reduced finite field F Q is not too far away from Q + 1. More precisely, the difference between this is bounded by 2 root Q. So, the difference is at most 2 root Q.

**5:45:16** · And right after Hasse's theorem, let's give a name to the quantity that appears there. Let E over Q be an elliptic curve and suppose P is a prime of good reduction, meaning that free reduce modulo P no singular points occurs. Then we can reduce E modulo P and get a new curve which is defined over a finite field F P and count its point over F P.

**5:45:39** · And we will define A P E as P + 1 minus the number of the number of reduced points. This is exactly the error term from Hasse's theorem. Hasse's theorem says that this error absolute value is no greater than 2 root P. And from now on, we call this number A P the trace of a Frobenius.

**5:46:06** · And for good primes, this definition comes from point counting P + 1 minus the number of points. And for bad primes, the curve does not reduce nicely, so we have to use this convention instead. A P is defined as 1 uh when you have a split multiplicative reduction and minus 1 when non-split multiplicative reduction and 0 when additive reduction.

**5:46:28** · So, you do not have to memorize all of these values in bad reduction case. For now, it's enough to remember that at a good prime, we define the trace of Frobenius A P E as P + 1 minus the number of reduced points.

### Torsion Points, Tate Modules, and Galois Representations

**5:46:45** · Now we move on to division points. A point P on an elliptic curve is called a N division point if if you add P N times and you get back to the identity element. I will write this as nP. This doesn't mean that we are multiplying n with p. It means that we are adding p n times. And there's a small distinction here.

**5:47:09** · Saying that p is an n division point does not necessarily mean that n is the first time we return to zero. For example, uh if p is a two division point, of course p is a four division point. Right? Uh so, the order of a p is more precise. Um we say p has order n if n is the smallest point that satisfies n p equals zero.

**5:47:37** · And if you collect all of these n division points and you write it e n, it forms a subgroup of uh the elliptic curves. So, why is this a group? Uh first of all, is addition well defined here?

**5:47:50** · Meaning that if you pick any n division points, is the sum of the two division points also lies on n division point? Yes, because if you add p plus q n times, because addition defined elliptic curves points are associative and commutative, this is equal to n p plus n q, which is zero cuz p and q are n division points.

**5:48:21** · And uh is o the identity n division point? Yes, if you add o times, it's still an o.

**5:48:28** · And uh lastly, for every p, does minus p uh lies in n division point? Yes, because you can add minus p n times, and this is equal to minus n p, and this is zero. So, uh e n forms a group, and since the e k, this group is an abelian group, this e n is also an Abelian group.

**5:48:54** · So, we already know that EN is an Abelian group. So, now we want to know what kinds of group structure EN has. Let's start with the simplest non-trivial case, and we'll take N equals 2. Now, let's use the short Weierstrass equation y squared equals x cubed plus ax plus b. And we will pick p from E2, which means that uh p plus p equals 0.

**5:49:21** · So, p equals minus p. And if I uh uh name the coordinates of p x and y, we know that in the short Weierstrass equation the coordinates of minus p is the reflection through the x-axis. So, minus p uh the coordinates are x {comma} minus y. So, in order for these two points to be the same, y and minus y has to be the same, which means that y has to be zero.

**5:49:49** · So, we get x cubed plus ax plus b equals y squared, and y is zero. And if we work over the algebraic closure, the cubed has three roots, right? This is a third-degree polynomial. Uh so, we name the roots of this equation, three roots, uh as E1, E2, E3. So, the three division points are E1 {comma} 0, E2 {comma} 0, E3 {comma} 0. And don't forget the identity O.

**5:50:25** · So, you put the identity O, and this is E2. So, you have a total of four points. And because it's finite Abelian group and has order four, we know that it's either Z mod 4Z or Z mod 2Z times Z mod 2Z. But every element in two division points satisfies 2P = 0, right? But here we have elements with order four. So we know that only this structure is possible for E division two division points.

**5:51:06** · So we get the conclusion that two division points are isomorphic to the product of two cyclic groups. Z mod 2Z times Z mod 2Z. And how about third division points? So we start from the short Weierstrass equation Y squared equals X cubed plus AX plus B.

**5:51:28** · And if we look at uh third division point, 3P equals 0, which means that 2P equals minus P. So if we let P X comma Y, uh we also know that minus P equals X comma minus Y. And actually we have a formula for the coordinates of 2P. The X coordinate of 2P is computed as 3X squared plus A over 2Y squared minus 2X. So this is equal to X.

**5:52:12** · Okay? So if we simplify this, 3X squared plus A squared equals 3X times 4Y squared. And this is equal to 12X. We know that Y squared is this expression here. So X squared plus AX plus B. Um without expanding this, we know that this is a degree four polynomial.

**5:52:37** · So over the algebraic closure, we have four roots. And each roots, uh if we plug this here, uh gives two Y values of the elliptic curve. So, we get 2 \* 4 = 8 non-zero three division points. And together with O, the points at infinity, we have total of nine three division points.

**5:53:01** · And since E3 is finitely generated abelian group, we know that the structure is either Z mod 9Z or Z mod 3Z \* Z mod 3Z. But every three division point satisfies a 3P = 0. But Z mod 9Z has uh order nine points in it. So, we know that this is the only possible structure. So, Z3 is isomorphic to Z mod 3Z \* Z mod 3Z.

**5:53:36** · So, we have a look at E2 and E3. For E2, we have found four division points over the algebraic structure, and it was isomorphic to Z mod 2Z product Z mod 2Z. And E3, uh the structure was similar. Z mod 3Z \* Z mod 3Z. Now, the surprise, in fact, is that this is not a coincidence. The same structure holds for every positive integer N, at least in characteristic zero.

**5:54:08** · So, let E be an elliptic curve defined over field K of characteristic zero, and let K bar uh its algebraic structure. The group of N division points over K bar, uh over algebraic structure, is isomorphic to Z mod NZ product Z mod NZ. So, over the algebraic closure, the N division points form a very clean group.

**5:54:31** · There are two independent cycles directions, each of order N. In other words, EN behaves like a two-dimensional module over Z mod NZ. From now on, we want to relate Galois theory with elliptic curves. Take an element from the absolute Galois group, and we call it sigma. By definition, sigma acts on algebraic numbers.

**5:54:54** · The points that EN have algebraic numbers uh we didn't prove this, but like let's just take it as given. So, it means that sigma can act on the coordinates. So, if sigma acts on point P with coordinate X and Y, this becomes sigma X sigma Y.

**5:55:11** · Now, the important point is that since the elliptic curve is defined over Q, applying sigma to the coordinates of the N-division points gives another points on the same curve. So, what do I mean?

**5:55:23** · So, if we look at the short Weierstrass equation, Y squared equals X cubed plus AX plus B. If we apply sigma to both sides, and since sigma is a homomorphism, sigma Y squared is uh square of sigma Y. So, the uh multiplication and addition can be split up like this. Plus uh sigma A sigma X. But, sigma A, since A is a rational number, this is A.

**5:55:53** · Plus B. So, it means that if X and Y are a point of an elliptic curve, sigma X and sigma Y also lies on the same elliptic curve. And one more thing, if P is an N-division point, uh meaning that P is an N-division points for some N, sigma P is also an N-division point.

**5:56:23** · So, why is this? Because uh NP equals zero, and if you apply uh sigma to both sides, sigma NP equals N sigma P.

**5:56:36** · And this is zero, right?

**5:56:38** · Uh, this is mainly because Sigma P plus Q equals Sigma P plus uh Sigma Q. Uh, we will not going to prove this right now, but uh remember when we computed three division points, uh the coordinates of the points 2P were given as a rational functions of X and Y. So, if you add P and Q, the coordinates of P plus Q are given by some rational expressions in the coordinates of P and Q.

**5:57:05** · And since Sigma is a field automorphism, it preserves those rational expresses rational expressions. So, it preserves the whole addition operations, which means that uh we can say Sigma preserves the addition defined on elliptic curves. Therefore, Sigma maps EN to itself. In other words, Sigma gives a map EN to EN, and it defines an automorphism of the group EN. Now, we will use the structure of EN.

**5:57:35** · Over the algebraic closure, we know that EN is isomorphic to Z mod NZ times Z mod NZ. So, we can choose a basis of EN. We will uh name that P1 and P2. Remember, EN can be viewed as a Z mod NZ module over So, we can choose a basis of EN, and we will name that P1, P2. Remember, EN could be viewed as a Z mod NZ module.

**5:58:06** · Uh this means that every points in EN can be uniquely writed as P equals AP1 plus BP2 with A B in uh Z mod NZ.

**5:58:22** · Now, what happens if Sigma is applied to both sides?

**5:58:25** · Uh we get sigma P equals A sigma P1 plus B sigma P2. And since sigma P1 and sigma P2 is are still a point in EN, sigma P1 can be written as X P1 plus YP2 for some uh Z mod NZ or X and Y. Plus B sigma P2 can be also expressed as linear combinations of the basis, so ZP1 plus WP2.

**5:58:57** · And uh if you collect the coordinates of P1, you get AX plus BZ and P2 AY plus ZW. And we can express this with a matrix multiplication. So, we have AB X X Z um YW. So, uh to compute this, we have AX plus BZ, which is this coefficients, and AY plus BW, which is this coefficients.

**5:59:42** · So, it means that we can represent this automorphism sigma as this matrix. This is exactly what I just constructed. We started with an element in the absolute Galois group. And each element sigma gives an automorphism of EN. Then, after choosing a basis of EN, we could represent the automorphisms as a 2x2 invertible matrices over Z mod NZ. And this map is called the Galois representation attached to the N-torsion points of E.

**6:00:14** · About the Galois representation we just constructed, uh there are some limitations. First is about the information loss. The important thing is that if you look at prime power torsion points, they're not isolated from each other. So, we will look at E P. E P is uh this sits inside a larger group E P squared.

**6:00:38** · And this is in E P cubed. So, we have these um inclusion relationship. And also, we can find a natural maps going uh downwards. So, a point in E P to the R + 1 can be sent to the point at E P R by uh multiplying P or adding up P times. So, these levels are connected by homomorphisms.

**6:01:04** · So, it feels like a waste to look at these uh groups as totally separate objects where we have this nice inclusion relationships and homomorphism connecting these levels. Second, uh the coefficients keep changing. For E P, the matrices have coefficients in Z mod N Z.

**6:01:26** · So, general linear group, general linear two, N Z. And for E P squared, uh the coefficients come from Z mod P squared Z. And for E P cubed, the coefficients are from Z mod P cubed Z. So, the target keeps moving. That makes it hard to do serious analysis. So, we need something new that fixes these two problems.

**6:01:52** · Now, let's again look at how these prime power division points are related to each other. So, we'll fix a prime L and look at the L power torsion points. Uh first of all, they are stacked on top of each other, which means that E L is a subgroup of E L squared, and this uh includes this, and this is a subgroup of this group.

**6:02:10** · And also, we had a homomorphism. If we take points from E L squared, and we multiply it L and the points lands on this group. We pick a point from here and multiply it by L and the point lands in this group. And generally, we can send the point from EL to the L plus one to E to the L N by multiplying L or adding up N times. So, we get this chain like structure.

**6:02:39** · And this is very important because the torsion points are not meant to be studied one level at a time. The level EL squared knows something about uh EL and level EL cubed knows something about EL squared and so on and so on. And we know that this EL is isomorphic to Z mod LZ squared and this is isomorphic to Z mod L squared Z. And we kind of want to use it.

**6:03:04** · And on the other hand, here we have the chain like structure when we saw when we constructed ZL. So, we have Z mod LZ, Z mod L squared Z, Z mod L cubed Z. And these levels uh there were homomorphism that connects these levels. And if you compare these two, these two looks very similar. The tower and the homomorphism that connects each level.

**6:03:27** · So, here maybe we should do the same thing for E. Maybe instead of looking at each level separately, we should bundle up them together. And maybe if we use a ZL because here EL is isomorphic to Z mod LZ squared and this uh matches, right?

**6:03:49** · So, maybe if we use ZL, we can keep this whole tower structure alive and get a better color representation. And that's what we exactly do. So, this is where we define new object that fixes the problem from the previous slide. Instead of looking at EL, EL squared, EL cubed, and so on and so on separately, we want to package all them into one object.

**6:04:11** · So, let L be a and E be an elliptic curve. The Tate module of E at L, denoted like this, TLE, is the inverse limit or infinite terms of sequences uh that looks like this.

**6:04:25** · So, an element of the Tate module, uh if you pick X from the Tate module, it will be a infinite sequence X1, X2, X3, where X1 is a element of EL, X2 is a element of EL squared, and X3 is a element of EL cubed.

**6:04:49** · But again, these points cannot be random. They have to be compatible with the maps between the torsion groups. The natural maps that goes from E L K + 1 to E L to the K uh is basically multiplication by L. So, the compatibility conditions is L X to the N + 1 equals XN. We see it here.

**6:05:18** · So, an element of a Tate module is not a single torsion group. It's a whole compatible tower of torsion points. It's very similar to the construction of uh ZL. And the nice thing about Tate module is that Tate module is a free module of rank two over ZL. So, Tate module is isomorphic to ZL squared. And to see why Tate module has such a structure, let's draw the tower again.

**6:05:43** · So, we have L division point, L squared division point, L cubed division point, and so on. And between these levels, we had homomorphisms that connecting these levels. Uh we could send points in uh L to the K + 1 torsion points to uh L to the K torsion points by uh multiplying L uh or adding L times. And now, each level, we know that this is isomorphic to Z mod LZ times Z mod LZ.

**6:06:19** · So, we could choose a basis P1 Q1 here, the same P2 Q2, P3 Q3, and basis for this torsion group. So, P4 Q4. But, we don't want these bases to be random.

**6:06:31** · Since the levels are connected by the homomorphism, we choose the basis so that they also match under the map. In other words, we choose them so that um L Pn + 1 = Pn and L Qn + 1 = Qn. So, P2 here sends to P1 by the homomorphism. Q2 sends to Q1 by this homomorphism. Same here, P3 is sent to P2, P4 is sent to P3.

**6:06:58** · Now, take one element of the Tate module, and by definition, this is a compatible sequence that looks like this.

**6:07:05** · And we can write each Xn like this as the linear combinations of the basis we chose. And we know that um L Xn + 1 equals Xn, right? So, let's put this in and see what happens. So, L an + 1 So, Lan + 1 Pn + 1 plus Bn + 1 Qn + 1 is equal to um an Pn plus Bn Qn.

**6:07:43** · But, we know that L Pn + 1 is equal to Pn, right? And L Qn + 1 is equal to Qn. So, uh Lan + 1 is same as an modulo L Pn. And L B N + 1 = B N modulo L N.

**6:08:11** · This is important because if we collect all the A's, A1, A2, A3, blah blah, this would be a element in ZL. And if you collect B, B1, B2, this will also be an element of ZL because it satisfies the homomorphism, right? And this is why the Tate modules becomes isomorphic to ZL squared after choosing a compatible basis.

**6:08:37** · I draw this picture for you to understand the Tate module a little bit better. Here we take L uh as 2. At each layer uh E2, E4, E8, the division points are isomorphic to Z mod 2 to the K Z times Z mod 2 to the K Z.

**6:08:56** · So, we can draw each layer E2, E4, E8 as a grid. So, E2 here it's isomorphic to Z mod 2 Z and we can draw it as a grid, same as E4 and E4 like this. First, in E2, let's choose a point R1. In coordinates, uh this is 1,0 modulo 2. And if P1 and Q1's are bases of E2, then this means that R1 is equal to 1 P1 + 0 Q1.

**6:09:23** · Now we move to E4 and we want to choose R2 here, but we cannot choose R2 randomly cuz there's a homomorphism between the layer. So, the choices have to match. Specifically, we want that 2 R2 = R1.

**6:09:41** · In terms of coordinates, if R2 is X,Y modulo 4, in terms of coordinate, if R2 is X,Y modulo 4, X should be congruent to 1 modulo 2 and Y should be congruent to 0 modulo two, which is shown in the previous slide. So, here we choose R2 as 1, 2 modulo 4. So, 0 1 0 1 2. So, here is R2.

**6:10:09** · Then we do the same thing for R3. So, 5 is equal to 1 modulo 4 and 6 is equal to 2 modulo 4.

**6:10:18** · So, we choose the point R3. Uh this is the point R3. Now, every time we choose an Rn, we can look at its coefficients of the basis P and Qn. If we collect the P coefficients, uh in this case here, it's 1 1 5 and blah blah blah. So, this is the collections of P coefficients. And we collect the coefficients of Q. So, 0 2 6 blah blah blah. It's here.

**6:10:43** · These coefficient sequence are actually uh element of Z2, right? Because 1 equals 1 modulo 2 and 1 equals 5 modulo 4. This is also an element of Z2. And if we collect all the Ps and all the Qs, this infinite sequence itself is a element of the Tate module T2E.

**6:11:09** · \[clears throat\] This is also an element of T2E. And these two elements of the Tate module forms a basis.

**6:11:23** · So, we can write R as the linear combinations of the basis. So, these two are the basis and these two These two are uh element of Z2 and this is a constant. So, while this notation is not mathematically 100% precise, cuz we've never defined uh the dot product between these factors. Uh but this is enough to show the structures of Tate module.

**6:11:50** · So, from this picture, it becomes natural that the Tate module key to E is a Z two module with two basis directions.

**6:12:00** · And uh think about this. As we go higher and higher in the ladder, each layer contains more refined information. For example, E2 here only sees the points modulo two. It's very rough version of the picture. But E4 here sees the same structure with twice as much resolution in each direction. And E8 sees it even with more more resolution.

**6:12:21** · Imagine there's a point you can never reach directly, and you keep taking pictures of with better and better cameras. The first picture uh you take with your smartphone, so low resolution. The next one, you bring a slightly better camera.

**6:12:37** · So, the second one has more pixels. And the next one, you bring an even better camera. So, uh after a while or something. So, you bring a better camera, and the pictures will be sharper again. So, each picture has to be compatible with the previous one. When you lower the resolution, it should look like the earlier picture cuz because the cameras might be different. We are looking at the same point. So, if we collect this whole infinite sequence of better and better compatible pictures, that is a good way to think about an element in a Tate module.

**6:13:07** · We made the Tate module because the finite level Galois representation were a little unsatisfying. So, now that we built the Tate module, let's let the Galois group act on it. Take an element from the Tate module. So, X is in TLE. And X is an infinite sequence X1, X2, X3, blah blah. So, X is an L-torsion point, X2 is L-squared torsion point, and so on.

**6:13:35** · Now, take sigma from the absolute Galois group, and let sigma act on this X. So, sigma X equals sigma X1, sigma X2, sigma X3, and so on. But since Sigma preserves division points, which means that Sigma X1 is again an element of EL and Sigma X2 is an element of EL squared, this is also an element of Tate module. So, the Galois action on the Tate module is an isomorphism of uh the Tate module.

**6:14:12** · And since Tate module we know that this is isomorphic to ZL squared, right? So, this is isomorphic to the general linear group, which is the matrices with entries in ZL. So, when we let an element of the Galois group act on Tate module, we get a 2 by 2 matrix with entries in ZL.

**6:14:32** · Earlier, when we constructed a Galois representation from the finite torsion group EN, after choosing a basis, it looked like this. So, row EN This sends one uh element from the absolute Galois group to this general linear group, which is a matrix with entries in Z mod NZ. This is useful, but it only saw one finite level at a time. So, to keep the whole P power torsion tower together, we introduced the Tate module. And from that, we got the P-adic Galois representation, uh which looks like this.

**6:15:06** · This sends an element of GQ to the general linear group of ZP, which is a matrix uh with ZP coefficients. But sometimes, this P-adic representation contains too much information. So, what we do is that if um row EP Sigma is a matrix with entries in ZP, we reduce each entry modulo P, and we get a matrix \[clears throat\] over entries in FP.

**6:15:35** · Uh this gives a new representation, which looks like this. And this is called a mod P representation. So, what information does this representation keep? It keeps only the first layer of the P power torsion tower, the uh EP, remember? And actually, this is basically the same representation we would get if we went back to our first construction, simply chose n equals P.

**6:15:57** · So, this representation is the same as if we choose n equals P in this uh representation. So, the point is that the mod P representation is not a a totally new kinds of object. It's a finite P torsion representation, but viewed as the modular P reduction of the richer P-adic representation.

**6:16:17** · Now, this is one of the moments where I would say something almost miraculous happens. So, let E over Q have good reduction at a prime P. For any prime L, uh the L-adic representation is unramified at L. So, let E defined over Q have good reduction at prime P. For any prime, the L-adic representation is unramified at P. And the characteristic polynomial of the Frobenius element is given by uh something like this.

**6:16:47** · Now, look at this carefully. The left-hand side comes from L-adic representations, right? Row EL. Uh we chose L, we built the Tate module, we got matrices over ZL, then we took the Frobenius matrix, and this is what the uh left-hand side means. But the right-hand side, uh this has no L in it, and this is quite surprising.

**6:17:08** · And by the way, from this equation, we recognize that the trace of this uh matrix row EL Frobenius P is equal to a p e, uh because the characteristic polynomials of 2 by 2 matrix is equal to lambda squared minus a plus d lambda plus a d minus b c. So, a plus d here is the trace of the 2x2 matrix.

**6:17:38** · Anyway, this is telling us that the Galois representation really remembers the arithmetic of the elliptic curves.

**6:17:45** · In particular, it knows the point counting data. AP this is related to the number of points reduced to finite field P. And this is a very strong signal that the elliptic curve and the Galois representations are tied together in a deep way. We started with the geometry, torsion points, tape modules and Galois actions, but somehow when we look at Frobenius, the answer is controlled by this APE which is related to point countings. So take this slides as a bit of foreshadowing.

**6:18:13** · Galois representations are going to play a major role in the story of elliptic curves. Now we move on to a slightly different topic. We are going to introduce a few basic invariants of an elliptic curve. So let's look at E as a short Weierstrass equation. So Y squared equals X cubed plus AX plus B. First, the determinant is defined as minus 16 4 A cubed plus 27 B squared.

### Invariants, Minimal Models, Semistability, L-functions, and the Conductor

**6:18:49** · This determines whether if the curve is smooth or not. So if this value is zero, it means that the curve is singular and if this is non-zero, it means that the curve is smooth. And J invariant, J invariant is defined as C4 cubed over the discriminant. And C4 here is minus 48 A. So if you compute this, it looks like something like 728 4 A 4 A cubed and the denominator 4 A cubed plus 27 B squared.

**6:19:20** · And over the algebraic closure, two elliptic curves are isomorphic if and only if they have the same J invariant. So, the J invariant is like an ID number for an elliptic curve. There is one more useful thing that we can do with the discriminant. The discriminant does not only tells us whether the original curve is smooth, it also helps us understand what happens after reducing the curve modulo prime P.

**6:19:50** · So, let E be an elliptic curve defined over Q and we choose P greater or equal to 5, a prime number. And to determine the reduction type of E, we consider a minimal Weierstrass equation and we will learn this later. So, if the p-adic valuation of the discriminant equals 0, it means that E has good reduction at P. And if the p-adic valuation is greater than 0, it means that it's a bad reduction.

**6:20:17** · And bad reduction, we had two bit bad reductions, right? Multiplicative reduction and additive reduction. And additive reduction was the worst thing.

**6:20:26** · And if the p-adic valuation of the discriminant is positive and the p-adic valuation of C4 equals 0, it's a multiplicative reduction. And if the p-adic valuation of discriminant is positive and the p-adic valuation of C4 is greater than 0, it means additive reduction. So, with this criterion, we do not have to reduce the curve, find the points and compute partial derivatives directly every time to identify singular points. Instead, we can just look at valuations of the delta and C4 and that already tells us the reduction type.

**6:21:01** · Now, even if two elliptic curves are isomorphic over Q, they can look quite different as equations. In other words, the same elliptic curves can have many different Weierstrass equations depending on the coordinate system we use. For example, consider the elliptic curve that looks like this. Y squared equals X cubed plus 16 X plus 64. Now, make the change of variables x = 4x' and y = 8y'. So, let's plug this in.

**6:21:38** · Uh 64y'² is equal to 64x' ³ + 64x' + 64. Oh, so what do you get? We have uh y'² = x' ³ + x' + 1.

**6:21:58** · So, these two equations look different, but they are describing essentially the same elliptic curves over Q. Uh cuz the isomorphism is just a rational change of coordinates. But now, this creates a small problem. Cuz if the same elliptic curve can be written in many different ways, uh then which equation should we use? This matters because quantity like discriminant depends on the equation.

**6:22:21** · If we choose a bad equation, the discriminant may look complicated, and the reduction behavior may look worse than it uh really should be. So, we need a way to choose the best equation among all these possible Weierstrass equation.

**6:22:35** · And what should the criterion be?

**6:22:38** · And we find the answer by looking at one prime p at a time. For a fixed prime p, among all integral Weierstrass equation for the same elliptic curve, we decide that a better equations uh are the ones with smaller p-adic valuation of the discriminant. Why?

**6:22:56** · Because the p-adic valuation of the discriminant measures how many powers of p appears in the discriminant.

**6:23:02** · And the discriminant is what we use to detect bad reduction. So, if v p discriminant is large just because we chose a bad coordinate system, then the equation is making the curve looks worse at p than it really is. So, at the prime p, we try to remove all necessary powers of prime for the discriminant, and that leads to definition. A minimal equation is P is an Weierstrass equation whose discriminant has the smallest possible P-adic valuation among all other Weierstrass equation for the same curve.

**6:23:33** · So, from the point of view of P, smaller VP discriminant means a better equation. So, there is one small problem.

**6:23:41** · Um there are infinitely many primes. So, maybe one equation is good at P equals 3, but another equation is better at P equals 5. Then which prime should be prioritized?

**6:23:51** · The nice fact is that over the set of rational numbers, we do not have to choose one prime over other because there exists a Weierstrass equation that is minimal at every prime P at the same time. And that is called the globally minimal Weierstrass equation. So, locally at each prime P, we try to minimize the VP discriminant. And a globally minimal equation is an equation that does this simultaneously for all primes.

**6:24:18** · If you have made this far, you may have heard that phrase before, semistable elliptic curves. Wiles first proved the modularity theorem for semistable elliptic curves. And this is exactly the word, semistable. So, an elliptic curve defined over Q is called semistable if its globally minimal model has either good reduction or multiplicative reduction at every prime number.

**6:24:42** · So, you can think of semistable curve as an elliptic curve whose reduction is never too bad. At each prime, it's allowed to have good reduction. And it's even allowed to have multiplicative reduction, which is uh not a good reduction, right? But additive reduction is never allowed on a semistable elliptic curve.

**6:25:00** · Here I want to briefly introduce one of the most famous functions in number theory, the Riemann zeta function. It's defined as the infinite series like this. So, you take every positive number n, uh take it to the power s, and take the reciprocals, and and add everything up.

**6:25:16** · And this function can be also written like this, the product of all factors 1 over 1 - P to the - S for all prime. And this particular term in product for primes is defined as the local zeta function.

**6:25:30** · Now, why does this equation hold? Let's see. So, we want to show that 1 + 1 over 2 S + 1 over 3 S + 1 over 4 S + blah blah blah is equal to the product of 1 over 1 - P to the - S. But, we know that this is equal to the sum of geometric series P to the S + 1 2 S + blah blah blah, right?

**6:25:54** · So, if we write this for all P, this becomes 1 + 1 over 2 S + 1 over 2 2 S 2 3 S and we have P equals 3. And P equals 5. And so on and so on for all primes. Now, think about expanding the factors on the right side. From P equals 2 factor, we choose one of these. So, let's say we choose this 1 over 2 S.

**6:26:38** · And for P equals 3, let's say we choose this factor. And P equals 5, we choose 1.

**6:26:45** · So, if we multiply these together, we have 1 over 2 S 1 over 3 2 S blah blah blah. I don't know, we can have 1 over 11 uh And we can also have 1 over 11 7 S blah blah blah. So, every term we get on the right hand side looks like this. But, actually this is equal to 1 over 2 3 squared 11 7 to the power of S like this.

**6:27:19** · And by unique factorization domain, every positive integer n appears exactly once in this way. So, when we expand the product over primes, we found every one of one over n to the S. And that's how this formula works.

**6:27:34** · This part is a little bit technical, so if you don't want to follow every details, that's completely fine. The main point here is that we are trying to imitate what we did for Riemann zeta functions on the elliptic curve side. To do that, we first attach a ring to the affine part of the curve. And this ring is defined as the quotient like this.

**6:27:52** · So, F P X Y, this is basically a polynomial ring. And this E, this is a ideal generated by reduced elliptic curve. And this is a Dedekind domain. What is a Dedekind domain? It's an integral domain in which every non-zero proper ideals factors into a product of prime ideals.

**6:28:14** · And for any non-zero ideals alpha of A, its norm I would define as the cardinality of the quotient A mod A. And the important property is that the norm is multiplicative, meaning that n AB equals n A n B. This is the important part.

**6:28:32** · And because ideals factors uniquely into prime ideals of the Dedekind domain settings, and because the norm has multiplicative property, this one over n A S would be written as something like n A is factorized into a prime ideal, so it would be like P1 E1 P2 E2 ba ba ba PK EK. And since the norm function is multiplicative like this, this is equal to n p1 e1 n p2 e2 n pk ek.

**6:29:16** · So, because this ring is a Dedekind domain and this norm is multiplicative, we can do the exact same thing when we did for the Riemann zeta function. So, the sum of these it can be described by the product of these factors. And this only describes the affine part of the curve, but the projective elliptic curve also has the point infinity O. And to account for that extra point, uh we will also uh multiply this uh additional term. And we will define this as the local zeta function of an elliptic curve.

**6:29:47** · And the same zeta function can be built in a more geometric way. Uh instead of talking about ideals and primary ideals, and the same zeta functions can be built in a more geometric way. Instead of talking about ideals and primary ideals, we can count points. Uh so, let E bar uh be an elliptic curve over FP, and we can count points of points over FP, but we can also count points on larger finite fields like FP squared or FP cubed and so on.

**6:30:15** · And the local zeta function packages all of these point counting into one generating function, and that looks like this. So, it's uh defined as the exponent of uh this sum, where T equals P to the minus S.

**6:30:30** · And the remarkable thing is that these two perspectives are describing the same zeta function. On one side, uh we have the algebraic perspective, we built the zeta functions using ideals, prime ideals, and norms in a way that looks very similar to the Riemann zeta function. On the other side, we have the geometric perspective, uh we built it by counting points over the finite field FP, FP squared, and FP cubed, and so on.

**6:30:54** · These are very completely different two constructions. One is about ideals in a ring, and others is is counting points on a curve. But, the surprising point is that they meet. There are two ways of seeing the same arithmetic object. And this is one reason why zeta functions are so important. They let us see the same arithmetic object from two completely different angles.

**6:31:16** · And one really surprising thing is that that the complicated looking infinite object uh the zeta functions can actually be written in a very uh closed form uh like this. So, uh let's show how this works. So, the zeta function uh on the geometric side was defined defined like this. So, Z E T equals exponential of T N over N. And we know that T is P to the minus S.

**6:31:55** · And uh about the number of points over the finite field FPN.

**6:32:00** · Uh E F P N. So, we made a whole big deal out of Hasse's theorem uh getting bounds and stuff. So, um this might feel a little bit funny. But, actually we do have an explicit formula for this number. And this is P to the N plus one minus alpha to the N minus beta to the N where alpha and beta's are um roots of X squared minus APX plus P equals zero. So, the roots are alpha and beta.

**6:32:31** · And before we uh expand this and simplify this, we would first want to look at a Taylor series of one over one minus X. And this is uh sum of X to the power of N to infinity. And we will integrate both sides. So, minus ln one minus X equals uh the sum of N plus one X to the N plus one. But, uh I'll change the index to make it simple. So, x to the power of n, n, where n starts from one to infinity.

**6:33:07** · So, using this and using the fact that this can be described as uh this expression, let's look at this. This is exponential uh sigma denominator we have n and we have tn plus one minus alpha n minus beta n uh tn, right?

**6:33:30** · This is equals to uh pt over n plus tn over n minus alpha t over n minus beta t over n. And so, if we use this, we can simplify this as denominator we have uh as a denominator we have one minus pt one minus t and numerator we have one minus alpha t one minus beta t.

**6:34:15** · But, we know that alpha plus beta equals ap and alpha beta equals p. So, uh the numerator is one minus alpha plus beta equals ap, apt plus uh alpha beta equals p, right? So, pt squared. And the denominator it stays the same. And if we put uh t equals p to the minus s, we finally get this formula.

**6:34:50** · Now, you just saw that the zeta functions of a reduced elliptic curves has the form and here the denominator is kind of like a standard background part. The elliptic curve itself is really showing up in the numerator because AP has the point count data, right?

**6:35:07** · So I will take the numerator and take the reciprocals and we will define that as the local L factors of an elliptic curve. So this local L factor is like the concentrated extract of the elliptic curves at the prime P. It packs a lot of information about how the curve behaves at P into one small factor.

**6:35:30** · Now we already defined the L functions of an elliptic curve. For each prime P we had a local factor LPS and for good reduction it looked like this. We just defined it.

**6:35:42** · And when we have a bad reduction the factor is slightly different and it looks like this. Then we multiply all these local factors together for all prime P's and this gives us the Hasse-Weil L functions of the elliptic curve. So what does this mean? Each prime P gives us a small piece of information about the elliptic curve, the LPS local zeta local L functions. At good primes that information comes from counting points on the reduced finite field FP. At bad primes the curve degenerates so the factor changes depending on the type of bad reduction.

**6:36:17** · The L functions takes all these local information prime by prime and packages into the one global analytic object. And this is why the L function is such a big deal cuz it's take the data from every primes and put it into a one small function. So instead of studying infinitely many primes separately we can study this one object. We have already seen a conductor on the Galois representation side. There the conductor measured how the representation behaves at each primes, especially where it is ramified and how badly it is ramified.

**6:36:48** · For elliptic curves, we define a similar kinds of invariant. The conductor of an elliptic curve is uh NE that records the bad primes of the curve, and also how bad the reduction at those primes. Here, uh NE is defined as the product of P to the FP for all uh primes P. If E has good reductions at P, then FP equals 0, meaning that P does not appear in the conductor.

**6:37:18** · And if E has multiplicative reduction at P, then FP is defined as 1. So, multiplicative bad reduction contributes one power of P.

**6:37:27** · And if E has additive reduction, which is uh the worst, then FP is greater or equal to 2. So, it contributes a higher power of P. You can think of it as the elliptic curve version of the conductor we saw for Galois representation. On both sides, the conductors measures bad behaviors prime by prime. Chapter 5 is modular forms. Now, the word modular uh may sound familiar. You might think it has something to do with modular like number theory, but modular forms are something completely different. They are complex functions.

**6:37:59** · And if you have watched pop science videos about Fermat's Last Theorem, you have probably heard people say something like, "A modular form is about symmetry."

**6:38:08** · But what does that actually mean? What kind of function has that much symmetry?

**6:38:12** · Why would such a function appear in number theory? And does it have anything to do with elliptic curves? Uh and that we're going to find out in this chapter. There's a function called the Dedekind eta function, and it's defined on the upper half plane H. So, this H is the upper half plane on the complex plane.

### The Eta Function, Modular Group, and Modular Forms

**6:38:31** · So, if tau is in H, it means that tau uh has positive imaginary part. And the definition of Dedekind eta function is like this, where Q equals e to the 2 i pi this is uh defined to be Q to the 1 over 24 and we product and we multiply all the factors 1 minus Q to the n.

**6:38:53** · So, let's \[clears throat\] just plug in a simple value and see what happens. We will take tau equals i. So, Q becomes e to the minus 2 pi, uh which is approximately 0.00187. So, positive very small number. And eta i is Q to the 1 over 24 1 minus Q 1 minus Q squared 1 minus Q cubed and so on.

**6:39:26** · And since Q is already a small positive number, this Q to the 1 over 24, this will be very close to 1. And these factors 1 minus Q, 1 minus Q squared, 1 minus Q cubed will be numbers that are very close to 1. So, after we do the computation, this value will be This value is 0.768225.

**6:39:54** · So, why do you care about this function?

**6:39:56** · The reason is that this Dedekind eta function satisfies some very special transformations a lot. The two important ones are written here. So, eta tau plus 1 is equal to this expression and eta minus 1 over tau is uh uh this. The two important ones are written here. Uh it's about eta tau plus 1 and eta 1 over minus tau.

**6:40:18** · Now, if you look at these two formulas, there's something a little annoying. In the first formula, we have e to the i power over 12 and for the second formula, we have square root minus i tau. Of course, these are not wrong, but they make the symmetry look a bit messy.

**6:40:33** · So, what if you raise both sides to the 24th power?

**6:40:37** · So, if we raise both sides to 24th power of the both equation, we have eta eta tau plus one to the 24th. And the 24th power of this factor equals e to the 2 pi i, which is one. So, eta tau to the 24th.

**6:40:55** · And the second formula, minus one over tau 24 equals uh If you take a 24th power to this, the i terms get disappears. It's It's one. So, it's tau to the 24th uh tau to the 12th eta And it will make the formula much cleaner. So, we take the 24th power of the Dedekind eta function and redefine the function as a modular discriminant like this.

**6:41:26** · Now, the modular discriminant we just defined satisfies much cleaner transformations law. So, let's look. Modular discriminant tau plus one is by definition the 24th power of eta tau plus one. And this is equal to uh e to the i power over 12 eta tau 24th. This is basically the same thing we did previously. So, uh This is equal to eta tau to the 24th and this is just modular discriminant tau.

**6:42:00** · And how about uh the second one?

**6:42:03** · This is equal to minus one over tau 24th. And this is root two minus i tau eta 24th and this equals to tau 12 modular discriminant tau. So, the modular discriminant satisfies two very clean symmetry laws. From these two properties, we eventually get the most general transformation law. It looks like this. Modular discriminant A tau plus B over C tau plus D is equal to C tau plus D to the 12th power modular discriminant tau.

**6:42:45** · The reason why this formula holds from these properties is because modular group is generated by two transformation tau to tau plus one tau to minus one over tau. And we will come back to that soon. For now, just remember that shape of this formula. Roughly speaking, functions satisfying these kind of transformation law are what we call modular forms.

**6:43:11** · Here, the exponent 12 is we call it the weight. And for other modular forms, this number can be different. Now, let's look at another important families of modular forms, the Eisenstein series. The Eisenstein series are defined for even number K greater equal to four as this expression. So, 1 minus 2K over BK. This BK is Bernoulli number. I'm not going to go deep into this. You can just think of as a constant depending on K.

**6:43:43** · And here's the sum of sigma K minus one N Q to the N. Sigma K minus one N here means the sum of all K minus one's power of the positive divisors of N. So, for example, if N equals six, sigma K minus one six equals one plus two to K minus one plus three to the K minus one plus six to the K minus one.

**6:44:07** · And here Q is the same Q before. Q equals E to the 2 pi I tau. Now, the important thing is that this function also satisfies a modular transformation law for every gamma two by two matrix in special linear group. The Eisenstein series of a tau plus b over c tau plus d is equal to c tau plus d to the k e k tau.

**6:44:44** · One thing we notice before we move on is that this e k has non-zero constant term. Uh the q expansion starts with one, right? Whereas the modular discriminant had no constant term. Now we need to introduce the space where modular form lives. This space is called Poincaré upper half plane. Uh I think this is French. Uh I don't really know how to pronounce it. Anyways. Um it's a set of complex numbers whose imaginary part is positive.

**6:45:12** · So set of complex numbers that the imaginary parts are positive. So So the upper half plane of the complex plane. So if we write tau equals x plus i y and if we know tau is in this Poincaré upper plane, we know that y is greater than zero. This is natural domain for modular forms. Functions like Dedekind eta functions, modular discriminant, or the Eisenstein series are all functions defined on this Poincaré upper plane.

**6:45:39** · And their special transformation law comes from moving points around and inside the space. Now we want to introduce the modular group. Uh the basic idea is this. Special linear group z, uh sl2z, can act on the upper half plane h. In other words, h becomes a sl2z set.

**6:46:02** · So we take a matrix, any matrix from the special linear group, a b c d, and if we define a gamma tau as a tau plus b over c tau plus d, this gamma is a group action and h, Poincaré upper plane, becomes a special linear two group set.

**6:46:18** · Uh remember what it means for some set to be a G set. If a group G uh uh acts on a set X, it needed to uh satisfy some conditions. First, E star X to be X, and G1 G2X has to be same as G1G2 X.

**6:46:44** · So, let's show that this group action satisfies these two. Uh first of all, E star X. So, E here is the identity element of the special unitary group, which is a 2 by 2 identity matrix. So, if the identity matrix acts on tau, uh what do we get? Uh from by definition, we have tau plus zero over zero plus one, and this is tau. So, the first condition we satisfy.

**6:47:13** · And uh how about the second one?

**6:47:16** · We will take arbitrary gamma one and gamma two from special unitary two groups. So, gamma one we will write it as A B C D, and gamma two uh E F G H. Now, let's compute this G1G2X. Uh in this case, it's gamma one gamma two X. Gamma one gamma two tau.

**6:47:38** · So, what is gamma one gamma two? This is also a 2 by 2 matrix. It's AE plus BG uh BF plus AF plus BH C plus DG CF plus DH. So, this is equal to AF plus BH over C plus DG tau plus CF plus DH. And on the other hand, how about uh the first one? So, gamma one acting on gamma two tau.

**6:48:25** · This is actually um gamma one acting. And uh what is gamma two tau? Gamma two tau is E tau plus F over G tau plus H. So, if gamma one ABCD acts on this uh complex number, it becomes A tau plus B over C tau plus D.

**6:48:59** · Uh plus D.

**6:49:03** · So, if you multiply G tau plus H here to both the numerator and denominator, these two becomes the same. So, the uh second uh second So, this group action satisfies the second rule to be a group action. Now, there's actually one more thing we have to check. Is this operation even well defined as an action on H? In other words, uh if tau is in H, do we always have gamma tau on H?

**6:49:32** · Because if we start with something like one plus I and then the transformation sends it to three minus I, then we are no longer in the upper half plane, and that would not be an action on H. So, we want to show that the result, gamma tau, is also on the upper half upper plane. So, we examine the imaginary part of gamma tau, which is imaginary part of A tau plus B, C tau plus D.

**6:50:00** · And to do this, um I will multiply C tau bar plus D over C tau bar plus D. And since this complex number and complex number conjugates uh the product is a real number, so this is the absolute value of zeta plus t squared over one. And image, if you expand this, we have a c tau bar plus a d tau plus b c tau bar plus b d.

**6:50:33** · Oh, a c tau tau bar. But a c tau tau bar and b d are both are uh real numbers, so we can just wipe this out. And the imaginary part of tau and tau bar has the same absolute values and different signs, so this is equal to a d tau minus b c tau.

**6:50:55** · So, if you sum it up, this becomes the imaginary part of a d minus b c tau. And we know that a d minus b c equals one because uh a b c d is uh uh in the special linear two group, which means that the determinant a d minus b c equals one. So, this is equals to imaginary part tau over c tau plus d squared. So, we know that this is uh positive.

**6:51:25** · So, now I've shown that special linear two group really acts on the upper half uh Poincaré upper plane. And the modular group here is defined as the special linear two group. Uh there's one small point we should mention here. The matrices I and minus I act on the upper plane in exactly same way cuz you put I and minus I here and it gives the same result. So, the actual transformation only depends on the matrix up to plus or minus I.

**6:51:55** · Uh because of this, some books define the modular group as special linear two group modulo uh I and minus I uh the quotient group. But in this book, I will use the convention that the modular group means the special linear group. Uh, this is slightly cleaner for our algebraic discussion. We have just defined the modular group G as special linear group Z.

**6:52:23** · The surprising thing is that all of these transformation can be built from two different, uh, basic moves.

**6:52:31** · The first one is sending tau to tau plus one. So, this just shifts the upper half plane one unit to the right. And the second one, uh, sends tau to minus one over tau. This is much less obvious transformation, but, uh, this is the other basic move. So, the theorem says that every elements of the modular group special linear two group can be built by combining these two operations. For example, the transformation that sends tau to two tau plus one over tau plus one.

**6:52:58** · This transformation, uh, can be represented as a composition of T and S. So, T T S and T. Remember earlier when we said that the transformation law for modular discriminant worked on these two transformations, and then we basically said it works for all special linear groups. Um, this is the reason because every element of the special linear group can be built from these two generators. Now, we're going to learn about fundamental domain of the modular group.

**6:53:31** · A fundamental domain is a region in H containing exactly one representative from each orbit of the action. And for the modular group special linear two group, a fundamental domain, uh, looks like this.

**6:53:44** · So, we take all the points in the Poincaré upper plane whose real parts is between, uh, plus one over two and minus one over two. And that gives a strip here. And then we remove the parts inside the unit circle. So, we can only keep the points where, uh, uh, the absolute value of tau greater than one.

**6:54:03** · This remaining region here, the remaining region, uh, is the standard fundamental domain. So, what does it actually means that this contains exactly one representatives from each orbits? In group action, remember orbit, what was an orbit? Let's look at the situation where the modular group acts on the Poincaré upper plane. Pick one point from the upper half plane, for example, I'll pick this point. And this point can be moved around using modular transformation.

**6:54:33** · For example, um, we had modular transformation that sends tau to tau plus one, right? So, this point can be moved to this point using modular transformation. And this point can be also moved to this point because we can move tau to tau plus two.

**6:54:49** · And we can also move this point to this point. And by applying more modular transformation, we get many different points in H. So, this point can be moved here, this can be moved here, this point can be moved here by some using a random modular transformations. And instead of all orbits that can be reached from the original point by modular transformation, it's called the orbit.

**6:55:11** · So, in this pictures, points with same color belongs to the same orbit. So, the red ones, these are the points that lies in the same orbit. The blue ones, these are one orbit.

**6:55:24** · So, what does it mean that the region is a fundamental domain? It means that the region contains exactly one representatives from each orbit ignoring boundary overlap. So, this region here, we said that the fundamental domain for a modular group was this region. This region exactly contains one points for each color. So, one red here, uh, one purple here, one blue here, one green here.

**6:55:47** · Conversely, if you choose any points inside this fundamental domain, you can think of it as the representatives of some orbit. And every points in complex upper half plane, uh for example, I will choose uh any random point, and this point can be moved inside to the fundamental domain by some modular transformations. Before we define modular forms properly, we need one more piece of language, and that is congruent subgroups.

**6:56:13** · So far, the main groups we have seen is the full modular group, which is special linear 2Z acting on the upper-half plane. But in many parts of number theory, as well as you want to elliptic curves enter the story, we do not always use the full modular group. Instead, we use often uh we often use smaller subgroups of special linear group defined by congruence conditions on the entries of the matrix. The principal congruence subgroup of level N is defined uh by this.

**6:56:43** · So, the collection of all ABCD's in special linear group that is uh congruent to the identity matrix modulo N. And the Hecke subgroup, we have two types. For example, gamma zero N here is the set of all matrices in special linear two group uh that satisfies a C uh equals zero modulo N.

**6:57:03** · The reason we introduced this now is that modular forms do not always exist for the full modular group. We can also define modular forms for congruent subgroups like this, uh gamma zero N. And later, this number N will be extremely important because it will match the conductor of an elliptic curve.

**6:57:22** · Now, let's talk about cusps. This is slightly strange word at first because a cusp is not an ordinary point inside the upper-half plane. Instead, it's a kind of boundary point that we add when you want to understand the modular group action more completely. The most important cusp to keep in mind is I infinity. This just means that tau's go straight upwards in the upper-half plane with uh imaginary tau uh reaching infinity.

**6:57:49** · Now, let's see why rational numbers appear here. Take a modular transformation gamma tau equals a tau plus b over c tau plus d.

**6:58:01** · And here, what happens if tau goes to i infinity?

**6:58:09** · When tau is very large, the dominant terms on the the denominator would be c tau and the dominant term on the numerator would be a tau. So, roughly, this will approach a over c as tau reaches i infinity.

**6:58:24** · So, under modular transformations, the points i infinity can be sent to rational boundary points at this irrational number. And if c equals 0, let's say it's an infinity. So, the natural set of cusps is the union with rational number set with i infinity. Later, when we define modular forms, we will care not only about how our function behaves inside Poincaré upper plane, but also how it behaves on the cusps. Finally, the definition of modular form.

**6:58:56** · A function that goes from h to c, we call it a meromorphic modular form of weight k for a congruent subgroup h if number one, f is uh meromorphic on h. So, a meromorphic function is a function that is holomorphic except for isolated poles.

**6:59:15** · So, it's allowed to blow up at some isolated points uh like, for example, 1 over z blows up at z equals 0. But, it's not allowed to have arbitrary bad behaviors. I will not uh go deeper in this. And the second one is the most important one, modular conditions. For every gamma uh from congruent subgroup, this has to hold. So, f gamma tau is equal to f a tau plus b over c tau plus d. So, this function value equals c to plus d to the K F tau.

**6:59:48** · And condition three is about what happens at the cusp. Uh remember, if we plug T equals 1101 to this modularity condition, we have F tau plus 1 equals uh C tau plus D equals 1, so F tau. So, F is periodic with period 1. And when we have a period 1 function, we can write it using a Fourier expansion. Remember, uh since this we said Q as E to the 2 pi I tau.

**7:00:23** · And the Q expansion is written like this. And is integer and A N Q to the N.

**7:00:33** · Now, meromorphic at the cusp means that in Q expansions, negative powers of Qs are allowed, but only finitely many of them. So, it will look like something like uh A minus 3 Q minus 3 plus A minus 1 Q minus 1 plus A 0 plus A 1 Q 1 plus blah blah blah. This cannot go forever in this direction. It cannot have infinitely many negative power terms going downwards forever.

**7:01:02** · Types of modular forms. A modular form is a meromorphic modular form that is holomorphic everywhere, including at the cusp. And this means that its Q expansion at any cusp has no terms with negative exponents, so it start with N equals 0. And a cusp form is a modular form that vanishes at the cusp. So, let's see what it means at the cusp I infinity. Since Q equals E to the 2 pi I tau, we have Q reaching 0 at the cusp.

**7:01:33** · So, if F has Q expansion F tau equals A 0 plus A 1 Q plus A 2 Q square plus blah blah blah. All the terms with positive Q powers will disappear and it will reach zero. So, vanishing at the cusp means exactly the constant term A zero is zero. And that's why at I infinity the cusp form condition is uh equivalent to saying A zero equals zero.

**7:02:02** · Now, let's introduce a piece of notation that makes the transformation a lot much shorter, and that is the slash operator. For a function F and integer K and a matrix in uh general linear group, the slash operator is defined like this. So, F bar K gamma uh tau is determinant gamma to the K over two and C tau plus D to the minus K F gamma tau.

**7:02:27** · So, you might wonder why the determinant appears here. For the modular group, uh which is a special linear two group, the determinant is always one. So, this factor does nothing.

**7:02:38** · But, this notation is often used for general matrices as well, not only matrices with determinant one. So, the determinant factor is included to make the notation work in that more general setting. Uh the point of this notation is that it turns the usual modularity condition into a very short equation.

**7:02:56** · Instead of writing F A tau plus B over C tau plus D equals C tau plus D to the K F tau every time, we can just write F bar K gamma equals F. And there's one property that I want to mention here. That is uh for every matrix AB from general linear group F bar K A bar KB uh so, uh two slash operator notation is actually equals to F F K AB.

**7:03:37** · So, now uh let's prove this.

**7:03:42** · So, F bar KA bar KB This is equal to determinant B K over 2 C B tau plus D to the minus K DB. So, CB and DB here this means that these are entries from B. Uh so, B we are writing B as this. Okay?

**7:04:17** · And we have F bar K A B tau. So, we have determinant B K over 2 CB tau plus DB. And about this F bar KA B tau, uh we have determinant A K over 2 CA B tau plus DA and F A B tau.

**7:04:57** · Um so, if we regroup this, we have determinant AB over 2 over 2 and we have F AB tau and here CB tau plus DB and I will write B tau explicitly, which is CA uh A B tau plus BB over CB tau plus DB plus DA. Okay, and then we will compute this. And this will give us tau.

**7:05:47** · CAB plus DACB DA CB And about the constant terms, it will be it will be CABB CABB plus DADB. And on the other hand, we will compute matrix multiplication AB.

**7:06:19** · So, AA BA CA DA BA AB BB CB DB. So, our goal is to show So, our goal So, our goal here is to show that this is DAB. So, what is CAB here?

**7:06:43** · Uh this is second row, first column, so it's CAB AB plus DACB.

**7:06:58** · And how about DAB?

**7:07:01** · DAB is equal to second row, second column, so CABB plus DADB. DB and these are the same. So, this is CAB tau plus DAB. And if you uh consider all these, This is equal to F bar K AB. So, we uh prove this property.

**7:07:35** · Now, we can start asking a slightly more structural question. We have defined modular forms, but what happens if we collect all modular forms of a fixed weight? Do they form some kind of algebraic object? A vector space? Maybe a ring? Can we talk about bases and dimension? And the balance formula gives us the first clue here.

### Spaces of Modular Forms and the Petersson Inner Product

**7:07:55** · Roughly speaking, this formula says that if F is a non-zero modular form of weight K, then the total number of zeros and poles of F, counting the right way on the fundamental domain, is controlled by K.

**7:08:08** · So, more precisely, the total weighted orders of vanishing is K over 12. So, let F be a non-zero meromorphic modular form of weight K for the full modular group. And the sums of all orders of zeros and poles of F in the fundamental domain, uh weighted by the stabilizer orders of the points, is constant, which is K over 12.

**7:08:31** · So, a zero here means that a point where the function becomes zero. And a pole is where a function blows up to infinity. Uh so, like if a function F is something like 1 over Z minus 3 cubed plus 1 over Z minus 2 squared.

**7:08:48** · Here, Z equals 2 and Z equals 3. They blow up, right? So, uh we say that uh this function has poles in Z equals 2 and Z equals 3. And the order is uh 2 and 3.

**7:09:01** · And here, I is uh just I and rho is e to the 2 pi i over 3. And this is infinitely And this infinity means cusp. These three are in These three are, for whatever reasons, uh treated differently, and they are weighted by a 1 over 2 and 1 over 3. And these are all the other zeros and poles of the function. So, the important point is not the exact technical form of this formula right now for us.

**7:09:29** · So, the important point is not the exact formula right now. The important point is that once the weight K is fixed, the function is heavily constrained. Modular forms have a limited freedom. In other words, it start to make sense to ask for a basis or dimension and an actual linear algebraic structure on modular forms.

**7:09:52** · So, the balance formula tells us that modular forms have limited freedom. And in fact, for a given weight K, the spaces of modular forms and cos forms are finite dimensional complex vector spaces. And this holds true for all kinds of subgroups, whether the group is the full modular group or the congruent subgroups like gamma zero N. MK here denotes the space of modular forms and SK here means the set of cos forms.

**7:10:18** · And this is a big deal because now modular forms become something we can study using linear algebra.

**7:10:25** · We can ask what is the dimension of this space? Can we find a basis? Or can we write every modular forms as a linear combinations of some standard modular forms?

**7:10:35** · And when we talk about modular forms from now on, the subgroup can often be confusing because sometimes the subgroup will be the full modular group and sometimes it will be a congruent subgroup gamma zero N. They are similar, but there are also many differences. So, it's important to distinguish between them.

**7:10:52** · If we write MK and SK without specifically mentioning the associated subgroup, we mean the full modular group. And if we write MK gamma zero N SK gamma zero N like this, explicitly mentioning the subgroup, then we usually mean a congruent subgroup. And in some cases, we can actually compute the dimension explicitly. For example, when the weight is a k equals 2 and the group is gamma zero n, there is a dimension formula for the space of cusp forms.

**7:11:22** · So, we can literally hand compute the dimensions of this modular group ourselves. Of course, I'm not going to derive the formula here. The point is just that these spaces are concrete enough that we can talk about their dimensions. And this is spoiler, but this will become very important later. Another structural fact about the space of modular forms is that the space of modular forms can be split like this.

**7:11:50** · So, the space of modular forms is decomposed into the Eisenstein series and the cusp form space. Of course, this is only for the full modular group. So, what does it mean? It means that if we take any modular forms from the space of modular forms, this can be uniquely written as c e k plus g, where g is a cusp form.

**7:12:17** · And if you think about it, this is actually very obvious \[clears throat\] because earlier we saw that the Eisenstein series e k has constant term one, right?

**7:12:32** · And if f has constant term a zero, we can choose a c to be a zero and then f minus a zero e k has constant term zero. But a modular form with constant term zero is a cusp form, meaning that f minus a zero e e k is a cusp form. And that's why every modular form can be split into Eisenstein part and the cusp form part.

**7:13:02** · Now, think back to what we did in linear algebra. Once we had a vector space, we did not stop there. We introduced an inner product. And once we had an inner product, we could talk about things like length, norm, and orthogonality. We want to do the same kind of thing here.

**7:13:20** · We have these uh finite dimensional vector spaces of modular forms like mk or sk. So, we want to know if it's possible to define an inner product on the space. Can we say that two modular forms are perpendicular? Can we measure the size of a modular form? And the answer is yes. The inner product we use is called the Peterssen inner product.

**7:13:42** · It's defined on the cusp forms, so f and g here uh are cusp forms, and it's defined by this equation. You do not need to memorize this integral right now. The important part is the role it plays. Now that we have the Peterssen inner product, the space of uh cusp form with weight k, skh, becomes more than just a vector space.

**7:14:07** · It becomes an inner product space, so we can talk about geometric ideas inside the space of functions. For example, the norms of a cusp form is defined as the square root of the uh Peterssen inner product with the same uh function. And two cusp forms are said to be orthogonal if their Peterssen inner product is zero.

**7:14:29** · So, the slide says that this gives the space of cusp form with weight k uh the structure of a Hilbert space. Very briefly, a Hilbert space is an inner product space that is complete. Complete means that if a sequence of vectors should converge according to the norm, then its limit always uh stays inside the space. It's similar to the analytic constructions of QP. In our case, we don't need to worry too much about the technical condition.

**7:14:58** · \[clears throat\] Now, let's look at something a bit different. So far, modular forms were functions on the upper half plane, but once we write them as Q expansions, uh like this F tau equals the sum of A and Q to the N, we got a sequence of numbers A0 A1, A2. The coefficients of the Q expansion the coefficients of the powers of Q in the Q expansions of the modular form. And mathematicians know there's something interesting.

### Hecke Operators and Hecke Forms

**7:15:32** · For some very important modular forms, these coefficients are multiplicative. So multiplicative means that tau MN can be split up to tau M tau N for some co-prime M and N. For example, we have the modular discriminant here. Here uh the coefficients of Q squared equals minus 24. I'll just write it as like the function like this. And the coefficients of Q cubed is 252.

**7:16:03** · So if I multiply this together A2 A3 um take out your calculator. So minus minus 24 times 252 equals minus 6,048. Minus 6,048 is here. So it's A6. Uh maybe we try another one. So A3 times A4.

**7:16:30** · A3 is 252.

**7:16:33** · A4 is minus 1472. And this is equals to 200 52 times 1472. This is equal to uh 370944.

**7:16:51** · 370944.

**7:16:53** · We we found it here. This is exactly A12. So why does this happen? Uh we don't know. Uh we just assume that something very systematic is going on here. And on the other hand, uh, modular forms, the space of modular forms and cusp forms, they were uh, finite dimensional vector spaces. So, we want to actually find good basis elements of those spaces explicitly.

**7:17:18** · So, we need some kind of tool to solve these problem I just mentioned. And that is where Hecke operator enters.

**7:17:25** · Now, let's pause for a moment and talk about multiplicative functions, because this language will keep appearing when you talk about Fourier coefficients. So, what is a multiplicative function? A function f that goes from natural numbers to complex numbers is multiplicative if f 1 = 1 and for any two coprime integers m and n, f mn = fm fn. So, if f is a multiplicative function, if you take like 12, this is equals to f3 f4. You can uh, split like this.

**7:17:56** · Some examples of multiplicative functions are here. So, sigma n. Sigma n is just the sum of divisors of n. So, of course, positive divisors of n. So, for example, sigma 6 equals to 1 + 2 + 3 + 6. Tau n is the number of divisors of n. So, tau 6 would be 4 cuz 6 has four divisors.

**7:18:21** · And this phi n, this is called the Euler phi function. It means the number of integers 1 to n that are relatively prime to n. So, for example, uh, phi 12. The number between 1 to 12 that are uh, relatively prime to 12. So, 1, 2, 3, no, 4, 5, 6, 7, 8, 9, 10, 11. So, uh, phi 12 equals 4.

**7:18:48** · And sigma k n is the sum of k-th power of the positive divisors of n. So, um, phi k, for example, 6 would be 1 + 2 to the k + 3 to the k + 6 to k. These are all multiplicative functions. And one nice property is that if f is multiplicative, then gn defined using fn like this is also multiplicative. So, let's prove this.

**7:19:15** · So, we want to prove that for any co-prime integers m and n, we want to show that g mn is equals to gm gn. So, let's look at g mn. This is the sum of fd, where d is a positive divisors of mn. But if d is a positive divisors of mn, we can write d uh equals d1 d2 for d1 uh is dividing m and d2 dividing n cuz m and n are co-prime.

**7:19:54** · So, we can write uh d1 dividing m, d2 dividing n, f d1 d2. But f d1 d2 equals f d1 f d2 because we know that d1 and d2 are co-prime since m and n are co-prime, right?

**7:20:10** · And we will change the order of the sum like this, d2 dividing n, f d1 f d2.

**7:20:19** · And this is equals to we can take this out, right?

**7:20:23** · So, d1 dividing m, f d1, d2 dividing n, f d2. See what we've got?

**7:20:32** · This is fm fn. So, we proved this formula. Now, we can immediately use this to prove some of the examples above are multiplicative. For example, sigma n uh we can write sigma n as the sum of ds, right? But fx equals x is obviously this multiplicative, right? Uh since this D is a multiplicative function, automatically sigma n becomes multiplicative because of this formula. Uh same as tau n.

**7:21:05** · Tau n, we can write it like this, the sum of one when you have a divisor. Uh since the constant function f 1 equals 1, f n equals 1 is obviously multiplicative, tau n is also multiplicative. And same with sigma n.

**7:21:21** · D to the power of k is multiplicative, right? If I define f n equals n to the power of k, of course m n equals f m f n. So, uh sigma k n, this is multiplicative. So, finally we look at Hecke operators.

**7:21:38** · Let n be an integer greater or equal to 1, and let M n be the set of integer matrices a b c d with determinant n. So, a d minus b c equals 1. The Hecke operator of index n, T n, um the definition looks like this. So, T n applied to f equals n to the k over 2 minus 1, sum, and we sum all these uh slash operators.

**7:22:03** · And uh now we look at this gamma 0 1 slash M n. So, what is this?

**7:22:09** · We know that gamma 0 1, this is just equal to the full modular group, special linear 2 group, right?

**7:22:15** · This means that we let this gamma 0 1, uh aka special linear 2 group, act on M n by left multiplication. And then we look at its orbits of this action. In the sum, we choose one representatives from each orbit, and we uh add the sums.

**7:22:32** · The important fact about Hecke operators is that if M is a modular form, so let f be an element of M k, then after applying the Hecke operators, this T n f is also in M K meaning that this is also a modular form. So T N is a linear operator that goes from the space of modular forms to the space of modular forms. So let's show this. So we pick one gamma from special linear group.

**7:23:05** · And we want to show that T N F is again a modular form, right? So we compute the slash operator and we want to show that this is again equals to T N F.

**7:23:19** · So T N F bar K gamma, this is equals to by the definition N K over 2 minus 1 and we uh look at each representatives of the orbit gamma 0 1 slash M N and F K mu K gamma, right? But we know that this is equals to F bar K mu gamma, right? We proved this. So N K over 2 minus 1 sum F bar K mu gamma.

**7:23:56** · But here, uh look at what gamma is doing. Gamma is just re-indexing the sum. Right multiplication by gamma uh sends M N to itself because gamma is determinant 1. So the term F K mu gamma run through the same collection of F K mu. Therefore, uh we can write this like this. And this is uh the definition of T N F, right? So we proved that T N F is again a modular form of weight K.

**7:24:30** · So let's rewrite the definitions of Hecke operators. So T N F uh tau, this was equal to N K over 2 minus 1 sum gamma 0 1 F on MN and we add F bar K gamma tau.

**7:24:52** · Now, this definition we just wrote down is correct, but if we actually want to compute this, this is kind of painful and complicated because what are we supposed to do? For every N, find representatives in gamma 0 N acting on MN then apply this slash operator to each one and then add everything up. Uh that's happening, fine, but it's not the way we want to calculate because usually when we use a modular form, we look at its Q expansion, right? So, instead of staring at these matrices, we want to ask more concrete questions. What does TN do to the coefficients of the Q expansions?

**7:25:25** · And this is exactly what this formula tells us. The new Fourier coefficients of Q to the H is computed like this when Hecke operators is applied to F. So, let's prove this formula.

**7:25:40** · Before we do this, uh for this computation, we will use a standard set of representatives for the left gamma orbits in MN. So, we will pick gamma from the set A B 0 D where AD equals N and B ranges from 0 to uh D minus 1. Okay, so let's go.

**7:26:04** · TNF tau this is equals to uh by the definition of Hecke operators and K over 2 minus 1 and AD should uh equal to N. AD equals N and B ranges from 0 to D minus 1.

**7:26:25** · And we are adding uh remember the slash operator notation? So, we had first determinant determinant of the matrix equals AB and AD equals N. So, N K over 2 and we had c tau plus d, right? But c here is zero, so we only have d to the power of minus k. And we have uh f gamma tau, which is a tau plus b over c tau plus b, but c equals zero here, so it's d.

**7:26:53** · And since we know the q expansions of f tau, uh let's use it to this uh calculation. So, we have n uh k minus 1 uh using this and we add for a d minus n and b ranges from zero to d minus 1 and we have d to the minus k and we uh let m ranges from zero to infinity

**7:27:22** · and we have a m q to the h, but q was equal to e to the 2 pi i tau, right? 2 pi i and this big thing acts as tau, so a tau plus b over d and we also have m here.

**7:27:40** · And I want to um uh simplify this a bit, so we have n d k minus 1 uh a d equals n b ranges from zero to d minus 1 and we have d to the minus k and we will take this out and we will change the order of the sum a little bit, so n k minus 1 a d equals

**7:28:06** · n and we will take the sigma out, so m ranges from zero to infinity and we have d to the minus k and since we moved the sigma here, we can take this out, so a m uh q equals to e to the 2 pi i tau, right? So, this this thing is q to the power of a over d m and we have B range from 0 to D minus 1 and we have E to the 2 pi IM over D B.

**7:28:43** · And now we want to focus on this. So we'll take this up. So we are summing when B ranges from 0 to D minus 1 E to the 2 pi IM over D B. And let's go case by case. If D divides M, what happens? This value this value is just 1, right? So the the total sum equals D.

**7:29:12** · And how about D does not dividing M?

**7:29:15** · Here we can put E to the 2 pi IM over D as Z and what we get this is a geometric sequence. So the sum will be just summing up the power the B's power of D which is using the formula Z minus 1 first term first term is equal 0 so D 2 Z to the D minus 1 but Z to the D equals 1, right? So this is 0.

**7:29:50** · So this means that we only have to consider the case where D divides M, right?

**7:29:57** · So we will put N as JD for some integer J. So this becomes N to the K minus 1. AD equals N when M ranges from 0 to infinity J also ranges from 0 to infinity, right? So J ranges from 0 to infinity D to the minus K AM but M equals JD Q A over DM but A over D I know M over D equals J, right? So, this becomes AJ.

**7:30:30** · And this, since we only consider the case where M is a multiple of D, this becomes D. So, we uh uh we plus one here. And we also will make a substitution. We will put AJ equals H.

**7:30:45** · So, this becomes uh when J ranges from zero to infinity, H ranges from zero to infinity. So, H ranges from zero to infinity. And for J and D to exist, A should divide H. And since AD here was N, A should divide also N. That means that A should divide the GCD of N and H.

**7:31:11** · And we have uh D over N to the power of K minus one. And D over N is equals to one, right? So, we have A to the K minus one. And we have A uh JD. J equals A to the H uh A over H. And D over A over N. And we have uh finally Q to the H.

**7:31:35** · So, we're done. This is the new Fourier coefficients. And if I just uh change A to D, this becomes this formula. So, we have proved this formula. So, here are some main properties of the Hecke operators. The first and most general one is this multiplication formula right here.

**7:31:54** · So, TM TN equals um like this, okay?

**7:31:59** · Uh this formula can be proved from the Q expansion formula we just derived. There's not a clever trick in this proof. We know the formula for the coefficients of Q to the H in TNF, right? So, you apply that coefficients twice here. But like, the proof cannot be that messy. So, I personally don't like it. Uh it's mostly bookkeeping with divisors. So, for our purpose, it's not really the part we need to spend time on.

**7:32:23** · So, we will take this multiplication formula as given and from this formula we will prove these three properties below. The first one says that TM TN equals TN TM. What do we call this? We call this uh that they operate commute. And this is obvious from this formula. TM TN equals TN TM. Uh we change M and N and uh it's the same. And about the second one.

**7:32:50** · If GCD M and N equals 1, what is TM TN?

**7:32:56** · So, only possible values of C equals 1, right? So, we put C equals 1 and we have TMN right from the formula. So, TM TN equals TMN uh if M and N are coprime. And the third one, it's like a recurrence formula. So, uh we will put M equals P to the R and N as P. So, what do we get? T P to the R TP equals the GCD of the two equals P.

**7:33:27** · So, the possible values of C will be 1 or either P. So, let's put C equals 1 and it becomes T P to the MN, which is P to the R plus 1. Uh plus when we put C uh as T P to the K minus 1 uh T MN over C squared equals P to the R minus 1.

**7:33:53** · Uh so, we prove this formula. And the last one, we're not going to prove this, but Hecke operators are self-adjoint with respect to the Peterssen inner product, meaning that the Peterssen inner product of TN F and G is equal to F and T and G. And spoiler alert, a bit later we'll use this uh commutativity property together with the self-adjointness to show something really cool. And those two words should sound familiar from linear algebra.

**7:34:22** · Remember, each Hecke operator is TN was a linear operator on the space of modular forms. So, once we have these operators, the natural thing we can ask is can we find eigenvectors of these operators? And that's exactly what a Hecke form is. A Hecke form is a modular form that is an eigenvector for every Hecke operator is TN all at once. And this is the surprising part. We are not saying that F is an eigenvector for just one operator is like T2 or for a few selected operators.

**7:34:53** · We are asking for something much stronger. For every N greater or equal to 1, the operator TN sends F back to the scalar multiplication by itself. And that is a very rigid and strong condition because a random modular form will not usually behave this nicely under all Hecke operators at the same time.

**7:35:13** · And that is a very rigid and strong condition because a random modular form will not usually behave this nicely under all Hecke operators at the same time. But the forms that do satisfy this condition are exactly the ones we want to focus on. And they are called Hecke operators or Hecke eigenforms. And a Hecke form is said to be normalized if its first Fourier coefficients equals 1.

**7:35:36** · And for a normalized Hecke form, the eigenvalue is the nth coefficients.

**7:35:41** · So, AN.

**7:35:43** · This is because if F tau looks something like this, A to the H, Q to the H, then the Q1 coefficients of TN F will be how do we compute this? We have the formula. So, D dividing N H and D D K minus 1 A N H over D squared.

**7:36:11** · So, so if we put H here, the only possible values of D equals 1, so this becomes 1 to the K minus 1 A and 1 over D squared, so this is just A1.

**7:36:27** · But since F is a Hecke form, we also have T and F equals lambda F. And comparing the Q T1 coefficients of each side, we have lambda equals A1. And compare the Q coefficients on each side, this gives AN equals lambda A1. But since F is normalized, if A1 equals N, lambda becomes AN. So from now on, we will usually be looking at only normalized Hecke forms.

**7:36:57** · Now we can finally see why Hecke forms are so useful. From the properties of Hecke operators, we can prove that the Fourier coefficients of a normalized Hecke form satisfy multiplicative relations. Because if F is a normalized Hecke form, we have T MN equals TM TN for co-prime integers MN, right? And we apply these to F, which becomes TM TNF. And TM and F equals A MNF.

**7:37:32** · And this TM TN F equals TM ANF, and we can take the AN out, so this becomes AN TMF, and this is equals to AN AMF. So AMN equals AN AM, so we prove that the Fourier coefficients of Hecke operators are multiplicative.

**7:37:55** · So earlier, we said that the coefficients of many modular forms are multiplicative, but now we see what's going on. Those modular forms we looked at are actually special ones called the Hecke eigenforms. And there's also a second relation for prime powers.

**7:38:10** · Earlier, we saw that the Hecke operators had this recurrence P T P T R + 1 = T P T P K T P T R P P K - 1 T P to the R - 1. And And similarly, if we apply this to F in both sides, we easily get this recurrence formula for Fourier coefficients of Hecke forms.

**7:38:40** · So far, we have talked about Hecke forms. And honestly, the condition for being a Hecke form was pretty strong. A Hecke form has to be an eigenvectors for all Hecke operators T N at the same time. And simultaneous diagonalization is not something that happens for easily. So at this point, we might wonder, do we actually have examples of Hecke forms? And the answer is yes. The Eisenstein series, which we already know quite well by now, turns out to be a Hecke form.

**7:39:08** · So let's show that the Eisenstein series is a Hecke form. So we want to show that for any N T N E K equals lambda E K.

**7:39:21** · And if you see And if you see the Eisenstein series, there's a constant one in this multiplied factors on the front. But that constant we can just think that it will be carried along. So it's not the main part here. It's not the main issue. I can think that it will match up correctly. So we want to show that So we will show that this part of the Eisenstein series is a Hecke form.

**7:39:47** · That's enough.

**7:39:49** · So we have the formula T N F. This was equals to So we have this coefficients formula. And And I will define F tau as the sum of uh sigma k minus 1 h q to the h when h ranges from 1 to infinity. And we will show that this F is a Hecke eigenform. And here uh let's look at the coefficients of q to the h of uh T n f.

**7:40:26** · And by the formula, this is equals to d dividing n h d to the k minus 1 sigma k minus 1 n h over d squared. And remember, this was the coefficients of q to the h of T n f, right? So, we want this to be some uh lambda multiple of sigma k minus 1 h. And actually, we will show something stronger. We will show that um uh this is much stronger than this one.

**7:41:04** · And if we show this one, this one is automatically proved. So, it's enough to show that this equation holds. So, we want to show that this holds for all n and h. And from this expression, we can see that both sides are multiplicative in the pair n h. So, both sides are multiplicative in pair n, h. And So, I'll explain the term uh pair multiplicative here briefly.

**7:41:35** · Um if F is a two variable functions for n and h, and if F n1 n2 h1 h2 can be split to F n1 h1 F n2 uh h2 whenever n1 h1 and n2 h2 are coprime, we call that F is pair multiplicative. And here, uh the right-hand side and left-hand side is both pair multiplicative.

**7:42:01** · Because for the right side, uh this is clear because the sigma K, we know that it's already multiplicative. And for the left side, um remember the basic fact we saw earlier, if F is multiplicative, uh D dividing N F D is also multiplicative for N. Uh and this is basically the same idea, but now with two variables. So, this means that it's enough to check the identity for N equals P to the A and H equals P to the B.

**7:42:29** · Because if we look at any pair multiplicative function, uh F N {comma} H, uh N and H can be factorized into the product of primes. So, P1 alpha 1, P2 alpha 2, blah blah blah Pn alpha n.

**7:42:44** · H can be also factorized, P1 beta 1, P2 beta 2, uh Pn beta n. And since F is pair multiplicative, this is equal to the product of F, uh Pi alpha i, F Pi show that uh the two are the same for N being the power of prime P and H also being the power of prime.

**7:43:13** · This means that it's enough to check the identity when N equals P to the A and H equals P to the B. And without loss of generality, we'll put B greater or equal than A. So, if we look at the left-hand side, we have D dividing the GCD of N and H, right? The GCD is P to the A. Uh so, I'll put D equals P to the J. So, J ranges from 0 to A.

**7:43:43** · And we have D to the K, right? D to the K equals P to the JK. And I'll just change this uh to uh J ranging ranging from zero to A.

**7:43:56** · And we have sigma K uh, P A plus B minus 2 J. Okay?

**7:44:05** · And if we uh, compute this explicitly so J ranges from zero to A P to the J K and this is the geometric series and the denominator uh, the common ratio will be P to the K.

**7:44:22** · And the first term will be one and for the numerator we will have P A plus B minus 2 J plus one because we have A plus B minus 2 J plus one number of terms and multiply K and minus one.

**7:44:41** · And this will be something like uh, first of all we'll put this out so one over P to the K minus one sum P to the A plus B minus J plus one K minus P to the J K and J ranges from zero to A. And this is equal to uh, we'll first compute this sum and this is a geometric series and the common ratio will be P to the K.

**7:45:15** · And um, I will so I'm adding up this reversely meaning that uh, if we have uh, 27 9 3 1 this kind of geometric series we will uh, add in this direction. Okay?

**7:45:26** · So the first term here will be if we put A this will become P to the B plus one K and we have uh, in total of A plus one terms, right? So we have P to the A plus one K minus one. And how about this? Uh, this is easy.

**7:45:45** · The common ratio P to the K and the first term, we have one, and the last term Oh, no. The number of term equals A + 1, so A + 1 K - 1. And this is equals to um So, these two are common, right? So, if we take this out, this becomes uh P the A + 1 K - 1 uh K - 1 P to the B + 1 K - 1.

**7:46:16** · B + 1 K - 1 and this is sigma K P to the A, which is sigma K N. And this is sigma K to the H. So, we proved that the Eisenstein series is a Hecke form.

**7:46:37** · And the really nice thing about Hecke form is that the space of modular forms has a basis consisting of normalized Hecke forms. So, why is this Let's Let's prove this. Uh we know that modular form can be decomposed into Eisenstein series and the space of cusp form. So, C K uh O plus the space of cusp forms. And we just proved that the Eisenstein series is a Hecke form. So, it's enough to prove that the basis of cusp forms are Hecke forms. And this is where the Peterson inner product becomes useful.

**7:47:09** · Uh we showed that T N T M is equal to T M T N. So, they commute each other. And we also saw that the Hecke operators uh was self-adjoint with respect to the Peterson inner product, meaning that these two are the same. So, from these two, we can use the spectral theorem we saw in linear algebra.

**7:47:37** · So, that means that there is a basis of S K consisting of vectors that are eigen vectors for every Hecke operator TN at the same time. But that's exactly what a Hecke form is.

**7:47:48** · So we got a basis of SK uh made of Hecke forms. And since this EK Eisenstein series is also a Hecke form, putting the Eisenstein series part together with the cusp form gives a basis of MK consisting of Hecke forms. So at this point it feels like Hecke forms contains a lot of information about modular forms. It forms a basis for modular forms. So can we do something more with these Hecke forms? Can we take these Hecke forms uh play with them a little bit, process them somehow, and build a new mathematical object out of them?

**7:48:19** · If we do that, maybe we can get something that uh captures the core of modular forms. Remember how we constructed Riemann zeta function? We define zeta S like this. The sum of the reciprocals of the power of n.

### L-functions, Newforms, and Galois Representations

**7:48:39** · And this uh we wrote it with an Euler product. So 1 over 1 minus P to the minus S and we uh multiplied for all primes. And the reason this worked was because of prime unique prime factorization. And the reason this works was because of unique prime factorization. Every positive integers can be broken into prime powers. And we know that And we know that the Fourier coefficients of a Hecke form can behave similar because it's multiplicative.

**7:49:07** · For example, A84 can be split into a 4 A3 A7. This is very similar to uh integer factorization. 84 equals 2 squared 3 and 7. So the idea is let's do with Hecke form coefficients what we did with the integers in the Riemann zeta function.

**7:49:34** · We take the coefficient sequence uh A1 A2 A3 blah blah blah, and build a series out of it. And that gives a L function that looks like this. The sum of AM over M to the S. We just defined the L functions of a modular forms like this. L F S. This is equals to sum of AM over M to the S.

**7:50:00** · And the nice thing is that this can be expressed as a product of these factors.

**7:50:05** · So, why does it hold?

**7:50:07** · So, we know that this is the product of 1 plus AP over P to the S plus AP square P 2S plus blah blah blah. So, we will show that this expression is same as this expression. To do this, first we'll make a substitution. We'll put P to the minus S equals X. And we will show that if we multiply this with the denominator of this fraction, we get one.

**7:50:40** · So, if we write this expression using X, this will be 1 plus AP X to the S plus AP square X square plus blah blah blah.

**7:50:54** · Oh, that's right.

**7:50:55** · A few more terms. X cube plus blah blah blah. And we will multiply it by this. So, 1 minus AP X plus to the K minus 1 X square. So, think that we are expanding this.

**7:51:17** · What is the constant?

**7:51:19** · The constant equals 1, right?

**7:51:21** · And how about the coefficients of X? It's equal to AP minus AP, so it's zero. So, AP minus AP = 0. How about x squared?

**7:51:37** · So, P to the K - 1 uh AP squared + uh AP squared. So, how do we manage with this? But, we have the recurrence formula uh which was A to the P to the R + 1 = AP AP to the R P to the K - 1 A P to the R - 1. So, if we put R = 1 here, this becomes zero.

**7:52:17** · So, how about the coefficients of x cubed? The coefficients of x cubed will be A P cubed AP AP squared + P to the K - 1 uh AP. And if you put K And if you put R = 2 in this formula, this also becomes zero.

**7:52:46** · In general the coefficients of x to the R + 1 here will be A to the P R + 1 AP A P to the R + P to the R - 1 AP to the R 1. And by this formula, this becomes zero. So, uh the product of these equals 1, uh which means that we can write this as the reciprocal of this expression.

**7:53:17** · By far, we were mostly thinking about modular forms for the full modular group. But, in the actual modularity theory, we usually we modular forms for congruent subgroup, especially groups like uh the gamma zero n.

**7:53:31** · Hecke operators and Hecke forms we've discussed were actually only for the full modular group, but if we want to talk about congruent subgroup, uh things get a bit more complicated. We have to introduce new operators like uh Up instead of the Hecke operators uh to handle certain primes. But anyway, we can still achieve a very similar result.

**7:53:52** · So, even for a congruent subgroup, we define the L functions of a modular form in a very similar way. Uh it looks like this. The only thing is that the prime dividing the level n, uh we should handle this uh separately. So, for prime not dividing n, the local factor has the usual quadratic form uh we just saw, but for p dividing n, uh we use a different local factor uh that looks like this.

**7:54:18** · One interesting thing about modular forms is that we can sometimes build modular forms at a higher level from modular forms at a lower level. So, let m and n be positive integers such that m divides n. So, m divides n. Of course, n is larger than m, right? And let d zero be a divisor of m over n. So, d zero divides n over m.

**7:54:43** · And if f z is a cusp form of weight k and level m, then the function defined by f d zero z, this is a cusp form of level n. So, this says that a modular form of level m can be lifted up and viewed as a modular form of level n when n divides m. So, let's show this.

**7:55:08** · So, we claim that that g z defined by f d zero z is a element of the cusp form of level n, right?

**7:55:24** · So, we want to show that for every gamma ABCD in gamma zero N we want to show that we want to show that G gamma Z is equal to uh CZ + D to the K uh G Z. And this is equivalent to say uh F D0 uh gamma Z is equal to CZ + D to the K um F D0Z.

**7:56:05** · And on the other hand, let's look at this matrix gamma zero uh A B D0 C over D0 and D. Um if we look at this matrix, right away we know that this is a member of special linear group 2Z because the determinant the determinant equals AD - BC, right? And since ABCD is a member of gamma zero N, we know that the determinant of gamma prime is also one.

**7:56:33** · And and let's look at this C over D0. Is this an integer? Uh yes, because D0 divides N over M and C is a multiple of N, right? So, C over D0 is an integer. And uh let's look at this one more time, C over D0. We know that C is a multiple of N, so we can write C as some NT for some T.

**7:56:58** · And we know that D0 is uh dividing N over M. So, to use this, we will turn this like this MT over D0. And we know that this is an integer. So, actually this C over D0 is a multiple of M.

**7:57:16** · \[clears throat\] So, gamma prime was actually a member of gamma zero m. And let's try to compute gamma zero d zero z. Let's see what we get. So, gamma prime d zero z equals a tau So, a d zero z plus b here b is b d zero over c tau plus d, right? C tau plus d. And surprisingly, this is equal to d zero gamma z.

**7:57:54** · Oh, we have d zero gamma z here, so we use this to compute this. So, using this f d zero gamma z is equal to f gamma zero d zero z. And since gamma is a congruence subgroup of level m, we can use the modularity condition for f since f was a cusp form of level m. So, this is equals to c tau, so c z plus d to the k f d zero z.

**7:58:33** · So, we showed this. So, this is proved. So, from the previous slide, we already know that forms from lower levels can be pushed up to level m.

**7:58:46** · So, we define old form as a cusp form that is constructed from a form of a lower level m, where m is a proper divisor of m. So, if I write this explicitly, old form is the set of f d zero z when m divides n and d zero divides m over m and f is a member of uh the cusp form of level M.

**7:59:18** · So, old forms are the forms of level N that were already present at lower level and then lifted up to level N like this. Uh then what is left? So, if we have uh the cusp form of gamma zero N and we have old form here.

**7:59:39** · So, what is left here? We call this a new form. These are forms that did not come from a lower level and they're the ones that first appear of the cusp form at level N. So, we call these uh new form. One clean way to define new form is using the Peterson inner product. We define uh this SK gamma zero N new as the orthogonal complement of the old form.

**8:00:03** · So, we can write the space of cusp form using orthogonal decomposition like this. And usually when people say new form, they mean a normalized Hecke eigenform inside the new subspace.

**8:00:16** · We have made a Galois representation from an elliptic curve. Starting from the elliptic curve E, we look at the torsion points and built the Tate module uh TLE. And then what we have obtained is an L-adic Galois representation. Now, the funny thing is that the Galois representation can also constructed from modular forms. So, let F be a normalized Hecke form of level N and weight K. And there exists a Galois representation associated with F.

**8:00:42** · Uh here we go, Galois representation. Um actually, more precise way to write this representation is uh row F lambda that goes from GQ to GL2 KF lambda. Uh here KF is the number field generated by Fourier coefficients. So, we put A1, A2 uh in the rational number set and this is what we get. And K lambda F here is a lambda attic completion where lambda is a prime of K F lying over F.

**8:01:15** · But this K F lambda is just a finite periodic extension of QP which means that we can view it inside this QP bar. So it's like a broad way to write the representation, just not 100% accurate. So you don't have to care about all these technical parts. The important point is that a normalized new form gives us a periodic Galois representation.

**8:01:39** · So there are several ways to construct Galois representation from modular forms. For elliptic curves, we actually went through the construction torsion points, Tate modules, and the attic representation. But for modular forms, we're not going to do that cuz it's much harder and complicated. To be honest, I don't know all the details. And it depends on the weight. In a weight two, it's related to modular curves, Jacobians, and Equivariant theory. And for higher weights, the linear construction uses attic cohomology.

**8:02:10** · And weight one is a special case handled by the linear stair. What matters for us is that the fact that we can construct a Galois representation out of a modular form. And this Galois representation coming from a modular form will appear later in a very important way. So keep that in mind. If you have made this far, then you would probably already know that elliptic curves and modular forms are somehow related. But now think about that for a second. What does that even mean? How can an elliptic curve can be related to a modular forms?

**8:02:41** · One of them is a geometric curve, the other one is a complex functions. They are completely different mathematical object. So from now on, we're going to become detectives. We're going to look for clues. We're going to investigate the evidence and slowly figure out why these two objects might be connected. The first clue is matching L functions.

### Four Clues Connecting Elliptic Curves and Modular Forms

**8:03:03** · About the elliptic curve side, we saw that the zeta function of an elliptic curve can be approached from two different directions. One was the algebraic perspective when we used ideals and the norms, and the other was geometric perspective when we counted points over the finite field. On a modular form side, we also have an L function. If F is a Hecke form with Q expansion, then L is built with the Fourier coefficients of AM.

**8:03:29** · And without even telling you, these two looks exactly the same. And there's this correspondence, this APE on the elliptic curve side matches to the AP, which is the Fourier coefficients on the modular form side. And here this NE was a conductor of an elliptic curve, and this matches to the N. Uh this was the level on the modular forms.

**8:03:51** · And if we are particularly take K equals 2, we put K equals 2, this becomes P 1 - 2X, which becomes exactly the same with the elliptic curve sides. So, up to this point, elliptic curves and modular forms look like completely different objects, but when we look at their L functions, the formula looks too similar to ignore. And remember, both for the elliptic curves and the modular forms, the L function was kind of like a DNA.

**8:04:19** · It packaged the essential arithmetic data of the object onto one function. Of course, having the same shape does not automatically prove that these objects are related, but it's enough to make a suspicious. Two completely different constructions are producing local factors of the same structures. Maybe the elliptic curve and the modular form, especially when K weight equals 2, have some kind of relationship.

**8:04:43** · This time we're going to take a modular form, mess around with a little bit, and see what comes out. So, let F be a normalized weight two new form of level N with rational Fourier coefficients.

**8:04:53** · And by integrating FZ along closed path delta in the modular curve x0n. Wait, what is this x0n?

**8:05:03** · Earlier we saw the upper half plane H and we also saw the congruence subgroup gamma 0 n. This modular curve x0n is basically when we get when we quotient the upper half plane by gamma 0 n. And then add the cusp to make it compact. So you can think of this x0n modular curve as the geometric space where level n modular curves actually lives. So we integrate f z along the path of delta and delta is in H1 x0n. So what is this?

**8:05:37** · We're not going to study homology here so you can take this lightly. Roughly this H1 x0n means the set of closed path or loops on this modular curve counted up to continuous deformations. So you can just imagine that delta is a closed path on a modular curve. So if we do this and integrate f z along all paths, you get this set of a period.

**8:06:03** · And in this case where the coefficients are rational, these periods form a rank two lattice in C meaning that it looks like the form of this z w1 plus z w2.

**8:06:15** · So from the modular form we just produced this lattice. So lambda f equals z omega 1 plus z omega 2. Now if we have a rank two lattice like this, we can rescale it, basically divide everything by omega 1 and we get z plus z omega 2 over omega 1. And if we substitute this to tau, we get lambda tau which is z plus z tau with tau in the Poincaré upper plane.

**8:06:46** · And the quotient space is C mod uh tau is a compact Riemann space known as a complex torus. So, the question is, why is this a torus? Torus is a donut-shaped object, right? Um in the quotient group we're looking at C mod uh lambda tau, any complex number is equal to uh Z plus M plus N tau, right? So, we can divide the complex planes into many copies of the same parallelogram. So, we have the complex plane.

**8:07:20** · And we let this point be one. And if we let uh this point be the tau, we can divide the complex plane into many copies of same parallelograms. For example, this point would be one plus tau. This point would be two plus tau. Uh this point would be one plus two tau.

**8:07:37** · This point would be two plus two tau. Uh and this is the origin. And points in the same relative position inside this parallelograms are all identified with each other. So, for example, this point here uh close to this vertices is same as this point. And this point is same as this point. Uh and this point. These four points are basically the same because they're in the same relative positions in each parallelograms. So, we'll think of this one parallelogram uh with vertices uh zero, one, tau, and one plus uh tau.

**8:08:08** · And I will cut this uh fundamental parallelogram, which looks like this. So, zero, one, one plus tau, tau.

**8:08:20** · And the rule Z equals Z plus one says that basically this edge and this edge are the same, right? Because this point is the same point as this point because the difference is one. This point is the same point as this one. So, these two edge, they're the same edge. This edge and this edge are the same. So, I what I do is that I will roll this and make this edges meet. I will glue these two edges together.

**8:08:45** · So, we get So, we get a cylindrical object that looks like this. So, here the edges meet. We roll this to make a cylinder. And the other rule, Z equals Z plus tau says that these two edges are the same. So, these two edges are these two top and bottom cylindrical edges, right? And this says that these two edges are the same.

**8:09:28** · So, what do I do? I bend this to make the two green edges meet. I glue the two circular ends of the cylinders together, and what do we get? If I bend this and make the green edges meet, it'll be something like this.

**8:09:45** · So, I bend this to make the green edges meet, and this is a torus. So, that's why this C mod uh lambda tau uh we call it a complex torus. And now, on this lattice, I will define a function called the Weierstrass P function that looks like this. Uh we will not go over the definition technically, uh but this is called the Weierstrass P function. You don't have to digest the whole formula.

**8:10:09** · The main thing is that this is built from a lattice, which came from a modular form. Now, the Weierstrass P function we just defined satisfies this differential equation. Now, look at this equation. Uh we will make a simple substitution.

**8:10:23** · We'll let uh P prime Z as Y, and we'll put uh P Z as X. So, what do we get? We get uh Y squared equals 4 X cubed minus G2X minus G3. And this is an elliptic curve, right? A short-fire equation. And the coefficients are also interesting. The number G2 and G3 are given by Eisenstein series. This was a very famous modular forms.

**8:10:54** · So, we started from a modular form FC on a modular curve. Then we integrated FC along closed path on the modular curve. And from those periods, we got a lattice. And once you have a lattice, we can take the quotient C mod lambda tau.

**8:11:10** · And that gives a complex torus. Then we can use the Weierstrass P function defined from this lattice. And this map sends the complex torus into a Weierstrass equation, which looks like this. And this was an elliptic curve.

**8:11:23** · And even the coefficients of G2 and G3 came from Eisenstein series. So, modular forms are showing up again in the equations of the elliptic curve. In these constructions, we actually started from a modular form and produced an elliptic curve. Of course, this works under uh special conditions, but it's not a sign that modular forms and elliptic curves are tied together in a much more tightly than expected. And third clue is about J invariant of an elliptic curve and the modular J function. First, what was J invariant for an elliptic curve?

**8:11:55** · You can think of it as name tag for the elliptic curve. Two elliptic curves can be written in different-looking Weierstrass equation, but if they're isomorphic over the algebraic closure, then they had the same J invariant. Uh in the short Weierstrass equation, y squared equals x cubed plus ax plus b, uh we computed like this, uh 728 and this fraction thing.

**8:12:18** · And if we use the discriminant, uh we can also uh write like this. Now, on the modular form side, there's also something called the modular J function. It's defined uh like this, 728 with the Eisenstein series. Uh this is a modular function, meaning that it's a modular form of zero. And if you look at these two formulas, the two J's feel strangely similar. So, so same 728 and perfect cube on the numerator.

**8:12:49** · We just saw two J's, the elliptic curve the J invariant and the modular J functions on the modular form side. And there's a theorem saying that these two are actually matched. And there's a theorem saying that these two are actually matched. For elliptic curves defined over a complex number, there exists a unique tau up to the action of special linear groups such that these two are the same.

**8:13:14** · So, the left-hand side is the J invariant of the elliptic curve and the right-hand side is the modular J functions of tau.

**8:13:22** · So, if I take any elliptic curve, for example, y squared equals x cubed minus x, and if we compute the uh uh J invariant of this curve, this is 728. And this theorem says that some complex number exists in Poincaré upper plane such that the value of modular J function is equal to the uh J invariant of the elliptic curve. So, in this case, um uh the complex number we're looking for is I. So, J I equals 728. This works for any elliptic curves.

**8:13:54** · So, I'll uh take y squared equals x cubed plus 1. The J invariant of this elliptic curve is zero. And uh e to the power of 2 pi i over 3 exists such that the value of modular J function, we compute this, this becomes zero. And it's not only for these examples, no matter which elliptic curve you choose, there's always a corresponding tau in the upper half plane that satisfies this condition.

**8:14:23** · The fourth clue is about A's. So, we already saw them in the L function formulas. On the elliptic curve sides, we had this A P E. And on the modular form side, we have AP or AN. They appear in exactly the same positions inside the local factors. So, it already feels like there might be something going on. So, let's quickly recall what they means. On the elliptic curve side, the APE comes from point counting if it has good reduction. And if E had bad reductions on P, it was defined as -1, 0, or 1 depending on the reduction type.

**8:14:57** · And on the modular form side, this AN was basically a Fourier coefficients of the Q expansions. So, again, these two numbers comes from totally different places. One comes from counting points on an elliptic curve modulo P, and the other comes from Q expansion of a modular form. But they sit in the same positions on the L functions. And that's a clue that we want to keep following on. So, this is the Ramanujan-Petersson conjecture. Actually, it's not a conjecture anymore. It's now theorem proved by Deligne, but nobody calls it Deligne's theorem.

**8:15:28** · So, I'll just keep the name here. So, this says for a normalized Hecke eigenform that looks like this of weight K and infinite level, this AP is bounded by 2P to the K - 1 over 2 for every prime not dividing N. Now, let's try plugging K equals 2 in this theorem.

**8:15:50** · Why? Because earlier when we plug K equals 2 to the L functions, the L functions of the modular forms and elliptic curves became similar. So, at this point we are already suspecting that weight 2 modular forms and elliptic curves might somehow be related. So, we put K equals 2, and what do we get?

**8:16:09** · The absolute values of AP this is bounded by 2 square root P. And we've seen this before, right? Think back to the Hasse's theorem for elliptic curves. For an elliptic curve defined over rational numbers with good reduction at P, uh we define APE as P + 1 - uh number of points over the finite fields E F P and this APE was bounded by 2 square root P and this was the Hasse's theorem.

**8:16:43** · So, it's the same shape again, the Fourier coefficients of the AP and the point counting error APE of an elliptic curve satisfies the same kind of bound. Here's a concrete examples at conductor 11. Uh this elliptic curve uh this looks like this, Y squared + Y = X cubed - X squared. And this elliptic curve uh has conductor as 11, which means that the only bad prime is 11.

**8:17:11** · On the other hand, we have a weight two level 11. Uh again, this weight two and this 11 is the same as the conductor of an elliptic curve. Anyway, we have this modular form and its Q expansions is like this, which means that the Fourier coefficients is 1 - 2 - 1 2 1 2 blah blah blah. So, we expect the Fourier coefficients of the modular form and the APs uh the trace of Frobenius on the elliptic curve to have some kind of relationship. So, let's actually compute this APs of the elliptic curve side and then compare with each other, okay?

**8:17:46** · Uh so, we have uh our elliptic curve here. So, first we'll take P equals 2, which means that we're going to look at both sides modulo 2. So, Y squared + Y = X cubed - X squared. And this is equals to modulo 2. So, um if X is uh zero, the right hand side becomes zero. X is one, right hand side is becomes one.

**8:18:11** · Uh Y is zero, uh the left hand side becomes zero and if Y equals one, the left hand side becomes two and two is zero modulo two, so two. So, um no matter what values you put in X and Y, the right-hand side and left-hand side is always 0, which means that the number of points is 2 \* 2 + 1. This one is for the points at infinity.

**8:18:36** · So, the number of points is 5. And A2E, this is equals to 2 + 1 minus number of points, 5. And this is minus 2. Uh we'll take P equals 3. So, Y squared plus Y equals X cubed minus X squared modulo 3. So, if we put X as uh 0, the right-hand side becomes 0. 1 0 2 8 minus 4 equals 4 and 4 equals 1 modulo 3.

**8:19:13** · And about the Y, uh 0 0 1 2 2 4 + 2 = 6 and 6 is 0 modulo uh 3.

**8:19:23** · So, the right-hand side and left-hand side should be same uh with 0, right?

**8:19:29** · So, again, 2 \* 2 + 1 and the number of points is 5. So, A3E, this is equal to 3 + 1 minus 5, and this is minus 1. Uh If I take P as 5, Y squared plus Y equals X cubed minus X squared modulo 5. Put X 0 0 0 1 0 2 8 minus 4 uh uh 3 27 minus 9 18 18 is 3 modulo 5.

**8:20:08** · 4 64 minus 16 48 is 3 modulo 5. 0 0 1 2 2 uh 4 + 2 6 1 3 9 + 3 = 12 and 12 is 2 mod 5.

**8:20:23** · 4 20 20 = 0 mod 5. So again, the both sides should be both 0, right? So the possible number of point equals 2 \* 2 + 1 = 5. So A5E This is 5 + 1 - 5 = 1. And notice that this - 2 A2E This is actually the same value as the second Fourier coefficients, which is A2. And A3E, this is also same as A3.

**8:21:02** · A3 is -1 here. A5E E is also the same as A5. And if you try this out for more primes, 7 11 13 and so on, this always holds. I mean, this is pretty wild, right? So this is the point where our suspicion starts turning to something much more closer to conviction.

**8:21:27** · So far, we have looked at clues suggesting that elliptic curves and modular forms are connected. First, the trace of Frobenius APE on the elliptic curve side and the Pth Fourier coefficients from the modular form side.

**8:21:40** · These numbers comes from completely different constructions, right? But they keep appearing in the same role. And the second, matching L functions. This is basically the same as matching up the As, but the L functions also seem to be related. And third, the conductor of an elliptic curve and the level of the modular form seems to have some kind of relationship.

**8:22:03** · And there's one more thing. The modular form connected to the elliptic curve seems to have weight 2. So K = 2. We saw this in the shape of L function, we saw it in the Ramanujan Peterssen bound, and it came out to be exactly the same as Hasse bound. And we just saw it again on the conductor 11 example.

**8:22:21** · So, the clues are pointing towards something like this. An elliptic curve defined over Q should corresponds to a weight two modular form with level equal to the conductor of E, and with AP equals to APE, uh, for the primes where everything behaves well. So, this is exactly where the clues are pointing to. This is the modularity theorem, probably the most important theorem in the video.

### The Modularity Theorem and Galois Representations

**8:22:46** · Um, every elliptic curve defined over Q with conductor NE is modular. So, what do we mean by elliptic curve being modular? Uh, this means that there exists a normalized weight two new form, uh, with, uh, level the same as elliptic curve's conductor, such that the L function of an elliptic curve is equal to the L functions of the modular form.

**8:23:10** · So, all the clues we saw become one theory. The APEs from point countings matches the Fourier coefficients on the modular form side. The conductor NE becomes the level of the modular form, and the relevant modular form has weight two. And the two L functions are actually, uh, exactly the same. Historically, Wiles proved this in 1994, uh, for semi-stable elliptic curves, and that's was enough for Fermat's Last Theorem.

**8:23:38** · The full theorem for all of the elliptic curves over Q was proved by these four brilliant mathematicians in 2001. The proof of the theorem is known to be astronomically difficult. It's on a completely different level from what we're doing in this lecture, and to be honest, I do not really know the proof either. So, we're not going to prove the modularity theorem here. We'll accept this as a theorem, and we'll use this.

**8:24:05** · Now, the elliptic curves and modular forms were connected through L-functions, but now we are going to change the object we compare. Instead of comparing L-functions, we're going to compare Galois representations. Remember back in the modular form parts, we said that modular forms can also produce Galois representations. So, recall one of the constructions method. This theorem is about uh modular forms of weight two.

**8:24:29** · So, let f be a normalized new form of weight two and level n and trivial character. Uh don't get too obsessed with this trivial character. We're not going to go through. Let KF be the number field generated by its Fourier coefficients. Um this KF is basically a field you obtain by adjoining the uh Fourier coefficients a1 of f to uh the rational number field.

**8:24:57** · And for each prime ideals lying over a rational prime l, this lying over means that the intersection of lambda and Z is uh the multiples of l. Then there exists a continuous irreducible Galois representations that looks like this. And this representation is unramified at Q, and these equations hold.

**8:25:21** · If this looks technical, uh which really is, uh I try to remember one thing. So, roughly this says that from a weight two modular form, we can extract a l-adic Galois representation, and the Frobenius trace of that Galois representation is the same as aq, the Fourier coefficients of the modular form. Uh if it's hard, don't get too obsessed with this. It won't hurt the main flow. Just remember that from a weight two modular form, we can extract a Galois representation uh that satisfies this condition.

**8:25:55** · So, the modularity theorem can be also stated using Galois representation. On one side, we have the elliptic curve defined over Q and using the tape module we can extract an L attic representation. And on the other side we have a modular form and using this equal a Shima theorem we just start we can also get an L attic representation here and it meets together. So this is the algebraic way to say modularity theorem.

**8:26:21** · So the modularity theorem says that for every elliptic curve E there exists a modular form F such that their associated L attic representation we make this using the equal a Shima theorem. The gala representation is isomorphic to that of the elliptic curve.

**8:26:41** · So actually there are three ways to approach the modularity theorem. The first one is about L functions. So for every elliptic curve defined over Q there exists a new form F such that the L functions of the two are the same. And the second one is about gala representations. For every elliptic curve defined over Q there exists a new form F such that their associated gala representation is isomorphic to the gala representation made by elliptic curve.

**8:27:11** · And the third one is about modular curves. For every elliptic curve defined over Q there exists a non constant subjective rational map defined over Q that looks like this. We will not really going to talk about this. For us the gala representation version the second one will be the most useful. So the point of this slide is that they are talking about the same thing the modularity theorem just in different perspectives.

**8:27:37** · So now let's see why these two statements are basically equivalent. The L functions and the gala representation statement. First we'll go upwards meaning that we will assume that the gala representations are isomorphic and we'll prove that the L functions are the same. So suppose we know that gala representations match, then for every good prime the Frobenius matrices have the same trace, right? This is obvious cuz the Galois representations are isomorphic. So, we went here from here.

**8:28:08** · And about this equality, we know this from the Eichler-Shimura theorem. And about this equality, we know this from the characteristic polynomial of Frobenius, uh remember? And this equality is from the Eichler-Shimura theorem. So, if the representations are the same, the traces are the same, and we have the same APs. And if we have the same APs, we have the same local L-factors, and eventually we get the same L-functions.

**8:28:43** · The reverse directions, which is going downwards, is a little more bit technical. If the L-functions are equal, it means that their local factors are all the same.

**8:28:54** · Uh so, we have all the APs uh becoming the same. That means the Frobenius traces of the two Galois representations agrees for all primes. And to turn this trace equality into an isomorphism Galois representations, we use two standard results. So, the first one is uh Chebotarev density theorem, uh Russian mathematician, uh but I don't know how to pronounce his name.

**8:29:25** · So, anyways, uh this tells us that roughly uh Frobenius elements gives enough informations about the Galois group. And the second one is uh this is called Brauer- Nesbitt theorem, which says that a semi-stable representation is determined by its trace. Uh we haven't learned about semi-stable uh representations, so we're not going to deep into this. Anyway, so these two theorem implies that the quality of these uh trace gives the isomorphism of the scalar representations.

**8:30:04** · Uh so, the main point is that the equality of the L functions forces the scalar representations to be isomorphic, uh which means that uh saying that L function are the same and saying that two scalar representations are isomorphic, uh it's uh basically equivalent. Now, we move on from L attic scalar representation to mod P representation. Uh this is a full elliptic curve defined over Q. The Tate module gives us a PR representation, right? And if we reduce this uh matrix modulo P, this gives us the residual representation.

**8:30:36** · We wrote it uh like this. And we call this a residual representation or a mod P representation. We already saw this idea in the elliptic curve section where we constructed the L attic scalar representation. So, the object has changed. We are now looking at the full L attic scalar representations. We are looking at its reduced versions modulo L or uh modulo P here. And this is the versions that matters for the next part.

**8:31:04** · Serre's conjectures and Ribet's theorems are about these residual mod P representations. Now, we are going to think in the opposite direction. So far, we saw that the modular form can gives us a scalar representation like this. We can make a scalar representation out of modular form. The Eichler-Shimura theorem we just saw was one example of that.

### Serre, Ribet, and the Frey Curve

**8:31:25** · Uh Serre, however, he asked the reverse question. Suppose we start from a scalar representation, more precisely a mod P residual scalar representation.

**8:31:36** · Can this representation come from a modular form?

**8:31:41** · So, Serre took that question seriously, and he made into conjecture. Uh it's actually now a theorem by uh these two mathematicians. So, let this residual representation be a continuous odd irreducible representation.

**8:31:55** · Then, this modular, meaning that there exists a new form and uh prime, this actually prime ideal of this coefficient field, such that the associated Galois representation of this new form is isomorphic to the given uh residual representation. So, historically, uh they formulated this in the 1980s, uh especially in this 1987 paper, and at the time it was a conjecture. And much later, that these two uh mathematicians proved it, and the proof was published around uh I think it's 2009.

**8:32:29** · Serre did not stop here. He did not only say that a mod p Galois representation should come from some modular form. He also predicted which modular form it should come from in terms of its uh level and weight. Uh, about the level, he predicted level n of the modular form is the Artin conductor of the residual Galois representation. Uh, remember Artin conductor? This was related to uh ramification, right?

**8:32:56** · And then, he predicted the weight is determined by the local behavior of the residual representation at prime p. Serre's conjecture had two parts in spirit. First, he said that a suitable mod p representation should come from a modular form. Uh, so this is the existence part. Starting from row bar, we should be able to find some uh modular form f.

**8:33:22** · Second, uh Serre did not stop at existence. This is further from the existence. He also predicted the weight and the level of the modular form. The level should come from the ramification of the residual representation. And the weight should come from the behavior at prime p.

**8:33:39** · Roughly speaking, Ribet's theorem is about the second part when the first part is guaranteed. So, if we already know that some residual Galois representation is modular at some level N, then under the right condition, Ribet tells us that we can lower the level of the conductor predicted by the representation itself. So, it says that for prime greater than three, uh let this uh residual Galois representation be a continuous odd irreducible Galois representation.

**8:34:09** · Assume that this row bar is finite at P, and assume that this row bar is modular of weight two and level N. Uh modular means that there exists a weight two newform uh such that the associated Galois representation is isomorphic to the given residual representation.

**8:34:29** · If we let this N row bar be the Artin conductor of the residual representation, then row bar is also modular of weight two and level N row bar. That is, there exists a weight two newform with level same as the N row bar. And of course, the associated Galois representation is isomorphic to row bar.

**8:34:50** · So, this says that if a mod P Galois representation is already known to be modular at some level N, then under the right conditions, its level can be lowered to the conductor of the representation itself. So, the level is lowered from N to N row. That's why it's called the level lowering theorem. So, now we finally start the engine for the proof of Fermat's Last Theorem.

**8:35:15** · So, we want to prove that there exists no solution, no nonzero solution to this equation, X to the N plus Y plus N to the Z to the N equals zero. And to show that this equation has no solutions, we only need to consider the case where the exponent N is prime.

**8:35:32** · Uh this is because any counterexample for a composite exponent would already give a counterexample for a prime uh exponent. Uh that is why we'll consider uh only odd primes that are greater than uh five.

**8:35:45** · So, we will assume a non-trivial primitive solution ABC to the Fermat equation. So, A to the P plus B to the P plus C to the P equals zero, and ABC they're all uh primitive. And if you look at this closely, you know that ABC cannot be all odd numbers because if they were all odd numbers, the left-hand side would be odd, which uh leads to a contradiction.

**8:36:07** · Uh so, one of them should be even. And exactly one of them should be even cuz ABC are primitive. So, without loss of generality, uh we name that even number B. So, A to the P plus C to the P equals minus B to the P. And uh B to the P, this is divisible by four, right?

**8:36:32** · Uh because P is greater than four. And for odd numbers, A to the P, this is equals to A modulo four.

**8:36:41** · C to the P equals C modulo four. So, if we take this and bring here, A to the P plus C to the P, this is congruent to A plus C uh modulo four. And we know that this is uh zero modulo four. So, one of A and C is one modulo four, and the other is minus one modulo four.

**8:37:04** · And without loss of generality, uh we let A equals minus one modulo four. So, we write here A to the P equals minus one modulo four. Now, from this hypothetical Fermat solution, we attach a Frey curve. This is a Frey curve. And this A to the P and B to the P, uh we bring it from here. Right? And this is an elliptic curve defined over Q.

**8:37:30** · The equation we just wrote, Y squared equals X X minus p to the a x minus p to the p, is a standard Frey curve equation. Uh there's nothing wrong about this, but it is not yet the global minimal model.

**8:37:43** · For primes other than two, for example, three, four, five, seven, blah blah blah, this equation this already works as a local minimal model. So, away from two, we are fine. We can use this as a minimal model. But the annoying part is uh prime two. So, at two, we need to change variables to get a globally minimal model.

**8:38:04** · Uh so, we let x equals 4x and y equals 4y plus uh 8y plus 4x. If we put this, we get this equation. And this is a global minimal model. And if you compute the discriminant of the global minimal model, uh it looks like this, 2 to the minus 8 abc to the 2p.

**8:38:26** · So, what we want to do is that we want to apply Wiles' theorem to the Frey curve. Of course, today we know the full modularity theorem, so we could just apply modularity directly. But historically, Wiles proved the semistable case first. And for the Fermat proof, that's exactly what we need. So, uh let's respect the route and check the Frey curve is semistable. Uh what does semistable mean uh at the first place? It means that every prime the curve has either good reduction or multiplicative reduction.

**8:38:56** · Additive reduction is not allowed, okay?

**8:39:00** · And we already had a useful criterion for the reduction type. For minimal model at prime l, uh we could just uh compute the l-adic valuation of the discriminant and c4 and determine uh the reduction type. So, now we will apply this criterion to the Frey curve. For prime other than two, this is a local minimal model, right?

**8:39:22** · So, we can use this equation. If you compute the discriminant and C4, it looks like this. So, so we'll use this criterion.

**8:39:32** · We'll bring this.

**8:39:34** · What happens if L does not divides ABC?

**8:39:39** · If L does not divide ABC, the L at evaluation of the discriminant, because L does not divide uh the discriminant, this is zero, which means that uh if the prime L does not divide ABC, we have good reduction.

**8:39:57** · We are good.

**8:39:59** · And if L divides ABC, the L at evaluation of the discriminant is greater than zero.

**8:40:06** · And how about uh VLC4?

**8:40:12** · This is zero.

**8:40:14** · Uh because the fact that L divides ABC means that L divides either uh A or B or C, because ABC are primitive, right? Uh for example, if L divides A, uh and if L both divides A and C4, and C4 was 16 A2P + APBP + B32P. So, L divides L divides uh these two terms, which means that L has to divide 16 B32P.

**8:40:48** · And because B is prime and L does not divide two, it means that L should divide B. But this is a contradiction because A and B are primitive. Uh so that's why uh VLC4 is zero. So, for primes dividing ABC, we have uh multiplicative reduction.

**8:41:10** · Multiplicative.

**8:41:12** · And if L is equal to two, uh if we compute the valuation, the two at evaluation of the discriminant. This is This is greater than 2p - a, right? Because uh b was an even number. So, this is This is greater than zero.

**8:41:42** · And how about v2c4?

**8:41:49** · This is zero, right? Because only b was even number, and we know that a was an odd number. Uh so, this is even, this is odd. Hence why uh this is zero. So, if l equals 2, we have multiplicative reduction. So, in conclusion, if l equals 2 or l divides abc, we have multiplicative reduction. And otherwise, good reduction. So, Frey curve is semistable.

**8:42:36** · Now, what we want to do is extract a Galois representation from a Frey curve. Uh we started from a hypothetical Fermat solution a to the p + b to the p + c to the p = 0. And from this hypothetical solution, we made a Frey curve that looks like this. We just checked that the curve is semistable, uh which means that this curve is modular.

**8:42:59** · Now, from this elliptic curve, uh Frey curve e, we can build a p-adic Galois representation that's look like this using uh the p-adic K module. And by reducing modulo p, we get a residue mod p Galois representation. And this residue representation is the object we're going to study now. Remember when we started, we assumed that a non-trivial Fermat solution exists. To prove Fermat's Last Theorem, we need to get a contradiction from these assumptions.

**8:43:28** · So, the plan is um take the small p representation coming out from Frey curve, analyze its properties, and show that these properties force something impossible.

**8:43:40** · So, the next thing we're going to do, we will going to analyze this property of the residual Frey representation. Uh we can ask is it irreducible? What is its conductor?

**8:43:51** · Uh for this slide, we will treat part of the argument as a black box. Uh the whole point of this slide is to show that the Frey representation is irreducible.

**8:44:00** · And we will use this uh property that saying the residual Frey representation is reducible is equivalent to saying that there exists a Q-rational cyclic p-isogeny on the elliptic curve. Uh so, what is an isogeny? Isogeny is basically a uh it's like a rational functions defined between elliptic curves, but we will not get it go deeper, so you can just uh take this given.

**8:44:26** · And basically, Mazur's isogeny theorem says that this can happen in only finitely many primes, and these are the list of those primes. So, what mathematicians did, uh they analyzed for all of these primes, and they found out that uh these are impossible, which means that we could exclude all of these primes. So, this residual uh Frey representation is irreducible for all primes greater or equal to five.

**8:44:59** · Now, we want to compute the conductor of this residual Frey representation. And we introduce here a very useful tool called the Néron-Ogg-Shafarevich criterion. It connects the geometry of the elliptic curve to ramifications of the Galois representation. So, let E defined over Q be an elliptic curve, and for a prime other than L, the p-adic Galois representation is unramified at L if and only if E has good reduction at L.

**8:45:31** · So, this means that we can determine the ramification of the representations using the reduction type of the associated elliptic curves. So, this is very very useful.

**8:45:40** · And we know that good reduction at L means that L does not divide the discriminant of E. And since the discriminant of E looks like this, the only possible bad primes are the ones that divides this, the ones that divides 2 ABC. Uh but there's one thing to be careful about. This criterion is about the p-adic Galois representation. And what we are focusing on is the residual mod p representation. Uh those two are uh different, right?

**8:46:08** · Uh still, this is very useful because if the p-adic representation is unramified at L, uh then the mod p representation is also unramified at L. So, other than p dividing 2 ABC, we are good. We know that both p-adic and the mod p are unramified. So, we need to check the prime dividing 2 ABC.

**8:46:31** · Uh now we check the conductors prime by prime. We only need to check primes dividing 2 ABC, and unfortunately, we will leave most of them as black box cuz this is very difficult and technical. So, the first case where we look at primes dividing ABC, and we'll exclude 2 and p.

**8:46:50** · So, the Frey curve, this has multiplicative reduction at such L. But if you do the uh hard part, the hard analysis shows that the residual representation, however, this is actually unramified at L. So, the N value, this is zero. And about prime two, if I only tell you the result, the representation for a representation is ramified at prime two, and the exponent is one.

**8:47:17** · And since this is not pure representation, we'll separate prime P apart from the conductor. And since the Frey representation is only ramified at prime two, uh the conductor of the Frey representation is two, two to the power of one. So, this is everything you know about residual Frey representation. So, this is the Frey representation we are looking at, which came from uh the Frey curve.

**8:47:42** · And first of all, the Frey representation is modular. Why? Because the Frey curve was semistable, the attached p-adic representation was semistable. And if we reduce in modular P, the modularity still holds. And also, uh is irreducible. Uh is mainly due to the Mazur's isogeny theorem, and we could rule out the uh remaining primes.

**8:48:07** · And uh this is also continuous, uh and finite at P. Uh we're not really going to talk about this, although it's uh very important. And lastly, the odd conductor uh was two, meaning that this representation was only ramified at prime two. So, this residual Frey representation has exactly the properties we need for Ribet's theorem. This is modular, irreducible, odd, and it had conductor two. Finally, finally, proof of Fermat's Last Theorem.

### The Final Proof of Fermat’s Last Theorem

**8:48:39** · So, we start off by assuming there exists a solution to the Fermat equation, A to the P plus B to the P plus C to the P equals zero.

**8:48:48** · We assume that B is even, and A C are And of course, P was a prime greater or equal to five. And from this hypothetical solution, we constructed a Frey curve. This was an elliptic curve, and this was a semi-stable. We actually checked this by computing the L attic valuations of the discriminant at C4, and we applied the stability semi-stability criterion. So, this Frey curve is semi-stable, hence we could use the Wiles theorem.

**8:49:18** · And also, we could attach a Galois representation to this Frey curve by using a Tate module, and this was a periodic Galois representation. And on the other hand, because this curve was semi-stable, we can use this Wiles theorem, which tells us the existence of this new form F. This new form F has weight two and level same as the conductor of the Frey curve.

**8:49:43** · And this associated Galois representation was isomorphic to the Galois representation that was from the Frey curve. And the connection between these associated Galois representation and this new form was given through the Eichler-Shimura theorem.

**8:49:59** · So, we have these isomorphic periodic Galois representations, and once we have this periodic Galois representation, we can reduce it modulo P, and we get a residual mod P representation, and it it was attached to the P torsion points P torsion group of the Frey curve. We call this a Frey representation, which is modular. It was because Frey curve was semi-stable, and it was because of Wiles theorem.

**8:50:26** · And well, obviously, we did not talk about this, but it was odd, continuous at finite at P. And it was irreducible. It was mostly due to Mazur's isogeny theorem. And lastly, the conductor of this representation was two, meaning that only prime two the representation was ramified. So, this representation, Frey representation, satisfies every condition for us to apply the Ribet's theorem.

**8:50:57** · Ribet's level lowering theorem says that the representation stays the same modulo P, but the modular form can be moved down to smaller level, and that smaller level is the conductor of the residual representation. And in our case, since the conductor of the free representation is two, Ribet lowers the level all the way down to two.

**8:51:19** · Therefore, there must exist a new form G with weight two and level two such that the associated Galois representation is isomorphic to the free representation. So, we know that G comes from this space S2 gamma 02 cusp form with weight and level both two. But, remember, earlier we learned how to compute the dimension of this kind of space. So, this is the formula. So, this formula tells us the dimension of the space S2 gamma 0n.

**8:51:55** · So, let's put n equals two and see what happens. About mu, uh mu becomes two. P divides two, 1 + 1 over P. And since P is prime, uh P can only be two. So, new becomes two 1 + 1 over two, which is three. About new two, uh again, P could only be two. So, this is 1 + - 4 2. Uh this is the Legendre symbol. This is a notation from number theory.

**8:52:33** · I can just Google that up. If you compute this, this becomes zero. So, 1 + 0, this is 1.

**8:52:39** · How about new three?

**8:52:42** · 1 + - 3 2. This becomes -1. So, new three, uh if you add this two, this becomes zero.

**8:52:53** · And how about new infinity?

**8:52:57** · D divides two, and then you add phi GCD D and two over D. D can be one or two, and the GCD of D and two over D is one. So, this is equal to two phi one, and phi one is one, so this becomes two.

**8:53:17** · And we put all these value into this formula. So, the dimension dimension of S two comma zero two This is equals to one plus three over 12 minus one over four minus zero over three minus two over two.

**8:53:45** · And what we get?

**8:53:47** · This is zero.

**8:53:50** · The dimension is zero. There's no room here. No cusp form, no new form, nothing. But Ribet's theorem said that such new form exist. So, we have to reach a contradiction. And now the entire chain collapses backwards. If the new form does not exist, then the residual representation could have not exist in this way. And if the representation could have not existed, then the free curve could not have exist in the first place.

**8:54:16** · And therefore, the Fermat solution at the very beginning was impossible. So, after all this machinery, after elliptic curves, after modular forms, after Galois representations, after Wiles and Ribet's, we finally arrived at the conclusion. There are no positive \[music\] integer solution to the equation A to the N plus B to the N equals C to the N. Fermat's Last Theorem is proved.

**8:54:46** · \[music\] I really have to go.

**8:54:53** · \[music\] It is It is time to take you.

**8:55:02** · \[music\]
