import Std
namespace Rank31
set_option maxHeartbeats 3000000
abbrev Row := Array Int
def D : Int := 3 * 10^84
def S : Int := 10^44
def extra : Array (Int × Int) :=
  #[(11,14),(7,79),(32,44),(40,5),(21,33),(54,22),(11,49),(39,29),(73,8),(23,63)]
/-- The replay accepts only canonical signed decimal integers. -/
def integers (s sep : String) : Option (Array Int) := do
  let mut out : Array Int := #[]
  for word in s.splitOn sep do
    let n ← word.toInt?
    guard (toString n == word)
    out := out.push n
  return out

def pointRows (raw : String) : Option (Array (Array Int)) := do
  let mut pts : Array (Array Int) := #[]
  for line in (raw.replace "\r\n" "\n").trim.splitOn "\n" do
    let v ← integers line " "
    guard (v.size == 3)
    pts := pts.push v
  guard (pts.size == 166)
  return pts

def matrixRows (raw : String) : Option (Array (Array Int)) := do
  guard (raw.startsWith "[[" && raw.endsWith "]]")
  let mut rows : Array (Array Int) := #[]
  for line in ((raw.drop 2).dropRight 2).splitOn "],[" do
    rows := rows.push (← integers line ",")
  return rows

theorem rejectMalformed : integers "4,error,7" "," = none ∧
    integers "0,,2" "," = none ∧ integers "0,0,2" "," = some #[0,0,2] := by native_decide
#print axioms rejectMalformed

def sites : Array (Int × Int) :=
  match pointRows (include_str "../centers.txt") with
  | none => #[]
  | some rows =>
    let pts := rows.map fun v => (v[0]!,v[1]!)
    pts ++ extra.map (fun p => (p.1 * (D/100), p.2 * (D/100)))
def inverse : Array Row :=
  (matrixRows (include_str "../inverse31.json").trim).getD #[]
def fact : Nat → Int
  | 0 => 1
  | k+1 => (k+1:Int) * fact k

def test (pts : Array (Int × Int)) (A : Array Row) : Bool := Id.run do
  if pts.size != 176 || A.size != 528 then return false
  let den := D^31
  let mut cols : Array Row := #[]
  for i in [0:32] do
    for j in [0:32-i] do
      let k := 31-i-j
      let coef := S*(fact 31 / (fact i * fact j * fact k))
      let mut col : Row := #[]
      for p in pts do
        let x := p.1
        let y := p.2
        let z := D-x-y
        if min (min x y) z * 10000 ≤ D then return false
        let a := x^i
        let b := y^j
        let c := z^k
        let dx := (i:Int)*x^(i-1)*b*c
        let dy := (j:Int)*a*y^(j-1)*c
        let dz := (k:Int)*a*b*z^(k-1)
        col := col.push (coef*a*b*c/den)
        col := col.push (coef*D*(dx-dz)/den)
        col := col.push (coef*D*(dy-dz)/den)
      if col.size != 528 then return false
      cols := cols.push col
  if cols.size != 528 then return false
  for i in [0:528] do
    let row := A[i]!
    if row.size != 528 || row.foldl (fun u x => u+x.natAbs) 0 ≥ 10^70 then return false
    let mut err := 0
    for j in [0:528] do
      let c := cols[j]!
      let mut v := if i == j then S*S else 0
      for k in [0:528] do
        v := v-row[k]!*c[k]!
      err := err+v.natAbs
    if 4*err ≥ 10^88 then return false
  return true

theorem finite : test sites inverse = true := by native_decide
theorem movement : 4*10^26*528*((10:Nat)^45+8000*10^44) < 10^44*10^45 := by decide
#print axioms finite
#print axioms movement
end Rank31
