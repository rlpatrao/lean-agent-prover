/-
Worked example: (a + b)^2 = a^2 + 2ab + b^2 for natural numbers.
Two versions: one automated, one built step by step.
-/

theorem square_of_sum (a b : Nat) : (a + b)^2 = a^2 + 2*a*b + b^2 := by
  grind

theorem square_of_sum_by_steps (a b : Nat) : (a + b)^2 = a^2 + 2*a*b + b^2 := by
  calc (a + b)^2
      = (a + b) * (a + b)           := by rw [Nat.pow_two]
    _ = a*a + a*b + (b*a + b*b)     := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    _ = a*a + a*b + (a*b + b*b)     := by rw [Nat.mul_comm b a]
    _ = a*a + 2*a*b + b*b           := by rw [Nat.two_mul, Nat.add_mul]; omega
    _ = a^2 + 2*a*b + b^2           := by rw [Nat.pow_two, Nat.pow_two]
