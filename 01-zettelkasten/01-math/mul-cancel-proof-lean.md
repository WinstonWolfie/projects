---
date: 2026-12-29
---
```lean
import Mathlib.Algebra.Group.Defs

variable {G : Type*} [Group G]

example (a b c : G) (h : a * b = a * c) : b = c := by
  calc
    b = 1 * b := by rw [one_mul]
    _ = (a⁻¹ * a) * b := by rw [inv_mul_cancel]
    _ = a⁻¹ * (a * b) := by rw [mul_assoc]
    _ = a⁻¹ * (a * c) := by rw [h]
    _ = (a⁻¹ * a) * c := by rw [mul_assoc]
    _ = 1 * c := by rw [inv_mul_cancel]
    _ = c := by rw [one_mul]

example (a b c : G) (h : b * a = c * a) : b = c := by
  calc
    b = b * 1 := by rw [mul_one]
    _ = b * (a * a⁻¹) := by rw [mul_inv_cancel]
    _ = (b * a) * a⁻¹ := by rw [mul_assoc]
    _ = (c * a) * a⁻¹ := by rw [h]
    _ = c * (a * a⁻¹) := by rw [mul_assoc]
    _ = c * 1 := by rw [mul_inv_cancel]
    _ = c := by rw [mul_one]
```

This is only educational; you can just do `mul_left_cancel` or `mul_right_cancel`. Observe that `one_mul`/`mul_one`, `inv_mul_cancel`/`mul_inv_cancel`, `mul_assoc` correspond to the [[group|three group axioms]].
