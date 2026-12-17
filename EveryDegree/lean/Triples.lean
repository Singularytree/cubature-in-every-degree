import Std
namespace Triples
abbrev Cell := Nat × Nat

def area (a b c : Cell) : Int :=
  ((b.1:Int)-a.1)*((c.2:Int)-a.2)-((b.2:Int)-a.2)*((c.1:Int)-a.1)

def cells (d : Nat) : List Cell :=
  (List.range (d+1)).flatMap fun i =>
    ((List.range (d+1-i)).filter fun j =>
      decide (31 < i+j ∨ (31 = i+j ∧ 2 ≤ i))).map fun j => (i,j)

def peel : Nat → List Cell → Bool
  | 0, l => l.isEmpty
  | _+1, [_] => true
  | k+1, a :: b :: xs =>
    let p := fun x => area a b x != 0
    if xs.any p then peel k (xs.eraseP p) else false
  | _+1, _ => false

def valid (d : Nat) : Bool :=
  let m := (d+1)*(d+2)/2
  let l := cells d
  l.length == m-498 && peel ((m+2)/3 - 166) l

theorem finite : ((List.range 22).all fun i => valid (32+i)) = true := by native_decide
theorem counts : ∀ i : Fin 22, let d := i.val+32
    let m := (d+1)*(d+2)/2
    m % 3 ≤ 1 ∧ (m+2)/3 ≥ 166 := by decide
#print axioms finite
#print axioms counts
end Triples
