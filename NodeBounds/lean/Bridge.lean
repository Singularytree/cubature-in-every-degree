import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Metric Set Function
open scoped NNReal
noncomputable section
namespace Triangle
variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [CompleteSpace E] [FiniteDimensional ℝ E]

/-- Fixed point step for the preconditioned moment system. -/
theorem root (F : E → E) (A : E →L[ℝ] E) (J : E → E →L[ℝ] E) (c : E) (r : ℝ)
    (hr : 0 < r)
    (hd : ∀ x ∈ closedBall c r, HasFDerivAt F (J x) x)
    (hc : ‖A (F c)‖ ≤ r / 4)
    (hb : ∀ x ∈ closedBall c r, ‖ContinuousLinearMap.id ℝ E - A.comp (J x)‖ ≤ 1 / 4) :
    ∃! x, x ∈ closedBall c r ∧ F x = 0 := by
  let G : E → E := id - (A ∘ F)
  let L : E → E →L[ℝ] E := fun x => ContinuousLinearMap.id ℝ E - A.comp (J x)
  have hc' : c ∈ closedBall c r := mem_closedBall_self hr.le
  have der : ∀ x ∈ closedBall c r, HasFDerivWithinAt G (L x) (closedBall c r) x :=
    fun x hx => ((hasFDerivAt_id x).sub (A.hasFDerivAt.comp x (hd x hx))).hasFDerivWithinAt
  have lip (x y : E) (hx : x ∈ closedBall c r) (hy : y ∈ closedBall c r) :
      dist (G x) (G y) ≤ (1/4:ℝ) * dist x y := by
    rw [dist_eq_norm,dist_eq_norm]
    exact (convex_closedBall c r).norm_image_sub_le_of_norm_hasFDerivWithin_le der hb hy hx
  have inj : Injective (A.comp (J c)) := by
    intro x y heq
    have h := (L c).le_of_opNorm_le (hb c hc') (x-y)
    have hzero : (A.comp (J c)) (x-y) = 0 := by rw [map_sub, heq, sub_self]
    simp only [L, ContinuousLinearMap.sub_apply, ContinuousLinearMap.id_apply, hzero, sub_zero] at h
    exact sub_eq_zero.mp (norm_eq_zero.mp (by linarith [norm_nonneg (x-y)]))
  have onto : Surjective (A.comp (J c)) :=
    (LinearMap.injective_iff_surjective (f := (A.comp (J c)).toLinearMap)).mp inj
  have ainj : Injective A := by
    apply (LinearMap.injective_iff_surjective (f := A.toLinearMap)).mpr
    intro y
    obtain ⟨x,hx⟩ := onto y
    exact ⟨J c x,hx⟩
  have self : MapsTo G (closedBall c r) (closedBall c r) := by
    intro x hx
    have h0 : dist (G c) c ≤ r / 4 := by
      simpa [dist_eq_norm,G] using hc
    apply mem_closedBall.mpr
    linarith [dist_triangle (G x) (G c) c, lip x c hx hc', mem_closedBall.mp hx]
  have ct : ContractingWith (1/4 : ℝ≥0) (self.restrict G _ _) := by
    refine ⟨by norm_num, lipschitzWith_iff_dist_le_mul.mpr ?_⟩
    intro x y
    rw [NNReal.coe_div,NNReal.coe_one,NNReal.coe_ofNat]
    exact lip x.val y.val x.property y.property
  obtain ⟨x,hx,fix,_,_⟩ := ContractingWith.exists_fixedPoint'
    isClosed_closedBall.isComplete self ct hc' (edist_ne_top _ _)
  have zero : F x = 0 := by
    apply ainj
    rw [map_zero]
    have eq : x - A (F x) = x := fix
    exact sub_eq_self.mp eq
  refine ⟨x, ⟨hx,zero⟩, ?_⟩
  rintro y ⟨hy,hz⟩
  have fy : G y = y := by simp [G,hz]
  have h := lip y x hy hx
  rw [fy,show G x = x from fix] at h
  exact dist_eq_zero.mp (by linarith [dist_nonneg (x:=y) (y:=x)])

#print axioms root

/-- The arithmetic thresholds are those used in the integer replay.
    Their interpretation as bounds on these particular real maps is external. -/
theorem certificate (F : E → E) (A K : E →L[ℝ] E) (J : E → E →L[ℝ] E) (c : E)
    (hd : ∀ x ∈ closedBall c (1/10^42), HasFDerivAt F (J x) x)
    (hj : ∀ x ∈ closedBall c (1/10^42), ‖J x - J c‖ ≤ 10^22 * dist x c)
    (hf : ‖F c‖ ≤ 1/10^66)
    (ha : ‖A‖ ≤ 10^16)
    (hk : ‖J c - K‖ ≤ 496/10^40)
    (he : ‖ContinuousLinearMap.id ℝ E - A.comp K‖ ≤ 1/10^10)
    (r : ℝ) (hr : 1/10^45 ≤ r) (hr' : r ≤ 1/10^42) :
    ∃! x, x ∈ closedBall c r ∧ F x = 0 := by
  have sub : closedBall c r ⊆ closedBall c (1/10^42) := closedBall_subset_closedBall hr'
  apply root F A J c r (lt_of_lt_of_le (by norm_num) hr) (fun x hx => hd x (sub hx))
  · calc
      _ ≤ 10^16 * ‖F c‖ := A.le_of_opNorm_le ha _
      _ ≤ 10^16 * (1/10^66:ℝ) := mul_le_mul_of_nonneg_left hf (by norm_num)
      _ ≤ (1/10^45:ℝ) / 4 := by norm_num
      _ ≤ _ := by linarith
  intro x hx
  have v : ‖K - J x‖ ≤ 496/10^40 + 10^22 * (1/10^42) := by
    rw [norm_sub_rev]
    have tri := dist_triangle (J x) (J c) K
    simp only [dist_eq_norm] at tri
    exact tri.trans (by
      rw [add_comm]
      exact add_le_add hk ((hj x (sub hx)).trans
        (mul_le_mul_of_nonneg_left (mem_closedBall.mp (sub hx)) (by norm_num))))
  have eq : ContinuousLinearMap.id ℝ E - A.comp (J x) =
      (ContinuousLinearMap.id ℝ E - A.comp K) + A.comp (K - J x) := by
    ext z
    simp only [ContinuousLinearMap.sub_apply, ContinuousLinearMap.add_apply,
      ContinuousLinearMap.comp_apply,map_sub]
    abel
  rw [eq]
  calc
    _ ≤ _ := norm_add_le _ _
    _ ≤ 1/10^10 + 10^16 * (496/10^40 + 10^22 * (1/10^42)) := by
      exact add_le_add he ((A.opNorm_comp_le _).trans
        (mul_le_mul ha v (norm_nonneg _) (by norm_num)))
    _ ≤ _ := by norm_num


#print axioms certificate
end Triangle
