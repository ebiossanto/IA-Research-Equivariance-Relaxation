import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Edge isoperimetry on the Boolean hypercube

This file formalizes the objects and the precise Harper inequality used by the
trade-off argument. The general proof of Harper's theorem is deliberately not
re-created here; `HarperEdgeIsoperimetric` is the exact proposition to be supplied
by a future Mathlib theorem or a dedicated compression proof.
-/

namespace CostEquivariance
namespace CubeIso

/-- Boolean-coordinate model of the r-dimensional cube. -/
abbrev Cube (r : ℕ) := Fin r → Bool

/-- Toggle coordinate `i`. -/
def toggle {r : ℕ} (i : Fin r) (x : Cube r) : Cube r :=
  Function.update x i (!x i)

@[simp] theorem toggle_apply_same {r : ℕ} (i : Fin r) (x : Cube r) :
    toggle i x i = !x i := by
  simp [toggle]

@[simp] theorem toggle_involution {r : ℕ} (i : Fin r) (x : Cube r) :
    toggle i (toggle i x) = x := by
  funext j
  by_cases h : j = i
  · subst j
    simp [toggle]
  · simp [toggle, Function.update_noteq h]

/-- Directed boundary incidences leaving `A`; every undirected boundary edge has
exactly one endpoint in `A`, so this has the usual edge-boundary cardinality. -/
def boundaryIncidences {r : ℕ} (A : Finset (Cube r)) : Finset (Cube r × Fin r) :=
  Finset.univ.filter fun p => p.1 ∈ A ∧ toggle p.2 p.1 ∉ A

/-- Edge-boundary cardinality of a finite cube set. -/
def edgeBoundary {r : ℕ} (A : Finset (Cube r)) : ℕ :=
  (boundaryIncidences A).card

/-- The logarithmic lower bound, with the empty-set case separated explicitly. -/
def harperRHS (r : ℕ) (A : Finset (Cube r)) : ℝ :=
  if A.Nonempty then
    (A.card : ℝ) * Real.logb 2 (((2 : ℝ) ^ r) / A.card)
  else 0

/-- Exact formal statement of the edge-isoperimetric inequality used in the paper. -/
def HarperEdgeIsoperimetric : Prop :=
  ∀ (r : ℕ) (A : Finset (Cube r)), harperRHS r A ≤ edgeBoundary A

/-- The trade-off project only needs Harper through this named proposition. -/
theorem use_harper
    (hHarper : HarperEdgeIsoperimetric)
    (r : ℕ) (A : Finset (Cube r)) :
    harperRHS r A ≤ edgeBoundary A :=
  hHarper r A

/-- Empty sets have zero boundary and zero right-hand side. -/
@[simp] theorem empty_edgeBoundary (r : ℕ) :
    edgeBoundary (∅ : Finset (Cube r)) = 0 := by
  simp [edgeBoundary, boundaryIncidences]

@[simp] theorem empty_harperRHS (r : ℕ) :
    harperRHS r (∅ : Finset (Cube r)) = 0 := by
  simp [harperRHS]

end CubeIso
end CostEquivariance
