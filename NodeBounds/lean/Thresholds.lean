import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Nat.Factorial.Basic
namespace Thresholds
def nodes (d : ℕ) := ((d+1)*(d+2)+5)/6

theorem jump (d : ℕ) (h : 2 ≤ d) : nodes d < nodes (d+1) := by
  unfold nodes
  have hi : (d+1)*(d+2)+6 ≤ (d+1+1)*(d+1+2) := by nlinarith
  omega

theorem reserve (r d : ℕ) (h : 2*r ≤ d) (hr : 4 ≤ r) :
    (r+1)*(r+2)/2 ≤ nodes d := by
  have a : 2*r+1 ≤ d+1 := by omega
  have b : 2*r+2 ≤ d+2 := by omega
  have c := Nat.mul_le_mul a b
  have j : 3*((r+1)*(r+2)) ≤ (d+1)*(d+2) := by nlinarith
  unfold nodes
  omega

theorem constants :
    31*9*Nat.factorial 62*3^30*60^30 < 10^200 ∧
    (9^31:ℕ) < 10^190 ∧ (166*3^30*31*30*4:ℕ) < 10^22 ∧
    (166*8*3^15*31*30*2:ℕ) < 10^15 ∧ nodes 30 = 166 ∧ nodes 31 = 176 := by
  decide
#print axioms reserve
#print axioms jump
#print axioms constants
end Thresholds
