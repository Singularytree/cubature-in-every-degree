import Mathlib.Topology.Baire.Lemmas
open Set
namespace NodeBounds
variable {X : Type} [TopologicalSpace X] [BaireSpace X]

/-- Every weak neighborhood admits arbitrarily late open low events
    and arbitrarily late open high events, hence these events recur together. -/
theorem recurrence (low high : ℕ → Set X)
    (lo : ∀ i, IsOpen (low i)) (hi : ∀ i, IsOpen (high i))
    (ld : ∀ k : ℕ, Dense (⋃ i > k, low i))
    (hd : ∀ k : ℕ, Dense (⋃ i > k, high i)) :
    Dense {x | {i | x ∈ low i}.Infinite ∧ {i | x ∈ high i}.Infinite} := by
  let V : ℕ → Set X := fun k => (⋃ i > k, low i) ∩ (⋃ i > k, high i)
  have hopen : ∀ k, IsOpen (V k) := by
    intro k
    exact (isOpen_iUnion fun i => isOpen_iUnion fun _ => lo i).inter
      (isOpen_iUnion fun i => isOpen_iUnion fun _ => hi i)
  have hdense : ∀ k, Dense (V k) := by
    intro k
    rw [dense_iff_inter_open]
    intro U hU hne
    obtain ⟨x, ⟨hx,hxl⟩, hxh⟩ := dense_iff_inter_open.mp (hd k)
      (U ∩ (⋃ i > k, low i))
      (hU.inter (isOpen_iUnion fun i => isOpen_iUnion fun _ => lo i))
      (dense_iff_inter_open.mp (ld k) U hU hne)
    exact ⟨x,hx,hxl,hxh⟩
  apply (dense_iInter_of_isOpen_nat hopen hdense).mono
  intro x hx
  have hh : ∀ k, x ∈ V k := mem_iInter.mp hx
  constructor
  · apply Set.infinite_of_forall_exists_gt
    intro k
    obtain ⟨i,hi'⟩ := mem_iUnion.mp (hh k).1
    obtain ⟨l,h⟩ := mem_iUnion.mp hi'
    exact ⟨i,h,l⟩
  · apply Set.infinite_of_forall_exists_gt
    intro k
    obtain ⟨i,hi'⟩ := mem_iUnion.mp (hh k).2
    obtain ⟨l,h⟩ := mem_iUnion.mp hi'
    exact ⟨i,h,l⟩

theorem regular30 (n : ℕ) (h : 496 ≤ 3*n) : 166 ≤ n := by omega
theorem cyclic30 (a b : ℕ) (h : a ≤ 1) (n : a + 3*b = 166) : a = 1 ∧ b = 55 := by omega
theorem dimensions : (31 * 32 / 2 : ℕ) = 496 ∧ (16*17/2 : ℕ) = 136 := by decide
#print axioms recurrence
#print axioms regular30
#print axioms cyclic30
end NodeBounds
