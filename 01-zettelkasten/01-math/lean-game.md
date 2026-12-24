---
date: 2026-12-07
src: https://adam.math.hhu.de/
---
Outline:

*   [natural number game](https://adam.math.hhu.de/g/leanprover-community/nng4)
    *   natural number
        *   0 : ℕ
        *   succ (n : ℕ) : ℕ
    *   addition
        *   `add_zero : a + 0 = a`
        *   `add_succ : a + succ b = succ (a + b)`
    *   [[natural-number-game-first-boss]]
    *   `add_comm : a + b = b + a`
    *   `add_assoc : a + b + c = a + (b + c)`
        *   note that in lean `(a + b) + c` prints as `a + b + c`
    *   multiplication
        *   `mul_zero : a * 0 = 0`
        *   `mul_succ : a * succ b = a * b + a`
    *   implication
