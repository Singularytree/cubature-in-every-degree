import Std
namespace Exact166
set_option maxHeartbeats 2000000
def D : Int := 3 * 10^84
structure Pt where
  x : Int
  y : Int
  w : Int
deriving Inhabited, BEq
def Pt.z (t : Pt) : Int := D - t.x - t.y
def Pt.rot (t : Pt) : Pt := ⟨t.y,t.z,t.w⟩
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

def data : Array Pt :=
  match pointRows (include_str "../centers.txt") with
  | none => #[]
  | some pts => pts.map fun v => Pt.mk v[0]! v[1]! v[2]!
def fact : Nat → Int
 | 0 => 1
 | n+1 => (n+1:Int) * fact n
def test (a : Array Pt) : Bool := Id.run do
  if a.size != 166 || 3*a[0]!.x != D || 3*a[0]!.y != D then return false
  let mut s : Int := 0
  for i in [0:166] do
    let t := a[i]!
    if min (min t.x t.y) (min t.z t.w)*10000 ≤ D || 2*t.w ≥ D then return false
    if i % 3 == 1 && (a[i+1]! != t.rot || a[i+2]! != t.rot.rot) then return false
    if max (t.x-a[1]!.y).natAbs (t.y-a[1]!.x).natAbs * 1000 ≤ D.toNat then return false
    for j in [0:i] do
      if max (t.x-a[j]!.x).natAbs (t.y-a[j]!.y).natAbs * 1000 ≤ D.toNat then return false
    s := s+t.w*t.x^31
  if (s*32*33-2*D^32).natAbs*10^35 ≤ (32*33*D^32).toNat then return false
  let scale := D^31
  for i in [0:31] do
    for j in [0:31-i] do
      let k := 30-i-j
      let mut v : Int := 0
      for p in a do v := v+p.w*p.x^i*p.y^j*p.z^k
      let w := fact i * fact j * fact k
      if (496*fact 30*v-w*scale).natAbs * 10^66 ≥ (496*w*scale).toNat then return false
  return true

theorem finite : test data = true := by native_decide
#print axioms finite
abbrev Row := Array Int
def S : Int := 10^40
def witness : Array Row := Id.run do
  let raw := (include_str "../certificate.json").trim
  let rows := data.toList.map fun t => "[" ++ toString t.x ++ "," ++ toString t.y ++ "," ++ toString t.w ++ "]"
  let header := "{\"p\":[" ++ String.intercalate "," rows ++ "],\"pin\":[0,1],\"A\":"
  if !(raw.startsWith header && raw.endsWith "}") then return #[]
  return (matrixRows ((raw.drop header.length).dropRight 1)).getD #[]
def matrix (pts : Array Pt) (A : Array Row) : Bool := Id.run do
  if pts.size != 166 || A.size != 496 then return false
  let den := D^30
  let mut K : Array Row := #[]
  for i in [0:31] do
    for j in [0:31-i] do
      let k := 30-i-j
      let coef := S*(fact 30 / (fact i * fact j * fact k))
      let mut row : Row := #[]
      for h in [0:166] do
        let p := pts[h]!
        let a := p.x^i
        let b := p.y^j
        let c := p.z^k
        if h > 0 then
          let dx := (i:Int)*p.x^(i-1)*b*c
          let dy := (j:Int)*a*p.y^(j-1)*c
          let dz := (k:Int)*a*b*p.z^(k-1)
          row := row.push (coef*p.w*(dx-dz)/den)
          row := row.push (coef*p.w*(dy-dz)/den)
        row := row.push (coef*a*b*c/den)
      if row.size != 496 then return false
      K := K.push row
  if K.size != 496 then return false
  let mut cols : Array Row := #[]
  for j in [0:496] do
    cols := cols.push (K.map fun row => row[j]!)
  for i in [0:496] do
    let row := A[i]!
    if row.size != 496 || row.foldl (fun u x => u+x.natAbs) 0 ≥ 10^56 then return false
    let mut err := 0
    for j in [0:496] do
      let c := cols[j]!
      let mut v := if i == j then S*S else 0
      for k in [0:496] do
        v := v-row[k]!*c[k]!
      err := err+v.natAbs
    if err ≥ 10^70 then return false
  return true

theorem finiteMatrix : matrix data witness = true := by native_decide
#print axioms finiteMatrix
end Exact166
