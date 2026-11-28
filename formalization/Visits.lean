import Std

namespace DerivativeVisits

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

theorem fact_le_pow (d base : Nat) (h : d ≤ base) : fact d ≤ base^d := by
  induction d with
  | zero => simp [fact]
  | succ d ih =>
    rw [fact,Nat.pow_succ]
    simpa [Nat.mul_comm] using Nat.mul_le_mul h (ih (by omega))

def weight (k n : Nat) := (2*k+2) ^ ((k+1)^2-1-n)

theorem within_block (k n m : Nat) (hn : k^2 ≤ n) (order : n<m)
    (hm : m < (k+1)^2) : weight k m * fact (m-n) ≤ weight k n := by
  have expand : (k+1)^2 = k^2+2*k+1 := by grind
  have d := fact_le_pow (m-n) (2*k+2) (by omega)
  have split : (k+1)^2-1-n = ((k+1)^2-1-m)+(m-n) := by omega
  simp only [weight]
  conv => rhs; rw [split,Nat.pow_add]
  exact Nat.mul_le_mul_left _ d

theorem unique_visit (k : Nat) (visits : Nat → Prop)
    (coeff : ∀ n m, k^2 ≤ n ∧ n < (k+1)^2 → k^2 ≤ m ∧ m < (k+1)^2 →
      visits n → visits m → n<m →
      weight k n < weight k m * fact (m-n))
    (n m : Nat) (hn : k^2 ≤ n ∧ n < (k+1)^2)
    (hm : k^2 ≤ m ∧ m < (k+1)^2) (vn : visits n) (vm : visits m) : n=m := by
  rcases Nat.lt_trichotomy n m with h | h | h
  · have := coeff n m hn hm vn vm h; have := within_block k n m hn.1 h hm.2; omega
  · exact h
  · have := coeff m n hm hn vm vn h; have := within_block k m n hm.1 h hn.2; omega
end DerivativeVisits
#print axioms DerivativeVisits.unique_visit
