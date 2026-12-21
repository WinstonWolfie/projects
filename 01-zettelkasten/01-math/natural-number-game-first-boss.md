---
date: 2026-12-07
---
```
example : 2 + 2 = 4 := by
    nth_rewrite 2 [two_eq_succ_one] -- 2 + succ 1 = 4
    rw [add_succ]                   -- succ (2 + 1) = 4
    rw [one_eq_succ_zero]           -- succ (2 + succ 0) = 4
    rw [add_succ, add_zero]         -- succ (succ 2) = 4
    rw [← three_eq_succ_two]        -- succ 3 = 4
    rw [← four_eq_succ_three]       -- 4 = 4
    rfl
```
