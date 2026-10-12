import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

/-!
# Discreteness and the initial exact plateau

A directional defect is a mismatch count divided by `2^n`. Hence every positive
defect is at least `1 / 2^n`. The theorem below isolates the arithmetic fact.
-/

namespace CostEquivariance

/-- A positive integer mismatch count is at least one. -/
theorem one_le_of_mismatch_ne_zero {m : ℕ} (hm : m ≠ 0) : 1 ≤ m :=
  Nat.one_le_iff_ne_zero.mpr hm

/-- If `m/N` is strictly below the first positive grid point `1/N`, then `m = 0`. -/
theorem mismatch_eq_zero_of_ratio_lt_unit
    (m N : ℕ) (hN : 0 < N)
    (h : (m : ℚ) / N < 1 / (N : ℚ)) : m = 0 := by
  by_contra hm
  have hmNat : 1 ≤ m := Nat.one_le_iff_ne_zero.mpr hm
  have hmQ : (1 : ℚ) ≤ m := by exact_mod_cast hmNat
  have hNQ : (0 : ℚ) < N := by exact_mod_cast hN
  have hdiv : (1 : ℚ) / N ≤ (m : ℚ) / N := by
    exact (div_le_div_iff_of_pos_right hNQ).2 hmQ
  exact (not_lt_of_ge hdiv) h

/-- Abstract initial-plateau principle for a finite model.
If all directional defects are grid-valued with denominator `N` and bounded by
`ε < 1/N`, then all mismatch counts vanish. -/
theorem all_mismatches_zero_below_grid
    {ι : Type*} [Fintype ι]
    (mismatch : ι → ℕ) (N : ℕ) (hN : 0 < N) (ε : ℚ)
    (hε : ε < 1 / (N : ℚ))
    (hbound : ∀ i, (mismatch i : ℚ) / N ≤ ε) :
    ∀ i, mismatch i = 0 := by
  intro i
  apply mismatch_eq_zero_of_ratio_lt_unit (mismatch i) N hN
  exact lt_of_le_of_lt (hbound i) hε

end CostEquivariance
