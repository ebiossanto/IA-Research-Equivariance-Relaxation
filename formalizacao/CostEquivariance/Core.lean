import Mathlib.Algebra.Group.Subgroup.Defs
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
# Exact equivariance and coset fibres

This file formalizes the algebraic core independently of the hypercube coordinates.
The key assumption is translation invariance of the fibre relation. For the hypercube,
this follows from commutation with all labelled toggles, because the basis toggles
generate `F_2^n`.
-/

namespace CostEquivariance

variable {G Q : Type*} [AddCommGroup G]

/-- The fibre relation of an encoder is invariant under every translation. -/
def TranslationInvariant (φ : G → Q) : Prop :=
  ∀ ⦃x y : G⦄, φ x = φ y → ∀ g : G, φ (x + g) = φ (y + g)

/-- The fibre containing zero, equipped with its canonical additive subgroup structure. -/
def kernelSubgroup (φ : G → Q) (hφ : TranslationInvariant φ) : AddSubgroup G where
  carrier := {x | φ x = φ 0}
  zero_mem' := rfl
  add_mem' := by
    intro a b ha hb
    have hab := hφ ha b
    exact hab.trans hb
  neg_mem' := by
    intro a ha
    have h := hφ ha (-a)
    simpa using h.symm

@[simp] theorem mem_kernelSubgroup_iff (φ : G → Q) (hφ : TranslationInvariant φ) (x : G) :
    x ∈ kernelSubgroup φ hφ ↔ φ x = φ 0 := Iff.rfl

/-- Two points have the same label iff their difference belongs to the zero fibre. -/
theorem fibre_iff_sub_mem_kernel (φ : G → Q) (hφ : TranslationInvariant φ) (x y : G) :
    φ x = φ y ↔ x - y ∈ kernelSubgroup φ hφ := by
  constructor
  · intro hxy
    have h := hφ hxy (-y)
    simpa [sub_eq_add_neg] using h
  · intro hmem
    have hzero : φ (x - y) = φ 0 := hmem
    have h := hφ hzero y
    simpa [sub_eq_add_neg, add_assoc] using h

/-- Every fibre is precisely a coset of the zero fibre. -/
theorem fibre_eq_coset (φ : G → Q) (hφ : TranslationInvariant φ) (x : G) :
    {y : G | φ y = φ x} = {y : G | y - x ∈ kernelSubgroup φ hφ} := by
  ext y
  exact fibre_iff_sub_mem_kernel φ hφ y x

/-- A globally equivariant encoder: translating the source has a deterministic update on labels. -/
structure GloballyEquivariant (φ : G → Q) where
  step : G → Q → Q
  commutes : ∀ (g x : G), φ (x + g) = step g (φ x)

/-- Global equivariance implies translation invariance of fibres. -/
theorem GloballyEquivariant.translationInvariant {φ : G → Q}
    (h : GloballyEquivariant φ) : TranslationInvariant φ := by
  intro x y hxy g
  rw [h.commutes g x, h.commutes g y, hxy]

/-- Classification theorem in a form directly reusable for the hypercube. -/
theorem exact_classification {φ : G → Q} (h : GloballyEquivariant φ) (x y : G) :
    φ x = φ y ↔ x - y ∈ kernelSubgroup φ h.translationInvariant :=
  fibre_iff_sub_mem_kernel φ h.translationInvariant x y

/-- The binary hypercube as a finite vector-valued additive group. -/
abbrev Hypercube (n : ℕ) := Fin n → ZMod 2

end CostEquivariance
