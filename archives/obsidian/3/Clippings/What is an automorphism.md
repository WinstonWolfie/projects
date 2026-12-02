---
title: "What is an automorphism?"
source: "https://www.reddit.com/r/learnmath/comments/1c1f6dx/what_is_an_automorphism/"
author:
  - "[[TakingNamesFan69]]"
published: 2024-04-11
created: 2026-09-02
description: "I know it's a function from a group to itself, but that's confusing me. If you map N to -N by swapping the generators 1 and - 1 (is an autom"
tags:
  - "clippings"
---

I know it's a function from a group to itself, but that's confusing me. If you map N to -N by swapping the generators 1 and - 1 (is an automorphism always made by swapping generators around?), you still just have N no? Does an automorphism have to be a homomorphism or is it just from a group to its set?

---

## Comments

> **AlmightyCurrywurst** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz2qv0d/) · 7 points
>
> An automorphism is a bijective homomorphism from one set to itself
>
> > **JoeLamond** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz49z9r/) · 8 points
> >
> > I actually disagree with using this as the *definition* of automorphism. In the case of groups, automorphisms can be characterised in this way. But, in, say, the case of topological spaces, not every continuous bijection is a homeomorphism (topological isomorphism), and not every continuous bijection X->X is an automorphism. From a categorical perspective, an isomorphism is an invertible morphism, and automorphism of A is an isomorphism A->A.
> >
> > > **Infamous-Chocolate69** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz4bddw/) · 2 points
> > >
> > > I like both of these definitions! I think it depends on whether you are interested only in working at the category of groups or if you're interested in the big picture with all the categories.
> > >
> > > **OneMeterWonder** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz5kqtm/) · 1 points
> > >
> > > This is more of an issue with infinite structures which can embed into themselves like the free group on two generators, or the Cantor space, or the Stone-Čech compactification of ℕ. Though definitely important to be aware of.

> **OneMeterWonder** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz33lnb/) · 2 points
>
> No because the sets ℕ and -ℕ are not the same (and are not groups in this case). An automorphism of a structure X is an isomorphism of X with itself. If you map ℤ to ℤ by sending 1 to -1, *then* you have a group automorphism.
>
> [[automorphism]]
>
> Automorphisms are *not* always made by swapping generators around. It can be very difficult to show that there are such “nontrivial” automorphisms.
>
> > **TakingNamesFan69** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz4ekrm/) · 3 points
> >
> > Ah sorry I mean Z not N. I don't see how you can shift the number line by any amount and have it be an isomorphism. You will be mapping the identity to something that's not the identity so you'll break the homomorphism condition, no?
> >
> > > **OneMeterWonder** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz4szkc/) · 3 points
> > >
> > > You’re absolutely correct that a translation is not a group homomorphism of ℚ. But I’m not talking about groups for that isomorphism. I’m only talking about the ordering. There’s no addition involved.
> > >
> > > If you want a more interesting group homomorphism, take something like the Klein 4-group or the group of unit quaternions. There you have many automorphisms.
> > >
> > > > **TakingNamesFan69** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz5gxto/) · 2 points
> > > >
> > > > Ah OK thanks

> **spiritedawayclarinet** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz36bi2/) · 1 points
>
> If g is a generator for the cyclic group G and f is an automorphism from G to G, f(g) = g<sup>k</sup> for some integer k.
>
> Every element of G can be written in the form g<sup>n</sup> for some integer n.
>
> f(g<sup>n</sup> ) = (f(g))<sup>n</sup> = (g<sup>k</sup> ) <sup>n</sup> .
>
> Since f is surjective, this shows that every element of G is of the form (g<sup>k</sup> ) <sup>n</sup> , meaning that g<sup>k</sup> is a generator of G.
>
> Therefore, f must send a generator to a generator.

> **JoeLamond** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz48rbu/) · 1 points
>
> An automorphism is an isomorphism from an algebraic structure to itself. In the case of group G, it can be characterised as a bijective function from G to G such that f(ab)=f(a)f(b). But in your example, N is not even a group (at least, it’s not a group under the usual addition or multiplication).

> **dancingbanana123** · [2024-04-12](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz6jv8f/) · 1 points
>
> The idea of an automorphism is to have an isomorphism with itself. The idea of an isomorphism is to show we can "relabel" our elements and operator with that of a different group. So an automorphism shows us that we can "relabel" each element in a group with a different element in the group. There's a trivial automorphism with every group (namely f(x) = x), but sometimes we have nontrivial ones and those can be neat.

> **\[deleted\]** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz32vp7/) · 1 points
>
> How does that work? I'm very rusty on complex numbers
>
> > **TakingNamesFan69** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz4fwb8/) · 1 points
> >
> > How does that work? I'm very rusty on complex numbers
> >
> > > **OneMeterWonder** · [2024-04-11](https://reddit.com/r/learnmath/comments/1c1f6dx/comment/kz5l8ug/) · 2 points
> > >
> > > It’s the automorphism ϕ generated by setting ϕ(x)=x for x∈ℝ and ϕ(i)=-i.
