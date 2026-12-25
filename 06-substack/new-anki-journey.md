---
date: 2026-12-06
status: idea
---
I stopped using Anki in the beginning of 2021, making a full switch to SuperMemo.

In the end of 2026, I restart using Anki, with a mindful mindset, and having fun with exploration. I'm focusing on building a solid foundation of certain fields of study, namely languages and math. I also intend to type out many cards myself, unlike in SuperMemo, where I pretty much always did cloze deletion.

Yomitan was really helpful. I got started with switching to Firefox, since I always used Language Reactor and Google Translator extensions to learn languages, and these two do not work on Firefox. Tinkering with Yomitan, I thought clipping words to Anki might be fun. It was. The algorithm was completely different than six years ago, dictionaries are great, and I just reignited my love for reading in different languages. I find it's kind of humourous that I started trying Anki again simply because I got tired of Chromium browsers.

I also started learning Lean, properly. Previously I just read codes. For people who don't know, it's essentially automated math proving, so no human verification is needed; that was how Riemann hypothesis was proved, and that's why as of now, no human understands it. Anyway, playing Lean games was fun, and I made some notes, simply with cloze deletion of proofs.

```
example : 2 + 2 = 4 := by
  {{c1::nth_rewrite 2 [two_eq_succ_one] -- 2 + succ 1 = 4}}
  {{c2::rw [add_succ]                   -- succ (2 + 1) = 4}}
  {{c3::rw [one_eq_succ_zero]           -- succ (2 + succ 0) = 4}}
  {{c4::rw [add_succ, add_zero]         -- succ (succ 2) = 4}}
  {{c5::rw [← three_eq_succ_two]        -- succ 3 = 4}}
  {{c6::rw [← four_eq_succ_three]       -- 4 = 4}}
  rfl
```

Yes, you can prove 2 + 2 = 4 using Lean. How amazing. Big brother's gonna have a problem with that.

I also made a whole bunch of cloze deletions from an abstract algebra textbook I found. The notes are [on my website](https://winstonwolfie.github.io/projects/01-zettelkasten/01-math/subgroup.html) if anyone is curious.

[[anki-principles]]
