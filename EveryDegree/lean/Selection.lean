import Mathlib.Topology.Separation.Regular
import Mathlib.Topology.Compactness.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
open Set
namespace AllOrders
variable {X : Type} [TopologicalSpace X] [CompactSpace X] [T4Space X]

theorem selection (A U : ℕ → Set X) (start : (A 0).Nonempty)
    (hu : ∀ i, IsOpen (U i)) (inc : ∀ i, A i ⊆ U i)
    (next : ∀ i, A i ⊆ closure (A (i+1))) : (⋂ i, U i).Nonempty := by
  let V (i : ℕ) := {s : Set X // IsOpen s ∧ (s ∩ A i).Nonempty ∧ closure s ⊆ U i}
  have localize (i : ℕ) (s : Set X) (hs : IsOpen s) (h : (s ∩ A i).Nonempty) :
      ∃ v : V i, closure v.val ⊆ s := by
    obtain ⟨x,hx,ha⟩ := h
    have hsub : {x} ⊆ s ∩ U i := singleton_subset_iff.mpr ⟨hx,inc i ha⟩
    obtain ⟨v,hv,hxv,hv'⟩ :=
      normal_exists_closure_subset isClosed_singleton (hs.inter (hu i)) hsub
    exact ⟨⟨v,hv,⟨x,hxv (mem_singleton x),ha⟩,hv'.trans inter_subset_right⟩,
      hv'.trans inter_subset_left⟩
  have advance (i : ℕ) (s : V i) : ∃ v : V (i+1), closure v.val ⊆ s.val := by
    obtain ⟨x,hx,ha⟩ := s.property.2.1
    exact localize _ _ s.property.1 (mem_closure_iff.mp (next i ha) _ s.property.1 hx)
  obtain ⟨v0,_⟩ := localize 0 univ isOpen_univ (by simpa using start)
  let v : ∀ i, V i := Nat.rec v0 (fun i s => Classical.choose (advance i s))
  have sub (i : ℕ) : closure (v (i+1)).val ⊆ closure (v i).val :=
    (Classical.choose_spec (advance i (v i))).trans subset_closure
  have ne (i : ℕ) : (closure (v i).val).Nonempty :=
    ((v i).property.2.1.mono inter_subset_left).mono subset_closure
  obtain ⟨x,hx⟩ := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
    (fun i => closure (v i).val) sub ne isClosed_closure.isCompact (fun _ => isClosed_closure)
  exact ⟨x,mem_iInter.mpr fun i => (v i).property.2.2 (mem_iInter.mp hx i)⟩

theorem energy (a e p : ℝ) (he : 0 ≤ e) (h : e ≤ a)
    (ha : a ≤ 1) (hp : e ≤ p) : e - p^2/4 ≤ a - a^2/4 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 4-a-e by linarith),
    mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ p+e by linarith)]
#print axioms selection
#print axioms energy
end AllOrders
