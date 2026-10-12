import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-!
# Lower bounds for the partial-refinement family

The combinatorial input is intentionally an explicit hypothesis `edgeIso`.
Instantiating it with Harper's edge-isoperimetric theorem yields the logarithmic
lower bound discussed in the accompanying research note. No axiom and no `sorry`
is used: the dependence on the external combinatorial theorem is visible in the
hypotheses.
-/

namespace CostEquivariance

/-- Algebraic transfer from a boundary lower bound to a total-defect lower bound.
`V` is the number of coarse fibres (`2^r` in the application), `t` the number refined,
`B` their edge boundary, and `L` the isoperimetric logarithmic factor. -/
theorem boundary_lower_bound_to_total_defect
    (n V t B L Δ δsum : ℝ)
    (hn : 0 < n) (hV : 0 < V)
    (hΔ : Δ = t / (2 * V * n))
    (hδ : δsum = B / (2 * V))
    (edgeIso : t * L ≤ B) :
    n * Δ * L ≤ δsum := by
  rw [hΔ, hδ]
  have hden : 0 < 2 * V := by positivity
  apply (div_le_div_iff_of_pos_right hden).2
  field_simp [hn.ne']
  nlinarith

/-- Maximum directional defect dominates the average directional defect. -/
theorem max_defect_lower_bound
    (r δsum δmax : ℝ) (hr : 0 < r)
    (hsum : δsum ≤ r * δmax) :
    δsum / r ≤ δmax := by
  exact (div_le_iff₀ hr).2 hsum

/-- Combined lower bound. In the application `L = log₂(V/t)`.
Thus `δmax ≥ (n/r) * Δ * log₂(V/t)`. -/
theorem directional_tradeoff_lower_bound
    (n r V t B L Δ δsum δmax : ℝ)
    (hn : 0 < n) (hr : 0 < r) (hV : 0 < V)
    (hΔ : Δ = t / (2 * V * n))
    (hδ : δsum = B / (2 * V))
    (edgeIso : t * L ≤ B)
    (hsum : δsum ≤ r * δmax) :
    (n * Δ * L) / r ≤ δmax := by
  have htotal : n * Δ * L ≤ δsum :=
    boundary_lower_bound_to_total_defect n V t B L Δ δsum hn hV hΔ hδ edgeIso
  have havg : δsum / r ≤ δmax := max_defect_lower_bound r δsum δmax hr hsum
  exact le_trans (div_le_div_of_nonneg_right htotal (le_of_lt hr)) havg

/-- The improvement cannot exceed the gap between the exact and free optima. -/
theorem gain_at_most_endpoint_gap
    (Efree Erelaxed Eexact : ℝ)
    (hfree : Efree ≤ Erelaxed) (hexact : Erelaxed ≤ Eexact) :
    Eexact - Erelaxed ≤ Eexact - Efree := by
  linarith

/-- Monotonicity schema: enlarging the feasible set cannot increase an infimum.
This set-theoretic form avoids committing to a particular finite encoder type. -/
theorem infimum_monotone_schema
    {α : Type*} (cost : α → ℝ) (A B : Set α)
    (hAB : A ⊆ B)
    (a : α) (ha : a ∈ A) :
    ∃ b ∈ B, cost b ≤ cost a := by
  exact ⟨a, hAB ha, le_rfl⟩

end CostEquivariance
